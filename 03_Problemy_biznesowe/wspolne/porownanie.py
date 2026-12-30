"""Rozliczenie dopiero po zapisaniu wszystkich list. Porównuję z wersją 54c046a."""

import json

import numpy as np
import pandas as pd

from wspolne.finalisci import finalisci, tabela
from wspolne.pakiety import skrot, wersje
from wspolne.predykcja import CECHY, KANDYDACI, LATA, MODULY, d2, m1, m2
from wspolne.rozliczenie import ocen_liste, rozlicz
from wspolne.wydanie import LOKALNE, PROBA, metadane
import ocena_p003 as o3

KLUCZ = ["rok_y", "teryt"]


def csv(plik):
    return pd.read_csv(plik, dtype={"teryt": "string"})


def sprawdz_zapis(katalog):
    rejestr = csv(katalog / "rejestr.csv")
    if list(zip(rejestr.rok_y, rejestr.problem)) != [(r, p) for r in LATA for p in CECHY]:
        raise ValueError("Brak pełnego zestawu prognoz.")
    oczekiwane = wersje()
    for w in rejestr.itertuples():
        folder = katalog / str(w.rok_y) / w.problem
        pakiety = json.loads(w.finalisci)
        lista = finalisci(w.problem)
        if set(pakiety) != set(lista):
            raise ValueError("Niezgodna lista finalistów.")
        pliki = {folder / "X.csv": w.x, folder / "prognozy.csv": w.prognozy}
        for nazwa, ident in pakiety.items():
            cel = folder if nazwa == lista[0] else folder / nazwa
            meta = json.loads((cel / "metadata.json").read_text())
            if (meta["rok_y"] != w.rok_y or meta["problem"] != w.problem
                    or meta["kandydat"] != nazwa
                    or any(meta[k] != v for k, v in oczekiwane.items())):
                raise ValueError(f"Niezgodny pakiet {cel}")
            pliki[cel / "metadata.json"] = ident
            pliki[cel / "pipeline.pkl"] = meta["model_sha256"]
        for plik, suma in pliki.items():
            if skrot(plik.read_bytes()) != suma:
                raise ValueError(f"Niezgodny zapis {plik}")


def sprawdz_rok(problem, rok, folder, panel, proba):
    z = csv(folder / "prognozy.csv")
    x = csv(folder / "X.csv")
    znane = panel.loc[panel.rok == rok - 2, "teryt"].sort_values()
    if not z.rok_y.eq(rok).all() or list(z.teryt) != list(znane):
        raise ValueError("Lista nie odpowiada populacji w dniu decyzji.")
    pd.testing.assert_frame_equal(x[KLUCZ], z[KLUCZ])
    d = rozlicz(problem, z, panel)
    wa = proba[proba.rok_y == rok].set_index("teryt")
    g = d.dropna(subset="y").set_index("teryt")
    pd.testing.assert_index_equal(wa.index, g.index)
    np.testing.assert_array_equal(g.y, wa.y)
    # Każda cecha A/B/C, jej typ, wartość i położenie po odtworzeniu z CSV.
    pola = list(dict.fromkeys(c for lista in CECHY[problem].values() for c in lista))
    pd.testing.assert_frame_equal(x.set_index("teryt").loc[g.index], wa[["rok_y", *pola]],
                                  check_exact=True)
    return d


def miary(problem, g, nazwa):
    if problem == "P001":
        return m1.miary(g.y, g[nazwa])
    if problem == "P002":
        return m2.miary(g.y, g[nazwa])
    wybor = metadane(problem)["wybor"]
    prog = wybor.get(nazwa, {}).get("prog", 0.5)
    skala = o3.jakosc_skali(g.y, g[nazwa]) if nazwa in wybor else {}
    return dict(prog=prog, **o3.miary(g.y, g[nazwa] >= prog), **skala)


def porownaj(problem, d, proba):
    stare = MODULY[problem] / "results"
    plik = "wyniki.csv" if problem == "P003" else "prognozy.csv"
    wzor = csv(stare / plik).set_index(KLUCZ)
    ocenione = d.dropna(subset="y").set_index(KLUCZ)
    pd.testing.assert_index_equal(wzor.index, ocenione.index)
    roczne = csv(stare / "roczniki.csv")
    pole = "model" if problem == "P003" else "nazwa"
    grupy, zmiany = [], []
    for i, w in roczne.iterrows():
        rok, nazwa = w.rok_y, w[pole]
        g = ocenione.loc[rok]
        roznica = (g[nazwa] - wzor.loc[rok, nazwa]).abs().max()
        np.testing.assert_allclose(g[nazwa], wzor.loc[rok, nazwa], rtol=1e-8, atol=1e-8)
        nowe = miary(problem, g, nazwa)
        for k, v in nowe.items():
            roczne.at[i, k] = v
        if problem == "P001":
            male = g[g.wielkosc == "do 5 tys."]
            grupy.append(dict(nazwa=nazwa, grupa="do 5 tys.", podzial="wielkosc",
                               mae=m1.miary(male.y, male[nazwa])["mae"]))
        zmiany.append(dict(problem=problem, rok_y=rok, procedura=nazwa, n=len(g),
                            n_trening=int((proba.rok_y <= rok - 2).sum()),
                            prognozy=int((d.rok_y == rok).sum()), maks_roznica=roznica,
                            **{k: v for k, v in nowe.items() if k != "n"}))

    if problem == "P001":
        rank = m1.ranking(roczne, pd.DataFrame(grupy))
        wybor = m1.wybierz(rank)
    elif problem == "P002":
        rank = m2.ranking(roczne)
        wybor = rank.drop(index="baseline").index[0]
    else:
        rank = o3.podsumuj(roczne)
        wybor = o3.kandydat(rank)
    print(problem, wybor, rank.at[wybor, "sukces"], flush=True)
    po = pd.DataFrame(zmiany)
    sprzed = csv(stare / "roczniki.csv").rename(columns={pole: "procedura"})
    pola = po.columns.intersection(sprzed.columns)
    pd.testing.assert_frame_equal(po[pola], sprzed[pola], check_dtype=False,
                                  check_exact=False, rtol=1e-7, atol=1e-7)
    if wybor != KANDYDACI[problem] or rank.at[wybor, "sukces"] != metadane(problem)["sukces"]:
        raise ValueError(f"Zmiana wyniku {problem}. Potrzebna decyzja właściciela.")
    return po


def ocen(katalog=LOKALNE):
    sprawdz_zapis(katalog)
    panel = d2.wczytaj()
    roczne, braki, listy, prognozy = [], [], [], []
    for problem in CECHY:
        proba = PROBA[problem](panel)
        d = pd.concat([sprawdz_rok(problem, rok, katalog / str(rok) / problem, panel, proba)
                       for rok in LATA], ignore_index=True)
        braki.append(d.loc[d.y.isna(), KLUCZ + ["powod"]].assign(problem=problem))
        roczne.append(porownaj(problem, d, proba))
        # Skrót wydanych plików do notebooka, bez etykiet i pól z rozliczenia.
        pola = {"P001": ["B_las", "zero", "ostatnia", "srednia_3", "pelna_historia"],
                "P002": ["B_las", "baseline", "pelna_historia"],
                "P003": ["B_las_bez", "alarm", "miejsce", "k", "top10", "czestosc",
                         "brak", "ostatnia", "P001_las", "wielkosc", "rok"]}
        widok = d.set_index(KLUCZ)[pola[problem]]
        prognozy.append(widok if problem == "P003" else widok.add_prefix(problem + "_"))
        if problem == "P003":
            przed = csv(MODULY[problem] / "results/alarmy.csv")
            for rok, grupa in d.groupby("rok_y"):
                stare = przed[(przed.rok_y == rok) & przed.top10]
                wspolne = grupa.top10 & grupa.teryt.isin(stare.teryt)
                listy.append(dict(rok_y=rok, stare_k=len(stare), stare_tp=int(stare.y.sum()),
                                  wspolne=int(wspolne.sum()), **ocen_liste(grupa)))
    wspolna = pd.concat(prognozy, axis=1).reset_index().sort_values(["rok_y", "miejsce"])
    wspolna.to_csv(katalog / "prognozy.csv", index=False)
    pd.concat(braki).to_csv(katalog / "braki.csv", index=False)
    pd.concat(roczne).to_csv(katalog / "porownanie.csv", index=False)
    wybrani = [(w["problem"], w["model"]) for w in tabela(katalog / "porownanie.csv")
               if w["finalista"]]
    if wybrani != [(p, n) for p in CECHY for n in finalisci(p)]:
        raise ValueError("Zmiana kwalifikacji w odtworzonej walidacji.")
    top = pd.DataFrame(listy)
    top.to_csv(katalog / "top10.csv", index=False)
    print(top.round(4).to_string(index=False))


if __name__ == "__main__":
    ocen()
