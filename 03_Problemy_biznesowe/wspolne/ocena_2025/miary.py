"""Rozliczenie trzech list. Nie ma tu treningu ani wyboru procedur."""

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, roc_auc_score

from wspolne.czas import klucze_panelu
from wspolne.zamrozenie.integralnosc import wymagaj

GRUPY = ["do 5 tys.", "5–20 tys.", "20–100 tys.", "ponad 100 tys."]
REG = {"P001": ["zero", "ostatnia", "srednia_3", "B_las"],
       "P002": ["baseline", "B_las", "C_las", "B_boosting"]}
ALARM = {"brak": "brak", "ostatnia": "ostatnia", "czestosc": "alarm_czestosc",
         "P001_las": "P001_las", "B_las_bez": "alarm", "TOP10": "top10"}


def iloraz(a, b):
    return a / b if b else np.nan


def poprawa(a, b):
    return 100 * (1 - iloraz(a, b))


def dolacz(lista, pomiar, wyjatki=None):
    """Łączę po kodzie bez wnioskowania o tożsamości z nazwy czy błędu."""
    klucze_panelu(pomiar)
    wymagaj(set(pomiar.rok) == {2024, 2025}, "Niedozwolony rok pomiaru.")
    d = lista.copy()
    for rok in (2024, 2025):
        kolumny = ["N", "ha"] + (["R"] if rok == 2025 else [])
        t = pomiar.loc[pomiar.rok.eq(rok)].set_index("teryt")[kolumny]
        d = d.join(t.assign(kod=True).add_suffix(str(rok)), on="teryt", validate="1:1")
        d[f"kod{rok}"] = d[f"kod{rok}"].eq(True).fillna(False)
    a, b = ~d.kod2024, ~d.kod2025
    powod = d.teryt.map(wyjatki or {}).astype("string")
    for maska, opis in [(a & b, "brak kodu 2024 i 2025"), (a, "brak kodu 2024"),
                        (b, "brak kodu 2025")]:
        powod = powod.mask(maska & powod.isna(), opis)
    for problem, cel in [("P001", d.N2025 - d.N2024), ("P002", d.R2025)]:
        przyczyna = powod.mask(cel.isna() & powod.isna(), "brak pomiaru celu")
        d["brak_" + problem] = przyczyna
        d[problem] = cel.where(przyczyna.isna())
    d["P003"] = d.P001.lt(0).where(d.P001.notna()).astype(float)
    d["brak_P003"] = d.brak_P001
    d["zmiana_ha_pct"] = 100 * (d.ha2025 - d.ha2024) / d.ha2024.where(d.ha2024 > 0)
    return d


def biuro(y, p):
    # Obie liczby miejsc zaokrąglam w górę w każdej gminie osobno.
    roznica = np.ceil(p / 20) - np.ceil(y / 20)
    nadmiar = int(roznica.clip(lower=0).sum())
    niedobor = int((-roznica).clip(lower=0).sum())
    return dict(nadmiar=nadmiar, niedobor=niedobor, koszt_zl=100*nadmiar + 400*niedobor)


def regresja(y, p):
    blad = p - y
    suma = (y - y.mean()).pow(2).sum()
    return dict(mae=blad.abs().mean(), rmse=np.sqrt(blad.pow(2).mean()),
                r2=1 - iloraz(blad.pow(2).sum(), suma),
                bias=blad.mean(), mediana_ae=blad.abs().median(),
                suma_y=y.sum(), suma_prognoz=p.sum(), blad_sumy=blad.sum(),
                blad_sumy_pct=100 * iloraz(blad.sum(), y.sum()),
                suma_ae=blad.abs().sum(), suma_se=blad.pow(2).sum())


def klasyfikacja(y, alarm, skala=None):
    a = alarm.astype(bool)
    tak = y.eq(1)
    tp, fp, fn, tn = [int(x.sum()) for x in (a & tak, a & ~tak, ~a & tak, ~a & ~tak)]
    koszt = 3*fn + fp
    m = dict(tp=tp, fp=fp, fn=fn, tn=tn, accuracy=iloraz(tp+tn, len(y)),
             alarmy=iloraz(tp+fp, len(y)), koszt=iloraz(koszt, len(y)), koszt_laczny=koszt,
             precision=tp/(tp+fp) if tp+fp else 0, recall=iloraz(tp, tp+fn),
             f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0, odsetek=y.mean())
    if skala is not None:
        m.update(ap=average_precision_score(y, skala) if tak.any() else np.nan,
                 auc=roc_auc_score(y, skala) if y.nunique() == 2 else np.nan,
                 brier=(skala-y).pow(2).mean(), sredni_wynik=skala.mean())
    return m


def podzialy(d, problem):
    yield "ogółem", d
    for grupa in GRUPY:
        yield grupa, d.loc[d.wielkosc.eq(grupa)]
    if problem == "P001":
        yield "pełna historia", d[d.P001_pelna_historia]
        yield "bez skoku ha", d[~d.zmiana_ha_pct.abs().ge(1)]
    if problem == "P002":
        yield "do 20 tys.", d[d.do_20_tys]
        yield "ponad 20 tys.", d[~d.do_20_tys]
        yield "do 100 tys.", d[d.ludnosc.le(100000)]
        yield "10 największych", d[d.duze10]
        yield "bez 10 największych", d[~d.duze10]


def ocen_grupe(problem, grupa, lista):
    d = lista.dropna(subset=[problem])
    y = d[problem]
    wspolne = dict(problem=problem, grupa=grupa, wydane=len(lista), n=len(d))
    if problem in REG:
        baza = d[problem + "_" + REG[problem][0]]
        mae_bazy = (baza - y).abs().mean()
        for nazwa in REG[problem]:
            p = d[problem + "_" + nazwa]
            m = regresja(y, p)
            m["poprawa_pct"] = poprawa(m["mae"], mae_bazy)
            if problem == "P001":
                m.update(kierunek_pct=100*np.sign(y).eq(np.sign(p)).mean(),
                         spadki=int(y.lt(0).sum()), wykryte_spadki=int((y.lt(0) & p.lt(0)).sum()),
                         falszywe_spadki=int((y.ge(0) & p.lt(0)).sum()))
            else:
                m.update(biuro(y, p))
                m["oszczednosc_zl"] = biuro(y, baza)["koszt_zl"] - m["koszt_zl"]
            yield dict(**wspolne, metoda=nazwa, **m)
    else:
        for nazwa, pole in ALARM.items():
            skala = d[nazwa] if nazwa in ("B_las_bez", "czestosc") else None
            m = klasyfikacja(y, d[pole], skala)
            yield dict(**wspolne, metoda=nazwa, wszystkie_alarmy=int(lista[pole].sum()),
                       udzial_wydanych=lista[pole].mean(), **m)


def ranking(d):
    w = d[d.P003.notna()]
    k = int(d.top10.sum())
    m = int(w.top10.sum())
    t = int(w.loc[w.top10, "P003"].sum())
    p = int(w.P003.sum())
    los = iloraz(m*p, len(w))
    warstwy = []
    for nazwa, g in w.groupby("wielkosc", observed=True):
        warstwy.append(dict(grupa=nazwa, n=len(g), spadki=g.P003.sum(), miejsca=g.top10.sum(),
                            trafienia=g.loc[g.top10, "P003"].sum(),
                            oczekiwane=g.top10.sum()*g.P003.mean()))
    suma = sum(x["oczekiwane"] for x in warstwy)
    wynik = dict(n=len(w), spadki=p, k=k, rozliczone=m, braki=k-m, tp=t,
                 precision=iloraz(t, m), recall=iloraz(t, p), dol=iloraz(t, k),
                 gora=iloraz(t+k-m, k), losowo=los, warstwowo=suma,
                 lift=iloraz(t, los), lift_warstwy=iloraz(t, suma), koszt=3*(p-t)+m-t)
    return pd.DataFrame([wynik]), pd.DataFrame(warstwy)


def kalibracja(d):
    g = d.dropna(subset=["P003"])
    for nazwa in ("B_las_bez", "czestosc"):
        nr = np.searchsorted(np.arange(1, 10)/10, g[nazwa], side="right")
        for i in range(10):
            w = g.loc[nr == i]
            yield dict(metoda=nazwa, od=i/10, do=(i+1)/10, n=len(w),
                       ocena=w[nazwa].mean(), czestosc=w.P003.mean())


def kryteria(mi):
    def w(p, grupa="ogółem"):
        return mi[(mi.problem == p) & (mi.grupa == grupa)].set_index("metoda")

    male = w("P001", GRUPY[0])
    r = w("P001").loc["B_las"]
    yield dict(problem="P001", metoda="B_las", poprawa_pct=r.poprawa_pct,
               mae_male=male.at["B_las", "mae"], baza_male=male.at["zero", "mae"],
               warunek_1=r.mae <= .9 * w("P001").at["zero", "mae"] and w("P001").at["zero", "mae"] > 0,
               warunek_2=male.at["B_las", "mae"] <= male.at["zero", "mae"])
    for n in REG["P002"][1:]:
        r = w("P002").loc[n]
        yield dict(problem="P002", metoda=n, poprawa_pct=r.poprawa_pct,
                   blad_sumy_pct=r.blad_sumy_pct, warunek_1=r.mae <= .9 * w("P002").at["baseline", "mae"] and w("P002").at["baseline", "mae"] > 0,
                   warunek_2=abs(r.blad_sumy_pct) <= 5)
    tabela = w("P003")
    r = tabela.loc["B_las_bez"]
    baza = tabela.loc[["brak", "ostatnia", "czestosc"], "koszt"].min()
    redukcja = poprawa(r.koszt, baza)
    yield dict(problem="P003", metoda="B_las_bez", poprawa_pct=redukcja,
               koszt_bazy=baza, recall=r.recall, alarmy=r.alarmy,
               warunek_1=baza > 0 and r.koszt <= .9*baza, warunek_2=r.recall >= .7, warunek_3=r.alarmy <= .2)


def podsumuj(d):
    mi = pd.DataFrame(w for p in ("P001", "P002", "P003") for nazwa, grupa in podzialy(d, p)
                      for w in ocen_grupe(p, nazwa, grupa))
    k = pd.DataFrame(kryteria(mi))
    k["sukces"] = k.warunek_1 & k.warunek_2 & (k.problem.ne("P003") | k.warunek_3.eq(True))
    las = mi[(mi.problem == "P002") & (mi.metoda == "B_las")].set_index("grupa")
    a, b = las.at["do 20 tys.", "poprawa_pct"], las.at["ponad 20 tys.", "poprawa_pct"]
    hip = pd.DataFrame([dict(male_pct=a, duze_pct=b, potwierdzona=a > 0 and a > b)])
    top, warstwy = ranking(d)
    return dict(miary=mi, kryteria=k, hipoteza=hip, top10=top, warstwy=warstwy,
                kalibracja=pd.DataFrame(kalibracja(d)))
