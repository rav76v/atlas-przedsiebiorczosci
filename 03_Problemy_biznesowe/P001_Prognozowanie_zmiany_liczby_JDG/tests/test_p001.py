"""Sprawdzam dostępność historii, poprawność próby oraz opublikowane wyniki P001."""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dane_p001 import A, B, CFG, GRUPY, KLUCZ, historia, podzial, przygotuj, wczytaj
from eksperyment_p001 import WYNIKI
from modele_p001 import dopasuj, miary, ranking, wybierz, wybierz_lisc
from wspolne.zmiana import pary_stanow


@pytest.fixture(scope="module")
def panel():
    return wczytaj()


@pytest.fixture(scope="module")
def dane(panel):
    return przygotuj(panel)


def test_tylko_kolejne_lata_i_ten_sam_kod(panel):
    g = panel.loc[panel.teryt == "0201011"].sort_values("rok").tail(3).copy()
    para = pary_stanow(g)
    assert para.y.tolist() == [74]
    assert para.rok.tolist() == [2021]
    assert pary_stanow(g.drop(g.index[1])).empty
    g.loc[g.index[-1], "teryt"] = "0201022"
    assert pary_stanow(g).empty
    with pytest.raises(ValueError):
        pary_stanow(pd.concat([g, g]))


def test_przyszlosc_nie_zmienia_historii(panel):
    g = panel.loc[panel.teryt == "0201011"].copy()
    oczekiwane = historia(g.loc[g.rok <= 2021])
    g.loc[g.rok > 2021, A] = 123456
    wynik = historia(g.sample(frac=1, random_state=42))
    pd.testing.assert_frame_equal(wynik.loc[wynik.rok <= 2021], oczekiwane)
    with pytest.raises(ValueError):
        przygotuj(g.assign(rok=g.rok + 1))


def test_przerwanie_okna_i_granice(panel):
    g = panel.loc[(panel.teryt == "0201011") & (panel.rok != 2019)].copy()
    g = g.sort_values("rok")
    g.loc[g.rok >= 2018, "ludnosc"] = [5000, 5001, 20000, 100000, 100001]
    x = historia(g).set_index("rok")
    assert x.wielkosc.tail(5).tolist() == [GRUPY[i] for i in [0, 1, 1, 2, 3]]
    assert pd.isna(x.loc[2020, "roczna"]) and x.loc[2020, "ostatnia"] == 0
    assert pd.isna(x.loc[2022, "pelna_srednia"])
    assert x.loc[2022, "srednia_3"] == x.loc[2022, "ostatnia"]
    assert x.loc[2023, "pelna_srednia"] == pytest.approx(x.loc[2021:2023, "roczna"].mean())


def test_cechy_i_proba(dane):
    assert len(dane) == 24640 and not dane.duplicated(KLUCZ).any()
    assert dane.rok_y.max() == 2023 and dane.rok.max() == 2021
    assert len(set(A)) == 8 and len(set(B)) == 15
    assert not set(A + B).intersection({"stan_po", "stan_przed", "y", "zmiana_ha_pct", *KLUCZ})
    assert dane[A].notna().all().all()
    assert dane.y.eq(dane.stan_po - dane.stan_przed).all()
    assert dane.saldo.eq(dane.rejestracje - dane.wyrejestrowania).all()
    assert dane.loc[dane.rok_y.ge(2020), "pelna_srednia"].isna().sum() == 84


@pytest.mark.parametrize("rok", CFG["strojenie"] + CFG["walidacja"])
def test_czas(dane, rok):
    tr, wa = podzial(dane, rok)
    assert tr.rok_y.max() == rok - 2 and tr.rok.max() == rok - 4
    assert wa.rok.eq(rok - 2).all() and len(wa) == dane.rok_y.eq(rok).sum()
    assert tr.index.intersection(wa.index).empty


def test_pipeline_uczy_sie_wylacznie_z_treningu(dane):
    tr, _ = podzial(dane, 2020)
    model, _ = dopasuj(tr, "B", "regresja")
    mediany = tr[B].median()
    np.testing.assert_allclose(model["braki"].statistics_, mediany)
    np.testing.assert_allclose(model["skala"].mean_, tr[B].fillna(mediany).mean())


def test_znak_i_remis():
    wynik = miary([-2, 0, 2], [-1, 1, 2])
    assert wynik["bias"] == pytest.approx(2 / 3)
    assert wynik["kierunek_pct"] == pytest.approx(200 / 3)
    assert wynik["wykryte_spadki"] == 1
    proby = pd.DataFrame(dict(wariant=["B"] * 2, algorytm=["las"] * 2, mae=[1, 1], lisc=[2, 12]))
    assert wybierz_lisc(proby, "B", "las") == 12


def test_komplet_walidacji_i_wybor(dane):
    prog = pd.read_csv(WYNIKI / "prognozy.csv", dtype={"teryt": "string"})
    roczne = pd.read_csv(WYNIKI / "roczniki.csv")
    grupy = pd.read_csv(WYNIKI / "grupy.csv")
    kandydat = json.loads((WYNIKI / "kandydat.json").read_text())
    wal = dane.loc[dane.rok_y.isin(CFG["walidacja"])].reset_index(drop=True)
    pola = KLUCZ + ["y", "ostatnia", "srednia_3"]
    pd.testing.assert_frame_equal(wal[pola], prog[pola], check_dtype=False, check_exact=False)
    assert len(prog) == 9835 and len(roczne) == 36 and len(grupy) == 252
    assert prog.zero.eq(0).all() and prog.notna().all().all()
    for w in roczne.itertuples():
        g = prog.loc[prog.rok_y == w.rok_y]
        assert w.do_roku == w.rok_y - 2 and len(g) == w.n
        for pole, wartosc in miary(g.y, g[w.nazwa]).items():
            assert getattr(w, pole) == pytest.approx(wartosc, abs=1e-7)
    for w in grupy.itertuples():
        maska = wal.rok_y.eq(w.rok_y) & wal[w.podzial].eq(w.grupa)
        blad = prog.loc[maska, w.nazwa] - wal.loc[maska, "y"]
        assert len(blad) == w.n and blad.abs().mean() == pytest.approx(w.mae)
    tabela = ranking(roczne, grupy)
    pd.testing.assert_frame_equal(tabela.reset_index(), pd.read_csv(WYNIKI / "ranking.csv"),
                                  check_dtype=False, check_exact=False, atol=1e-7)
    assert tabela.index[0] == "ostatnia"
    assert wybierz(tabela) == kandydat["kandydat_ml"] == "B_las"
    assert tabela.loc["B_las", "sukces"] and not kandydat["test_wykonany"]
    assert kandydat["kolumny"] == B and kandydat["etykiety_do"] == 2023
