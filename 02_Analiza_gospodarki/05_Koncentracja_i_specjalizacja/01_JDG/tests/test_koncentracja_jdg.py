"""Sprawdzam rachunki ręczne, niepełne profile i rozdzielenie roczników."""

from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pytest

obszar = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(obszar / "02_Struktura_branzowa/01_JDG/src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from udzialy_pkd import PKD, liczebnosci_pkd
from koncentracja_jdg import koncentracja, udzialy_kraju, ilorazy_lokalizacji


def przyklad():
    # W pierwszej gminie N = 101, ale 19 sekcjom przypisano tylko 100 osób.
    d = pd.DataFrame(0.0, index=[8, 3], columns=[f"stan_{s}" for s in PKD])
    d["przedsiebiorcy"] = [101, 300]
    d[["stan_A", "stan_B", "stan_C", "stan_D"]] = [[40, 30, 20, 10], [160, 90, 40, 10]]
    return liczebnosci_pkd(d), pd.Series([2024, 2024], index=d.index)


def test_reczny_przyklad_i_rozne_mianowniki():
    stan, rok = przyklad()
    kopia = stan.copy()
    m = koncentracja(stan)
    assert m.loc[8].tolist() == pytest.approx([100, 40, 90, 0.30])
    pl = udzialy_kraju(stan, rok)
    assert pl.loc[2024, "A"] == 0.5
    assert pl.loc[2024, "D"] == 0.05
    lq = ilorazy_lokalizacji(stan, rok, pl)
    assert lq.loc[8, ["lq_A", "lq_D"]].tolist() == pytest.approx([0.8, 2])
    assert pd.isna(lq.loc[8, "lq_E"])  # E nie występuje w całej populacji.
    pd.testing.assert_frame_equal(stan, kopia)


def test_granice_hhi_i_remis_na_trzecim_miejscu():
    stan, _ = przyklad()
    stan.loc[8] = 1
    stan.loc[3] = 0
    stan.loc[3, "A"] = 20
    wynik = koncentracja(stan)
    assert wynik.loc[8].tolist() == pytest.approx([19, 100 / 19, 300 / 19, 1 / 19])
    assert wynik.loc[3].tolist() == pytest.approx([20, 100, 100, 1])


@pytest.mark.parametrize("usterka", ["brak", "zero"])
def test_wylaczenie_calego_profilu(usterka):
    stan, rok = przyklad()
    if usterka == "zero":
        stan.loc[8] = 0
    else:
        stan.loc[8, "C"] = np.nan
    wyniki = koncentracja(stan)
    assert wyniki.loc[8].drop("S").isna().all()
    pl = udzialy_kraju(stan, rok)
    assert pl.loc[2024, "A"] == pytest.approx(160 / 300)
    lq = ilorazy_lokalizacji(stan, rok, pl)
    assert lq.loc[8].isna().all()
    assert lq.loc[3, "lq_A"] == 1


def test_brak_poprawnych_gmin_i_lokalne_zero():
    stan, rok = przyklad()
    stan.loc[8, "A"] = 0
    kraj = udzialy_kraju(stan, rok)
    assert ilorazy_lokalizacji(stan, rok, kraj).loc[8, "lq_A"] == 0
    stan.loc[:] = 0
    assert udzialy_kraju(stan, rok).isna().all().all()


def test_pozniejszy_rok_nie_wplywa_na_wczesniejszy_i_moge_wybrac_jedna_gmine():
    stan, rok = przyklad()
    rok[:] = 2021
    stary = udzialy_kraju(stan, rok)
    stan.loc[4] = 0
    stan.loc[4, "C"] = 5000
    rok.loc[4] = 2024
    kraj = udzialy_kraju(stan, rok)
    pd.testing.assert_series_equal(kraj.loc[2021], stary.loc[2021])
    wynik = ilorazy_lokalizacji(stan.loc[[8]], rok.loc[[8]], kraj)
    assert wynik.loc[8, "lq_D"] == 2
    assert ilorazy_lokalizacji(stan, rok, stary).loc[4].isna().all()


def test_kontrola_wejscia():
    stan, rok = przyklad()
    with pytest.raises(ValueError):
        koncentracja(stan.drop(columns="B"))
    with pytest.raises(ValueError):
        udzialy_kraju(stan, rok.iloc[::-1])
    with pytest.raises(ValueError):
        ilorazy_lokalizacji(stan, rok, pd.DataFrame())
    stan.loc[8, "A"] = -1
    with pytest.raises(ValueError):
        koncentracja(stan)
