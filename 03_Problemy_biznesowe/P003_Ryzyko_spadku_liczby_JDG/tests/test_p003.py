"""Sprawdzam pochodzenie klas, czas oraz decyzje z opublikowanych prognoz."""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import average_precision_score, confusion_matrix, roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dane_p003 import A, B, CFG, KLUCZ, okna, podzial, porownanie_p001, proba, wczytaj
from eksperyment_p003 import WYNIKI
from modele_p003 import MODELE, dopasuj
from ocena_p003 import kandydat, miejsca, miary, ocen_top, podsumuj, wybierz_prog


def tabela(nazwa):
    return pd.read_csv(WYNIKI / f"{nazwa}.csv", dtype={"teryt": "string"})


@pytest.fixture(scope="module")
def panel():
    return wczytaj()


@pytest.fixture(scope="module")
def dane(panel):
    return proba(panel)


def test_etykiety_i_zera(dane):
    assert len(dane) == 24640 and dane.rok_y.max() == 2023
    assert len(A) == 8 and len(B) == len(set(B)) == 17
    assert not set(A + B).intersection(["zmiana", "y", "stan_przed", "stan_po", *KLUCZ])
    assert not dane.duplicated(KLUCZ).any() and not dane[A].isna().any().any()
    assert dane.y.eq(dane.stan_po < dane.stan_przed).all()
    zera = dane.loc[dane.zmiana == 0]
    assert len(zera) > 0 and not zera.y.any()
    assert len(porownanie_p001(dane)) == 9835
    with pytest.raises(ValueError):
        porownanie_p001(dane.iloc[:-1])


def test_luka_i_przyszlosc(panel):
    g = panel.loc[panel.teryt == "0201011"].sort_values("rok").copy()
    przed = okna(g.loc[g.rok <= 2018])
    g.loc[g.rok > 2018, A] = 100
    po = okna(g.sample(frac=1, random_state=1))
    pd.testing.assert_frame_equal(przed, po.loc[po.rok <= 2018])
    assert po.loc[po.rok == 2016, "spadki_3"].item() == 3
    assert po.loc[po.rok == 2016, "zmiennosc_3"].item() == pytest.approx(np.std([-10, -28, -2]))
    z_luka = okna(g.loc[g.rok != 2015])
    assert z_luka.loc[z_luka.rok.between(2016, 2018), "spadki_3"].isna().all()
    assert z_luka.loc[z_luka.rok == 2019, "spadki_3"].notna().all()


@pytest.mark.parametrize("rok", CFG["strojenie"] + CFG["walidacja"])
def test_czas(dane, rok):
    tr, wa = podzial(dane, rok)
    assert tr.rok_y.max() == rok - 2 and tr.rok.max() == rok - 4
    assert wa.rok.eq(rok - 2).all() and len(wa) == dane.rok_y.eq(rok).sum()
    assert not tr.index.intersection(wa.index).size


def test_przetwarzanie(dane):
    tr, _ = podzial(dane, 2017)
    model, _ = dopasuj(tr, "B_logit_wagi", 0.1)
    assert model["model"].class_weight == "balanced"
    med = tr[B].median().fillna(0)
    np.testing.assert_allclose(model["braki"].statistics_, med)
    np.testing.assert_allclose(model["skala"].mean_, tr[B].fillna(med).mean())


def test_miary_i_brak_alarmow():
    m = miary([1, 0, 0, 1, 0], [1, 1, 1, 0, 0])
    assert (m["tp"], m["fp"], m["tn"], m["fn"]) == (1, 2, 1, 1)
    assert m["koszt"] == 1 and m["f1"] == 0.4
    assert miary([1, 1], [0, 0])["precision"] == 0
    assert np.isnan(miary([0], [0])["recall"])
    with pytest.raises(ValueError):
        miary([1, np.nan], [1, 0])


def test_prog_i_limit():
    y = np.array([1, 0, 0, 0, 0])
    oceny = {r: (y, np.array([0.6, 0.55, 0.5, 0.3, 0.2])) for r in [2017, 2018]}
    p, siatka = wybierz_prog(oceny)
    assert p == 0.6 and siatka.wybrany.sum() == 1
    assert siatka.loc[siatka.wybrany, "maks_alarmy"].item() == 0.2
    stale = {r: (y, np.ones(5)) for r in oceny}
    assert wybierz_prog(stale)[0] == 1.01
    with pytest.raises(ValueError):
        wybierz_prog({2020: oceny[2017]})


def test_remisy_i_budzet():
    d = pd.DataFrame({"teryt": range(21), "wynik": [0.2] * 21})
    pierwsza = miejsca(d, 2020)
    druga = miejsca(d.sample(frac=1, random_state=7), 2020)
    pd.testing.assert_series_equal(pierwsza, druga.sort_index())
    assert sorted(pierwsza) == list(range(1, 22))
    top = ocen_top(d.assign(miejsce=pierwsza, y=pierwsza <= 3))
    assert top["k"] == top["tp"] == 2 and top["lift"] == 7


def test_wyniki_p003(dane):
    w = tabela("wyniki")
    wal = dane.loc[dane.rok_y.isin(CFG["walidacja"])].reset_index(drop=True)
    pd.testing.assert_frame_equal(w[KLUCZ + ["y"]], wal[KLUCZ + ["y"]], check_dtype=False)
    assert len(w) == 9835 and w.y.sum() == 668
    assert (w.ostatnia == (wal.ostatnia < 0)).all()
    ref = porownanie_p001(dane).reindex(pd.MultiIndex.from_frame(w[KLUCZ]))
    np.testing.assert_array_equal(w.P001_las, ref < 0)
    info = json.loads((WYNIKI / "kandydat.json").read_text())
    assert info["etykiety_do"] == 2023 and not info["test_wykonany"]
    roczne = tabela("roczniki")
    assert len(roczne) == 64 and len(tabela("strojenie")) == 48
    for r in roczne.itertuples():
        g = w.loc[w.rok_y == r.rok_y]
        assert r.do_roku == r.rok_y - 2 and len(g) == r.n
        wynik = g[r.model]
        if r.model in info["wybor"]:
            assert r.prog == info["wybor"][r.model]["prog"]
            assert r.ap == pytest.approx(average_precision_score(g.y, wynik))
            assert r.auc == pytest.approx(roc_auc_score(g.y, wynik))
            assert r.brier == pytest.approx(np.mean((g.y - wynik) ** 2))
        tn, fp, fn, tp = confusion_matrix(g.y, wynik >= r.prog).ravel()
        assert (r.tn, r.fp, r.fn, r.tp) == (tn, fp, fn, tp)
        assert r.koszt == pytest.approx((3 * fn + fp) / len(g))
    rank = podsumuj(roczne)
    pd.testing.assert_frame_equal(rank.reset_index(), tabela("ranking"), check_exact=False)
    assert not rank.sukces.any()
    assert kandydat(rank) == info["kandydat"] == "B_las_bez"
    assert info["prog"] == 0.8
    for rok, g in tabela("alarmy").groupby("rok_y"):
        assert not g.alarm.any()
        assert g.miejsce.equals(miejsca(g, rok))
        assert g.top10.eq(g.miejsce <= len(g) // 10).all()
        for pole, wartosc in ocen_top(g).items():
            assert tabela("top10").set_index("rok_y").at[rok, pole] == pytest.approx(wartosc)


def test_pierwszenstwo_sukcesu_i_ograniczenie_roczne():
    roczne = tabela("roczniki")
    # Syntetyczny kontrprzykład. Średni udział alarmów w limicie nie wystarcza.
    maska = roczne.model.eq(MODELE[0])
    roczne.loc[maska, ["koszt", "recall", "alarmy"]] = [0.1, 0.70, 0.10]
    assert kandydat(podsumuj(roczne)) == MODELE[0]
    roczne.loc[maska & roczne.rok_y.eq(2020), "alarmy"] = 0.21
    assert not podsumuj(roczne).loc[MODELE[0], "sukces"]
