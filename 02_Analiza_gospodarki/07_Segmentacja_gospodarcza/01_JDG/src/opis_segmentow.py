"""Charakterystyka gotowych grup i analiza błędów regresji z obszaru 06.

Wskaźniki JDG dołączamy do już ustalonych profili otoczenia. Pozwala to
sprawdzić, czy grupy wyznaczone bez liczby przedsiębiorców różnią się
pod tym względem. Druga funkcja oblicza oszacowania dla odłożonych powiatów.
Etykiety segmentów nie są cechami wejściowymi regresji.
"""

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
    # Tempo i rejestracje na 100 JDG wymagają stanu z poprzedniego roku.
    dane = dane.join(cechy_historyczne(dane))
    gminy = dodaj_wskazniki(dane.loc[dane.rok == rok].set_index("teryt"))
    stan = liczebnosci_pkd(gminy)
    # Wyznaczenie udziałów przed podziałem na grupy daje wszystkim gminom wspólny punkt odniesienia.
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
    # Litera C w obszarze 06 oznacza pełną regresję. Tutaj profil C opisuje otoczenie gminy.
    X = pd.DataFrame(index=g.index)
    X["wiek_prod_pct"] = g.wiek_prod_pct
    X["log2_gestosci"] = np.log2(g.gestosc_zaludnienia)
    # Przy dwóch zerach punktem odniesienia jest gmina wiejska.
    X["miejska"] = (g.rodzaj == "miejska").astype(int)
    X["mieszana"] = (g.rodzaj == "miejsko-wiejska").astype(int)
    for pole in ["bezrobotni_na_100_prod", "migracje_na_1000", "wlasne_pct"]:
        X[pole] = g[pole]
    y = g.jdg_na_1000
    podzialy = list(GroupKFold(n_splits=5).split(X, y, groups=g.powiat_kod))
    # Każda gmina otrzymuje wynik z modelu, który nie widział jej powiatu.
    odpowiedzi = cross_val_predict(LinearRegression(), X, y, cv=podzialy)
    wynik = pd.DataFrame({"J": y, "J_poza_proba": odpowiedzi})
    # Dodatnia reszta wskazuje niedoszacowanie. Do MAE potrzebujemy wielkości błędu bez znaku.
    wynik["reszta"] = y - odpowiedzi
    wynik["blad_bezwzgledny"] = wynik.reszta.abs()
    # Zapamiętujemy numer części, aby można było odtworzyć pięć osobnych ocen z obszaru 06.
    for nr, (trening, walidacja) in enumerate(podzialy, 1):
        assert set(g.powiat_kod.iloc[trening]).isdisjoint(g.powiat_kod.iloc[walidacja])
        wynik.loc[g.index[walidacja], "czesc"] = nr
    return wynik
