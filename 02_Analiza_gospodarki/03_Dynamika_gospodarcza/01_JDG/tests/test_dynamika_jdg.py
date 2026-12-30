"""Testy cech historycznych gminy.

Na krótkich, umownych historiach sprawdzamy tempo zmian, średnie kroczące
i długości serii. Liczby są na tyle małe, że wyniki można policzyć ręcznie.

Szczególnie ważne jest zachowanie kolejności w czasie. Dopisanie przyszłego
roku lub danych innej gminy nie powinno zmieniać wcześniejszych wyników.
"""

from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dynamika_jdg import cechy_historyczne


def panel(stany):
    # Każdy element listy to stan z końca kolejnego roku, począwszy od 2012 r.
    return pd.DataFrame({
        "teryt": "0101011",
        "rok": range(2012, 2012 + len(stany)),
        "przedsiebiorcy": stany,
        "rejestracje": range(10, 10 + len(stany)),
        "wyrejestrowania": 6,
    })


def test_mianownik_i_okna():
    f = cechy_historyczne(panel([100, 110, 110, 99]))
    assert f.iloc[0].isna().all()
    # Przy bazie 100 i zmianie o 10 tempo wynosi 10%. Zdarzeń jest 11 + 6, saldo to 11 − 6.
    assert f.iloc[1, :5].tolist() == [10, 11, 6, 17, 5]
    # Trzy roczniki dają trzy liczby rejestracji, ale tylko dwie zmiany stanu.
    assert f.loc[2, "srednia_rejestracji_3l"] == 11
    assert pd.isna(f.loc[2, "srednia_tempa_3l"])
    # Roczne tempa to +10%, 0% i −10%. Ich średnia wynosi zero, choć stan spadł ze 100 do 99.
    assert f.loc[3, "srednia_tempa_3l"] == 0
    assert f.loc[3, "zmiennosc_tempa_3l"] == pytest.approx(np.std([10, 0, -10]))


def test_remis_i_zmiana_kierunku_przerywaja_serie():
    f = cechy_historyczne(panel([9, 10, 12, 12, 10, 6, 7]))
    # Drugie wystąpienie 12 oznacza brak zmiany. Oba liczniki wracają wtedy do zera.
    assert f["seria_wzrostow"].iloc[1:].tolist() == [1, 2, 0, 0, 0, 1]
    assert f["seria_spadkow"].iloc[1:].tolist() == [0, 0, 0, 1, 2, 0]


def test_nowy_kod_i_luka_przerywaja_historie():
    d = panel([5, 6, 7, 8, 9, 10, 11, 12]).drop(index=3)
    d.loc[7, "teryt"] = "0101013"
    f = cechy_historyczne(d)
    # Wiersz 4 występuje po brakującym roku, a wiersz 7 rozpoczyna historię nowego kodu.
    assert f.loc[[4, 7]].isna().all().all()
    assert f.loc[5, "seria_wzrostow"] == 1
    assert pd.isna(f.loc[5, "srednia_rejestracji_3l"])
    assert f.loc[6, "srednia_rejestracji_3l"] == 15
    assert pd.isna(f.loc[6, "srednia_tempa_3l"])


def test_zera_i_braki_maja_rozne_znaczenie():
    d = panel([0, 10, 11, np.nan, 10, 11])
    d.loc[1, "rejestracje"] = 0
    d.loc[2, "wyrejestrowania"] = np.nan
    f = cechy_historyczne(d)
    # Zmiana z 0 do 10 jest wzrostem, ale nie można obliczyć jej tempa w procentach.
    assert pd.isna(f.loc[1, "tempo_pct"])
    assert f.loc[1, "seria_wzrostow"] == 1
    assert f.loc[2, "rejestracje_na_100"] == 120
    assert pd.isna(f.loc[2, "zdarzenia_na_100"])
    assert f.loc[[3, 4], "seria_wzrostow"].isna().all()
    assert f.loc[5, "seria_wzrostow"] == 1
    # Brak stanu nie wyklucza średniej z dostępnych rejestracji. Zero wchodzi do średniej.
    assert f.loc[3, "srednia_rejestracji_3l"] == pytest.approx((0 + 12 + 13) / 3)


def test_przyszlosc_i_inna_gmina_nie_zmieniaja_przeszlosci():
    d = panel([100, 104, 110, 111, 109, 900])
    druga = d.assign(teryt="0101022", przedsiebiorcy=11)
    # Mieszamy wiersze, żeby sprawdzić sortowanie według gminy i roku oraz przywrócenie indeksu.
    razem = pd.concat([d, druga], ignore_index=True).sample(frac=1, random_state=8)
    kopia = razem.copy()
    f = cechy_historyczne(razem)
    assert f.index.equals(razem.index)
    pd.testing.assert_frame_equal(razem, kopia)
    # Porównujemy pełny wynik z obliczeniami wykonywanymi po każdym kolejnym roku.
    for n in range(1, len(d) + 1):
        pd.testing.assert_frame_equal(f.loc[d.index[:n]], cechy_historyczne(d.iloc[:n]))
    assert f.loc[11, "seria_wzrostow"] == 0


# Każdy z czterech błędów sprawdzamy oddzielnie. Funkcja powinna zgłosić ValueError.
@pytest.mark.parametrize("usterka", ["duplikat", "kod", "rok", "ujemna"])
def test_wadliwe_wejscie(usterka):
    d = panel([8, 9])
    if usterka == "duplikat":
        d.loc[1, "rok"] = 2012
    elif usterka == "kod":
        d.loc[1, "teryt"] = None
    elif usterka == "rok":
        d["rok"] = d["rok"].astype(str)
    else:
        d.loc[0, "rejestracje"] = -1
    with pytest.raises(ValueError):
        cechy_historyczne(d)
