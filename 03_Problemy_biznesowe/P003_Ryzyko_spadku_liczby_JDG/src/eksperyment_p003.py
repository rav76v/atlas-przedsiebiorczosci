"""Powtarzam zamknięty zakres P003 bez otwierania końcowego testu."""

import hashlib
import json
import pickle
import platform
from time import perf_counter

import numpy as np
import pandas as pd
import sklearn
from threadpoolctl import threadpool_limits

from dane_p003 import CECHY, CFG, KLUCZ, MODUL, PANEL, podzial, porownanie_p001, proba, wczytaj
from modele_p003 import MODELE, dopasuj, strojenie
from ocena_p003 import jakosc_skali, kandydat, miejsca, miary, ocen_top, podsumuj

WYNIKI = MODUL / "results"
LOKALNE = MODUL / "robocze"


def walidacja(d, wybor):
    las_p001 = porownanie_p001(d)
    roczne, progi, prognozy, grupy = [], [], [], []
    for rok in CFG["walidacja"]:
        tr, wa = podzial(d, rok)
        tabela = wa[KLUCZ + ["y"]].copy()
        tabela["brak"] = 0
        tabela["ostatnia"] = wa.ostatnia.lt(0).astype(int)
        tabela["P001_las"] = (las_p001.reindex(pd.MultiIndex.from_frame(wa[KLUCZ])).to_numpy() < 0).astype(int)
        tabela["czestosc"] = tr.y.mean()
        for nazwa in ["brak", "ostatnia", "P001_las", "czestosc"] + MODELE:
            koszt = dict(sekundy=0, sekundy_pred=0, bajty=0)
            if nazwa in MODELE:
                model, koszt = dopasuj(tr, nazwa, wybor[nazwa]["parametr"])
                start = perf_counter()
                tabela[nazwa] = model.predict_proba(wa[CECHY[nazwa[0]]])[:, 1]
                koszt["sekundy_pred"] = perf_counter() - start

            wynik = tabela[nazwa].to_numpy()
            prog = wybor[nazwa]["prog"] if nazwa in wybor else 0.5
            alarm = wynik >= prog
            if nazwa in wybor:
                for p in sorted({0.1, 0.25, 0.5, 0.75, prog}):
                    progi.append(dict(model=nazwa, rok_y=rok, prog=p, wybrany=p == prog,
                                      **miary(wa.y, wynik >= p)))
            # Dla reguł binarnych nie interpretuję decyzji jako skalibrowanego ryzyka.
            skala = jakosc_skali(wa.y, wynik) if nazwa in wybor else {}
            roczne.append(dict(model=nazwa, rok_y=rok, do_roku=tr.rok_y.max(), n_trening=len(tr),
                               prog=prog, **miary(wa.y, alarm), **skala, **koszt))
            for pole in ["wielkosc", "rodzaj"]:
                for grupa, indeks in wa.groupby(pole, observed=True).indices.items():
                    grupy.append(dict(rok_y=rok, model=nazwa, podzial=pole, grupa=grupa,
                                       **miary(wa.y.iloc[indeks], alarm[indeks])))
            male = wa.ludnosc.to_numpy() <= 20_000
            grupy.append(dict(rok_y=rok, model=nazwa, podzial="razem", grupa="do 20 tys.",
                               **miary(wa.y[male], alarm[male])))
        prognozy.append(tabela)
    return dict(roczniki=pd.DataFrame(roczne), progi=pd.DataFrame(progi),
                grupy=pd.DataFrame(grupy), wyniki=pd.concat(prognozy, ignore_index=True))


def wykonaj():
    d = proba(wczytaj())
    with threadpool_limits(limits=1):
        wybor, proby, dobory = strojenie(d)
        t = walidacja(d, wybor)
        ranking = podsumuj(t["roczniki"])
        nazwa = kandydat(ranking)
        prog = wybor[nazwa]["prog"]
        model, koszt = dopasuj(d, nazwa, wybor[nazwa]["parametr"])

    oceny, listy = [], []
    for rok, g in t["wyniki"].groupby("rok_y"):
        lista = g[KLUCZ + ["y"]].assign(wynik=g[nazwa], alarm=g[nazwa] >= prog)
        lista["miejsce"] = miejsca(lista, rok)
        lista["top10"] = lista.miejsce <= len(g) * CFG["top_pct"] // 100
        listy.append(lista.sort_values("miejsce"))
        oceny.append(dict(rok_y=rok, **ocen_top(lista)))
    t.update(strojenie=proby, dobor_progu=dobory, ranking=ranking.reset_index(),
             alarmy=pd.concat(listy, ignore_index=True), top10=pd.DataFrame(oceny))
    info = dict(kandydat=nazwa, sukces=bool(ranking.loc[nazwa, "sukces"]), prog=prog,
                wybor=wybor, konfiguracja=CFG, cechy=CECHY, parametry=model["model"].get_params(),
                n=len(d), etykiety_do=int(d.rok_y.max()), test_wykonany=False, **koszt,
                python=platform.python_version(), pandas=pd.__version__, numpy=np.__version__,
                sklearn=sklearn.__version__, panel_sha256=hashlib.sha256(PANEL.read_bytes()).hexdigest())
    return t, info, model


def zapisz(t, info, model, folder=LOKALNE):
    folder.mkdir(exist_ok=True, parents=True)
    for nazwa, tabela in t.items():
        tabela.to_csv(folder / f"{nazwa}.csv", index=False)
    (folder / "kandydat.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n",
                                          encoding="utf-8")
    if folder == LOKALNE:
        (folder / "kandydat.pkl").write_bytes(pickle.dumps(model, protocol=5))


def sprawdz(t, info):
    pomin = {"sekundy", "sekundy_pred", "bajty"}
    for nazwa, tabela in t.items():
        wzor = pd.read_csv(WYNIKI / f"{nazwa}.csv", dtype={"teryt": "string"})
        pola = [c for c in wzor if c not in pomin]
        pd.testing.assert_frame_equal(tabela[pola], wzor[pola], check_dtype=False,
                                      check_exact=False, rtol=1e-7, atol=1e-9)
    wzor = json.loads((WYNIKI / "kandydat.json").read_text(encoding="utf-8"))
    for pole in wzor.keys() - pomin - {"python", "numpy", "pandas", "sklearn"}:
        if info[pole] != wzor[pole]:
            raise ValueError(f"Niezgodność metadanych {pole}")


def odtworz():
    t, info, model = wykonaj()
    sprawdz(t, info)
    zapisz(t, info, model)
    return t, info


if __name__ == "__main__":
    t, info = odtworz()
    print(t["ranking"].round(4).to_string(index=False))
    print("Odtworzyłem procedurę", info["kandydat"], "z progiem", info["prog"])
