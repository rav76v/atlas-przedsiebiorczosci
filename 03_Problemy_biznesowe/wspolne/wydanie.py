"""Powtarzam walidacje z zapisanymi ustawieniami, bez strojenia i końcowego refitu."""

import json
import sys
from pathlib import Path

import pandas as pd
from threadpoolctl import threadpool_limits

from wspolne.finalisci import finalisci
from wspolne.pakiety import prognozuj, skrot, wczytaj_model, zapisz
from wspolne.predykcja import (
    CECHY, KANDYDACI, LATA, MODULY, d1, d2, d3, decyzje, lista_krajowa,
    m1, m2, m3, przewiduj, wejscia,
)

TUTAJ = Path(__file__).resolve().parent
sys.path.insert(0, str(TUTAJ.parents[1] / "01_Dane/01_GUS_BDL/src"))
from jakosc import raport, wymagaj, sprawdz_czas

LOKALNE = TUTAJ / "robocze/rozwoj"
PROBA = {"P001": d1.przygotuj, "P002": d2.przygotuj, "P003": d3.proba}


def metadane(problem):
    return json.loads((MODULY[problem] / "results/kandydat.json").read_text())


def procedury(problem, tr):
    """Odtwarzam już wybrane ustawienia, bez oceniania nowych parametrów."""
    if problem == "P003":
        wybor = metadane(problem)["wybor"]
        for nazwa in m3.MODELE:
            model, _ = m3.dopasuj(tr, nazwa, wybor[nazwa]["parametr"])
            yield nazwa, model
    else:
        modul = m1 if problem == "P001" else m2
        proby = pd.read_csv(MODULY[problem] / "results/strojenie.csv")
        for wariant in CECHY[problem]:
            for alg in modul.ALGORYTMY:
                lisc = modul.wybierz_lisc(proby, wariant, alg)
                model, _ = modul.dopasuj(tr, wariant, alg, lisc)
                yield wariant + "_" + alg, model


def wydaj(problem, rok, h, folder):
    wymagaj(raport(h, rok - 2))
    tr = PROBA[problem](h)
    x = wejscia(problem, h, rok)
    sprawdz_czas(tr, x, rok)
    kandydat = KANDYDACI[problem]
    lista = finalisci(problem)
    if lista[0] != kandydat:
        raise ValueError("Zmiana głównego kandydata.")
    pakiety = {}
    info = metadane(problem)
    reguly = {}
    if problem == "P003":
        reguly = dict(prog=info["prog"], czestosc=tr.y.mean())
    wyniki = {}
    for nazwa, model in procedury(problem, tr):
        wyniki[nazwa] = przewiduj(problem, model, x, nazwa[0])
        if nazwa in lista:
            if nazwa == kandydat and model["model"].get_params() != info["parametry"]:
                raise ValueError("Zmiana parametrów względem walidacji.")
            cel = folder if nazwa == kandydat else folder / nazwa
            pakiety[nazwa] = zapisz(cel, problem, rok, model, h, tr, x, nazwa=nazwa, **reguly)
            pakiet = wczytaj_model(cel, pakiety[nazwa], h)
            wynik = decyzje(problem, x, wyniki[nazwa], nazwa=nazwa, **reguly)
            pd.testing.assert_frame_equal(wynik, prognozuj(pakiet, h), check_exact=True)
            if nazwa == kandydat:
                z = wynik

    if set(pakiety) != set(lista):
        raise ValueError("Niepełny zestaw finalistów.")
    z = z.assign(**wyniki)
    pola = list(dict.fromkeys(c for lista in CECHY[problem].values() for c in lista))
    x[["teryt", "rok_y", *pola]].to_csv(folder / "X.csv", index=False)
    return z, pakiety


def wydaj_wszystkie(katalog=LOKALNE):
    rejestr = []
    with threadpool_limits(limits=1):
        for rok in LATA:
            h = d2.wczytaj(rok - 2)
            for problem in CECHY:
                folder = katalog / str(rok) / problem
                z, pakiety = wydaj(problem, rok, h, folder)
                if problem == "P001":
                    znak = z.set_index("teryt").B_las.lt(0).astype(int)
                if problem == "P003":
                    z = lista_krajowa(z)
                    z["P001_las"] = z.teryt.map(znak)
                z.to_csv(folder / "prognozy.csv", index=False)
                rejestr.append(dict(rok_y=rok, problem=problem, finalisci=json.dumps(pakiety, sort_keys=True),
                                    x=skrot((folder / "X.csv").read_bytes()),
                                    prognozy=skrot((folder / "prognozy.csv").read_bytes())))
                print(rok, problem, len(z), flush=True)
    pd.DataFrame(rejestr).to_csv(katalog / "rejestr.csv", index=False)


if __name__ == "__main__":
    wydaj_wszystkie()
