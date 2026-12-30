"""Tworzę dwa rozłączne zestawy plików do odczytu. Nie uruchamiam ML."""

import hashlib
import json
import filecmp
import shutil
import subprocess
from tempfile import NamedTemporaryFile
from pathlib import Path

TUTAJ = Path(__file__).resolve().parent
ROOT = TUTAJ.parent
ROBOCZE = TUTAJ / "robocze"
API = ROBOCZE / "api"
UI = ROBOCZE / "widok"
GUS = Path("01_Dane/01_GUS_BDL/processed/bdl-v1")
ML = ROOT / "03_Problemy_biznesowe/wspolne"
ANALIZA = ROOT / "02_Analiza_gospodarki"
LOKALNE = ROOT / "modele_lokalne/2025-v1"
PUBLICZNE = ML / "zamrozenie/2025-v1"
OCENA = ML / "ocena_2025/wyniki"


def sprawdz(plik, skrot):
    if not plik.is_file() or hashlib.sha256(plik.read_bytes()).hexdigest() != skrot:
        raise ValueError(f"Brak lub inna wersja pliku {plik.relative_to(ROOT)}")


def kopia(plik, cel):
    cel.parent.mkdir(parents=True, exist_ok=True)
    if cel.is_file() and filecmp.cmp(plik, cel, shallow=False):
        return
    with NamedTemporaryFile(dir=cel.parent, delete=False) as plik_tmp:
        tmp = Path(plik_tmp.name)
    try:
        shutil.copyfile(plik, tmp)
        tmp.chmod(0o644)
        tmp.replace(cel)
    finally:
        tmp.unlink(missing_ok=True)


def galaz_dokumentacji():
    """Rozpoznaj lokalny main po scaleniu. Nie pobieraj danych ani adresu zdalnego."""
    try:
        wynik = subprocess.run(["git", "branch", "--show-current"], cwd=ROOT,
                               capture_output=True, text=True, timeout=3)
    except (OSError, subprocess.TimeoutExpired):
        return "wydanie/przygotowanie"
    return "main" if wynik.returncode == 0 and wynik.stdout.strip() == "main" else "wydanie/przygotowanie"


def przygotuj():
    sprawdz(PUBLICZNE / "manifest.json", "86e4d2687d836b76450f9be1061f382fd67864ec4505156fc9a53a94558def3f")
    sprawdz(OCENA / "manifest.json", "b97bdd1cc11ace06028146413952c2548e53bdd7d48923fe8302bc4b985e465f")
    m = json.loads((PUBLICZNE / "manifest.json").read_bytes())
    for nazwa, skrot in m["zrodla"].items():
        sprawdz(ROOT / nazwa, skrot)
        kopia(ROOT / nazwa, API / nazwa)
    for nazwa, skrot in m["dane"].items():
        p = LOKALNE / "wejscie" / nazwa
        sprawdz(p, skrot)
        kopia(p, API / GUS / nazwa)
    for nazwa, skrot in m["pakiety"].items():
        p = LOKALNE / "wydanie" / nazwa
        sprawdz(p, skrot)
        kopia(p, API / "modele" / nazwa)
    for nazwa, skrot in m["pliki"].items():
        p = PUBLICZNE / nazwa
        sprawdz(p, skrot)
        if p.name == "prognozy.csv":
            kopia(p, ROBOCZE / "wzorzec" / nazwa)
        if p.name == "metadata.json":
            kopia(p, API / "modele" / nazwa)
            kopia(p, UI / "metryki" / nazwa)
    for nazwa in ("manifest.json", "populacja.csv", "P003/ranking.csv"):
        kopia(PUBLICZNE / nazwa, API / nazwa)
    for nazwa in ("populacja.csv", "P003/ranking.csv"):
        kopia(PUBLICZNE / nazwa, UI / Path(nazwa).name)
    for plik, skrot in json.loads((OCENA / "manifest.json").read_bytes())["pliki"].items():
        sprawdz(OCENA / plik, skrot)
        if plik not in ("pomiary.csv", "skoki.csv", "braki.csv"):
            kopia(OCENA / plik, UI / plik)
    for p in ANALIZA.glob("0[123567]_*/01_JDG/src/*.py"):
        kopia(p, UI / "analizy" / p.name)
    segmenty = next(ANALIZA.glob("07_*/01_JDG/results/segmenty_2024.csv"))
    sprawdz(segmenty, "c4c8a7d8a7b9d0d934be01f977677c017ceb97da300345ed9f75f41ca2f38395")
    kopia(segmenty, UI / segmenty.name)
    panel = ROOT / GUS / "panel.csv"
    sprawdz(panel, "54cd4850bfcbba28fbd57c1aa08f05619721089eb1cde8ead252ed1676d1fb94")
    with panel.open("rb") as f, NamedTemporaryFile(dir=ROBOCZE) as wy:
        wy.write(next(f))
        wy.writelines(r for r in f if 2012 <= int(r.split(b",", 2)[1]) <= 2024)
        wy.flush()
        kopia(Path(wy.name), UI / "historia.csv")
    # Do widoku przekazujemy jedynie nazwę gałęzi, bez dostępu do katalogu .git.
    (UI / "galaz.txt").write_text(galaz_dokumentacji(), encoding="utf-8")
    print("Zgodne pakiety 2025-v1 i wyniki. Przygotowałem dane API i widoku.")


if __name__ == "__main__":
    przygotuj()
