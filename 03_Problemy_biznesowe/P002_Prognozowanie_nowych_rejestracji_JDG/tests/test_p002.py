"""Sprawdzam reguły czasowe oraz wyniki, bez otwierania testu końcowego."""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from threadpoolctl import threadpool_limits

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dane_p002 import A, B, BRANZE, WEJSCIA, podzial, przygotuj, wczytaj, wskazniki
from eksperyment import WYNIKI
from modele_p002 import CFG, dopasuj, miary, prognoza, ranking, wybierz_lisc
from wspolne.czas import pary_lat


@pytest.fixture(scope="module")
def panel():
    return wczytaj()


@pytest.fixture(scope="module")
def dane(panel):
    return przygotuj(panel)


def test_luka_lub_nowy_kod():
    p = pd.DataFrame({"teryt": ["0201011"] * 4 + ["0201022"],
                      "rok": [2014, 2012, 2013, 2016, 2015]})
    assert pary_lat(p).to_dict("records") == [
        {"teryt": "0201011", "rok": 2012, "rok_y": 2014}
    ]
    with pytest.raises(ValueError):
        pary_lat(pd.concat([p, p.iloc[:1]]))
    with pytest.raises(ValueError):
        pary_lat(p.assign(teryt="201011"))


def test_proba_i_etykiety(panel, dane):
    assert panel.rok.max() == dane.rok_y.max() == 2023
    assert len(dane) == 24640 and dane.rok.max() == 2021
    assert len(set(A)) == 8 and len(set(B)) == 19 and len(BRANZE) == 19
    assert not dane[A + BRANZE + ["y"]].isna().any().any()
    assert not set(WEJSCIA["C"]).intersection(["y", "rok_y", "teryt", "gmina", "zmiana_stanu"])
    klucz = panel.set_index(["teryt", "rok"]).rejestracje
    for kolumna, rok in [("rejestracje", "rok"), ("y", "rok_y")]:
        indeks = pd.MultiIndex.from_arrays([dane.teryt, dane[rok]])
        np.testing.assert_array_equal(dane[kolumna], klucz.reindex(indeks))
    with pytest.raises(ValueError, match="Zamknięte"):
        przygotuj(panel.assign(rok=panel.rok + 1))


def test_historia_konczy_sie_na_s(panel):
    p = panel.loc[panel.teryt == "0201011"].sort_values("rok").copy()
    d = wskazniki(p)
    p.loc[p.rok > 2018, "rejestracje"] = 100000
    inne = wskazniki(p)
    pd.testing.assert_frame_equal(d[d.rok <= 2018], inne[inne.rok <= 2018])
    luka = wskazniki(p[p.rok != 2017]).set_index("rok")
    assert pd.isna(luka.at[2018, "zmiana_rej"])
    assert luka.at[2018, "typowe_rej"] == luka.at[2018, "rejestracje"]
    assert pd.isna(luka.at[2019, "srednia_rejestracji_3l"])


@pytest.mark.parametrize("rok", CFG["strojenie"] + CFG["walidacja"])
def test_odstep_miedzy_etykietami(dane, rok):
    tr, wa = podzial(dane, rok)
    assert tr.rok_y.max() == rok - 2 and tr.rok.max() == rok - 4
    assert wa.rok.eq(rok - 2).all() and wa.rok_y.eq(rok).all()
    assert tr.index.intersection(wa.index).empty


def test_transformacje_tylko_na_treningu(dane):
    tr, wa = podzial(dane, 2020)
    tr = tr.sample(500, random_state=42)
    model, _ = dopasuj(tr, "C", "regresja", None)
    kroki = model["cechy"].named_transformers_
    km = kroki["pkd"]
    np.testing.assert_allclose(kroki["liczby"].statistics_, tr[B].median())
    assert len(km.labels_) == len(tr)
    for i, centrum in enumerate(km.cluster_centers_):
        # Dla średniej równej zero uwzględniam błąd zaokrąglenia w K-Means.
        np.testing.assert_allclose(centrum, tr.loc[km.labels_ == i, BRANZE].mean(), atol=1e-12)
    assert model["skala"].n_features_in_ == len(B) + 3
    przed = km.cluster_centers_.copy()
    with threadpool_limits(limits=1):
        assert (prognoza(model, wa[WEJSCIA["C"]]) >= 0).all()
    np.testing.assert_array_equal(przed, km.cluster_centers_)


def test_znak_i_prog_sukcesu():
    assert miary([2, 4], [3, 5])["blad_sumy"] == 2
    assert np.isnan(miary([0, 0], [1, 2])["blad_sumy_pct"])
    rekordy = []
    for rok in CFG["walidacja"]:
        for nazwa, mae, procent in [("baseline", 10, 0), ("A_las", 8, -5),
                                    ("B_las", 7, 6 if rok == 2021 else 0)]:
            rekordy.append(dict(nazwa=nazwa, rok_y=rok, mae=mae, blad_sumy_pct=procent,
                                rmse=mae, r2=0, bias=0, sekundy=0, bajty=0, mae_tr=0))
    kolejnosc = ranking(pd.DataFrame(rekordy))
    assert kolejnosc.index[0] == "A_las"
    assert not kolejnosc.at["B_las", "sukces"]


def test_wszystkie_zapisane_prognozy(dane):
    prog = pd.read_csv(WYNIKI / "prognozy.csv", dtype={"teryt": "string"})
    assert len(prog) == 9835 and set(prog.rok_y) == set(CFG["walidacja"])
    proby = pd.read_csv(WYNIKI / "strojenie.csv")
    oceny = pd.read_csv(WYNIKI / "roczniki.csv")
    assert len(proby) == 24 and len(oceny) == 40
    assert set(proby.rok_y) == set(CFG["strojenie"])
    assert (proby.do_roku == proby.rok_y - 2).all()
    for rok in CFG["walidacja"]:
        tr, wa = podzial(dane, rok)
        tabela = prog.loc[prog.rok_y == rok].set_index("teryt")
        assert set(tabela.index) == set(wa.teryt)
        np.testing.assert_array_equal(tabela.loc[wa.teryt, "baseline"], wa.rejestracje)
        for w in oceny.loc[oceny.rok_y == rok].itertuples():
            pred = tabela.loc[wa.teryt, w.nazwa]
            assert len(tr) == w.n_trening and pred.ge(0).all()
            for miara, oczekiwane in miary(wa.y, pred).items():
                assert getattr(w, miara) == pytest.approx(oczekiwane, rel=1e-6, abs=1e-6)
            if pd.notna(w.lisc):
                assert w.lisc == wybierz_lisc(proby, *w.nazwa.split("_"))
    meta = json.loads((WYNIKI / "kandydat.json").read_text())
    assert meta["kandydat_ml"] == ranking(oceny).index[0] == "B_las"
    assert meta["konfiguracja"] == CFG and not meta["test_wykonany"]
    assert not ranking(oceny).sukces.any()
