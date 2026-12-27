"""Trzy wskaźniki dla pojedynczej gminy w jednym roku."""

import pandas as pd


def dodaj_wskazniki(dane: pd.DataFrame) -> pd.DataFrame:
    """Zwracam kopię danych z trzema miarami obliczonymi w obrębie wiersza.

    Potrzebuję kolumn liczbowych z panelu GUS. Przed wywołaniem wybieram
    tylko pomiary dostępne w dacie badania. Funkcja nie zna dat publikacji.
    """
    stan = dane["przedsiebiorcy"]
    ludnosc = dane["ludnosc"]
    hektary = dane["powierzchnia_ha"]

    # Zero przedsiębiorców jest możliwe. Ujemna liczba osób wymaga sprawdzenia.
    stan = stan.where(stan >= 0)
    ludnosc = ludnosc.where(ludnosc >= 0)

    # Nie dzielę przez zero. Tam, gdzie warunek nie zachodzi, zostaje brak.
    mieszkancy = ludnosc.where(ludnosc > 0)
    km2 = hektary.where(hektary > 0) / 100

    # Każda miara korzysta tylko z własnej pary wartości.
    return dane.assign(
        jdg_na_1000=1000 * stan / mieszkancy,
        gestosc_zaludnienia=ludnosc / km2,
        jdg_na_km2=stan / km2,
    )
