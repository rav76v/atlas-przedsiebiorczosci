"""Sprawdzam istniejące wydanie 2025-v1. Nie dopasowuję modeli."""

import json
from pathlib import Path
import shutil
import sys

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from wspolne.predykcja import historia_do
from wspolne.zamrozenie import trening
from wspolne.zamrozenie.integralnosc import PUBLICZNE, sha, sprawdz


def test_wersja_w_git():
    m = sprawdz(PUBLICZNE)
    assert sha(PUBLICZNE / "manifest.json") == (
        "86e4d2687d836b76450f9be1061f382fd67864ec4505156fc9a53a94558def3f"
    )
    assert (m["trening"], m["populacja"], len(m["pakiety"])) == (24640, 2477, 5)
    assert m["etykiety_do"] == m["wejscie"] == 2023
    assert not list(PUBLICZNE.rglob("*.pkl"))


@pytest.mark.parametrize("plik", ["P002/prognozy.csv", "P003/ranking.csv", "manifest.json"])
def test_wykrywam_zmiane_kopii(tmp_path, plik):
    kopia = tmp_path / "kopia"
    shutil.copytree(PUBLICZNE, kopia, copy_function=shutil.copyfile)
    with (kopia / plik).open("ab") as f:
        f.write(b"X")
    with pytest.raises(ValueError):
        sprawdz(kopia)


def test_zakaz_nadpisania(tmp_path, monkeypatch):
    (tmp_path / "pochodzenie.json").write_text(json.dumps({"zrodla": {}}))
    monkeypatch.setattr(trening, "ROOT", tmp_path)
    monkeypatch.setattr(trening, "WYJSCIE", tmp_path)
    monkeypatch.setattr(trening, "przygotuj", lambda: pytest.fail("za późno"))
    with pytest.raises(ValueError, match="już istnieje"):
        trening.wykonaj()


def test_izolacja_rocznikow():
    probka = pd.DataFrame({"teryt": ["0201011"], "rok": [2023]})
    with pytest.raises(ValueError, match="walidacje"):
        historia_do(probka, 2025)
    for rok in (2024, 2025):
        with pytest.raises(ValueError, match="odizolowanej"):
            historia_do(probka.assign(rok=rok), 2025, koncowy=True)
