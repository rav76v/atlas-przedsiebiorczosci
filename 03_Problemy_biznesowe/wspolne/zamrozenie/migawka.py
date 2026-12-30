"""Kopiuję do nowego katalogu tylko kod z Git oraz znany wycinek B2 z dysku."""

import argparse
import fnmatch
import json
import shutil
import subprocess
from pathlib import Path

from integralnosc import LOKALNE, PROTOKOL, ROOT, ZGODA, sha, wymagaj


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def przygotuj(cel, wersja, obraz):
    commit = git("rev-parse", "--verify", wersja + "^{commit}").decode().strip()
    git("merge-base", "--is-ancestor", ZGODA, commit)
    cel.mkdir(exist_ok=False)
    gus = "01_Dane/01_GUS_BDL"
    ml = "03_Problemy_biznesowe"
    wsp = ml + "/wspolne"
    wzorce = [
        f"{gus}/src/*.py", f"{gus}/src/sources.json",
        "02_Analiza_gospodarki/0[12356]_*/01_JDG/src/*.py",
        f"{ml}/P00[123]_*/src/*.py", f"{ml}/P00[123]_*/config.yaml",
        f"{ml}/P00[123]_*/results/kandydat.json", f"{wsp}/results/porownanie.csv",
        f"{wsp}/*.py", f"{wsp}/zamrozenie/*.py", PROTOKOL, "Dockerfile", "requirements.txt",
    ]
    zrodla = {}
    for nazwa in git("ls-tree", "-r", "--name-only", commit).decode().splitlines():
        p = Path(nazwa)
        if not any(len(p.parts) == len(Path(w).parts) and fnmatch.fnmatchcase(nazwa, w) for w in wzorce):
            continue
        plik = cel / p
        plik.parent.mkdir(exist_ok=True, parents=True)
        plik.write_bytes(git("show", f"{commit}:{nazwa}"))
        zrodla[nazwa] = sha(plik)
    dane = cel / gus / "processed/bdl-v1"
    dane.mkdir(parents=True)
    for nazwa, skrot in [
        ("manifest.json", "f3a5ac5bbbf60b7136495b5dfb60d4810c36cb2bcb6af3c12fcdd2b6e1d06422"),
        ("panel.csv", "a1c6494c32966df1065fcc7c9dd3e21a4e677d559e226a38b54d92dc8a4f767d"),
    ]:
        plik = LOKALNE / "wejscie" / nazwa
        wymagaj(not plik.is_symlink() and sha(plik) == skrot, nazwa)
        shutil.copyfile(plik, dane / nazwa)
    opis = dict(commit=commit, zrodla=zrodla, obraz=obraz)
    (cel / "pochodzenie.json").write_text(json.dumps(opis, sort_keys=True))
    print(commit, len(zrodla), "plików kodu, ustawień i referencji oraz wycinek B2.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cel", type=Path)
    parser.add_argument("wersja")
    parser.add_argument("obraz")
    args = parser.parse_args()
    przygotuj(args.cel, args.wersja, args.obraz)
