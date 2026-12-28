"""Łączę zapis walidacji na wszystkich znanych kodach z wcześniejszą próbą ocenialną."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from wspolne.predykcja import LATA, MODULY

WYNIKI = Path(__file__).resolve().parents[1] / "results"
KLUCZ = ["rok_y", "teryt"]


def tabela(plik):
    return pd.read_csv(plik, dtype={"teryt": "string"})


@pytest.mark.parametrize("problem,liczba", [("P001", 9), ("P002", 10), ("P003", 16)])
def test_zgodnosc_miar_rocznych(problem, liczba):
    """Każdy model i reguła występują raz na rok, także gdy nie było alarmów."""
    przed = tabela(MODULY[problem] / "results/roczniki.csv")
    przed = przed.rename(columns={"nazwa": "procedura", "model": "procedura"})
    po = tabela(WYNIKI / "porownanie.csv")
    po = po[po.problem == problem]
    indeks = ["rok_y", "procedura"]
    assert przed.procedura.nunique() == liczba
    oczekiwane = pd.MultiIndex.from_product(
        [LATA, sorted(przed.procedura.unique())], names=indeks
    )
    przed = przed.set_index(indeks).sort_index()
    po = po.set_index(indeks).sort_index()
    pd.testing.assert_index_equal(przed.index, oczekiwane)
    pd.testing.assert_index_equal(po.index, oczekiwane)
    assert przed.do_roku.eq(przed.index.get_level_values("rok_y") - 2).all()
    # Zestawienie ma wspólny schemat. Porównuję wszystkie miary pierwotnego zadania.
    pola = po.columns.intersection(przed.columns)
    assert {"n", "n_trening", "ap" if problem == "P003" else "mae"} <= set(pola)
    pd.testing.assert_frame_equal(
        przed[pola], po[pola], check_dtype=False, check_exact=False, rtol=1e-7, atol=1e-7
    )
    liczby = tabela(WYNIKI / "prognozy.csv").groupby("rok_y").size()
    assert po.prognozy.eq(po.index.get_level_values("rok_y").map(liczby)).all()


def test_powiazanie_p001_p003():
    zmiany = tabela(MODULY["P001"] / "results/prognozy.csv").set_index(KLUCZ).sort_index()
    ryzyko = tabela(MODULY["P003"] / "results/wyniki.csv").set_index(KLUCZ).sort_index()
    lista = tabela(WYNIKI / "prognozy.csv").set_index(KLUCZ).sort_index()
    assert lista.index.is_unique and len(lista) == 9909
    assert zmiany.index.is_unique and len(zmiany) == 9835
    pd.testing.assert_index_equal(zmiany.index, ryzyko.index)
    np.testing.assert_array_equal(zmiany.y < 0, ryzyko.y)
    np.testing.assert_array_equal(lista.P001_B_las < 0, lista.P001_las)
    np.testing.assert_array_equal(lista.B_las_bez >= 0.80, lista.alarm)

    braki = tabela(WYNIKI / "braki.csv")
    for problem in ("P001", "P003"):
        brak = braki[braki.problem == problem].set_index(KLUCZ)
        pd.testing.assert_index_equal(lista.index.difference(zmiany.index), brak.index.sort_values())
    ocenione = lista.loc[zmiany.index]
    for nazwa in ("B_las", "zero", "ostatnia", "srednia_3"):
        np.testing.assert_allclose(ocenione["P001_" + nazwa], zmiany[nazwa], rtol=1e-8, atol=1e-8)
    for nazwa in ("B_las_bez", "brak", "ostatnia", "P001_las", "czestosc"):
        np.testing.assert_allclose(ocenione[nazwa], ryzyko[nazwa], rtol=1e-8, atol=1e-8)


def test_dwa_warianty_budzetu():
    # W pierwotnym badaniu K zależało od późniejszej dostępności etykiety.
    stare = tabela(MODULY["P003"] / "results/top10.csv").set_index("rok_y")
    nowe = tabela(WYNIKI / "top10.csv").set_index("rok_y")
    assert set(stare.index) == set(nowe.index) == set(LATA)
    assert stare.k.equals(nowe.stare_k) and stare.tp.equals(nowe.stare_tp)
    assert stare.k.equals(stare.n // 10)
    assert nowe.k.equals(nowe.n // 10)
    assert nowe.k.equals(nowe.rozliczone + nowe.braki)
    assert (stare.k.sum(), nowe.k.sum(), nowe.rozliczone.sum()) == (982, 988, 983)
    assert stare.tp.sum() == nowe.tp.sum() == 153
