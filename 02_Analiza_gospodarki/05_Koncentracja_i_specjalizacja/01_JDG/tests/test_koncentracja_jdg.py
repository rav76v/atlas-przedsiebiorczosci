"""Testy koncentracji branżowej i ilorazu lokalizacji.

Dwie fikcyjne gminy tworzą mały kraj. Dzięki temu można ręcznie obliczyć
udziały lokalne i krajowe oraz sprawdzić, czy funkcje używają właściwej
liczby osób i właściwego rocznika.

Przykłady obejmują także remisy, puste profile, brak pojedynczej wartości
i różnicę między zerowym udziałem w gminie a zerowym udziałem w kraju.
"""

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
    # W pierwszej gminie jest 101 osób ogółem, z czego 100 przypisano do grup PKD.
    d = pd.DataFrame(0.0, index=[8, 3], columns=[f"stan_{s}" for s in PKD])
    d["przedsiebiorcy"] = [101, 300]
    d[["stan_A", "stan_B", "stan_C", "stan_D"]] = [[40, 30, 20, 10], [160, 90, 40, 10]]
    return liczebnosci_pkd(d), pd.Series([2024, 2024], index=d.index)


def test_reczny_przyklad_i_rozne_mianowniki():
    stan, rok = przyklad()
    kopia = stan.copy()
    m = koncentracja(stan)
    # Kolejno sprawdzamy sumę S, udział największej branży, CR3 i HHI. W mianowniku jest 100.
    assert m.loc[8].tolist() == pytest.approx([100, 40, 90, 0.30])
    pl = udzialy_kraju(stan, rok)
    # W obu gminach razem branża A obejmuje 200 z 400 osób. Każda osoba ma tę samą wagę.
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
    # Przy 19 równych udziałach HHI jest najmniejsze. Do CR3 wliczamy dokładnie trzy pozycje.
    assert wynik.loc[8].tolist() == pytest.approx([19, 100 / 19, 300 / 19, 1 / 19])
    # W drugiej gminie wszystkie osoby są w jednej branży, więc HHI osiąga 1.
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
    # Gmina z niepełnym lub pustym profilem nie wchodzi do sumy krajowej. Pozostaje druga gmina.
    assert pl.loc[2024, "A"] == pytest.approx(160 / 300)
    lq = ilorazy_lokalizacji(stan, rok, pl)
    assert lq.loc[8].isna().all()
    assert lq.loc[3, "lq_A"] == 1


def test_brak_poprawnych_gmin_i_lokalne_zero():
    stan, rok = przyklad()
    # Gdy w kraju są wpisy w A, a lokalnie ich nie ma, LQ tej gminy wynosi zero.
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
    # Duża liczba wpisów w późniejszym roku nie powinna zmienić udziałów za 2021 r.
    stan.loc[4, "C"] = 5000
    rok.loc[4] = 2024
    kraj = udzialy_kraju(stan, rok)
    pd.testing.assert_series_equal(kraj.loc[2021], stary.loc[2021])
    # Dla jednej wybranej gminy nadal korzystamy z wcześniej obliczonego profilu całego kraju.
    wynik = ilorazy_lokalizacji(stan.loc[[8]], rok.loc[[8]], kraj)
    assert wynik.loc[8, "lq_D"] == 2
    assert ilorazy_lokalizacji(stan, rok, stary).loc[4].isna().all()


def test_kontrola_wejscia():
    stan, rok = przyklad()
    with pytest.raises(ValueError):
        koncentracja(stan.drop(columns="B"))
    # Odwrócenie indeksu lat powoduje, że nie pasuje on do kolejności wierszy z liczebnościami.
    with pytest.raises(ValueError):
        udzialy_kraju(stan, rok.iloc[::-1])
    with pytest.raises(ValueError):
        ilorazy_lokalizacji(stan, rok, pd.DataFrame())
    stan.loc[8, "A"] = -1
    with pytest.raises(ValueError):
        koncentracja(stan)
