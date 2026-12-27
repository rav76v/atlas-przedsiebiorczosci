"""Liczebności i udziały 19 grup PKD 2007 w panelu GUS bdl-v1."""

import pandas as pd

# Skrócone podpisy do wykresów. Pełny opis zamieściłem w pierwszym notebooku.
NAZWY = {
    "A": "Rolnictwo i leśnictwo",
    "B": "Górnictwo",
    "C": "Przetwórstwo",
    "D": "Energia",
    "E": "Woda i odpady",
    "F": "Budownictwo",
    "G": "Handel i naprawy",
    "H": "Transport i magazyny",
    "I": "Noclegi i gastronomia",
    "J": "Informacja i komunikacja",
    "K": "Finanse i ubezpieczenia",
    "L": "Nieruchomości",
    "M": "Usługi profesjonalne",
    "N": "Usługi wspierające",
    "O": "Administracja i obrona",
    "P": "Edukacja",
    "Q": "Zdrowie i pomoc",
    "R": "Kultura i rekreacja",
    "STU": "Pozostałe S, T, U",
}
PKD = tuple(NAZWY)
OGOLEM = {"stan": "przedsiebiorcy", "rej": "rejestracje", "wyr": "wyrejestrowania"}


def liczebnosci_pkd(dane: pd.DataFrame, miara: str = "stan") -> pd.DataFrame:
    """Wybieram 19 kolumn jednej miary i skracam ich nazwy do kodów PKD."""
    if miara not in OGOLEM:
        raise ValueError("Wybierz stan, rej albo wyr.")
    pola = [f"{miara}_{kod}" for kod in PKD]
    liczby = dane[pola].copy()
    liczby.columns = list(PKD)
    if (liczby < 0).any().any():
        raise ValueError("Liczebność grupy PKD nie może być ujemna.")
    return liczby


def udzialy_pkd(dane: pd.DataFrame, miara: str = "stan") -> pd.DataFrame:
    """Zwracam 19 ułamków dla każdego wiersza, zachowując indeks wejściowy.

    Przed wywołaniem wybieram dane dostępne w dniu badania. Nie korzystam
    z innych lat, średnich z próby ani wartości docelowych przyszłej prognozy.
    """
    liczby = liczebnosci_pkd(dane, miara)
    ogolem = dane[OGOLEM[miara]]

    # Przy braku lub niedodatnim mianowniku każdy udział pozostaje nieznany.
    # Gdy brakuje jednego licznika, tylko jego udział pozostaje pusty.
    mianownik = ogolem.where(ogolem > 0)

    # Dzielę przez oficjalne ogółem GUS. Zachowuję ewentualną lukę w sumie.
    udzialy = liczby.div(mianownik, axis="index")
    return udzialy.add_prefix(f"udzial_{miara}_")
