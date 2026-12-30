"""Uruchamiamy 11 notebooków na danych rozwojowych z lat 2012–2023.

Zaczynamy od kontroli jakości danych GUS. Następnie przechodzimy do
wybranych notebooków z trzech problemów biznesowych. Sprawdzamy, czy ich
komórki wykonują się w nowych jądrach bez ręcznego przygotowania zmiennych.

Polecenie make notebooki-rozwojowe uruchamia ten skrypt. Wyniki komórek
przechowujemy w pamięci, bez zapisywania ich w plikach .ipynb.
"""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

# Ścieżki wyznaczamy względem tego skryptu. Katalogi 01_Dane
# i 03_Problemy_biznesowe mają wspólny katalog nadrzędny.
gus = Path(__file__).resolve().parents[1]
ml = gus.parents[1] / "03_Problemy_biznesowe"

# Notebook 08 sprawdza jakość danych przed przejściem do modeli.
lekcje = [next(gus.glob("notebooks/08_*.ipynb"))]

# W każdym z trzech problemów wybieramy lekcje 01–03.
# Dodatkową lekcję 06 o błędach prognozy ma tylko P002.
for modul in sorted(ml.glob("P00[123]_*")):
    # Pomijamy 04 i 05, żeby nie powtarzać strojenia ani dopasowywania modeli.
    for nr in ("01", "02", "03", "06"):
        lekcje.extend(sorted(modul.glob(f"notebooks/{nr}_*.ipynb")))

# Oczekujemy 1 notebooka GUS, 3 z P001, 4 z P002 i 3 z P003.
# Bez tej kontroli brak pliku mógłby pozostać niezauważony.
if len(lekcje) != 11:
    raise ValueError("Sprawdź zestaw lekcji rozwojowych.")

# Każdy notebook zaczyna pracę we własnym katalogu. Po wykonaniu
# komórek sprawdzamy strukturę dokumentu bez zapisywania go na dysku.
for plik in lekcje:
    n = nbformat.read(plik, as_version=4)
    NotebookClient(n, timeout=360, kernel_name="python3").execute(cwd=str(plik.parent))
    nbformat.validate(n)
    print("OK", plik.name, flush=True)
