"""Testy wskaźników społeczno-gospodarczych i agregacji do powiatów.

Dwie fikcyjne gminy wystarczą, żeby ręcznie sprawdzić wzory i wychwycić
pomyłkę w doborze mianownika. Przykłady obejmują też brak pomiaru,
niedostępne roczniki i powtarzającą się w gminach płacę powiatową.

Na końcu sprawdzamy, czy porównywane grupy powstają z tej samej próby.
Testy działają bez pobierania danych z GUS i bez uruchamiania notebooków.
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wskazniki_spoleczne import agreguj_powiaty, porownaj_grupy, wskazniki_spoleczne


@pytest.fixture
def gminy():
    # Nietypowe indeksy 7 i 2 pozwalają zauważyć przypadkową zmianę kolejności wierszy.
    return pd.DataFrame({
        "rok": 2024, "teryt": ["0201011", "0201022"], "powiat_kod": "0201",
        "przedsiebiorcy": [10, 15], "ludnosc": [100, 400],
        "wiek_przed": 20, "wiek_prod": 50, "wiek_po": 30,
        "bezrobotni": 2, "pracujacy_grudzien": 35, "placa_powiat_zl": 6200,
        "saldo_migracji": -1, "przyrost_naturalny": 0, "dochody_zl": 1000,
        "dochody_wlasne_zl": 400, "wydatki_inwest_zl": 120,
    }, index=[7, 2])


def test_wzory_i_niezaleznosc_wierszy(gminy):
    kopia = gminy.copy()
    wynik = wskazniki_spoleczne(gminy)
    pd.testing.assert_frame_equal(gminy, kopia)
    assert wynik.index.equals(gminy.index)
    assert wynik.loc[7].to_dict() == {
        "wiek_przed_pct": 20, "wiek_prod_pct": 50, "wiek_po_pct": 30,
        "bezrobotni_na_100_prod": 4, "pracujacy_na_100": 35,
        "migracje_na_1000": -10, "przyrost_na_1000": 0,
        "dochody_na_os": 10, "wlasne_na_os": 4, "wlasne_pct": 40,
        "inwestycje_na_os": 1.2,
    }
    # Wskaźniki pierwszej gminy muszą być takie same także po usunięciu drugiej.
    pd.testing.assert_frame_equal(wynik.iloc[:1], wskazniki_spoleczne(gminy.iloc[:1]))


def test_brak_lub_zero(gminy):
    wynik = wskazniki_spoleczne(gminy.assign(
        ludnosc=[0, None], wiek_prod=0, dochody_zl=0,
    ))
    # Dzielenie przez zero lub brak danych daje NaN. Prawdziwe saldo równe zero zachowujemy.
    assert wynik.isna().all().all()
    assert wskazniki_spoleczne(gminy.assign(saldo_migracji=0)).migracje_na_1000.eq(0).all()


def test_ograniczenia_czasowe(gminy):
    # Ta sama liczba oznacza coś innego przy niepełnej serii migracji w 2015 r.
    wynik = wskazniki_spoleczne(gminy.assign(rok=[2015, 2022], saldo_migracji=0))
    assert wynik.loc[7, ["migracje_na_1000", "pracujacy_na_100"]].isna().all()
    assert wynik.loc[2, "pracujacy_na_100"] == 8.75
    assert wynik.loc[2, "migracje_na_1000"] == 0


def test_powiat_lacze_sumy_w_kazdym_roku_osobno(gminy):
    # Obie gminy mają tę samą płacę powiatową. Liczymy ją raz, a ludność i JDG sumujemy.
    starsze = gminy.assign(rok=2023, placa_powiat_zl=None, przedsiebiorcy=0)
    wynik = agreguj_powiaty(pd.concat([gminy, starsze])).set_index("rok")
    assert wynik.loc[2024, "jdg_na_1000"] == 50  # 1000 × 25 / 500
    assert wynik.loc[2024, "placa_powiat_zl"] == 6200
    assert wynik.loc[2024, "powiat_kod"] == "0201"
    assert pd.isna(wynik.loc[2023, "placa_powiat_zl"])
    assert wynik.loc[2023, "jdg_na_1000"] == 0


# Każdy słownik wprowadza osobny błąd do poprawnej tabeli.
# Niespójne płace, zerowa ludność, powtórzony TERYT lub brak stanu uniemożliwiają agregację.
@pytest.mark.parametrize("zmiany", [
    {"placa_powiat_zl": [6200, 6201]}, {"placa_powiat_zl": [None, 6200]},
    {"ludnosc": [0, 400]}, {"teryt": "0201011"}, {"przedsiebiorcy": [None, 15]},
])
def test_bledna_agregacja(gminy, zmiany):
    with pytest.raises(ValueError):
        agreguj_powiaty(gminy.assign(**zmiany))


def test_grupy_i_wspolna_proba():
    dane = pd.DataFrame({"rok": 2024, "rodzaj": ["wiejska", "miejska"] * 4,
                         "ludnosc": range(1, 9), "y": range(8, 0, -1)})
    pary = {"korelacja": ("ludnosc", "y")}
    wynik = porownaj_grupy(dane, pary)
    # Najpierw cała próba, potem dwa rodzaje gmin i cztery grupy według liczby mieszkańców.
    assert wynik["n"].tolist() == [8, 4, 4, 2, 2, 2, 2]
    # Gdy ludność rośnie, y zawsze maleje. Kolejność rang jest dokładnie odwrotna.
    assert wynik["korelacja"].round(6).eq(-1).all()
    with pytest.raises(ValueError):
        porownaj_grupy(dane.assign(rok=[2023, 2024] * 4), pary)
    with pytest.raises(ValueError):
        porownaj_grupy(dane.assign(y=None), pary)
