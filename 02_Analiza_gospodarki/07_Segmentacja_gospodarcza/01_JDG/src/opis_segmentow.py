"""Opis po dopasowaniu segmentów. Te wielkości nie służą do wyznaczania profili C."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import GroupKFold, cross_val_predict

from koncentracja_jdg import koncentracja, ilorazy_lokalizacji, udzialy_kraju
from dynamika_jdg import cechy_historyczne
from segmentacja import okno
from udzialy_pkd import liczebnosci_pkd
from wskazniki_jdg import dodaj_wskazniki
from wskazniki_spoleczne import wskazniki_spoleczne


def charakterystyka(panel, rok):
    """Łączę wyniki z 01, 03 i 05. LQ zawsze liczę względem całego przekroju kraju."""
    dane = okno(panel, rok)
    dane = dane.join(cechy_historyczne(dane))
    gminy = dodaj_wskazniki(dane.loc[dane.rok == rok].set_index("teryt"))
    stan = liczebnosci_pkd(gminy)
    kraj = udzialy_kraju(stan, gminy.rok)
    lq = ilorazy_lokalizacji(stan, gminy.rok, kraj)
    cechy = gminy[["jdg_na_1000", "tempo_pct", "rejestracje_na_100"]]
    return cechy.join(koncentracja(stan)[["hhi"]]).join(lq[["lq_I", "lq_J"]])


def regresja_06(gminy):
    """Odtwarzam dokładnie siedem wejść modelu C z notebooka 03 obszaru 06."""
    g = gminy.sort_index()
    if not g.index.is_unique or not g.rok.eq(2024).all() or g.powiat_kod.isna().any():
        raise ValueError("Potrzebuję jednego wiersza na gminę z kodem powiatu za 2024 r.")
    g = dodaj_wskazniki(g).join(wskazniki_spoleczne(g))
    X = pd.DataFrame(index=g.index)
    X["wiek_prod_pct"] = g.wiek_prod_pct
    X["log2_gestosci"] = np.log2(g.gestosc_zaludnienia)
    X["miejska"] = (g.rodzaj == "miejska").astype(int)
    X["mieszana"] = (g.rodzaj == "miejsko-wiejska").astype(int)
    for pole in ["bezrobotni_na_100_prod", "migracje_na_1000", "wlasne_pct"]:
        X[pole] = g[pole]
    y = g.jdg_na_1000
    podzialy = list(GroupKFold(n_splits=5).split(X, y, groups=g.powiat_kod))
    # Każda gmina otrzymuje wynik z modelu, który nie widział jej powiatu.
    odpowiedzi = cross_val_predict(LinearRegression(), X, y, cv=podzialy)
    wynik = pd.DataFrame({"J": y, "J_poza_proba": odpowiedzi})
    wynik["reszta"] = y - odpowiedzi
    wynik["blad_bezwzgledny"] = wynik.reszta.abs()
    for nr, (trening, walidacja) in enumerate(podzialy, 1):
        assert set(g.powiat_kod.iloc[trening]).isdisjoint(g.powiat_kod.iloc[walidacja])
        wynik.loc[g.index[walidacja], "czesc"] = nr
    return wynik
