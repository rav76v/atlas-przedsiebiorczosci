"""Walidacja z rosnącą historią oraz miary wspólne dla wszystkich prognoz."""

import pickle
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from dane_p001 import CECHY, CFG, KLUCZ, podzial

ALGORYTMY = ("regresja", "las", "boosting")
REGULY = ["zero", "ostatnia", "srednia_3"]


def procedura(algorytm, lisc=None):
    if algorytm == "regresja":
        model = LinearRegression()
    else:
        klasa = {"las": RandomForestRegressor, "boosting": GradientBoostingRegressor}[algorytm]
        model = klasa(random_state=CFG["ziarno"], min_samples_leaf=lisc, **CFG[algorytm])
    return Pipeline([
        ("braki", SimpleImputer(strategy="median")),
        ("skala", StandardScaler() if algorytm == "regresja" else "passthrough"),
        ("model", model),
    ])


def dopasuj(trening, wariant, algorytm, lisc=None):
    x = trening[CECHY[wariant]]
    model = procedura(algorytm, lisc)
    with threadpool_limits(limits=1):
        start = perf_counter()
        model.fit(x, trening.y)
        sekundy = perf_counter() - start
    return model, {"sekundy": sekundy, "bajty": len(pickle.dumps(model, protocol=5))}


def miary(y, prognoza):
    y = np.asarray(y, dtype=float)
    p = np.asarray(prognoza, dtype=float)
    if y.shape != p.shape or y.ndim != 1 or not len(y) or not np.isfinite([y, p]).all():
        raise ValueError("Oczekuję zgodnych, kompletnych wektorów.")
    blad = p - y
    ujemne = y < 0
    return dict(n=len(y), mae=np.abs(blad).mean(), rmse=np.sqrt(np.mean(blad**2)),
                r2=r2_score(y, p) if len(y) > 1 and np.ptp(y) else np.nan,
                mediana_ae=np.median(np.abs(blad)), bias=blad.mean(),
                kierunek_pct=100 * np.mean(np.sign(p) == np.sign(y)),
                spadki=ujemne.sum(), wykryte_spadki=((p < 0) & ujemne).sum())


def strojenie(dane):
    wyniki = []
    for rok in CFG["strojenie"]:
        tr, wa = podzial(dane, rok)
        for wariant, pola in CECHY.items():
            for algorytm in ("las", "boosting"):
                for lisc in CFG["liscie"]:
                    model, koszt = dopasuj(tr, wariant, algorytm, lisc)
                    pred = model.predict(wa[pola])
                    wyniki.append(dict(rok_y=rok, do_roku=tr.rok_y.max(), wariant=wariant,
                                        algorytm=algorytm, lisc=lisc, **miary(wa.y, pred), **koszt))
    return pd.DataFrame(wyniki)


def wybierz_lisc(proby, wariant, algorytm):
    if algorytm == "regresja":
        return None
    pasuja = proby.loc[(proby.wariant == wariant) & (proby.algorytm == algorytm)]
    srednie = pasuja.groupby("lisc").mae.mean().reset_index()
    return int(srednie.sort_values(["mae", "lisc"], ascending=[True, False]).iloc[0].lisc)


def ocen_rok(tr, wa, proby):
    prog = wa[KLUCZ + ["y", "ostatnia", "srednia_3"]].copy()
    prog["zero"] = 0.0
    koszty, mae_tr, liscie = {}, {}, {}
    for nazwa in REGULY:
        mae_tr[nazwa] = (tr.y - (0 if nazwa == "zero" else tr[nazwa])).abs().mean()
    for wariant, pola in CECHY.items():
        for algorytm in ALGORYTMY:
            nazwa = wariant + "_" + algorytm
            liscie[nazwa] = wybierz_lisc(proby, wariant, algorytm)
            model, koszty[nazwa] = dopasuj(tr, wariant, algorytm, liscie[nazwa])
            mae_tr[nazwa] = np.mean(np.abs(tr.y - model.predict(tr[pola])))
            start = perf_counter()
            prog[nazwa] = model.predict(wa[pola])
            koszty[nazwa]["sekundy_pred"] = perf_counter() - start

    roczne, grupy = [], []
    for nazwa in mae_tr:
        opis = dict(rok_y=int(wa.rok_y.iloc[0]), nazwa=nazwa)
        koszt = koszty.get(nazwa, dict(sekundy=0, sekundy_pred=0, bajty=0))
        roczne.append(dict(**opis, n_trening=len(tr), do_roku=tr.rok_y.max(),
                           mae_tr=mae_tr[nazwa], lisc=liscie.get(nazwa),
                           **miary(wa.y, prog[nazwa]), **koszt))
        for podzial_po in ["wielkosc", "rodzaj"]:
            for etykieta, grupa in wa.groupby(podzial_po, observed=True):
                grupy.append(dict(**opis, podzial=podzial_po, grupa=etykieta,
                                   **miary(grupa.y, prog.loc[grupa.index, nazwa])))
    return prog, roczne, grupy


def ranking(roczne, grupy):
    """Uśredniam po latach. Nie liczę średniej z procentowych popraw."""
    z = roczne.groupby("nazwa", sort=False)
    r = z[["mae", "rmse", "r2", "mediana_ae", "bias", "kierunek_pct", "mae_tr", "bajty"]].mean()
    r[["sekundy", "sekundy_pred"]] = z[["sekundy", "sekundy_pred"]].sum()
    male = grupy.loc[(grupy.podzial == "wielkosc") & (grupy.grupa == "do 5 tys.")]
    r["mae_male"] = male.groupby("nazwa").mae.mean()
    for nazwa in REGULY:
        baza = r.at[nazwa, "mae"]
        r["poprawa_" + nazwa] = 100 * (1 - r.mae / baza) if baza > 0 else np.nan
    r["sukces"] = (r.poprawa_zero.ge(CFG["minimum_poprawy_pct"])
                   & r.mae_male.le(r.at["zero", "mae_male"]))
    return r.sort_values("mae", kind="stable")


def wybierz(tabela):
    ml = tabela.drop(index=REGULY)
    return ml.sort_values("sukces", ascending=False, kind="stable").index[0]
