"""Przygotowuję dla Compose tylko lata 2012–2023. Na hoście wystarczy Python 3.11+."""

import argparse
import hashlib
import json
import tempfile
from pathlib import Path
from zipfile import ZipFile

import build

GUS = Path(__file__).resolve().parents[1]
ROBOCZY = GUS / "work/rozwoj/01_GUS_BDL/processed/bdl-v1"
LATA = range(2012, 2024)
SKROT = "a1c6494c32966df1065fcc7c9dd3e21a4e677d559e226a38b54d92dc8a4f767d"


def wycinek(plik):
    with plik.open("rb") as f:
        naglowek = next(f)
        if not naglowek.startswith(b"teryt,rok,"):
            raise ValueError("Nieznany układ panelu.")
        return naglowek + b"".join(w for w in f if int(w.split(b",", 2)[1]) in LATA)


def filtruj(plik, cel):
    """W tych eksportach rok jest zawsze piątym polem od końca.

    Sprawdzam pozycję w nagłówku. Do parsera wartości i słownika nazw
    dopuszczam tylko wiersze z dozwolonych roczników.
    """
    with ZipFile(plik) as z, ZipFile(cel, "x") as kopia:
        nazwa, = z.namelist()
        with z.open(nazwa) as dane, kopia.open(nazwa, "w") as wynik:
            naglowek = next(dane)
            if naglowek.rsplit(b";", 5)[1] != b'"Rok"':
                raise ValueError(f"Nieznana pozycja roku w {plik.name}")
            wynik.write(naglowek)
            for w in dane:
                rok = int(w.rsplit(b";", 5)[1].strip(b'"'))
                if rok in LATA:
                    wynik.write(w)


def odtworz():
    with tempfile.TemporaryDirectory() as katalog:
        praca = Path(katalog)
        wynik = praca / "wynik"
        wynik.mkdir()
        for linia in (GUS / "SHA256SUMS").read_text().splitlines():
            sha, nazwa = linia.split("  ")
            if not nazwa.startswith("raw/bdl-v1/"):
                continue
            plik = GUS / nazwa
            if build.sha(plik) != sha:
                raise ValueError(f"Zmienione archiwum {plik.name}")
            if plik.name == "metadane_i_proba.zip":
                with ZipFile(plik) as z:
                    for n in z.namelist():
                        if "-vars" in n or "-subject" in n:
                            z.extract(n, praca)
            else:
                filtruj(plik, praca / plik.name)
        build.build(praca, praca, wynik, lata=LATA)
        return (wynik / "panel.csv").read_bytes()


def przygotuj(archiwa=False):
    panel = wycinek(GUS / "processed/bdl-v1/panel.csv")
    if hashlib.sha256(panel).hexdigest() != SKROT:
        raise ValueError("Niezgodny wycinek bdl-v1. Sprawdź wersję i integralność źródła.")
    if archiwa:
        zrodlo = odtworz()
        if zrodlo != panel:
            raise ValueError("Odtworzony wycinek różni się od wersji referencyjnej.")
        panel = zrodlo
    ROBOCZY.mkdir(parents=True, exist_ok=True)
    for folder in ("database", "01_GUS_BDL/src", "01_GUS_BDL/tests", "01_GUS_BDL/notebooks"):
        (GUS / "work/rozwoj" / folder).mkdir(exist_ok=True)
    (GUS / "work/raporty").mkdir(exist_ok=True)
    (ROBOCZY / "panel.csv").write_bytes(panel)
    (ROBOCZY / "manifest.json").write_text(json.dumps(
        dict(panel_sha256=SKROT, lata=list(LATA), wiersze=29734, wydanie="bdl-v1")))
    print("Zgodny wycinek 2012–2023", SKROT)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiwa", action="store_true")
    przygotuj(parser.parse_args().archiwa)
