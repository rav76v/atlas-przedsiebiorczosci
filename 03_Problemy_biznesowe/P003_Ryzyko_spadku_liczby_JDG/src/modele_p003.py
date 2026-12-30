"""Strojenie na dwóch wczesnych rocznikach, z zachowaniem opóźnienia publikacji."""

import pickle
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from threadpoolctl import threadpool_limits

from dane_p003 import CECHY, CFG, podzial
from ocena_p003 import jakosc_skali, wybierz_prog

MODELE = [f"{w}_{alg}_{waga}" for w in CECHY for alg in CFG["parametry"]
          for waga in ("bez", "wagi")]


def procedura(nazwa, parametr):
    _, alg, wariant = nazwa.split("_")
    opcje = dict(random_state=CFG["ziarno"], class_weight="balanced" if wariant == "wagi" else None)
    if alg == "logit":
        # Parametr z protokołu to C. W tej wersji biblioteki podaję równoważne alpha = 1/C.
        model = LogisticRegression(alpha=1 / float(parametr), max_iter=1500, **opcje)
    else:
        opcje.update(max_depth=int(parametr), min_samples_leaf=CFG["min_samples_leaf"])
        if alg == "drzewo":
            model = DecisionTreeClassifier(**opcje)
        elif alg == "las":
            model = RandomForestClassifier(n_estimators=CFG["n_estimators"], n_jobs=1, **opcje)
        else:
            raise ValueError(alg)
    return Pipeline([
        ("braki", SimpleImputer(strategy="median", keep_empty_features=True)),
        ("skala", StandardScaler() if alg == "logit" else "passthrough"),
        ("model", model),
    ])


def dopasuj(tr, nazwa, parametr):
    model = procedura(nazwa, parametr)
    x = tr[CECHY[nazwa[0]]]
    with threadpool_limits(limits=1):
        start = perf_counter()
        model.fit(x, tr.y)
        sekundy = perf_counter() - start
    return model, dict(sekundy=sekundy, bajty=len(pickle.dumps(model, protocol=5)))


def strojenie(d):
    """Przechowuję prognozy w pamięci, aby dobór progu nie wymagał ponownego treningu."""
    podzialy = {rok: podzial(d, rok) for rok in CFG["strojenie"]}
    proby, krzywe, wybor = [], [], {}
    czestosc = {rok: (wa.y.to_numpy(), np.full(len(wa), tr.y.mean()))
                for rok, (tr, wa) in podzialy.items()}
    for nazwa in MODELE:
        zestaw, alg, _ = nazwa.split("_")
        oceny, wyniki = {}, {}
        for parametr in CFG["parametry"][alg]:
            wyniki[parametr] = {}
            ap = []
            for rok, (tr, wa) in podzialy.items():
                model, koszt = dopasuj(tr, nazwa, parametr)
                wynik = model.predict_proba(wa[CECHY[zestaw]])[:, 1]
                wyniki[parametr][rok] = (wa.y.to_numpy(), wynik)
                skala = jakosc_skali(wa.y, wynik)
                ap.append(skala["ap"])
                proby.append(dict(model=nazwa, parametr=parametr, rok_y=rok,
                                   do_roku=tr.rok_y.max(), **skala, **koszt))
            oceny[parametr] = np.mean(ap)
        najlepszy = min(oceny, key=lambda p: (-oceny[p], p))
        prog, tabela = wybierz_prog(wyniki[najlepszy])
        krzywe.append(tabela.assign(model=nazwa))
        wybor[nazwa] = dict(parametr=najlepszy, prog=prog)
    prog, tabela = wybierz_prog(czestosc)
    krzywe.append(tabela.assign(model="czestosc"))
    wybor["czestosc"] = dict(prog=prog)
    return wybor, pd.DataFrame(proby), pd.concat(krzywe, ignore_index=True)
