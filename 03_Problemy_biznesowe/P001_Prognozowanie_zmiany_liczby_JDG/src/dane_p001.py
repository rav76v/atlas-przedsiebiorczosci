"""Źródła i wskaźniki wyznaczane oddzielnie od etykiet P001."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

MODUL = Path(__file__).resolve().parents[1]
P002 = MODUL.parent / "P002_Prognozowanie_nowych_rejestracji_JDG"
sys.path.insert(0, str(P002 / "src"))
# Korzystam z tego samego czytnika, odcięcia i listy pól co w P002.
from dane_p002 import A, PANEL, wczytaj
from dynamika_jdg import cechy_historyczne
from wskazniki_spoleczne import wskazniki_spoleczne
from wspolne.czas import klucze_panelu, podzial
from wspolne.zmiana import pary_stanow

CFG = yaml.safe_load((MODUL / "config.yaml").read_text(encoding="utf-8"))
GRUPY = ["do 5 tys.", "5–20 tys.", "20–100 tys.", "ponad 100 tys."]
DYNAMIKA = ["tempo_pct", "rejestracje_na_100", "wyrejestrowania_na_100"]
# Saldo i rejestracje wystarczą do odtworzenia wyrejestrowań.
B = [c for c in A if c != "wyrejestrowania"] + [
    "saldo", "ostatnia", "srednia_3", *DYNAMIKA, "na_1000", "bezrobotni_na_100_prod"
]
CECHY = {"A": A, "B": B}
KLUCZ = ["teryt", "rok_y"]


def historia(panel):
    """Każdy wiersz korzysta tylko z bieżącego roku pomiaru i jego historii."""
    klucze_panelu(panel)
    d = panel.sort_values(["teryt", "rok"]).reset_index(drop=True)
    x = d[["teryt", "rok", "gmina", "rodzaj"] + A].copy()
    g = d.groupby("teryt", sort=False)
    ciaglosc = g.rok.diff().eq(1)
    x["roczna"] = g.przedsiebiorcy.diff().where(ciaglosc)
    # Trzy różnice wymagają czterech stanów bez luki w obrębie jednego kodu.
    odcinek = (~ciaglosc).cumsum()
    okna = x.roczna.groupby(odcinek).rolling(3, min_periods=3)
    x["pelna_srednia"] = okna.mean().droplevel(0)
    x["ostatnia"] = x.roczna.fillna(0)
    x["srednia_3"] = x.pelna_srednia.fillna(x.ostatnia)
    x["saldo"] = d.rejestracje - d.wyrejestrowania
    x[DYNAMIKA] = cechy_historyczne(d)[DYNAMIKA]
    x["na_1000"] = 1000 * d.przedsiebiorcy / d.ludnosc.where(d.ludnosc > 0)
    x["bezrobotni_na_100_prod"] = wskazniki_spoleczne(d).bezrobotni_na_100_prod
    x["wielkosc"] = pd.cut(d.ludnosc, [0, *CFG["granice_ludnosci"], np.inf], labels=GRUPY)
    return x


def przygotuj(panel):
    """Jedna próba dla trzech reguł i sześciu procedur ML."""
    if panel.rok.max() > 2023:
        raise ValueError("Roczniki po 2023 są poza rozwojem P001.")
    pary = pary_stanow(panel)
    x = historia(panel.loc[panel.rok <= panel.rok.max() - 2])
    d = pary.merge(x, on=["teryt", "rok"], validate="1:1").dropna(subset=A)
    if d.wielkosc.isna().any():
        raise ValueError("Nie można przypisać gminy do grupy wielkości.")
    # Obliczenie w panelu jest niezależną kontrolą celu. Nie trafia do X.
    etykieta = panel.set_index(["teryt", "rok"]).zmiana_stanu
    np.testing.assert_array_equal(d.y, etykieta.reindex(pd.MultiIndex.from_frame(d[KLUCZ])))
    return d.sort_values(["rok_y", "teryt"]).reset_index(drop=True)
