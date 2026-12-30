"""Łączę trzy zamrożone listy z jednym pomiarem. Bez dostępu do modeli."""

import csv
from io import BytesIO, TextIOWrapper
from pathlib import Path

import numpy as np
import pandas as pd

from wspolne.zamrozenie.integralnosc import PUBLICZNE, sprawdz, wymagaj
from .miary import ALARM, GRUPY, REG, dolacz, podsumuj

HISTORIA = Path(__file__).resolve().parents[1] / "results"


def lista():
    sprawdz(PUBLICZNE)
    def czytaj(nazwa):
        return pd.read_csv(PUBLICZNE / nazwa, dtype={"teryt": str})

    d = czytaj("populacja.csv").sort_values("teryt", ignore_index=True)
    wymagaj(len(d) == d.teryt.nunique() == 2477 and d.rok.eq(2023).all(), "Populacja")
    for p in ("P001", "P002", "P003"):
        t = czytaj(p + "/prognozy.csv").sort_values("teryt", ignore_index=True)
        wymagaj(t.teryt.equals(d.teryt) and t.rok.eq(2023).all() and t.rok_y.eq(2025).all()
                and t.notna().all().all(), "Klucze lub braki " + p)
        if p == "P001":
            d["wielkosc"] = t.wielkosc
        wymagaj(t.wielkosc.equals(d.wielkosc) and set(t.wielkosc) == set(GRUPY), "Grupy")
        if p == "P003":
            pd.testing.assert_frame_equal(czytaj("P003/ranking.csv"),
                                          t.sort_values("miejsce", ignore_index=True),
                                          check_exact=True)
            remis = np.random.default_rng(42 + 2025).permutation(len(t))
            idx = np.lexsort((remis, -t.B_las_bez.to_numpy()))
            wymagaj(t.iloc[idx].miejsce.tolist() == list(range(1, len(t)+1))
                    and t.k.eq(247).all() and t.top10.eq(t.miejsce <= 247).all()
                    and t.alarm.eq(t.B_las_bez >= .80).all()
                    and t.P001_las.eq(d.P001_B_las < 0).all(), "Ranking lub alarmy")
        wartosci = t.drop(columns=["teryt", "rok", "rok_y", "wielkosc"])
        if p != "P003":
            wartosci = wartosci.rename(columns=lambda c: c if c == "do_20_tys" else p + "_" + c)
        d = d.join(wartosci)
    wymagaj(d.do_20_tys.eq(d.ludnosc <= 20000).all(), "Podgrupa")
    d["duze10"] = d.ludnosc.rank(method="first", ascending=False) <= 10
    return d


def pomiary(bufor):
    """W drugim roku pobieram też R. Nie importuję innych wskaźników."""
    wiersze = []
    for r in csv.DictReader(TextIOWrapper(BytesIO(bufor), encoding="utf-8-sig")):
        rok = int(r["rok"])
        if rok in (2024, 2025):
            wiersze.append((r["teryt"], rok, r["przedsiebiorcy"], r["powierzchnia_ha"],
                            r["rejestracje"] if rok == 2025 else ""))
    t = pd.DataFrame(wiersze, columns=["teryt", "rok", "N", "ha", "R"])
    for c in ("N", "ha", "R"):
        t[c] = pd.to_numeric(t[c]).astype(float)
        wymagaj(t[c].dropna().between(0, 1e9).all(), "Zakres " + c)
    return t


def zmiany(lista, pomiar):
    w = []
    stare = set(lista.teryt)
    for rok in (2024, 2025):
        nowe = set(pomiar.teryt[pomiar.rok.eq(rok)])
        for kody, typ in [(stare - nowe, "ubył"), (nowe - stare, "przybył")]:
            w.extend((rok, k, typ) for k in sorted(kody))
        stare = nowe
    return pd.DataFrame(w, columns=["rok", "teryt", "zmiana"])


def najwieksze(d):
    """Porządkuję błędy bez zmiany kolejności wydanych wskazań."""
    pola = ["teryt", "gmina", "wielkosc", "zmiana_ha_pct"]
    for p, nazwy in REG.items():
        w = d[d[p].notna()]
        for n in nazwy:
            prog = w[p + "_" + n]
            t = w[pola].assign(problem=p, metoda=n, y=w[p], prognoza=prog,
                               blad=prog-w[p], modul=(prog-w[p]).abs())
            yield t.sort_values(["modul", "teryt"], ascending=[False, True]).head(10)
    for typ, maska in [("FN", d.P003.eq(1) & ~d.alarm), ("FP", d.P003.eq(0) & d.alarm),
                        ("TOP pominięte", d.P003.eq(1) & ~d.top10),
                        ("TOP chybione", d.P003.eq(0) & d.top10)]:
        w = d[maska]
        t = w[pola].assign(problem="P003", metoda=typ, y=w.P003, prognoza=w.B_las_bez,
                           miejsce=w.miejsce, modul=(w.B_las_bez-w.P003).abs())
        yield t.sort_values(["modul", "teryt"], ascending=[False, True]).head(10)


def porownanie(mi):
    w = pd.read_csv(HISTORIA / "porownanie.csv").rename(columns={"procedura": "metoda"})
    w = pd.concat([w[w.problem.eq(p) & w.metoda.isin(n)]
                   for p, n in {**REG, "P003": list(ALARM)[:-1]}.items()])
    grupy = w.groupby(["problem", "metoda"])
    wymagaj(len(grupy) == 13 and grupy.rok_y.nunique().eq(4).all(), "Okna walidacji")
    srednie = grupy.mean(numeric_only=True)
    for c in ("n", "spadki", "wykryte_spadki", "tp", "fp", "fn", "tn"):
        srednie[c] = grupy[c].sum(min_count=1)
    srednie["maks_blad_sumy_pct"] = grupy.blad_sumy_pct.agg(lambda x: x.abs().max())
    srednie["maks_alarmy"] = grupy.alarmy.max()
    test = mi[mi.grupa.eq("ogółem")].set_index(["problem", "metoda"])
    pola = [c for c in srednie if c in test]
    return srednie[pola+["maks_blad_sumy_pct", "maks_alarmy"]].join(
        test[pola], suffixes=("_wal", "_test"), validate="1:1").reset_index()


def tabele(lista, pomiar):
    d = dolacz(lista, pomiar)
    braki = d.loc[d[["P001", "P002", "P003"]].isna().any(axis=1)]
    skoki = d.loc[d.zmiana_ha_pct.abs().ge(1)]
    wyniki = podsumuj(d)
    return dict(rozliczone=d, braki=braki, skoki=skoki, zmiany_kodow=zmiany(lista, pomiar),
                najwieksze=pd.concat(najwieksze(d)), porownanie=porownanie(wyniki["miary"]),
                **wyniki)
