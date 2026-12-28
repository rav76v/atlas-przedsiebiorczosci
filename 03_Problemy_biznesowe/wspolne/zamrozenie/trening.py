"""Jedno wydanie po zatwierdzeniu protokołu, bez ścieżki rozliczenia."""

import argparse
import json
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from threadpoolctl import threadpool_limits

from wspolne.finalisci import finalisci
from wspolne.pakiety import skrot_tabeli, wersje, zapisz
from wspolne.predykcja import (
    CECHY, KANDYDACI, MODULY, d2, decyzje, lista_krajowa, m1, m2, m3, przewiduj, wejscia,
)
from wspolne.wydanie import PROBA, metadane
from wspolne.zamrozenie.integralnosc import (
    IDENTYFIKATORY, MODELE, PROTOKOL, ROOT, SHA_PROTOKOLU, WERSJA, ZGODA, sha, sumy, wymagaj,
)
from jakosc import raport, wymagaj as dopusc
from rozwoj import SKROT

PANEL = d2.PANEL.parent
WYJSCIE = Path("/wynik/wydanie")
PROG = 0.80
KLUCZ = ["teryt", "rok_y"]


def teraz():
    return datetime.now(timezone.utc).isoformat()


def zweryfikuj_wejscie():
    wymagaj(sha(ROOT / PROTOKOL) == SHA_PROTOKOLU, "Inna wersja protokołu.")
    wymagaj(sha(PANEL / "manifest.json") ==
            "f3a5ac5bbbf60b7136495b5dfb60d4810c36cb2bcb6af3c12fcdd2b6e1d06422",
            "Wymagany manifest wycinka rozwojowego.")
    opis = json.loads((PANEL / "manifest.json").read_bytes())
    wymagaj(set(PANEL.iterdir()) == {PANEL / "manifest.json", d2.PANEL}
            and opis["lata"] == list(range(2012, 2024))
            and opis["panel_sha256"] == SKROT == sha(d2.PANEL), "Niezgodne wejście.")
    h = d2.wczytaj(2023)
    r = raport(h)
    dopusc(r)
    wymagaj(len(h) == opis["wiersze"] == 29734, "Rozmiar danych.")
    return h, r


def przygotuj():
    h, r = zweryfikuj_wejscie()
    populacja = h[h.rok == 2023].sort_values("teryt").reset_index(drop=True)
    wymagaj(len(populacja) == 2477 and populacja.teryt.is_unique, "Populacja.")
    treningi, cechy = {}, {}
    biblioteki = wersje()
    for p, grupa in MODELE.items():
        ref = metadane(p)
        wymagaj(finalisci(p) == grupa and KANDYDACI[p] == grupa[0], p)
        wymagaj(all(ref[k] == biblioteki[k] for k in ("python", "numpy", "pandas", "sklearn")),
                "Zmiana wersji bibliotek.")
        konfiguracja = yaml.safe_load((MODULY[p] / "config.yaml").read_text())
        wymagaj(konfiguracja == ref["konfiguracja"] and konfiguracja["ziarno"] == 42, p)
        wymagaj(CECHY[p]["B"] == (ref["cechy"]["B"] if p == "P003" else ref["kolumny"]), "Cechy B.")
        tr = PROBA[p](h)
        x = wejscia(p, h, 2025, koncowy=True)
        wymagaj(len(tr) == 24640 and not tr.duplicated(KLUCZ).any()
                and set(tr.rok_y) == set(range(2014, 2024))
                and tr.rok_y.eq(tr.rok + 2).all() and tr.y.notna().all(), "Pary treningowe.")
        if treningi:
            pd.testing.assert_frame_equal(tr[KLUCZ], treningi["P001"][KLUCZ])
        wymagaj(x.teryt.equals(populacja.teryt) and x.rok.eq(2023).all()
                and x.rok_y.eq(2025).all() and "y" not in x, "Czas lub populacja X.")
        treningi[p], cechy[p] = tr, x
    wymagaj(metadane("P003")["prog"] == PROG, "Próg.")
    return h, r, populacja, treningi, cechy


def dopasuj(p, n, tr):
    if p == "P003":
        return m3.dopasuj(tr, n, 10)
    modul = m1 if p == "P001" else m2
    return modul.dopasuj(tr, *n.split("_"), 2)


def metryka(p, n, model, tr, koszt, commit):
    pola = CECHY[p][n[0]]
    final = dict(id=f"{p}/{n}", wersja=WERSJA, commit=commit, ziarno=42,
                 algorytm=type(model["model"]).__name__, glowny=n == KANDYDACI[p],
                 lata_panelu=[2012, 2023], lata_X_trening=[2012, 2021],
                 lata_y_trening=[2014, 2023], trening_sha256=skrot_tabeli(tr[KLUCZ+pola+["y"]]),
                 typy_trening=list(tr[pola].dtypes.astype(str)),
                 konfiguracja=metadane(p)["konfiguracja"], **koszt)
    if p == "P002":
        imputer = model["cechy"].named_transformers_["liczby"]
        if n == "C_las":
            km = model["cechy"].named_transformers_["pkd"]
            final["kmeans"] = km.get_params()
            final["kolumny_kmeans"] = list(km.feature_names_in_)
            final["centra"] = km.cluster_centers_.tolist()
    else:
        imputer = model["braki"]
    final["imputacja"] = imputer.get_params()
    final["mediany"] = imputer.statistics_.tolist()
    return final


def wydaj(wyjscie, h, treningi, cechy, commit):
    modele = {}
    for ident in IDENTYFIKATORY:
        p, n = ident.split("/")
        tr = treningi[p]
        model, koszt = dopasuj(p, n, tr)
        modele[ident] = model
        opis = metryka(p, n, model, tr, koszt, commit)
        reguly = dict(prog=PROG, czestosc=float(tr.y.mean())) if p == "P003" else {}
        zapisz(wyjscie / ident, p, 2025, model, h, tr, cechy[p], nazwa=n, final=opis, **reguly)
        print(ident, koszt, flush=True)

    for p, grupa in MODELE.items():
        x = cechy[p]
        for wariant in sorted({n[0] for n in grupa}):
            x[["teryt", *CECHY[p][wariant]]].to_csv(wyjscie / p / f"X_{wariant}.csv", index=False)
        wyniki = {n: przewiduj(p, modele[f"{p}/{n}"], x, n[0]) for n in grupa}
        reguly = dict(prog=PROG, czestosc=treningi[p].y.mean()) if p == "P003" else {}
        z = decyzje(p, x, wyniki[grupa[0]], **reguly).assign(**wyniki)
        if p == "P001":
            z["brak_ostatniej"] = x.roczna.isna()
            z["zastepcza_srednia"] = ~z.pelna_historia
            z["kierunek"] = np.sign(z.B_las).astype(int)
            spadek = z.set_index("teryt").kierunek.eq(-1)
        elif p == "P002":
            z["do_20_tys"] = x.ludnosc.le(20000)
        else:
            z["P001_las"] = z.teryt.map(spadek).astype(int)
            z["alarm_czestosc"] = z.czestosc.ge(1.01)
            z = lista_krajowa(z)
            z.sort_values("miejsce").to_csv(wyjscie / p / "ranking.csv", index=False)
        wymagaj(not z.isna().any().any(), "Niekompletna prognoza.")
        z.to_csv(wyjscie / p / "prognozy.csv", index=False)


def wykonaj():
    start = teraz()
    pochodzenie = json.loads((ROOT / "pochodzenie.json").read_bytes())
    for plik, skrot in pochodzenie["zrodla"].items():
        wymagaj(sha(ROOT / plik) == skrot, f"Zmiana źródła {plik}")
    wymagaj(not WYJSCIE.exists(), "Katalog już istnieje. Nie ponawiam wydania.")
    h, r, populacja, treningi, cechy = przygotuj()
    print("B6", r.wynik.value_counts().to_dict(), "populacja", len(populacja), flush=True)
    WYJSCIE.mkdir(exist_ok=False)
    r.to_csv(WYJSCIE / "jakosc.csv", index=False)
    pola = ["teryt", "rok", "wojewodztwo", "powiat", "gmina", "rodzaj", "ludnosc"]
    populacja[pola].to_csv(WYJSCIE / "populacja.csv", index=False)
    treningi["P001"][["teryt", "rok", "rok_y"]].to_csv(WYJSCIE / "pary.csv", index=False)
    wydaj(WYJSCIE, h, treningi, cechy, pochodzenie["commit"])
    pliki = sumy(WYJSCIE)
    pakiety = {k: pliki.pop(k) for k in list(pliki) if k.endswith(".pkl")}
    m = dict(wersja=WERSJA, start_utc=start, zapis_utc=teraz(), decyzja="2024-12-31",
             zatwierdzenie=ZGODA, podstawa="aad8737", **pochodzenie,
             dane={p.name: sha(p) for p in PANEL.iterdir()}, wiersze=len(h),
             etykiety_do=2023, wejscie=2023, cel=2025, trening=len(treningi["P001"]),
             populacja=len(populacja), finalisci=IDENTYFIKATORY, prog=PROG,
             prog_czestosci=1.01, k=247, ziarno_remisow=2067, **wersje(),
             biblioteki={k: version(k) for k in ("scipy", "threadpoolctl", "PyYAML", "joblib")},
             pliki=pliki, pakiety=pakiety)
    plik = WYJSCIE / "manifest.json"
    plik.write_text(json.dumps(m, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    (WYJSCIE / "SHA256SUMS").write_text(f"{sha(plik)}  manifest.json\n")
    print("Do niezależnej kontroli", sha(plik))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wydaj-raz", action="store_true", required=True)
    parser.parse_args()
    with threadpool_limits(limits=1):
        wykonaj()
