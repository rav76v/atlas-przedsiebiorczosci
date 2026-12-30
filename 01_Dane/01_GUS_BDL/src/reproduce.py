"""Odtwarzam bdl-v1 bez sieci i porównuję pliki z zapisanym wydaniem."""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
DATA = HERE.parent


def main():
    # Zaczynam od sum kontrolnych. Rozpoznaję w ten sposób zmianę pliku
    # wejściowego jeszcze przed rozpakowaniem archiwów i budową tabeli.
    for line in (DATA / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        with (DATA / name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"Niezgodny SHA-256: {name}")
    raw = DATA / "raw/bdl-v1"
    frozen = DATA / "processed/bdl-v1"
    # Używam katalogu tymczasowego, żeby wynik próby nie nadpisał oryginału.
    # Po porównaniu Python automatycznie sprząta pliki robocze.
    with tempfile.TemporaryDirectory() as work:
        meta, panel = Path(work, "meta"), Path(work, "panel")
        with ZipFile(raw / "metadane_i_proba.zip") as archive:
            archive.extractall(meta)
        subprocess.run([sys.executable, HERE / "build.py", raw, meta, panel], check=True)
        subprocess.run([sys.executable, HERE / "verify.py", panel, meta, "--pilot-csv",
                        panel / "proba_bochenska.csv"], check=True)
        if {p.name for p in panel.iterdir()} != {p.name for p in frozen.iterdir()}:
            raise ValueError("Inny zestaw plików wydania")
        for p in panel.iterdir():
            if p.read_bytes() != (frozen / p.name).read_bytes():
                raise ValueError(f"Różnica po odtworzeniu: {p.name}")
        print("Wszystkie pliki wydania bdl-v1 są identyczne bajtowo.")


if __name__ == "__main__":
    main()
