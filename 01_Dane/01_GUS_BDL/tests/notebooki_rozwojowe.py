"""Wykonuję jądra w pamięci, bez nadpisywania lekcji w Git."""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

gus = Path(__file__).resolve().parents[1]
ml = gus.parents[1] / "03_Problemy_biznesowe"
lekcje = [next(gus.glob("notebooks/08_*.ipynb"))]
for modul in sorted(ml.glob("P00[123]_*")):
    # Pomijam 04 (historyczne strojenie i refit) oraz 05 (powtórne dopasowanie lasu).
    for nr in ("01", "02", "03", "06"):
        lekcje.extend(sorted(modul.glob(f"notebooks/{nr}_*.ipynb")))
if len(lekcje) != 11:
    raise ValueError("Sprawdź zestaw lekcji rozwojowych.")
for plik in lekcje:
    n = nbformat.read(plik, as_version=4)
    NotebookClient(n, timeout=360, kernel_name="python3").execute(cwd=str(plik.parent))
    nbformat.validate(n)
    print("OK", plik.name, flush=True)
