"""Odtworzenie czterech okien walidacji. Osobny katalog na każdy przebieg."""

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from tempfile import mkdtemp

KATALOG = Path(__file__).resolve().parent / "robocze" / "walidacja"
RAPORTY = ("braki.csv", "porownanie.csv", "prognozy.csv", "top10.csv")
REJESTR = "przebieg.json"
WZOR = re.compile(r"wal-[0-9]{8}T[0-9]{12}-[a-z0-9_]{8}")


def foldery():
    if KATALOG.resolve() != KATALOG:
        raise ValueError("Katalog roboczy nie może być dowiązaniem.")
    return sorted(p for p in KATALOG.glob("wal-*") if WZOR.fullmatch(p.name))


def spis(folder):
    """Sumy tylko dla plików w tym przebiegu, bez podążania za dowiązaniami."""
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Nieznany katalog {folder}")
    wynik = {}
    for p in sorted(folder.rglob("*")):
        if p.is_symlink() or not (p.is_dir() or p.is_file()):
            raise ValueError(f"Nieznany typ pliku {p}")
        if p.is_file() and p != folder / REJESTR:
            wynik[p.relative_to(folder).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return wynik


def zapisz(folder, etap, wersje):
    dane = dict(katalog=folder.name, etap=etap, wersje=wersje,
                czas_utc=datetime.now(timezone.utc).isoformat(), pliki=spis(folder))
    plik = folder / REJESTR
    plik.write_text(json.dumps(dane, indent=2, sort_keys=True) + "\n")


def sprawdz(folder):
    pliki = spis(folder)
    opis = json.loads((folder / REJESTR).read_text())
    if (opis["katalog"] != folder.name or not pliki or opis["pliki"] != pliki
            or opis["etap"] not in ("train", "evaluate")):
        raise ValueError(f"Niezgodny zapis {folder}. Zachowuję pliki.")
    return opis


def clean():
    """Usuwaj tylko rozpoznane, niezmienione wyniki programu."""
    wzor = re.compile(r"202[0-3]/P00[123]/(?:(?:C_las/|B_boosting/)?"
                      r"(?:metadata\.json|pipeline\.pkl)|X\.csv|prognozy\.csv)")
    for folder in foldery():
        try:
            pliki = sprawdz(folder)["pliki"]
        except (ValueError, KeyError, TypeError, OSError):
            print("Pozostawiono niekompletny lub zmieniony katalog", folder.name)
            continue
        if "rejestr.csv" not in pliki or any(
            p not in (*RAPORTY, "rejestr.csv") and not wzor.fullmatch(p) for p in pliki
        ):
            print("Nieznany zestaw plików, pomijam", folder.name)
            continue
        # Ścieżki pochodzą ze sprawdzonego spisu, bez rekursywnego kasowania.
        katalogi = set()
        for nazwa in (*pliki, REJESTR):
            p = folder / nazwa
            p.unlink()
            katalogi.update((folder / nazwa).parents[:len(Path(nazwa).parts)])
        for p in sorted(katalogi, key=lambda x: -len(x.parts)):
            if not any(p.iterdir()):
                p.rmdir()
        print("Usunięto produkty przebiegu", folder.name)


def wykonaj(etap):
    if etap == "clean":
        clean()
        return

    import pandas as pd
    from wspolne.pakiety import wersje
    from wspolne.porownanie import ocen, sprawdz_zapis
    from wspolne.wydanie import wydaj_wszystkie

    poprzednie = foldery()
    if etap == "train":
        KATALOG.mkdir(exist_ok=True, parents=True)
        data = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        folder = Path(mkdtemp(prefix=f"wal-{data}-", dir=KATALOG))
        wydaj_wszystkie(folder)
        sprawdz_zapis(folder)
        zapisz(folder, etap, wersje())
    else:
        if not poprzednie:
            raise SystemExit("Najpierw wykonaj make train.")
        folder = poprzednie[-1]
        stan = sprawdz(folder)
        if stan["etap"] == "train":
            ocen(folder)
        else:
            sprawdz_zapis(folder)
        for nazwa in RAPORTY:
            def odczytaj(plik):
                return pd.read_csv(plik, dtype={"teryt": "string"})

            wzorzec = Path(__file__).parent / "results" / nazwa
            pd.testing.assert_frame_equal(odczytaj(wzorzec), odczytaj(folder / nazwa),
                                          check_dtype=False, check_exact=False,
                                          rtol=1e-7, atol=1e-7)
        if stan["etap"] == "train":
            zapisz(folder, etap, wersje())
        print("Zgodne prognozy walidacyjne, miary, braki i ranking.")
    print("Wyniki", folder)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("etap", choices=("train", "evaluate", "clean"))
    wykonaj(parser.parse_args().etap)
