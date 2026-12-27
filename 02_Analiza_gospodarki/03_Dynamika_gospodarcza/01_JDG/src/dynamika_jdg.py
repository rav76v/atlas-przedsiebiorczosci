"""Cechy historyczne dla jednej gminy w roku pomiaru, bez przesuwania celu."""

import pandas as pd


def _dlugosc_serii(zmiana: pd.Series, kierunek: int) -> pd.Series:
    """Liczę kolejne zmiany o podanym znaku do bieżącego roku włącznie."""
    zgodna = (kierunek * zmiana > 0).fillna(False)
    # Każde przerwanie serii otwiera nową grupę. Na początku każdego
    # kodu i po luce zmiana jest pusta, więc licznik też zaczyna od nowa.
    grupa = (~zgodna).cumsum()
    wynik = zgodna.groupby(grupa).cumsum()
    return wynik.astype("Int64").where(zmiana.notna())


def cechy_historyczne(dane: pd.DataFrame) -> pd.DataFrame:
    """Zwracam same cechy w kolejności i z indeksem danych wejściowych.

    Wiersz oznacza koniec roku pomiaru t. Używam tylko jego i przeszłości
    pod tym samym TERYT. Przed prognozą trzeba osobno sprawdzić, czy
    wartości były już opublikowane i w jakiej wersji były dostępne.
    """
    klucz = ["teryt", "rok"]
    pola = ["przedsiebiorcy", "rejestracje", "wyrejestrowania"]
    if dane[klucz].isna().any().any() or dane.duplicated(klucz).any():
        raise ValueError("Potrzebuję pełnego i unikalnego klucza teryt, rok.")
    if not pd.api.types.is_integer_dtype(dane["rok"]):
        raise ValueError("Rok musi być liczbą całkowitą.")
    if (dane[pola] < 0).any().any():
        raise ValueError("Liczebności nie mogą być ujemne.")

    # Zapamiętuję pierwotne pozycje, by po obliczeniach odtworzyć kolejność.
    d = dane[klucz + pola].reset_index(drop=True).sort_values(klucz)
    gminy = d.groupby("teryt", sort=False)
    ciaglosc = gminy["rok"].diff().eq(1).fillna(False)
    poprzedni = gminy["przedsiebiorcy"].shift().where(ciaglosc)
    zmiana = d["przedsiebiorcy"] - poprzedni
    baza = poprzedni.where(poprzedni > 0)
    rej = d["rejestracje"]
    wyr = d["wyrejestrowania"]

    cechy = pd.DataFrame(index=d.index)
    cechy["tempo_pct"] = 100 * zmiana / baza
    cechy["rejestracje_na_100"] = 100 * rej / baza
    cechy["wyrejestrowania_na_100"] = 100 * wyr / baza
    cechy["zdarzenia_na_100"] = 100 * (rej + wyr) / baza
    cechy["saldo_na_100"] = 100 * (rej - wyr) / baza
    cechy["seria_wzrostow"] = _dlugosc_serii(zmiana, 1)
    cechy["seria_spadkow"] = _dlugosc_serii(zmiana, -1)

    # Okno kończę na t. Każdy nowy kod lub brak kolejnego roku przerywa okno.
    # Dla trzech temp potrzebuję aż czterech kolejnych stanów.
    odcinek = (~ciaglosc).cumsum()
    okna = pd.DataFrame({"rej": rej, "tempo": cechy["tempo_pct"]})
    okna = okna.groupby(odcinek).rolling(3, min_periods=3)
    srednie = okna.mean().droplevel(0)
    cechy["srednia_rejestracji_3l"] = srednie["rej"]
    cechy["srednia_tempa_3l"] = srednie["tempo"]
    cechy["zmiennosc_tempa_3l"] = okna["tempo"].std(ddof=0).droplevel(0)

    return cechy.sort_index().set_axis(dane.index)
