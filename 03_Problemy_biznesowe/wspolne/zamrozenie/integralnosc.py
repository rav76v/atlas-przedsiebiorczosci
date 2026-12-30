"""Sprawdzam wydanie SHA-256 bez uczenia, odczytu panelu projektu i deserializacji."""

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WERSJA = "2025-v1"
PUBLICZNE = Path(__file__).parent / WERSJA
LOKALNE = ROOT / "modele_lokalne" / WERSJA
ZGODA = "3e29193ebfb8aae221e1107dd1c7d446e4078ab4"
PROTOKOL = "docs/PROTOKOL_TESTU_KONCOWEGO_2025.md"
SHA_PROTOKOLU = "2d8549ec3aad9f4de9217aa499ded89e5afb814cc2cda761d37f28695556b23a"
MODELE = {
    "P001": ["B_las"],
    "P002": ["B_las", "C_las", "B_boosting"],
    "P003": ["B_las_bez"],
}
IDENTYFIKATORY = [f"{p}/{n}" for p, grupa in MODELE.items() for n in grupa]


def wymagaj(ok, opis):
    if not ok:
        raise ValueError(opis)


def sha(plik):
    with plik.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def sumy(folder):
    return {p.relative_to(folder).as_posix(): sha(p) for p in sorted(folder.rglob("*"))
            if p.is_file() and p.name not in {"manifest.json", "SHA256SUMS"}}


def sprawdz(folder, pakiety=False):
    plik = folder / "manifest.json"
    wymagaj((folder / "SHA256SUMS").read_text() == f"{sha(plik)}  manifest.json\n",
            "Niezgodny manifest.")
    m = json.loads(plik.read_bytes())
    wymagaj(m["wersja"] == WERSJA and m["zatwierdzenie"] == ZGODA
            and m["zrodla"][PROTOKOL] == SHA_PROTOKOLU
            and m["finalisci"] == IDENTYFIKATORY, "Niewłaściwe wydanie.")
    oczekiwane = dict(m["pliki"])
    for ident in IDENTYFIKATORY:
        nazwa = ident + "/metadata.json"
        wymagaj(sha(folder / nazwa) == oczekiwane[nazwa], nazwa)
        dane = json.loads((folder / nazwa).read_bytes())
        binarny = ident + "/pipeline.pkl"
        wymagaj(dane["model_sha256"] == m["pakiety"][binarny]
                and dane["final"]["id"] == ident, ident)
    if pakiety:
        oczekiwane.update(m["pakiety"])
    obecne = sumy(folder)
    rozne = sorted(k for k in obecne.keys() | oczekiwane.keys()
                   if obecne.get(k) != oczekiwane.get(k))
    wymagaj(not rozne, f"Niezgodność plików wydania {rozne}")
    return m


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lokalne", action="store_true")
    parser.add_argument("--kod", action="store_true")
    opcje = parser.parse_args()
    m = sprawdz(PUBLICZNE)
    if opcje.lokalne:
        wymagaj(sprawdz(LOKALNE / "wydanie", True) == m, "Różne manifesty.")
        for nazwa, skrot in m["dane"].items():
            wymagaj(sha(LOKALNE / "wejscie" / nazwa) == skrot, nazwa)
    if opcje.kod:
        for nazwa, skrot in m["zrodla"].items():
            wymagaj(sha(ROOT / nazwa) == skrot, nazwa)
    print("Zgodne wydanie", WERSJA, "SHA-256 manifestu", sha(PUBLICZNE / "manifest.json"))
