import pytest
import pandas as pd

from dane import agreguj, branze, csv, sasiedzi, segmenty, slownik, szereg


def test_przekroje():
    h = csv("historia")
    assert set(h.rok) == set(range(2012, 2025))
    p = szereg()
    assert p.loc[2024, "n"] == 2477
    assert pd.isna(p.loc[2015, "migracje_na_1000"])
    assert pd.isna(p.loc[2021, "pracujacy_na_100"])
    t = h.query("rok == 2024 and woj_kod == '16'")
    w = szereg("woj_kod", "16").loc[2024]
    assert w.jdg_na_1000 == pytest.approx(1000*t.przedsiebiorcy.sum()/t.ludnosc.sum())
    assert "placa_powiat_zl" not in p
    assert len(branze(w)) == 19
    assert branze(p.loc[2024]).LQ.round(6).eq(1).all()
    assert szereg("teryt", "2211023").loc[2024, "hhi"] == pytest.approx(.5222, abs=.0001)


def test_kody_i_podobienstwo():
    t = segmenty()
    assert t.B.isna().sum() == 73 and (t.A == "A3").sum() == 41
    assert slownik().loc["1465011", "gmina"] == "Warszawa"
    assert "1018012" in slownik().index and "1018012" not in t.index
    for wariant, nazwa in zip("ABC", ("Zakopane", "Radłów", "Wisła")):
        assert sasiedzi("0206011", wariant).iloc[0].gmina == nazwa


def test_brak_nie_jest_zerem():
    dane = csv("historia").head(3).copy()
    dane["rok"] = 2024
    dane.loc[0, "saldo_migracji"] = None
    t = agreguj(dane, ["rok"])
    assert pd.isna(t.loc[0, "migracje_na_1000"])
