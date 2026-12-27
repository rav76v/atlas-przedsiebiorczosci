"""Od historii do prognozy. Tu nie buduję par z przyszłym rokiem."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

OBSZAR = Path(__file__).resolve().parents[1]
for katalog in OBSZAR.glob("P00[123]_*/src"):
    sys.path.insert(0, str(katalog))

import dane_p001 as d1
import dane_p002 as d2
import dane_p003 as d3
import modele_p001 as m1
import modele_p002 as m2
import modele_p003 as m3
from ocena_p003 import miejsca
from wspolne.czas import klucze_panelu

LATA = (2020, 2021, 2022, 2023)
CECHY = {"P001": d1.CECHY, "P002": d2.WEJSCIA, "P003": d3.CECHY}
MODULY = {"P001": d1.MODUL, "P002": d2.MODUL, "P003": d3.MODUL}
KANDYDACI = {"P001": "B_las", "P002": "B_las", "P003": "B_las_bez"}


def historia_do(panel, rok, *, koncowy=False):
    """Odcinam późniejsze roczniki przed kontrolą klucza i obliczeniami."""
    if koncowy:
        if rok != 2025 or not panel.rok.isin(range(2012, 2024)).all():
            raise ValueError("Wymagam prognozy 2025 z odizolowanej historii 2012–2023.")
    elif rok not in LATA:
        raise ValueError("Dopuszczam wyłącznie walidacje 2020–2023.")
    historia = panel.loc[panel.rok.between(2012, rok - 2)]
    klucze_panelu(historia)
    if not historia.rok.eq(rok - 2).any():
        raise ValueError("Brak rocznika wejściowego.")
    return historia


def wejscia(problem, panel, rok, kody=None, *, koncowy=False):
    """Wybór gmin w s. Krótkie szeregi zachowuję zgodnie z protokołami."""
    h = historia_do(panel, rok, koncowy=koncowy)
    populacja = h.loc[h.rok == rok - 2, "teryt"]
    if kody is not None:
        kody = [kody] if isinstance(kody, str) else list(kody)
        if not kody or len(kody) != len(set(kody)) or not set(kody) <= set(populacja):
            raise ValueError("Podaj unikalne kody TERYT znane w roku wejścia.")
        h = h[h.teryt.isin(kody)]
    if problem == "P002":
        x = d2.wskazniki(h)
        x["pelna_historia"] = x.srednia_rejestracji_3l.notna()
        x["wielkosc"] = pd.cut(x.ludnosc, [0, *d1.CFG["granice_ludnosci"], np.inf],
                               labels=d1.GRUPY)
    elif problem in ("P001", "P003"):
        x = d1.historia(h)
        if problem == "P003":
            x = x.merge(d3.okna(h), on=["teryt", "rok"], how="left", validate="1:1")
        x["pelna_historia"] = x.pelna_srednia.notna()
    else:
        raise ValueError("Nieznany problem.")
    x = x.loc[x.rok == rok - 2].copy()
    if x[d2.A + ["wielkosc"]].isna().any().any():
        raise ValueError("Niepełne pomiary bazowe w roku wejścia.")
    if problem == "P002" and x[d2.BRANZE].isna().any().any():
        raise ValueError("Niepełne udziały branżowe w roku wejścia.")
    return x.assign(rok_y=rok).sort_values("teryt").reset_index(drop=True)


def przewiduj(problem, model, x, wariant="B"):
    """Jedna ścieżka dla walidacji i późniejszego klienta modelu."""
    pola = CECHY[problem][wariant]
    if list(model.feature_names_in_) != pola:
        raise ValueError("Niezgodna kolejność lub nazwy cech.")
    if problem == "P003":
        return model.predict_proba(x[pola])[:, 1]
    if problem == "P002":
        return m2.prognoza(model, x[pola])
    return model.predict(x[pola])


def decyzje(problem, x, wynik, *, nazwa=None, prog=None, czestosc=None):
    """Pozycję krajową wyznaczam osobno na pełnej liście."""
    z = x[["teryt", "rok", "rok_y", "wielkosc", "pelna_historia"]].copy()
    z[nazwa or KANDYDACI[problem]] = wynik
    if problem == "P001":
        z = z.assign(zero=0., ostatnia=x.ostatnia, srednia_3=x.srednia_3)
    elif problem == "P002":
        z["baseline"] = x.rejestracje
    else:
        z = z.assign(brak=0, ostatnia=x.ostatnia.lt(0).astype(int),
                     czestosc=czestosc, alarm=wynik >= prog)
    return z


def lista_krajowa(z):
    """Wywołuję raz dla wszystkich gmin znanych w s, przed rozliczeniem."""
    if z.rok_y.nunique() != 1 or "y" in z:
        raise ValueError("Oczekuję jednego rocznika bez etykiet.")
    k = len(z) * d3.CFG["top_pct"] // 100
    pozycje = miejsca(z.assign(wynik=z[KANDYDACI["P003"]]), z.rok_y.iloc[0])
    return z.assign(miejsce=pozycje, k=k, top10=pozycje <= k)
