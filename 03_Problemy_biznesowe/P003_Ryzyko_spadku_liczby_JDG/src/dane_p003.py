"""Wspólne klucze z P001, klasy oraz historia dostępna przed prognozą."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

MODUL = Path(__file__).resolve().parents[1]
P001 = MODUL.parent / "P001_Prognozowanie_zmiany_liczby_JDG"
sys.path.insert(0, str(P001 / "src"))
from dane_p001 import A, B as B_P001, KLUCZ, PANEL, historia, podzial, przygotuj, wczytaj

CFG = yaml.safe_load((MODUL / "config.yaml").read_text(encoding="utf-8"))
DODATKOWE = ["spadki_3", "zmiennosc_3"]
B = B_P001 + DODATKOWE
CECHY = {"A": A, "B": B}


def okna(panel):
    """Trzy zmiany wymagają czterech kolejnych stanów pod tym samym TERYT."""
    x = historia(panel)[["teryt", "rok", "roczna"]].copy()
    # Maskuję nieznany znak. Samo porównanie NaN < 0 dałoby False.
    x["spadek"] = x.roczna.lt(0).where(x.roczna.notna()).astype(float)
    g = x.groupby("teryt", sort=False)[["spadek", "roczna"]].rolling(3)
    x["spadki_3"] = g["spadek"].sum().droplevel(0)
    x["zmiennosc_3"] = g["roczna"].std(ddof=0).droplevel(0)
    return x[["teryt", "rok"] + DODATKOWE]


def proba(panel):
    """Wyprowadzam klasę z etykiety regresji. Stany i prognozy P001 nie są wejściami."""
    d = przygotuj(panel).rename(columns={"y": "zmiana"})
    if d.zmiana.isna().any():
        raise ValueError("Brak zmiany w parze stanów.")
    d["y"] = d.zmiana.lt(0).astype(int)
    dodatkowe = okna(panel.loc[panel.rok <= d.rok.max()])
    d = d.merge(dodatkowe, how="left", on=["teryt", "rok"], validate="1:1")
    if not d.spadki_3.isna().equals(d.pelna_srednia.isna()):
        raise ValueError("Niezgodna ciągłość historii.")
    return d


def porownanie_p001(dane):
    """Porównuję te same obserwacje. Do regresji nie dopasowuję już żadnego modelu."""
    zapis = pd.read_csv(P001 / "results/prognozy.csv", dtype={"teryt": "string"})
    wal = dane.loc[dane.rok_y.isin(CFG["walidacja"])]
    wspolne = wal.merge(zapis[KLUCZ + ["y", "ostatnia", "B_las"]],
                        on=KLUCZ, suffixes=("", "_p001"), validate="1:1")
    if len(wspolne) != len(wal) or len(wspolne) != len(zapis):
        raise ValueError("Próby P001 i P003 muszą być identyczne.")
    np.testing.assert_array_equal(wspolne.zmiana, wspolne.y_p001)
    np.testing.assert_array_equal(wspolne.ostatnia, wspolne.ostatnia_p001)
    return wspolne.sort_values(KLUCZ).set_index(KLUCZ).B_las
