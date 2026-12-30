"""Sprawdzam rzeczywiste modele względem wydanych prognoz, bez etykiet."""

from pathlib import Path

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from api import app, MODELE

KODY = ["1609132", "0206011", "2211023", "0201011", "0201022", "1018012", "1465011"]


@pytest.fixture(scope="module")
def klient():
    with TestClient(app) as c:
        yield c


@pytest.mark.parametrize("kod", KODY)
@pytest.mark.parametrize("p", MODELE)
def test_modele(klient, kod, p):
    z = pd.read_csv(Path("/wzorzec") / p / "prognozy.csv", dtype={"teryt": str}).set_index("teryt").loc[kod]
    wynik = klient.post("/predict", json={"teryt": kod, "problem": p})
    assert wynik.status_code == 200
    d = wynik.json()
    assert d["teryt"] == kod and d["rok"] == 2025 and d["dane_do"] == 2023
    assert set(d["prognozy"]) == set(MODELE[p])
    assert d["pelna_historia"] == z.pelna_historia
    for pole, wartosc in {**d["prognozy"], **d["odniesienia"]}.items():
        assert wartosc == pytest.approx(float(z[pole]), abs=1e-10)
    if p == "P003":
        assert (d["prog"], d["miejsce"], d["top10"], d["alarm"]) == (.80, z.miejsce, z.top10, z.alarm)
    assert not {"y", "pomiar", "P001", "P002", "P003"} & set(d)
    assert not Path("/dane/rozliczone.csv").exists()


@pytest.mark.parametrize("parametry,status", [
    ({"teryt": 1609132}, 422), ({"teryt": "0000001"}, 404), ({"teryt": "201011"}, 422),
    ({"model": "B_las_bez"}, 422), ({"problem": "P004"}, 422), ({"rok": 2026}, 422),
    ({"y": 2}, 422), ({"model": "C_las"}, 200),
])
def test_wejscie(klient, parametry, status):
    r = klient.post("/predict", json={"teryt": "1609132", "problem": "P002", **parametry})
    assert r.status_code == status
    if status == 200:
        assert set(r.json()["prognozy"]) == {"C_las"}
