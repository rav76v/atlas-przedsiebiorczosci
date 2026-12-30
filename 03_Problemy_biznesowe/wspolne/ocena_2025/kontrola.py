"""Niezależna kontrola utrwalonych wyników. Używam tylko biblioteki standardowej."""

import csv
import hashlib
import json
from itertools import groupby
from math import ceil, fsum, isclose, sqrt
from pathlib import Path

TU = Path(__file__).resolve().parent
W = TU / "wyniki"
Z = TU.parent / "zamrozenie/2025-v1"


def csv_z(nazwa):
    with nazwa.open(encoding="utf-8", newline="") as plik:
        return list(csv.DictReader(plik))


def blisko(a, b):
    if not isclose(float(a), float(b), rel_tol=1e-11, abs_tol=1e-10):
        raise ValueError(f"Niezgodność {a} względem {b}")


def sprawdz():
    if not __debug__:
        raise RuntimeError("Uruchom bez optymalizacji -O")
    for plik, h in json.loads((W / "manifest.json").read_bytes())["pliki"].items():
        assert hashlib.sha256((W / plik).read_bytes()).hexdigest() == h, plik
    dane = csv_z(W / "rozliczone.csv")
    kody = {r["teryt"] for r in dane}
    assert len(kody) == len(dane) == 2477
    pom = {(r["teryt"], r["rok"]): r for r in csv_z(W / "pomiary.csv")}
    mi = {(r["problem"], r["metoda"]): r for r in csv_z(W / "miary.csv")
          if r["grupa"] == "ogółem"}
    y = {p: {} for p in ("P001", "P002", "P003")}
    for r in dane:
        k = r["teryt"]
        if (k, "2024") in pom and (k, "2025") in pom:
            a, b = pom[k, "2024"], pom[k, "2025"]
            if a["N"] and b["N"]:
                y["P001"][k] = float(b["N"]) - float(a["N"])
                y["P003"][k] = int(y["P001"][k] < 0)
            if b["R"]:
                y["P002"][k] = float(b["R"])
        for p in y:
            assert (float(r[p]) if r[p] else None) == y[p].get(k)
    for p, pola in [("P001", ["B_las", "zero", "ostatnia", "srednia_3"]),
                    ("P002", ["B_las", "C_las", "B_boosting", "baseline"])]:
        prog = csv_z(Z / p / "prognozy.csv")
        assert {r["teryt"] for r in prog} == kody
        for nazwa in pola:
            m = mi[p, nazwa]
            pary = [(float(r[nazwa]), y[p][r["teryt"]]) for r in prog if r["teryt"] in y[p]]
            n = len(pary)
            blisko(m["n"], n)
            blisko(m["mae"], fsum(abs(a-b) for a, b in pary)/n)
            blisko(m["rmse"], sqrt(fsum((a-b)**2 for a, b in pary)/n))
            blisko(m["blad_sumy"], fsum(a for a, _ in pary) - fsum(b for _, b in pary))
            if p == "P002":
                delta = [ceil(a/20)-ceil(b/20) for a, b in pary]
                blisko(m["koszt_zl"], sum(max(100*i, -400*i) for i in delta))
    ranking = csv_z(Z / "P003/ranking.csv")
    assert [int(r["miejsce"]) for r in ranking] == list(range(1, 2478))
    def klasa(r):
        return y["P003"][r["teryt"]]
    ocenione = [r for r in ranking if r["teryt"] in y["P003"]]
    top = [r for r in ranking[:247] if r["teryt"] in y["P003"]]
    n = len(ocenione)
    p = sum(map(klasa, ocenione))
    t = sum(map(klasa, top))
    m = mi["P003", "B_las_bez"]
    wyniki = [float(r["B_las_bez"]) for r in ocenione]
    assert wyniki == sorted(wyniki, reverse=True)
    for nazwa in ("B_las_bez", "TOP10", "brak", "ostatnia", "czestosc", "P001_las"):
        def decyzja(r):
            if nazwa == "B_las_bez":
                return float(r[nazwa]) >= .8
            if nazwa == "TOP10":
                return int(r["miejsce"]) <= 247
            if nazwa == "czestosc":
                return float(r[nazwa]) >= 1.01
            return int(r[nazwa])
        alarmy = [r for r in ocenione if decyzja(r)]
        tp = sum(map(klasa, alarmy))
        fp, fn = len(alarmy)-tp, p-tp
        for pole, a in dict(tp=tp, fp=fp, fn=fn, tn=n-p-fp, koszt=(fp+3*fn)/n).items():
            blisko(mi["P003", nazwa][pole], a)
    # AP po całych blokach remisów, AUC z liczby uporządkowanych par.
    trafione = koniec = ap = pary = 0
    for _, grupa in groupby(ocenione, key=lambda r: float(r["B_las_bez"])):
        blok = list(grupa)
        a = sum(map(klasa, blok))
        pary += (trafione + a/2)*(len(blok)-a)
        koniec += len(blok)
        trafione += a
        ap += a*trafione/koniec
    blisko(m["ap"], ap/p)
    blisko(m["auc"], pary/(p*(n-p)))
    blisko(m["brier"], fsum((x-klasa(r))**2 for x, r in zip(wyniki, ocenione))/n)
    w = csv_z(W / "top10.csv")[0]
    warstwy = 0
    for grupa in set(r["wielkosc"] for r in ocenione):
        g = [r for r in ocenione if r["wielkosc"] == grupa]
        warstwy += sum(r["wielkosc"] == grupa for r in top)*sum(map(klasa, g))/len(g)
    for pole, liczba in dict(rozliczone=len(top), tp=t, spadki=p, losowo=len(top)*p/n,
                             warstwowo=warstwy, koszt=3*(p-t)+len(top)-t).items():
        blisko(w[pole], liczba)
    print("Zgodne skróty, cele, regresje, koszty, alarmy, AP, AUC, Brier i ranking.")


if __name__ == "__main__":
    sprawdz()
