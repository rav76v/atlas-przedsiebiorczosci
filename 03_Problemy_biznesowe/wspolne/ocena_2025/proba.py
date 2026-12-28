"""Uruchamiam jawnie w izolacji. Tu panel powstaje od zera w pamięci."""

import json

import numpy as np
import pandas as pd
import pytest

from wspolne.ocena_2025.miary import biuro, dolacz, klasyfikacja, ranking, regresja
from wspolne.ocena_2025.otwarcie import kontrola, sha, utrwal, zarezerwuj


def test_brak_i_przerwa():
    lista = pd.DataFrame({"teryt": ["0201011", "0201022", "0201032", "0201042"]})
    t = pd.DataFrame([
        ["0201011", 2024, 10, 100, None], ["0201011", 2025, 9, 99, 12],
        ["0201022", 2025, 3, 10, 6], ["0201032", 2024, 4, 5, None],
        ["0201032", 2025, None, 5, 0], ["0201042", 2024, 2, 4, None],
        ["0201042", 2025, 2, 4, None], ["0201052", 2025, 10, 4, 1],
    ], columns=["teryt", "rok", "N", "ha", "R"])
    d = dolacz(lista, t)
    assert len(d) == 4 and d.P001[0] == -1 and d.P003[0] == 1
    assert d.zmiana_ha_pct[0] == -1 and d.P003[3] == 0
    assert d.P002.isna().tolist() == [False, True, False, True]
    assert d.P003.isna().tolist() == [False, True, True, False]
    assert dolacz(lista, t, {"0201011": "zmiana granic"}).P001.isna()[0]
    with pytest.raises(ValueError):
        dolacz(lista, pd.concat([t, t]))


def test_rachunki():
    y = pd.Series([21, 20, 0])
    p = pd.Series([20, 40, 0])
    assert biuro(y, p) == dict(nadmiar=1, niedobor=1, koszt_zl=500)
    assert regresja(y, p)["mae"] == 7
    z = pd.Series([0, 0])
    m = klasyfikacja(z, z, z)
    assert m["f1"] == 0 and np.isnan(m["ap"]) and np.isnan(m["auc"])
    assert np.isnan(regresja(z, z)["r2"])
    d = pd.DataFrame(dict(P003=[1, 0, np.nan, 0, 0], wielkosc=list("aaabb"),
                          top10=[True, False, True, False, False]))
    r = ranking(d)[0].iloc[0]
    assert (r.k, r.rozliczone, r.tp, r.dol, r.gora) == (2, 1, 1, .5, 1)
    assert (r.losowo, r.warstwowo, r.koszt) == (.25, .5, 0)


def test_wszystkie_procedury(tmp_path):
    d = kontrola()
    folder = tmp_path / "wyniki"
    zarezerwuj(folder, tmp_path)
    with pytest.raises(ValueError, match="już zapisany"):
        zarezerwuj(folder, tmp_path)
    with pytest.raises(FileExistsError):
        zarezerwuj(folder, tmp_path / "inny")
    linie = ["teryt,rok,przedsiebiorcy,powierzchnia_ha,rejestracje"]
    for i, kod in enumerate(d.teryt):
        linie.append(f"{kod},2024,100,10,pole_pomijane")
        if d.miejsce[i] != 1:
            linie.append(f"{kod},2025,{99+i%3},10,{i%40}")
    utrwal(folder, "\n".join(linie).encode(), d)
    for plik, s in json.loads((folder / "manifest.json").read_bytes())["pliki"].items():
        assert sha(folder / plik) == s
    def csv(n):
        return pd.read_csv(folder / (n + ".csv"))
    assert csv("top10").rozliczone[0] == 246
    assert len(csv("braki")) == 1 and len(csv("porownanie")) == 13
    assert len(csv("kryteria")) == 5 and len(csv("kalibracja")) == 20
    assert csv("miary").query("grupa == 'ogółem'").n.tolist() == [2476]*14
    assert csv("rozliczone").P003.sum() == sum(
        1 for i in range(len(d)) if i % 3 == 0 and d.miejsce[i] != 1)
