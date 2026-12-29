"""Odtwarzamy przygotowanie panelu GUS w notebookach od 01 do 07.

Każdy notebook uruchamiamy w osobnym jądrze Pythona. Dzięki temu możemy
sprawdzić, czy kolejne etapy działają bez zmiennych pozostawionych w pamięci
po ręcznej pracy w JupyterLab. Między etapami przekazujemy pliki robocze.

Na końcu porównujemy z wydaniem bdl-v1 dwa pliki CSV. Pierwszy powstaje
w Pandas, drugi po zapisaniu danych w PostgreSQL i odczytaniu ich przez SQL.
"""

import hashlib
from pathlib import Path

import nbformat
from nbclient import NotebookClient

KATALOG = Path(__file__).resolve().parents[1]

# Zachowujemy kolejność ćwiczeń. Na przykład notebook 07 wczytuje CSV
# przygotowany przez notebook 06. Notebook 08 ma osobny test jakości.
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
    """Uruchamiamy kolejne notebooki i porównujemy zapisane pliki CSV."""
    notebooki = KATALOG / "notebooks"
    for nazwa in LEKCJE:
        print(f"Wykonuję {nazwa}", flush=True)
        lekcja = nbformat.read(notebooki / nazwa, as_version=4)
        # Przed wykonaniem komórek sprawdzamy strukturę pliku .ipynb.
        nbformat.validate(lekcja)

        # Ustawiamy katalog roboczy na folder notebooków, żeby ścieżki względne
        # prowadziły do właściwych plików. Limit 420 sekund dotyczy jednej komórki.
        klient = NotebookClient(
            lekcja,
            kernel_name="python3",
            timeout=420,
            resources={"metadata": {"path": str(notebooki)}},
        )
        klient.execute()

    # Samo wykonanie komórek bez błędu nie gwarantuje poprawności wyniku.
    # Czytamy oba pliki jako bajty, więc wykryjemy nawet zmianę zapisu liczb
    # lub kolejności wierszy. Plik wzorcowy pozostaje bez zmian.
    wzorzec = (KATALOG / "processed" / "bdl-v1" / "panel.csv").read_bytes()
    for nazwa in ("panel.csv", "panel_z_postgresql.csv"):
        plik = notebooki / "robocze" / "bdl-v1" / nazwa
        if plik.read_bytes() != wzorzec:
            raise ValueError(f"Plik {nazwa} różni się od wydania bdl-v1.")
    print("Siedem lekcji wykonanych. Oba pliki CSV są identyczne ze wzorcem.")
    print("SHA-256", hashlib.sha256(wzorzec).hexdigest())


if __name__ == "__main__":
    main()
