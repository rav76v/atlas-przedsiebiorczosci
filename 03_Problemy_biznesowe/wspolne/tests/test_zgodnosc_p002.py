"""Porównanie zachowanych prognoz walidacyjnych przed korektą TERYT i po niej."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from wspolne.predykcja import d2, wejscia

WYNIKI = Path(__file__).resolve().parents[1] / "results"


def test_wspolna_populacja_p002():
    klucz = ["rok_y", "teryt"]

    def odczytaj(plik):
        tabela = pd.read_csv(plik, dtype={"teryt": "string"})
        wynik = tabela.set_index(klucz).sort_index()
        assert wynik.index.is_unique
        return wynik

    stare = odczytaj(d2.MODUL / "results/prognozy.csv")
    nowe = odczytaj(WYNIKI / "prognozy.csv")
    braki = pd.read_csv(WYNIKI / "braki.csv", dtype={"teryt": "string"})
    braki = braki.loc[braki.problem == "P002"].set_index(klucz)
    assert braki.index.is_unique
    assert len(nowe) == 9909 and len(stare) == 9835 and len(braki) == 74
    assert nowe.index.difference(stare.index).equals(braki.index.sort_values())
    assert nowe[["P002_B_las", "P002_baseline"]].notna().all().all()
    porownywalne = nowe.loc[stare.index]
    np.testing.assert_array_equal(porownywalne.P002_baseline, stare.baseline)
    # Pierwotny CSV przechowuje dziesięć cyfr znaczących.
    np.testing.assert_allclose(porownywalne.P002_B_las, stare.B_las, rtol=1e-7, atol=1e-7)


def test_turawa_bez_etykiety():
    historia = d2.wczytaj(2021)
    kod = "1609132"
    jedna = wejscia("P002", historia, 2023, kod)
    kilka = wejscia("P002", historia, 2023, [kod, "0206011"])
    assert "y" not in jedna and jedna.rejestracje.item() == 90
    pd.testing.assert_frame_equal(jedna, kilka[kilka.teryt == kod].reset_index(drop=True))
    for kody in ([kod, kod], "9999992"):
        with pytest.raises(ValueError, match="unikalne kody"):
            wejscia("P002", historia, 2023, kody)
