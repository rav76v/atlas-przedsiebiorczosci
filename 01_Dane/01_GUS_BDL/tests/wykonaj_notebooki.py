"""Sprawdzam pełną ścieżkę GUS w oddzielnych jądrach Jupytera."""

import hashlib
from pathlib import Path

import nbformat
from nbclient import NotebookClient

KATALOG = Path(__file__).resolve().parents[1]
LEKCJE = [
    "01_Poznanie_zrodla_danych.ipynb",
    "02_Pobieranie_danych.ipynb",
    "03_Poznanie_danych_surowych.ipynb",
    "04_Czyszczenie_i_standaryzacja.ipynb",
    "05_Integracja_danych.ipynb",
    "06_Budowa_panelu.ipynb",
    "07_Import_do_PostgreSQL.ipynb",
]


def main():
    """Uruchamiam zapisany kod, a wyniki komórek pozostawiam w pamięci."""
    notebooki = KATALOG / "notebooks"
    for nazwa in LEKCJE:
        print(f"Wykonuję {nazwa}", flush=True)
        lekcja = nbformat.read(notebooki / nazwa, as_version=4)
        nbformat.validate(lekcja)
        # Każdy klient uruchamia nowe jądro. Błąd komórki kończy sprawdzanie.
        # Katalog startowy jest taki jak po otwarciu pliku w JupyterLab.
        klient = NotebookClient(
            lekcja,
            kernel_name="python3",
            timeout=420,
            resources={"metadata": {"path": str(notebooki)}},
        )
        klient.execute()

    # Porównuję zapisane pliki, więc stary wydruk komórki nie wystarczy do zaliczenia próby.
    wzorzec = (KATALOG / "processed" / "bdl-v1" / "panel.csv").read_bytes()
    for nazwa in ("panel.csv", "panel_z_postgresql.csv"):
        plik = notebooki / "robocze" / "bdl-v1" / nazwa
        if plik.read_bytes() != wzorzec:
            raise ValueError(f"Plik {nazwa} różni się od wydania bdl-v1.")
    print("Siedem lekcji wykonanych. Oba pliki CSV są identyczne ze wzorcem.")
    print("SHA-256", hashlib.sha256(wzorzec).hexdigest())


if __name__ == "__main__":
    main()
