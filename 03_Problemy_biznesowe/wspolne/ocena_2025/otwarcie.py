"""Jednorazowy punkt wejścia, poza Make i notebookami."""

import argparse
import hashlib
import json
import os
import platform
import re
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from wspolne.zamrozenie.integralnosc import (
    PUBLICZNE, ROOT, PROTOKOL, SHA_PROTOKOLU, sha, sprawdz, wymagaj,
)
from .rozliczenie import HISTORIA, lista, pomiary, tabele

TU = Path(__file__).resolve().parent
PANEL = "54cd4850bfcbba28fbd57c1aa08f05619721089eb1cde8ead252ed1676d1fb94"
BDL = ROOT / "01_Dane/01_GUS_BDL/processed/bdl-v1/manifest.json"
SKROTY = {
    BDL: "df9fde944484cb79d54b6a17c7a62c7f5578ba688c659554b08f54557b962007",
    ROOT / PROTOKOL: SHA_PROTOKOLU,
    PUBLICZNE / "manifest.json": "86e4d2687d836b76450f9be1061f382fd67864ec4505156fc9a53a94558def3f",
    HISTORIA / "porownanie.csv": "cf0b773f20baff44bfa61c54b4cf6e19b6baf77ebfcd8f143516b1b6f06db0e5",
    HISTORIA / "top10.csv": "238ce2edbcbce4d84fc27ec50d1c93aa2d4d53d8c6f42fb375b068d7159b1402",
}


def teraz():
    return datetime.now(timezone.utc).isoformat()


def zapisz(plik, obiekt):
    with plik.open("x", encoding="utf-8") as f:
        print(json.dumps(obiekt, indent=2, ensure_ascii=False), file=f)


def kontrola():
    for plik, oczekiwany in SKROTY.items():
        wymagaj(sha(plik) == oczekiwany, str(plik))
    return lista()


def zarezerwuj(folder, repo=TU):
    wymagaj(not (repo / "wyniki").exists(), "Test już zapisany w repozytorium.")
    folder.mkdir(exist_ok=False)


def utrwal(folder, dane, lista):
    t = pomiary(dane)
    t.to_csv(folder / "pomiary.csv", index=False, mode="x")
    for klucz, tabela in tabele(lista, t).items():
        tabela.to_csv(folder / (klucz + ".csv"), index=False, mode="x")
    zapisz(folder / "manifest.json", dict(koniec_utc=teraz(), pliki={
        p.name: sha(p) for p in sorted(folder.iterdir())}))
    print("Zapisano wyniki, SHA-256 manifestu", sha(folder / "manifest.json"))


def wykonaj():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--otworz-raz", choices=["2025-v1"], required=True)
    parser.parse_args()
    folder = Path("/zapis/wyniki")
    wersja = os.environ["KOD_OCENY"]
    wymagaj(re.fullmatch("[0-9a-f]{40}", wersja), "Commit oceny")
    prognozy = kontrola()
    m = sprawdz(PUBLICZNE)
    zarezerwuj(folder)
    dane = Path("/panel.csv").read_bytes()
    wymagaj(hashlib.sha256(dane).hexdigest() == PANEL, "Panel GUS")
    zapisz(folder / "otwarcie.json", dict(
        start_utc=teraz(), wydanie=m["wersja"], pakiety=m["pakiety"], kod_oceny=wersja,
        zamrozenie="0801db7abc6718bf9a2d756ba5a7e607523c6608", dokumentacja="af52e8b",
        zrodlo="GUS BDL bdl-v1 2026-12-02", panel_sha256=PANEL,
        sha256={str(k.relative_to(ROOT)): v for k, v in SKROTY.items()},
        python=platform.python_version(), biblioteki={
            k: version(k) for k in ("numpy", "pandas", "scikit-learn")}))
    utrwal(folder, dane, prognozy)


if __name__ == "__main__":
    wykonaj()
