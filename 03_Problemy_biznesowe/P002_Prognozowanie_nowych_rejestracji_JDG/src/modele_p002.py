"""Procedury dopasowuję od początku dla każdego rocznika."""

import pickle
from time import perf_counter

import numpy as np
import pandas as pd
import yaml
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from dane_p002 import A, B, BRANZE, MODUL, WEJSCIA, podzial

CFG = yaml.safe_load((MODUL / "config.yaml").read_text())
ALGORYTMY = ("regresja", "las", "boosting")


def procedura(wariant, algorytm, lisc=None):
    """W C surowe udziały trafiają do K-Means przed skalowaniem regresji."""
    pola = A if wariant == "A" else B
    kroki = [("liczby", SimpleImputer(strategy="median"), pola)]
    seed = CFG["ziarno"]
    if wariant == "C":
        kroki.append(("pkd", KMeans(random_state=seed, **CFG["segmentacja"]), BRANZE))

    if algorytm == "regresja":
        model = LinearRegression()
    else:
        klasa = {"las": RandomForestRegressor, "boosting": GradientBoostingRegressor}[algorytm]
        model = klasa(min_samples_leaf=lisc, random_state=seed, **CFG[algorytm])

    return Pipeline([
        ("cechy", ColumnTransformer(kroki)),
        ("skala", StandardScaler() if algorytm == "regresja" else "passthrough"),
        ("model", model),
    ])


def prognoza(model, x):
    return np.maximum(0, model.predict(x))


def miary(y, pred):
    """Przyjmuję dodatni znak, gdy zaplanowałem zbyt dużo."""
    blad = np.asarray(pred) - np.asarray(y)
    suma = np.sum(y)
    return dict(n=len(y), mae=mean_absolute_error(y, pred),
                rmse=root_mean_squared_error(y, pred), r2=r2_score(y, pred),
                bias=blad.mean(), suma_y=suma, blad_sumy=blad.sum(),
                blad_sumy_pct=100 * blad.sum() / suma if suma else np.nan)


def dopasuj(trening, wariant, algorytm, lisc):
    x = trening[WEJSCIA[wariant]]
    model = procedura(wariant, algorytm, lisc)
    # Jeden wątek pomaga porównywać czasy i odtwarzać wyniki.
    with threadpool_limits(limits=1):
        start = perf_counter()
        model.fit(x, trening.y)
        czas = perf_counter() - start
    koszt = dict(sekundy=czas, bajty=len(pickle.dumps(model, protocol=5)))
    return model, koszt


def strojenie(dane):
    """Dwa liście i dwa starsze roczniki. Późniejsze y nie biorą udziału."""
    wyniki = []
    for rok in CFG["strojenie"]:
        trening, ocena = podzial(dane, rok)
        for wariant, pola in WEJSCIA.items():
            for algorytm in ("las", "boosting"):
                for lisc in CFG["liscie"]:
                    model, koszt = dopasuj(trening, wariant, algorytm, lisc)
                    pred = prognoza(model, ocena[pola])
                    wyniki.append(dict(rok_y=rok, do_roku=trening.rok_y.max(),
                                        wariant=wariant, algorytm=algorytm, lisc=lisc,
                                        mae=mean_absolute_error(ocena.y, pred), **koszt))
    return pd.DataFrame(wyniki)


def wybierz_lisc(proby, wariant, algorytm):
    if algorytm == "regresja":
        return None
    wybrane = proby.loc[(proby.wariant == wariant) & (proby.algorytm == algorytm)]
    srednie = wybrane.groupby("lisc").mae.mean().reset_index()
    return int(srednie.sort_values(["mae", "lisc"], ascending=[True, False]).iloc[0].lisc)


def profile(model_c, x):
    """Etykiety diagnostyczne kotwiczę w udziałach I i F, a nie numerach klas."""
    km = model_c["cechy"].named_transformers_["pkd"]
    centra = pd.DataFrame(km.cluster_centers_, columns=BRANZE)
    noclegi = centra.udzial_stan_I.idxmax()
    budowy = centra.drop(noclegi).udzial_stan_F.idxmax()
    nazwy = {noclegi: "najwyższe I", budowy: "wyższe F w reszcie"}
    centra["profil"] = [nazwy.get(i, "pozostały") for i in centra.index]
    return centra.profil.to_numpy()[km.predict(x[BRANZE])], centra


def walidacja(dane, proby):
    oceny, prognozy, srodki = [], [], []
    for rok in CFG["walidacja"]:
        tr, wa = podzial(dane, rok)
        wynik = wa[["teryt", "rok_y"]].copy()
        wynik["baseline"] = wa.rejestracje
        podstawa = miary(wa.y, wa.rejestracje)
        opis = dict(rok_y=rok, do_roku=tr.rok_y.max(), n_trening=len(tr))
        oceny.append(dict(**opis, nazwa="baseline", mae_tr=mean_absolute_error(tr.y, tr.rejestracje),
                          **podstawa, poprawa_pct=0, sekundy=0, bajty=0))
        for wariant, pola in WEJSCIA.items():
            for algorytm in ALGORYTMY:
                nazwa = wariant + "_" + algorytm
                lisc = wybierz_lisc(proby, wariant, algorytm)
                model, koszt = dopasuj(tr, wariant, algorytm, lisc)
                wynik[nazwa] = prognoza(model, wa[pola])
                miara = miary(wa.y, wynik[nazwa])
                poprawa = 100 * (1 - miara["mae"] / podstawa["mae"])
                oceny.append(dict(**opis, nazwa=nazwa, **miara, poprawa_pct=poprawa,
                                  mae_tr=mean_absolute_error(tr.y, prognoza(model, tr[pola])),
                                  lisc=lisc, **koszt))
                if wariant == "C" and algorytm == "regresja":
                    wynik["profil"], centra = profile(model, wa)
                    srodki.append(centra.assign(rok_y=rok))
        prognozy.append(wynik)
    return pd.DataFrame(oceny), pd.concat(prognozy, ignore_index=True), pd.concat(srodki)


def ranking(oceny):
    """Jeden głos na rok. Warunek sumy musi być spełniony w każdym roku."""
    w = oceny.assign(abs_pct=oceny.blad_sumy_pct.abs()).groupby("nazwa", sort=False)
    tabela = w.agg(mae=("mae", "mean"), rmse=("rmse", "mean"), r2=("r2", "mean"),
                   bias=("bias", "mean"), max_abs_pct=("abs_pct", "max"),
                   mae_tr=("mae_tr", "mean"), sekundy=("sekundy", "sum"),
                   bajty=("bajty", "mean"))
    tabela["poprawa_pct"] = 100 * (1 - tabela.mae / tabela.loc["baseline", "mae"])
    tabela["sukces"] = (tabela.poprawa_pct.ge(CFG["minimum_poprawy_pct"])
                        & tabela.max_abs_pct.le(CFG["limit_sumy_pct"])
                        & w.abs_pct.count().eq(len(CFG["walidacja"])))
    # Stabilne sortowanie zachowuje kolejność z protokołu przy identycznym MAE.
    return tabela.sort_values("mae", kind="stable").sort_values(
        "sukces", ascending=False, kind="stable"
    )
