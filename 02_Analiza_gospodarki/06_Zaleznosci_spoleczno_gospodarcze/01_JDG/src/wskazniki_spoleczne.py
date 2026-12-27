"""Wskaźniki społeczne i gospodarcze dla panelu GUS BDL bdl-v1."""

import pandas as pd


def wskazniki_spoleczne(dane: pd.DataFrame) -> pd.DataFrame:
    """Zwracam tylko nowe kolumny. Dołączam je do gmin po pierwotnym indeksie."""
    if not dane.index.is_unique:
        raise ValueError("Przed połączeniem nadaj wierszom unikalny indeks.")

    # Brak lub niedodatni mianownik nie pozwala obliczyć wskaźnika.
    ludnosc = dane["ludnosc"].where(dane["ludnosc"] > 0)
    produkcyjni = dane["wiek_prod"].where(dane["wiek_prod"] > 0)
    dochody = dane["dochody_zl"].where(dane["dochody_zl"] > 0)
    wynik = pd.DataFrame(index=dane.index)
    for grupa in ["wiek_przed", "wiek_prod", "wiek_po"]:
        wynik[grupa + "_pct"] = 100 * dane[grupa] / ludnosc

    wynik["bezrobotni_na_100_prod"] = 100 * dane["bezrobotni"] / produkcyjni
    # Te dwa ograniczenia wynikają z dostępności serii w tym wydaniu BDL.
    pracujacy = dane["pracujacy_grudzien"].where(dane["rok"] >= 2022)
    migracje = dane["saldo_migracji"].where(dane["rok"] != 2015)
    wynik["pracujacy_na_100"] = 100 * pracujacy / ludnosc
    wynik["migracje_na_1000"] = 1000 * migracje / ludnosc
    wynik["przyrost_na_1000"] = 1000 * dane["przyrost_naturalny"] / ludnosc
    wynik["dochody_na_os"] = dane["dochody_zl"] / ludnosc
    wynik["wlasne_na_os"] = dane["dochody_wlasne_zl"] / ludnosc
    wynik["wlasne_pct"] = 100 * dane["dochody_wlasne_zl"] / dochody
    wynik["inwestycje_na_os"] = dane["wydatki_inwest_zl"] / ludnosc
    return wynik


def agreguj_powiaty(dane: pd.DataFrame) -> pd.DataFrame:
    """Dla pełnego przekroju gmin sumuję liczniki. Płacę biorę raz na powiat i rok."""
    klucz = ["rok", "powiat_kod"]
    if dane[klucz + ["teryt"]].isna().any().any() or dane.duplicated(["teryt", "rok"]).any():
        raise ValueError("Sprawdź identyfikatory oraz unikalność gmin w roku.")
    if dane[["przedsiebiorcy", "ludnosc"]].isna().any().any() or (dane["ludnosc"] <= 0).any():
        raise ValueError("Do sumowania potrzebuję kompletnych liczb i dodatniej ludności.")

    grupy = dane.groupby(klucz)
    # Dopuszczam brak płacy dla całego powiatu, ale nie niespójne kopie.
    if (grupy["placa_powiat_zl"].nunique(dropna=False) != 1).any():
        raise ValueError("Niespójne płace w obrębie powiatu i roku.")
    wynik = grupy.agg(
        gminy=("teryt", "size"),
        przedsiebiorcy=("przedsiebiorcy", "sum"),
        ludnosc=("ludnosc", "sum"),
        placa_powiat_zl=("placa_powiat_zl", "first"),
    ).reset_index()
    wynik["jdg_na_1000"] = 1000 * wynik["przedsiebiorcy"] / wynik["ludnosc"]
    return wynik


def porownaj_grupy(dane: pd.DataFrame, pary: dict) -> pd.DataFrame:
    """Liczę korelacje rang dla kompletnych par w jednym roku i na wspólnej próbie."""
    kolumny = {k for para in pary.values() for k in para}
    if dane["rok"].nunique(dropna=False) != 1 or dane["rok"].isna().any():
        raise ValueError("Wybierz jeden rok.")
    if dane[sorted(kolumny | {"rodzaj", "ludnosc"})].isna().any().any():
        raise ValueError("Wybierz wspólną próbę bez braków w porównywanych cechach.")

    # Rodzaj i wielkość badam oddzielnie. Remisy na granicy kwartyli zostają razem.
    wielkosc = pd.qcut(dane["ludnosc"], 4, labels=["Q1", "Q2", "Q3", "Q4"])
    grupy = [("Ogółem", dane)]
    grupy.extend(dane.groupby("rodzaj"))
    grupy.extend(dane.groupby(wielkosc, observed=True))
    wynik = []
    for nazwa, grupa in grupy:
        wiersz = {"grupa": nazwa, "n": len(grupa)}
        for opis, (x, y) in pary.items():
            wiersz[opis] = grupa[x].corr(grupa[y], method="spearman")
        wynik.append(wiersz)
    return pd.DataFrame(wynik).set_index("grupa")
