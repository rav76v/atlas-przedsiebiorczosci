"""Grupowanie gmin i wyszukiwanie podobnych jednostek.

A porównuje udziały branż, B przebieg rozwoju opisany trzema miarami,
a C otoczenie społeczno-gospodarcze. Kod TERYT identyfikuje wiersz.
Współrzędne gminy wynikają wyłącznie z cech danego wariantu.

Kolejne funkcje przygotowują cechy, dopasowują K-Means, pomagają ocenić
podział i wyszukują sąsiadów. Współrzędne przechowujemy razem z modelem,
żeby podczas wyszukiwania użyć dokładnie tej samej skali.
"""

from dataclasses import dataclass
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from dynamika_jdg import cechy_historyczne
from udzialy_pkd import PKD, udzialy_pkd
from wskazniki_spoleczne import wskazniki_spoleczne


# Liczby grup wybrane w notebookach. POLA określa także kolejność kolumn dla każdego wariantu.
K = {"A": 3, "B": 4, "C": 3}
POLA = {
    "A": list(PKD),
    "B": ["tempo", "zmiennosc", "rotacja"],
    "C": ["gestosc", "wiek_prod_pct", "bezrobotni_na_100_prod", "migracje_na_1000", "wlasne_pct"],
}
# Opisy dotyczą wyłącznie pełnego przekroju 2024 z wydania bdl-v1.
NAZWY = {
    "A1": "Większy udział budownictwa",
    "A2": "Handel i usługi profesjonalne",
    "A3": "Zakwaterowanie i gastronomia",
    "B1": "Wolniejszy wzrost, mniejsze wahania",
    "B2": "Wolniejszy wzrost, większe wahania",
    "B3": "Szybszy wzrost, duża rotacja i wahania",
    "B4": "Szybszy wzrost, mniejsze wahania",
    "C1": "Mniejsza gęstość i niższy udział dochodów własnych",
    "C2": "Dodatnie saldo migracji i niższe bezrobocie",
    "C3": "Wysoka gęstość i większy udział dochodów własnych",
}


def okno(panel, rok):
    """Odcinam późniejsze roczniki, zanim powstaną cechy i skale."""
    if not 2012 <= rok <= 2024:
        raise ValueError("W tym badaniu dopuszczam tylko lata 2012–2024.")
    # Wariant B potrzebuje sześciu stanów do obliczenia pięciu zmian. A i C użyją ostatniego roku.
    dane = panel.loc[panel.rok.between(rok - 5, rok)].copy()
    if not dane.rok.eq(rok).any() or dane.duplicated(["teryt", "rok"]).any():
        raise ValueError("Brak przekroju lub powtórzony klucz gmina–rok.")
    if not dane.teryt.astype("string").str.fullmatch(r"[0-9]{7}").fillna(False).all():
        raise ValueError("Potrzebuję siedmiocyfrowego TERYT.")
    return dane.sort_values(["teryt", "rok"]).reset_index(drop=True)


def dynamika(dane, rok):
    """Wymagam pięciu pełnych zmian dla tego samego kodu, w tym stanu sprzed okna."""
    historia = okno(dane, rok)
    roczne = historia.join(cechy_historyczne(historia))
    # Pierwszy stan posłużył do obliczenia zmiany. Do średnich wchodzi pięć następnych lat.
    lata = roczne.loc[roczne.rok > rok - 5].copy()
    lata["spadek"] = lata.tempo_pct.lt(0).where(lata.tempo_pct.notna()).astype(float)
    grupy = lata.groupby("teryt")
    pola = ["tempo_pct", "rejestracje_na_100", "wyrejestrowania_na_100"]
    # Każda z trzech kolumn musi mieć pięć pomiarów. Brak danych nie jest zerową zmianą.
    pelne = grupy[pola].count().eq(5).all(axis=1)
    opis = grupy.agg(
        tempo=("tempo_pct", "mean"), rotacja=("zdarzenia_na_100", "mean"),
        rejestracje=("rejestracje_na_100", "mean"),
        wyrejestrowania=("wyrejestrowania_na_100", "mean"),
        saldo=("saldo_na_100", "mean"), spadki_pct=("spadek", "mean"),
    )
    opis["spadki_pct"] *= 100
    # ddof=0 oznacza, że opisujemy cały pięcioletni okres i dzielimy sumę kwadratów odchyleń przez 5.
    opis["zmiennosc"] = grupy.tempo_pct.std(ddof=0)
    return opis.loc[pelne]


def cechy(panel, rok, wariant):
    """Zwracam tylko dane wejściowe w oryginalnych jednostkach, po jednym wierszu na gminę."""
    dane = okno(panel, rok)
    g = dane.loc[dane.rok == rok].set_index("teryt")
    if wariant == "A":
        x = 100 * udzialy_pkd(g)
        x.columns = list(PKD)
    elif wariant == "B":
        x = dynamika(dane, rok)
    elif wariant == "C":
        # Celowo omijam każdą kolumnę przedsiębiorczości, nawet przy liczeniu gęstości.
        x = wskazniki_spoleczne(g)
        x["gestosc"] = g.ludnosc / (g.powierzchnia_ha.where(g.powierzchnia_ha > 0) / 100)
    else:
        raise ValueError("Wybierz A, B lub C.")
    # Dodatkowe wskaźniki obliczone do opisu grup nie są przekazywane do modelu.
    return x[POLA[wariant]].dropna().sort_index()


def przeksztalc(x, wariant):
    """Te operacje nie uczą się z próby. Średnie i skale dopasowuję oddzielnie."""
    if list(x.columns) != POLA[wariant] or not x.index.is_unique:
        raise ValueError("Sprawdź zestaw cech i unikalność gmin.")
    z = x.astype(float).copy()
    if wariant == "B":
        # log1p(x) liczy logarytm z 1 + x. Możemy zachować gminy o zerowej zmienności.
        z["zmiennosc"] = np.log1p(z.zmiennosc)
    if wariant == "C":
        z["gestosc"] = np.log2(z.gestosc)
        z["bezrobotni_na_100_prod"] = np.log1p(z.bezrobotni_na_100_prod)
        # Saldo może być ujemne. arcsinh zachowuje jego znak i ogranicza wpływ skrajnych wartości.
        z["migracje_na_1000"] = np.arcsinh(z.migracje_na_1000)
    if not np.isfinite(z).all().all():
        raise ValueError("Dane muszą być kompletne i skończone.")
    return z


def kmeans(X, k, ziarno=42):
    """Używam tych samych ustawień także w porównaniach stabilności."""
    # Dla każdego k algorytm porówna 20 inicjalizacji i zachowa wynik z najmniejszą sumą kwadratów odległości.
    with threadpool_limits(limits=1):
        return KMeans(n_clusters=k, n_init=20, random_state=ziarno,
                      init="k-means++", algorithm="lloyd", max_iter=300, tol=1e-4).fit(X)


@dataclass
class Podzial:
    wariant: str
    skala: StandardScaler | None
    model: KMeans
    numery: dict
    X: pd.DataFrame
    grupa: pd.Series

    def przypisz(self, nowe):
        """Przypisuję nowe gminy bez ponownego uczenia skali lub centroidów."""
        z = przeksztalc(nowe, self.wariant)
        macierz = z.to_numpy() if self.skala is None else self.skala.transform(z)
        etykiety = self.model.predict(macierz)
        return pd.Series(etykiety, index=z.index).map(self.numery).rename(self.wariant)


def dopasuj(x, wariant, k=None, ziarno=42):
    """Podaję wyłącznie wiersze treningowe. Wynik pamięta ich przestrzeń odległości."""
    z = przeksztalc(x, wariant)
    if k is None:
        k = K[wariant]
    if not 2 <= k < len(x) or len(z.drop_duplicates()) < k:
        raise ValueError("Za mało różnych obserwacji dla wybranego k.")
    # W A każdy punkt procentowy ma tę samą wagę. Cechy B i C mają różne jednostki.
    skala = None if wariant == "A" else StandardScaler().fit(z)
    macierz = z.to_numpy() if skala is None else skala.transform(z)
    X = pd.DataFrame(macierz, index=x.index, columns=x.columns)
    model = kmeans(macierz, k, ziarno)
    # Porządkuję tylko numery. Nie narzucam grup ani profili na podstawie nazw.
    cecha = {"A": "F", "B": "tempo", "C": "gestosc"}[wariant]
    mediany = x[cecha].groupby(model.labels_).median()
    kolejnosc = mediany.sort_values(ascending=wariant != "A").index
    numery = {nr: f"{wariant}{i}" for i, nr in enumerate(kolejnosc, start=1)}
    grupa = pd.Series(model.labels_, index=x.index, name=wariant).map(numery)
    return Podzial(wariant, skala, model, numery, X, grupa)


def porownaj_k(X, zakres):
    """Sprawdzam rozrzut, sylwetkę i zgodność z trzema innymi ziarnami."""
    wyniki = []
    with threadpool_limits(limits=1):
        for k in zakres:
            start = perf_counter()
            model = kmeans(X, k)
            etykiety = model.labels_
            s = silhouette_score(X, etykiety)
            # Porównujemy z podstawowym podziałem przy ziarnie 42. Do tabeli trafia najmniejsza zgodność.
            ari = [adjusted_rand_score(etykiety, kmeans(X, k, i).labels_) for i in [7, 21, 99]]
            wyniki.append([k, model.inertia_, s, sorted(np.bincount(etykiety).tolist()),
                           min(ari), perf_counter() - start])
    return pd.DataFrame(wyniki, columns=[
        "k", "inertia", "sylwetka", "liczebności", "min ARI", "sekundy",
    ]).set_index("k")


def przyklady(podzial, gminy):
    """Wskazuję dla każdego profilu punkt najbliższy środka i najbliższy granicy."""
    X = podzial.X
    centra = podzial.model.cluster_centers_
    odleglosci = podzial.model.transform(X.to_numpy())
    przydzial = podzial.model.labels_
    # Odległość do symetralnej dwóch centroidów wynika z różnicy kwadratów odległości.
    wlasna = odleglosci[np.arange(len(X)), przydzial]
    rozstaw = np.linalg.norm(centra[przydzial, None] - centra[None, :], axis=2)
    # Własny środek ma zerowy rozstaw. Pomijamy go przy szukaniu najbliższej granicy.
    margines = np.full_like(odleglosci, np.inf)
    np.divide(odleglosci**2 - wlasna[:, None]**2, 2 * rozstaw,
              out=margines, where=rozstaw > 0)
    opis = gminy.loc[X.index, ["gmina", "rodzaj"]].copy()
    opis["profil"] = podzial.grupa
    opis["do_środka"] = wlasna
    opis["do_granicy"] = margines.min(axis=1)
    opis["sąsiadujący_profil"] = pd.Series(margines.argmin(axis=1), index=X.index).map(podzial.numery)
    grupy = opis.groupby("profil")
    return pd.concat({"blisko środka": opis.loc[grupy["do_środka"].idxmin()],
                      "blisko granicy": opis.loc[grupy["do_granicy"].idxmin()]})


def tabela_2024(gminy, podzialy):
    """Opisane nazwy przypisuję wyłącznie opublikowanemu rozwiązaniu z 2024 roku."""
    if not gminy.rok.eq(2024).all() or not gminy.index.is_unique:
        raise ValueError("Potrzebuję pojedynczego przekroju z 2024 r.")
    tabela = gminy[["gmina", "rok", "rodzaj"]].copy()
    for litera in K:
        p = podzialy[litera]
        if p.wariant != litera or p.model.n_clusters != K[litera] or p.model.random_state != 42:
            raise ValueError("Nazwy odnoszą się do wybranego rozwiązania.")
        # Pandas dopasuje wiersze po TERYT. Jeśli gminy brakuje w podziale B, jej pole pozostanie puste.
        tabela[litera] = p.grupa
        tabela["profil_" + litera] = tabela[litera].map(NAZWY)
        tabela["dostepny_" + litera] = tabela[litera].notna()
    return tabela.sort_index()


def podobne(teryt, wariant, podzialy, tabela, liczba=5):
    """Pierwszy wiersz to punkt odniesienia, dalej inni sąsiedzi w wybranej przestrzeni."""
    if wariant not in podzialy or liczba < 1:
        raise ValueError("Sprawdź wariant i liczbę sąsiadów.")
    if teryt not in tabela.index:
        raise ValueError("Nieznany TERYT. Podaj kod jako tekst z zerami początkowymi.")
    X = podzialy[wariant].X
    if teryt not in X.index:
        raise ValueError("Gmina nie ma pełnych danych dla tej segmentacji.")
    # Porównujemy gminę ze wszystkimi dostępnymi gminami, również z innych klastrów.
    dystans = np.linalg.norm(X.to_numpy() - X.loc[teryt].to_numpy(), axis=1)
    odleglosc = pd.Series(dystans, index=X.index)
    # Wykluczamy samą gminę z listy sąsiadów. Przy równych odległościach rozstrzyga kod TERYT.
    pozostale = odleglosc.drop(teryt).sort_index().nsmallest(liczba)
    wynik = tabela.loc[[teryt, *pozostale.index]].copy()
    wynik.insert(0, "odleglosc", odleglosc.loc[wynik.index])
    return wynik
