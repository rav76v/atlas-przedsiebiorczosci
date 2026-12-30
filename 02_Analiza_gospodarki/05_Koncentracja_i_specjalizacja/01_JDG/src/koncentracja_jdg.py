"""Koncentracja i specjalizacja. Wejściem jest wynik liczebnosci_pkd z obszaru 02."""

import numpy as np
import pandas as pd


def _suma(stan: pd.DataFrame) -> pd.Series:
    """Suma S obejmuje dokładnie 19 znanych liczebności, bez pola ogółem."""
    if len(stan.columns) != 19 or not stan.columns.is_unique:
        raise ValueError("Potrzebuję 19 różnych kolumn z liczebnościami PKD.")
    if (stan < 0).any().any() or np.isinf(stan.astype(float)).any().any():
        raise ValueError("Liczebności muszą być nieujemne i skończone.")
    # Brak choćby jednej wartości oznacza, że nie znam sumy.
    return stan.sum(axis=1, min_count=19).rename("S")


def koncentracja(stan: pd.DataFrame) -> pd.DataFrame:
    """Liczę udział lidera i CR3 w procentach oraz HHI na skali do 1."""
    suma = _suma(stan)
    q = stan.div(suma.where(suma > 0), axis="index")
    # Sortuję osobno każdy wiersz. Z ostatnich trzech pozycji biorę
    # trzy największe udziały, także gdy kilka ma tę samą wartość.
    trzy = np.sort(q.to_numpy(dtype=float, na_value=np.nan), axis=1)[:, -3:]
    return pd.DataFrame({
        "S": suma,
        "lider_pct": 100 * q.max(axis=1),
        "cr3_pct": 100 * trzy.sum(axis=1),
        "hhi": q.pow(2).sum(axis=1, min_count=19),
    })


def _sprawdz_lata(stan: pd.DataFrame, rok: pd.Series) -> None:
    if not stan.index.equals(rok.index) or rok.isna().any():
        raise ValueError("Każdy wiersz potrzebuje roku pod tym samym indeksem.")


def udzialy_kraju(stan: pd.DataFrame, rok: pd.Series) -> pd.DataFrame:
    """Dla pełnej tabeli krajowej tworzę oddzielny profil każdego roku.

    Przed wywołaniem sprawdzam w panelu unikalność par TERYT i rok.
    Odrzucam cały niekompletny wiersz również z sum krajowych.
    """
    _sprawdz_lata(stan, rok)
    poprawne = _suma(stan).gt(0).fillna(False)
    liczby = stan.where(poprawne, axis=0).groupby(rok).sum(min_count=1)
    return liczby.div(liczby.sum(axis=1, min_count=19), axis=0)


def ilorazy_lokalizacji(
    stan: pd.DataFrame, rok: pd.Series, kraj: pd.DataFrame
) -> pd.DataFrame:
    """Dzielę lokalne udziały przez krajowe z tego samego roku.

    Tabelę odniesienia przekazuję jawnie, aby np. po wyborze gmin wiejskich
    porównywać je nadal z Polską. Brak roku odniesienia daje puste LQ.
    """
    _sprawdz_lata(stan, rok)
    if not kraj.index.is_unique or not kraj.columns.is_unique or set(stan) != set(kraj):
        raise ValueError("Potrzebuję jednego profilu na rok z tymi samymi branżami.")
    suma = _suma(stan)
    q = stan.div(suma.where(suma > 0), axis=0)
    # Rok może się powtarzać w wielu gminach. Po dobraniu rocznika
    # przywracam indeks gmin, aby Pandas podzielił właściwe wiersze.
    odniesienie = kraj.reindex(index=rok, columns=stan.columns).set_axis(stan.index)
    return q.div(odniesienie.where(odniesienie > 0)).add_prefix("lq_")
