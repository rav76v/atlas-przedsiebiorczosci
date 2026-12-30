import pytest
import pandas as pd

from dane import koszt_planu, miejsca, rejestracje_przed_decyzja, typowe_rej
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


def test_p002_historia_przed_decyzja():
    r = rejestracje_przed_decyzja(csv("historia"), "1609132")
    assert r.to_dict() == {2021: 90, 2022: 75, 2023: 66}
    assert typowe_rej(r) == 77
    fragment = pd.DataFrame({
        "teryt": ["0201011"] * 4 + ["0201022"],
        "rok": [2020, 2021, 2023, 2024, 2022],
        "rejestracje": [300, 10, 0, 900, 600],
    })
    r = rejestracje_przed_decyzja(fragment, "0201011")
    assert r.index.tolist() == [2021, 2022, 2023]
    assert r.loc[2021] == 10 and pd.isna(r.loc[2022]) and r.loc[2023] == 0
    assert typowe_rej(r) == 0
    r.loc[2023] = 17
    assert typowe_rej(r) == 17
    r.loc[2022] = 0
    assert typowe_rej(r) == 9
    r.loc[2023] = None
    assert pd.isna(typowe_rej(r))


def test_p002_plan_i_koszt():
    assert [miejsca(x) for x in (0, 20, 20.01, 56, 66, 75.31)] == [0, 1, 2, 3, 4, 4]
    assert [koszt_planu(plan, 3) for plan in (0, 2, 3, 4)] == [1200, 400, 0, 100]
    assert koszt_planu(0, miejsca(0)) == 0


def test_p002_oszczednosci_w_grupach():
    miary = csv("miary")
    wybrane = miary.loc[miary.problem.eq("P002")].set_index(["metoda", "grupa"])
    for grupa, kwota in [("do 20 tys.", 34900), ("ponad 20 tys.", -76100), ("ogółem", -41200)]:
        las = wybrane.loc[("B_las", grupa), :]
        regula = wybrane.loc[("baseline", grupa), :]
        assert regula.koszt_zl - las.koszt_zl == las.oszczednosc_zl == kwota
