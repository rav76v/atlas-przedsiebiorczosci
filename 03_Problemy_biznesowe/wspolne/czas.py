"""Wspólne reguły dla rocznych prognoz o opóźnionej publikacji."""

import pandas as pd


def klucze_panelu(panel):
    """Przyjmuję wyłącznie całe gminy z jednoznacznym rokiem i kodem."""
    klucz = panel[["teryt", "rok"]]
    if klucz.isna().any().any() or klucz.duplicated().any():
        raise ValueError("Brak lub duplikat klucza gmina–rok.")
    if not pd.api.types.is_integer_dtype(klucz.rok):
        raise ValueError("Rok musi być całkowity.")
    if not klucz.teryt.astype("string").str.fullmatch(r"[0-9]{6}[123]").all():
        raise ValueError("Oczekuję siedmiu cyfr TERYT i rodzaju 1, 2 lub 3.")
    return klucz.copy()


def pary_lat(panel, wyprzedzenie=2):
    """Sprawdzam ciągłość po fakcie. Z późniejszych lat biorę tylko klucze."""
    if wyprzedzenie < 1:
        raise ValueError("Wynik musi dotyczyć późniejszego roku.")
    klucze = klucze_panelu(panel)
    pary = klucze.rename(columns={"rok": "rok_y"})
    for krok in range(1, wyprzedzenie + 1):
        # Zamiast przesuwać wiersze, przesuwam datę w kluczu.
        dawniej = klucze.assign(rok_y=klucze.rok + krok)
        pary = pary.merge(dawniej[["teryt", "rok_y"]], validate="1:1")
    return pary.assign(rok=pary.rok_y - wyprzedzenie)


def podzial(dane, rok_y, opoznienie=2):
    """Rok Y−1 nie jest jeszcze znaną etykietą w dniu decyzji."""
    if opoznienie < 1 or (dane.rok_y - dane.rok != opoznienie).any():
        raise ValueError("Niezgodne lata wejść i wyniku.")
    trening = dane.loc[dane.rok_y <= rok_y - opoznienie]
    ocena = dane.loc[dane.rok_y == rok_y]
    if trening.empty or ocena.empty:
        raise ValueError("Brakuje treningu lub roku do oceny.")
    return trening, ocena
