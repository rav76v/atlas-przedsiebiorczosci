"""Niezależna kontrola zapisów. Nie uczę, nie otwieram etykiet testowych."""

import json

import numpy as np
import pandas as pd

from wspolne.pakiety import prognozuj, skrot_tabeli, wczytaj_model
from wspolne.predykcja import CECHY, d2, m2
from wspolne.wydanie import metadane
from wspolne.zamrozenie.integralnosc import (
    MODELE, ROOT, sha, sprawdz, wymagaj,
)
from wspolne.zamrozenie.trening import KLUCZ, PANEL, WYJSCIE, przygotuj

KODY = ["1609132", "0206011", "2211023", "0201011", "0201022", "1018012"]


def csv(plik, liczby=()):
    return pd.read_csv(plik, dtype={"teryt": "string"}, converters=dict.fromkeys(liczby, float))


def rowne(a, b):
    np.testing.assert_array_equal(np.asarray(a), np.asarray(b))


def sprawdz_model(m, p, n, h, tr, x, z):
    ident = f"{p}/{n}"
    cel = WYJSCIE / ident
    pakiet = wczytaj_model(cel, m["pliki"][ident + "/metadata.json"], h)
    model, meta = pakiet
    opis = meta["final"]
    pola = CECHY[p][n[0]]
    ref = metadane(p)
    parametry = ref["parametry"]
    if n == "B_boosting":
        parametry = m2.procedura("B", "boosting", 2)["model"].get_params()
        wymagaj(parametry["learning_rate"] == 0.08 and parametry["max_depth"] == 3
                and parametry["n_estimators"] == 60 and parametry["loss"] == "squared_error"
                and parametry["min_samples_leaf"] == 2, ident)
    wymagaj(parametry == meta["parametry"] == model["model"].get_params()
            and parametry["random_state"] == 42 and opis["commit"] == m["commit"]
            and meta["n_trening"] == len(tr) == 24640 and meta["rok_y"] == 2025
            and meta["decyzja"] == "2024-12-31" and opis["konfiguracja"] == ref["konfiguracja"]
            and meta["kolumny"] == pola == list(model.feature_names_in_)
            and opis["bajty"] == (cel / "pipeline.pkl").stat().st_size
            and opis["trening_sha256"] == skrot_tabeli(tr[KLUCZ+pola+["y"]]), ident)
    wymagaj(sha(cel.parent / f"X_{n[0]}.csv") == skrot_tabeli(x[["teryt", *pola]]), "X")
    pola_median = CECHY[p]["B"]
    imputer = model["cechy"].named_transformers_["liczby"] if p == "P002" else model["braki"]
    rowne(imputer.statistics_, tr[pola_median].median())
    if n == "C_las":
        km = model["cechy"].named_transformers_["pkd"]
        wymagaj(km.get_params() == opis["kmeans"] and len(km.labels_) == len(tr)
                and model["model"].n_features_in_ == 22 and list(km.feature_names_in_) == d2.BRANZE,
                "Kontrola KMeans")
        udzialy = tr[d2.BRANZE]
        rowne(km.labels_, km.predict(udzialy))
        reszty = udzialy.to_numpy() - km.cluster_centers_[km.labels_]
        np.testing.assert_allclose(np.square(reszty).sum(), km.inertia_, rtol=1e-10)
    for kody in [None, KODY, *KODY]:
        wynik = prognozuj(pakiet, h, kody)
        oczekiwane = z if kody is None else z[z.teryt.isin([kody] if isinstance(kody, str) else kody)]
        rowne(wynik.teryt, oczekiwane.teryt)
        for pole in wynik.columns:
            rowne(wynik[pole], oczekiwane[pole])
    print("Zgodny pakiet, X i prognozy", ident, len(pola), opis["sekundy"], opis["bajty"])


def kontrola():
    wymagaj(sha(WYJSCIE / "manifest.json") ==
            "86e4d2687d836b76450f9be1061f382fd67864ec4505156fc9a53a94558def3f",
            "Inne wydanie. Nie otwieram pakietów.")
    m = sprawdz(WYJSCIE, pakiety=True)
    for plik, skrot in m["zrodla"].items():
        wymagaj(sha(ROOT / plik) == skrot, plik)
    for plik, skrot in m["dane"].items():
        wymagaj(sha(PANEL / plik) == skrot, plik)
    wymagaj(len(m["pakiety"]) == 5 and m["prog"] == 0.80 and m["k"] == 247, "Manifest.")
    h, r, populacja, treningi, cechy = przygotuj()
    wymagaj(skrot_tabeli(r) == sha(WYJSCIE / "jakosc.csv"), "Raport jakości.")
    pop = csv(WYJSCIE / "populacja.csv")
    wymagaj(skrot_tabeli(populacja[pop.columns]) == sha(WYJSCIE / "populacja.csv"), "Populacja.")
    rowne(pop.teryt, populacja.teryt)
    wymagaj(set(KODY) <= set(pop.teryt) and len(pop) == 2477, "Kody przykładów.")
    pary = csv(WYJSCIE / "pary.csv")
    pd.testing.assert_frame_equal(pary, treningi["P001"][["teryt", "rok", "rok_y"]])
    for p, grupa in MODELE.items():
        tr, x = treningi[p], cechy[p]
        liczby = grupa + {"P003": ["czestosc"], "P001": ["srednia_3"], "P002": []}[p]
        z = csv(WYJSCIE / p / "prognozy.csv", liczby)
        wymagaj(not z.isna().any().any() and np.isfinite(z[liczby]).all().all()
                and "y" not in z and z.teryt.is_unique and z.rok.eq(2023).all()
                and z.rok_y.eq(2025).all(), p)
        rowne(z.teryt, pop.teryt)
        for n in grupa:
            sprawdz_model(m, p, n, h, tr, x, z)
        if p == "P001":
            rowne(z.brak_ostatniej, x.roczna.isna())
            rowne(z.zastepcza_srednia, x.pelna_srednia.isna())
            rowne(z.ostatnia, x.roczna.fillna(0))
            rowne(z.srednia_3, x.pelna_srednia.fillna(z.ostatnia))
            rowne(z.kierunek, np.sign(z.B_las))
            wymagaj(z.zero.eq(0).all(), p)
            zmiana = z
        elif p == "P002":
            rowne(z.do_20_tys, pop.ludnosc.le(20000))
            rowne(z.baseline, x.rejestracje)
            wymagaj(z[grupa].ge(0).all().all(), p)
        else:
            rowne(z.P001_las, zmiana.B_las.lt(0))
            rowne(z.alarm, z.B_las_bez.ge(0.80))
            rowne(z.ostatnia, zmiana.ostatnia.lt(0))
            rowne(z.alarm_czestosc, z.czestosc.ge(1.01))
            wymagaj(z.brak.eq(0).all() and z.czestosc.eq(tr.y.mean()).all()
                    and z.B_las_bez.between(0, 1).all(), "Odniesienia P003.")
            ranking = csv(WYJSCIE / p / "ranking.csv", liczby)
            remis = np.random.default_rng(42 + 2025).permutation(len(z))
            indeks = np.lexsort((remis, -z.B_las_bez.to_numpy()))
            pd.testing.assert_frame_equal(ranking, z.iloc[indeks].reset_index(drop=True),
                                          check_exact=True)
            rowne(ranking.miejsce, np.arange(1, 2478))
            rowne(ranking.top10, ranking.miejsce.le(247))
            wymagaj(ranking.k.eq(247).all() and ranking.top10.sum() == 247, "TOP 10%")
    print("OK · 5 pakietów, 3 listy po 2477 kodów, 247 miejsc, bez etykiet testowych.")


if __name__ == "__main__":
    kontrola()
