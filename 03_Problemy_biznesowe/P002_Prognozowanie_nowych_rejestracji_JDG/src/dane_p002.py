"""Symulacja na migawce bdl-v1. Nie odtwarza wersji sprzed rewizji GUS."""

import sys
from pathlib import Path

import pandas as pd

MODUL = Path(__file__).resolve().parents[1]
ROOT = MODUL.parents[1]
PANEL = ROOT / "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv"
sys.path.insert(0, str(MODUL.parent))
for nr in ("01", "02", "03", "05", "06"):
    obszar = next((ROOT / "02_Analiza_gospodarki").glob(nr + "_*"))
    sys.path.insert(0, str(obszar / "01_JDG/src"))

from wspolne.czas import klucze_panelu, pary_lat, podzial
from dynamika_jdg import cechy_historyczne
from koncentracja_jdg import koncentracja
from udzialy_pkd import PKD, liczebnosci_pkd, udzialy_pkd
from wskazniki_jdg import dodaj_wskazniki
from wskazniki_spoleczne import wskazniki_spoleczne

A = ["przedsiebiorcy", "rejestracje", "wyrejestrowania", "ludnosc",
     "wiek_prod", "bezrobotni", "powierzchnia_ha", "przyrost_naturalny"]
BRANZE = ["udzial_stan_" + kod for kod in PKD]
B = A + ["zmiana_rej", "typowe_rej", "rej_na_1000",
         "gestosc_zaludnienia", "wiek_prod_pct", "bezrobotni_na_100_prod",
         "udzial_stan_F", "udzial_stan_G", "udzial_stan_I", "hhi", "cr3_pct"]
# Do modelu C przechodzą B i trzy odległości, a nie wszystkie surowe udziały.
WEJSCIA = {"A": A, "B": B, "C": list(dict.fromkeys(B + BRANZE))}
OPIS = ["teryt", "gmina", "rok", "rodzaj"]


def wczytaj(do_roku=2023):
    if not 2012 <= do_roku <= 2023:
        raise ValueError("Poza rocznikami rozwojowymi bdl-v1.")
    # Odcinam roczniki przed parsowaniem pozostałych pól CSV.
    from io import StringIO

    with PANEL.open(encoding="utf-8-sig") as plik:
        tekst = next(plik) + "".join(
            w for w in plik if 2012 <= int(w.split(",", 2)[1]) <= do_roku
        )
    panel = pd.read_csv(StringIO(tekst), dtype=dict.fromkeys(["teryt", "woj_kod", "powiat_kod"], "string"))
    klucze_panelu(panel)
    if panel.rejestracje.dropna().lt(0).any() or (panel.rejestracje.dropna() % 1 != 0).any():
        raise ValueError("Rejestracje powinny być nieujemną liczbą całkowitą.")
    return panel


def wskazniki(historia):
    """Cechy w roku s. Wykorzystuję wyłącznie ten rok i wcześniejsze."""
    klucze_panelu(historia)
    d = historia.sort_values(["teryt", "rok"]).reset_index(drop=True)
    wynik = d[OPIS + A].copy()
    grupy = d.groupby("teryt", sort=False)
    ciaglosc = grupy.rok.diff().eq(1)
    wynik["zmiana_rej"] = grupy.rejestracje.diff().where(ciaglosc)
    srednia = "srednia_rejestracji_3l"
    wynik[srednia] = cechy_historyczne(d)[srednia]
    # Przy krótkiej historii jawnie wracam do R(s). Zachowuję też oryginalne braki.
    wynik["typowe_rej"] = wynik[srednia].fillna(d.rejestracje)
    wynik["rej_na_1000"] = 1000 * d.rejestracje / d.ludnosc.where(d.ludnosc > 0)
    wynik["gestosc_zaludnienia"] = dodaj_wskazniki(d).gestosc_zaludnienia
    spoleczne = wskazniki_spoleczne(d)
    wynik[["wiek_prod_pct", "bezrobotni_na_100_prod"]] = spoleczne[
        ["wiek_prod_pct", "bezrobotni_na_100_prod"]
    ]
    wynik[BRANZE] = 100 * udzialy_pkd(d)
    wynik[["hhi", "cr3_pct"]] = koncentracja(liczebnosci_pkd(d))[["hhi", "cr3_pct"]]
    return wynik


def przygotuj(panel):
    """Dla trzech wariantów zachowuję jedną próbę. Nie usuwam krótkich historii."""
    if panel.rok.max() > 2023:
        raise ValueError("Zamknięte roczniki poza symulacją P002.")
    pary = pary_lat(panel)
    x = wskazniki(panel.loc[panel.rok <= panel.rok.max() - 2])
    cele = panel[["teryt", "rok", "rejestracje"]].rename(
        columns={"rok": "rok_y", "rejestracje": "y"}
    )
    d = pary.merge(x, on=["teryt", "rok"], validate="1:1")
    d = d.merge(cele, on=["teryt", "rok_y"], validate="1:1")
    d = d.dropna(subset=A + ["y"])
    if d[BRANZE].isna().any().any():
        raise ValueError("Brak udziału branżowego. Sprawdź wspólną próbę.")
    d["wielkosc"] = pd.cut(d.ludnosc, [0, 5000, 20000, 100000, float("inf")],
                           labels=["do 5 tys.", "5–20 tys.", "20–100 tys.", "ponad 100 tys."])
    return d.sort_values(["rok_y", "teryt"]).reset_index(drop=True)
