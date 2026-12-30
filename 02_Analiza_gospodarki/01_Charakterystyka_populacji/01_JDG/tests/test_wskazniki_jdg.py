"""Sprawdzamy trzy wskaźniki na małych tabelach z ręcznie dobranymi liczbami.

Dzięki temu łatwo policzyć oczekiwane wyniki bez wczytywania panelu GUS.
Oprócz samych wzorów kontrolujemy, czy funkcja zachowuje oryginalną tabelę,
odróżnia zero od braku pomiaru i liczy każdy rok niezależnie.
"""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from wskazniki_jdg import dodaj_wskazniki


def test_jednostki_i_zachowanie_wejscia():
    # Dla 30 przedsiębiorców i 600 mieszkańców oczekujemy 50 JDG na 1000 osób.
    # Indeks 7 pozwala zauważyć przypadkową zmianę numeracji wierszy.
    dane = pd.DataFrame(
        {"teryt": ["0201011"], "przedsiebiorcy": [30], "ludnosc": [600], "powierzchnia_ha": [200]},
        index=[7],
    )
    kopia = dane.copy()
    wynik = dodaj_wskazniki(dane)

    # 200 ha to 2 km². Na każdy km² przypada 300 mieszkańców i 15 wpisów.
    assert wynik.loc[7, "jdg_na_1000"] == 50
    assert wynik.loc[7, "gestosc_zaludnienia"] == 300
    assert wynik.loc[7, "jdg_na_km2"] == 15
    # Sprawdzamy osobno tabelę wejściową i oryginalne kolumny w wyniku.
    pd.testing.assert_frame_equal(dane, kopia)
    pd.testing.assert_frame_equal(wynik[dane.columns], kopia)


def test_zera_braki_i_ujemne_wartosci():
    dane = pd.DataFrame({
        "przedsiebiorcy": [0, 5, 5, None, 5, -1, 5],
        "ludnosc": [100, 0, 100, 100, None, 100, -1],
        "powierzchnia_ha": [100, 100, 0, 100, None, -1, 100],
    })
    wynik = dodaj_wskazniki(dane)
    miary = ["jdg_na_1000", "gestosc_zaludnienia", "jdg_na_km2"]
    # W drugim wierszu ludność wynosi zero. Nie da się wtedy obliczyć
    # JDG na 1000 mieszkańców, ale można policzyć obie miary na km².
    # W trzecim wierszu powierzchnia wynosi zero, więc jest odwrotnie.
    oczekiwane = pd.DataFrame({
        "jdg_na_1000": [0, None, 50, None, None, None, None],
        "gestosc_zaludnienia": [100, 0, None, 100, None, None, None],
        "jdg_na_km2": [0, 5, None, None, None, None, 5],
    })
    pd.testing.assert_frame_equal(wynik[miary], oczekiwane)


def test_dopisanie_pozniejszego_roku_nie_zmienia_wczesniejszego():
    dane = pd.DataFrame({
        "rok": [2022, 2023],
        "przedsiebiorcy": [5, 500],
        "ludnosc": [100, 1000],
        "powierzchnia_ha": [200, 400],
    })
    # Gdyby wzór wykorzystywał np. średnią z obu lat, dodanie 2023 r.
    # mogłoby zmienić wynik za 2022 r. Porównujemy pierwszy wiersz obu tabel.
    osobno = dodaj_wskazniki(dane.iloc[:1])
    razem = dodaj_wskazniki(dane)
    pd.testing.assert_frame_equal(osobno, razem.iloc[:1])
