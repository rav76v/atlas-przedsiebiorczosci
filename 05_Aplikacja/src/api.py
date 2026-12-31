"""Jedna predykcja z odizolowanej historii. Do API nie trafiają wyniki testu."""

import json
import os
from threading import BoundedSemaphore
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

import pandas as pd
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from wspolne.pakiety import prognozuj, wczytaj_model
from wspolne.predykcja import d2
from wspolne.zamrozenie.integralnosc import MODELE, sha, wymagaj

DANE = Path("/dane")
Problem = Literal["P001", "P002", "P003"]


class Zapytanie(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    teryt: str = Field(pattern=r"^[0-9]{6}[123]$")
    problem: Problem
    model: Literal["B_las", "C_las", "B_boosting", "B_las_bez", "wszystkie"] = "wszystkie"


class Odpowiedz(BaseModel):
    teryt: str
    problem: Problem
    wydanie: str = "2025-v1"
    decyzja: str = "2024-12-31"
    dane_do: int = 2023
    rok: int = 2025
    pelna_historia: bool
    prognozy: dict[str, float]
    odniesienia: dict[str, float]
    alarm: bool | None = None
    prog: float | None = None
    miejsce: int | None = None
    top10: bool | None = None


@asynccontextmanager
async def start(app):
    plik = DANE / "manifest.json"
    wymagaj(sha(plik) == "86e4d2687d836b76450f9be1061f382fd67864ec4505156fc9a53a94558def3f",
            "Inny manifest modeli")
    m = json.loads(plik.read_bytes())
    for nazwa in ("populacja.csv", "P003/ranking.csv"):
        wymagaj(sha(DANE / nazwa) == m["pliki"][nazwa], nazwa)
    wymagaj(sha(d2.PANEL) == m["dane"]["panel.csv"], "Inna historia")
    h = d2.wczytaj(2023)
    pakiety = {}
    for p, grupa in MODELE.items():
        for model in grupa:
            nazwa = f"{p}/{model}"
            pakiety[p, model] = wczytaj_model(
                DANE / "modele" / nazwa, m["pliki"][nazwa + "/metadata.json"], h)
    ranking = pd.read_csv(DANE / "P003/ranking.csv", dtype={"teryt": str}).set_index("teryt")
    app.state.zasoby = h, pakiety, ranking
    yield


app = FastAPI(title="Mapa przedsiębiorczości", version="2025-v1", lifespan=start)


@app.get("/health")
def stan():
    return {"stan": "gotowe", "wydanie": "2025-v1"}


# Jedna instancja Uvicorn w środowisku użytkowym. Kontrola zdrowia pozostaje dostępna.
_limit = BoundedSemaphore(1) if os.getenv("ATLAS_PUBLIC") == "1" else None


@app.post("/predict", response_model=Odpowiedz, response_model_exclude_none=True)
def oblicz(q: Zapytanie, request: Request):
    if _limit is None:
        return odpowiedz(q, request)
    if not _limit.acquire(timeout=2):
        raise HTTPException(429, "Trwa inne obliczenie.", headers={"Retry-After": "3"})
    try:
        return odpowiedz(q, request)
    finally:
        _limit.release()


def odpowiedz(q: Zapytanie, request: Request):
    h, pakiety, ranking = request.app.state.zasoby
    p, kod = q.problem, q.teryt
    if kod not in ranking.index:
        raise HTTPException(404, "Kod spoza populacji 2023.")
    if q.model != "wszystkie" and q.model not in MODELE[p]:
        raise HTTPException(422, "Model niedostępny dla tego problemu.")
    wyniki = {}
    for n in MODELE[p] if q.model == "wszystkie" else [q.model]:
        r = prognozuj(pakiety[p, n], h, kod).iloc[0]
        wyniki[n] = float(r[n])
    pola = {"P001": ["zero", "ostatnia", "srednia_3"], "P002": ["baseline"],
            "P003": ["brak", "ostatnia", "czestosc"]}
    reguly = {k: float(r[k]) for k in pola[p]}
    extra = {}
    if p == "P003":
        pozycja = ranking.loc[kod]
        reguly["alarm_czestosc"] = float(pozycja.alarm_czestosc)
        reguly["P001_las"] = float(pozycja.P001_las)
        extra = dict(alarm=bool(r.alarm), prog=pakiety[p, n][1]["reguly"]["prog"],
                     miejsce=int(pozycja.miejsce), top10=bool(pozycja.top10))
    return Odpowiedz(teryt=kod, problem=p, pelna_historia=bool(r.pelna_historia),
                     prognozy=wyniki, odniesienia=reguly, **extra)
