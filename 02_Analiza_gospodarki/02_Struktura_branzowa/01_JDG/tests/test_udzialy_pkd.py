"""Testy obliczania udziałów branżowych JDG.

Na dwóch przykładowych gminach sprawdzamy, czy każda branża ma właściwy
mianownik, co dzieje się z brakami i czy obliczenia zachowują indeks.
Małe liczby pozwalają łatwo sprawdzić wyniki ręcznie.

Ostatni test korzysta z panelu GUS za 2024 r. Kontroluje również znane
rozbieżności między sumą branż a liczbą przedsiębiorców ogółem.
"""

import sys
from pathlib import Path

import pandas as pd
import pytest

KATALOG = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KATALOG / "src"))
from udzialy_pkd import PKD, liczebnosci_pkd, udzialy_pkd


def przyklad():
    # Nietypowa kolejność indeksów ułatwia wykrycie przypadkowego sortowania wierszy.
    dane = pd.DataFrame(0.0, columns=[f"stan_{k}" for k in PKD], index=[12, 3])
    dane["przedsiebiorcy"] = [10, 4]
    dane["stan_F"] = [6, 1]
    dane["stan_STU"] = [3, 3]
    return dane


def test_zachowuje_indeks_kolejnosc_i_luke():
    dane = przyklad()
    kopia = dane.copy()
    wynik = udzialy_pkd(dane)

    assert list(wynik) == [f"udzial_stan_{k}" for k in [*"ABCDEFGHIJKLMNOPQR", "STU"]]
    assert wynik.index.tolist() == [12, 3]
    assert wynik.loc[12, "udzial_stan_F"] == 0.6
    # Do branż przypisano 9 z 10 osób. Udziały mają się sumować do 90%.
    assert wynik.loc[12].sum() == pytest.approx(0.9)
    assert wynik.loc[3, "udzial_stan_STU"] == 0.75
    pd.testing.assert_frame_equal(dane, kopia)


def test_zera_i_braki():
    dane = przyklad()
    # Brak liczby osób w jednej branży pozostawia pozostałe udziały bez zmian.
    dane.loc[12, "stan_STU"] = float("nan")
    dane.loc[3, "przedsiebiorcy"] = 0
    wynik = udzialy_pkd(dane)
    assert pd.isna(wynik.loc[12, "udzial_stan_STU"])
    assert wynik.loc[12, "udzial_stan_A"] == 0
    assert wynik.loc[12, "udzial_stan_F"] == 0.6
    # Przy zerowym mianowniku nie da się obliczyć żadnego z 19 udziałów.
    assert wynik.loc[3].isna().all()
    dane.loc[12, "przedsiebiorcy"] = float("nan")
    assert udzialy_pkd(dane).isna().all().all()


@pytest.mark.parametrize("miara, pole", [("rej", "rejestracje"), ("wyr", "wyrejestrowania")])
def test_przeplyw_ma_wlasny_mianownik(miara, pole):
    dane = przyklad().rename(columns=lambda k: k.replace("stan_", miara + "_"))
    # W pierwszym wierszu jest 6 zdarzeń w F i 12 ogółem, więc udział wynosi 6/12.
    dane[pole] = [12, 0]
    wynik = udzialy_pkd(dane, miara)
    assert wynik.loc[12, f"udzial_{miara}_F"] == 0.5
    assert wynik.loc[3].isna().all()


def test_kontrola_wejscia():
    dane = przyklad()
    # Test przejdzie, jeśli funkcja odrzuci błędne dane i zgłosi oczekiwany wyjątek.
    with pytest.raises(ValueError):
        udzialy_pkd(dane, "inna")
    with pytest.raises(KeyError):
        udzialy_pkd(dane.drop(columns="stan_A"))
    dane.loc[12, "stan_A"] = -1
    with pytest.raises(ValueError):
        udzialy_pkd(dane)


def test_dopisanie_roku_nie_zmienia_udzialow():
    dane = przyklad()
    dane["rok"] = [2023, 2024]
    # Wynik dla 2023 r. ma być taki sam po dołączeniu obserwacji z 2024 r.
    pd.testing.assert_frame_equal(udzialy_pkd(dane.iloc[:1]), udzialy_pkd(dane).iloc[:1])


def test_przekroj_2024():
    plik = KATALOG.parents[2] / "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv"
    dane = pd.read_csv(plik, dtype={"teryt": "string"}).query("rok == 2024")
    assert len(dane) == dane["teryt"].nunique() == 2477
    stan = liczebnosci_pkd(dane)
    assert not stan.isna().any().any()
    # Suma branż w 12 gminach jest o jedną osobę niższa od liczby ogółem.
    assert stan.sum().sum() == 3_757_640
    assert (dane["przedsiebiorcy"] - stan.sum(axis=1)).value_counts().to_dict() == {0: 2465, 1: 12}
    assert udzialy_pkd(dane).shape == (2477, 19)
    # W Regnowie nie było wyrejestrowań, więc cały wiersz udziałów jest pusty.
    assert udzialy_pkd(dane, "wyr").isna().all(axis=1).sum() == 1
    # Sumę liczymy tylko przy komplecie 19 liczb, żeby nie przeoczyć braku jednej branży.
    for miara, pole in [("rej", "rejestracje"), ("wyr", "wyrejestrowania")]:
        suma = liczebnosci_pkd(dane, miara).sum(axis=1, min_count=19)
        assert suma.eq(dane[pole]).all()
