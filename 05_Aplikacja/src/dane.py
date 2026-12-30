"""Widok czyta przekroje BDL i oddzielny, zamknięty zapis oceny."""

import json
from math import ceil
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import streamlit as st
from segmentacja import cechy, podobne, przeksztalc
from udzialy_pkd import PKD, NAZWY, liczebnosci_pkd
from koncentracja_jdg import koncentracja, ilorazy_lokalizacji, udzialy_kraju
from wskazniki_jdg import dodaj_wskazniki
from wskazniki_spoleczne import wskazniki_spoleczne

ROOT = Path("/dane")
TYP = dict.fromkeys(["teryt", "woj_kod", "powiat_kod"], "string")
MODELE = {"B_las": "Random Forest B", "B_boosting": "Gradient Boosting B",
          "C_las": "Random Forest C", "B_las_bez": "Random Forest B bez wag",
          "P001_las": "Znak prognozy P001", "baseline": "Rejestracje 2023",
          "zero": "Brak zmiany", "ostatnia": "Ostatnia zmiana", "srednia_3": "Średnia trzech zmian",
          "brak": "Brak alarmu", "czestosc": "Częstość w treningu",
          "alarm_czestosc": "Alarm z częstości", "TOP10": "Lista jako alarmy"}
GRUPY = ["do 5 tys.", "5–20 tys.", "20–100 tys.", "ponad 100 tys."]
SUMY = ["przedsiebiorcy", "ludnosc", "rejestracje", "wyrejestrowania", "powierzchnia_ha",
        "wiek_prod", "wiek_przed", "wiek_po", "bezrobotni", "przyrost_naturalny", "dochody_zl",
        "saldo_migracji", "pracujacy_grudzien", "dochody_wlasne_zl", "wydatki_inwest_zl",
        *["stan_" + k for k in PKD]]


@st.cache_resource
def csv(nazwa):
    # Wspólnych tabel nie modyfikuję w sesji.
    return pd.read_csv(ROOT / f"{nazwa}.csv", dtype=TYP)


@st.cache_resource
def slownik():
    pola = ["teryt", "gmina", "wojewodztwo", "powiat", "rodzaj", "woj_kod", "powiat_kod", "rok"]
    h = csv("historia")[pola].sort_values("rok").drop_duplicates("teryt", keep="last").copy()
    h.loc[h.teryt == "1465011", "gmina"] = "Warszawa"
    h["opis"] = h.gmina + " · " + h.rodzaj + " · " + h.powiat + " · " + h.teryt
    return h.sort_values("gmina").set_index("teryt")


@st.cache_resource
def kraj():
    h = csv("historia")
    return udzialy_kraju(liczebnosci_pkd(h), h.rok)


def agreguj(h, klucze):
    """Pełna suma albo brak dla każdej kolumny. Następnie przeliczam wskaźniki."""
    g = h.groupby(klucze, observed=True)
    t = g[SUMY].sum(min_count=1).where(g[SUMY].count().eq(g.size(), axis=0))
    t["n"] = g.size()
    if "powiat_kod" in klucze or "teryt" in klucze:
        t["placa_powiat_zl"] = g.placa_powiat_zl.first().where(g.placa_powiat_zl.nunique() == 1)
    t = t.reset_index()
    stan = liczebnosci_pkd(t)
    return (dodaj_wskazniki(t).join(wskazniki_spoleczne(t)).join(koncentracja(stan))
            .join(ilorazy_lokalizacji(stan, t.rok, kraj())))


@st.cache_resource
def przekroj(poziom):
    return agreguj(csv("historia"), ["rok"] + ([poziom] if poziom else []))


def szereg(poziom="", kod=""):
    t = przekroj(poziom)
    if poziom:
        t = t[t[poziom].eq(kod)]
    return t.sort_values("rok").set_index("rok")


def rejestracje_przed_decyzja(historia, kod):
    """Trzy konkretne lata użyte w P002. Późniejsze pomiary zostają poza przykładem."""
    lata = [2021, 2022, 2023]
    wybrane = historia.teryt.eq(kod) & historia.rok.isin(lata)
    return historia.loc[wybrane].set_index("rok").rejestracje.reindex(lata)


def typowe_rej(r):
    """Ilustracja P002. Średnia wymaga trzech kolejnych pomiarów, także gdy wynoszą zero."""
    return r.mean(skipna=False) if r.notna().all() else r.loc[2023]


def miejsca(rejestracje):
    """Hipotetyczne biuro przejmuje 5% rynku. Potrzebuje całych miejsc."""
    return ceil(rejestracje / 20)


def koszt_planu(plan, potrzeba):
    """W symulacji brak miejsca kosztuje cztery razy więcej niż wolne miejsce."""
    roznica = plan - potrzeba
    return 100 * roznica if roznica >= 0 else -400 * roznica


def branze(w):
    return pd.DataFrame([{"PKD": k, "Branża": NAZWY[k], "JDG": w["stan_" + k],
                          "Udział (%)": 100*w["stan_" + k]/w.S if w.S > 0 else None,
                          "LQ": w["lq_" + k]} for k in PKD]).sort_values("JDG", ascending=False)


@st.cache_resource
def segmenty():
    t = csv("segmenty_2024").set_index("teryt")
    g = przekroj("teryt")
    return t.join(g[g.rok.eq(2024)].set_index("teryt")[["jdg_na_1000", "hhi", "ludnosc"]])


@st.cache_resource
def przestrzen(wariant):
    # Odtwarzam wyłącznie skalę odległości pełnego przekroju 2024 z obszaru 07.
    x = przeksztalc(cechy(csv("historia"), 2024, wariant), wariant)
    if wariant != "A":
        x = (x - x.mean()) / x.std(ddof=0).replace(0, 1)
    return SimpleNamespace(X=x)


def sasiedzi(kod, wariant):
    return podobne(kod, wariant, {wariant: przestrzen(wariant)}, segmenty()).iloc[1:]


@st.cache_data
def zasoby():
    w = []
    for plik in sorted((ROOT / "metryki").glob("*/*/metadata.json")):
        m = json.loads(plik.read_bytes())
        q = m["final"]
        w.append([m["problem"], MODELE[m["kandydat"]], m["n_trening"], q["sekundy"], q["bajty"]/1e6])
    return pd.DataFrame(w, columns=["Problem", "Model", "Trening (n)", "Czas uczenia (s)", "Rozmiar (MB)"])
