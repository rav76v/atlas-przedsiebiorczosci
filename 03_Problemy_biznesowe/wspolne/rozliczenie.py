"""Rozliczam zachowaną listę. Brak etykiety pozostaje brakiem."""

import numpy as np
import pandas as pd

from wspolne.czas import klucze_panelu
from wspolne.predykcja import LATA, d1, d3


def rozlicz(problem, z, panel, nieporownywalne=None):
    """Jeden rok. Opcjonalne udokumentowane zmiany administracyjne według TERYT."""
    if z.empty or z.rok_y.nunique() != 1 or "y" in z or problem not in ("P001", "P002", "P003"):
        raise ValueError("Oczekuję wydanych prognoz jednego problemu i roku.")
    rok = z.rok_y.iloc[0]
    if rok not in LATA or panel.rok.max() > max(LATA) or not z.rok.eq(rok - 2).all():
        raise ValueError("Niedopuszczalny rocznik rozliczenia.")
    klucze_panelu(z)
    klucze_panelu(panel)
    d = z.copy()
    for r, nazwa in [(rok - 1, "przed"), (rok, "po")]:
        pola = ["teryt", "przedsiebiorcy", "rejestracje", "powierzchnia_ha"]
        prawda = panel.loc[panel.rok == r, pola].set_index("teryt")
        d = d.join(prawda.assign(kod=True).add_suffix("_" + nazwa),
                   on="teryt", how="left", validate="1:1")

    if problem == "P002":
        y = d.rejestracje_po
    else:
        y = d.przedsiebiorcy_po - d.przedsiebiorcy_przed
        if problem == "P003":
            y = y.lt(0).where(y.notna()).astype(float)
    ha = d.powierzchnia_ha_przed
    d["zmiana_ha_pct"] = 100 * (d.powierzchnia_ha_po - ha) / ha.where(ha > 0)
    d["skok_ha"] = d.zmiana_ha_pct.abs().ge(d1.CFG["prog_powierzchni_pct"]).where(
        d.zmiana_ha_pct.notna())
    d["powod"] = d.teryt.map(nieporownywalne or {}).astype("string")
    brak = d.kod_przed.isna()
    koniec = d.kod_po.isna()
    for maska, powod in [(brak & koniec, "brak kodu w Y−1 i Y"),
                          (brak, "brak kodu w Y−1"), (koniec, "brak kodu w Y"),
                          (y.isna(), "brak pomiaru celu")]:
        d.loc[maska & d.powod.isna(), "powod"] = powod
    d["y"] = y.where(d.powod.isna())
    return d


def ocen_liste(d):
    """Bez uzupełniania miejsc. Losowanie porównuję przy takim samym pokryciu."""
    k = len(d) * d3.CFG["top_pct"] // 100
    if (sorted(d.miejsce) != list(range(1, len(d)+1)) or not d.k.eq(k).all()
            or not d.top10.eq(d.miejsce <= k).all()):
        raise ValueError("Niespójna lista lub budżet.")
    ocenione = d.dropna(subset=["y"])
    m = int(ocenione.top10.sum())
    tp = int(ocenione.loc[ocenione.top10, "y"].sum())
    p = int(ocenione.y.sum())
    los = m * p / len(ocenione) if len(ocenione) else np.nan
    grupy = ocenione.groupby("wielkosc", observed=True)
    warstwy = (grupy.top10.sum() * grupy.y.mean()).sum(min_count=1)
    return dict(n=len(d), ocenione=len(ocenione), k=k, rozliczone=m, braki=k-m, tp=tp,
                fp=m-tp, fn=p-tp, spadki=p, precision=tp/m if m else np.nan,
                recall=tp/p if p else np.nan, losowo=los, warstwowo=warstwy,
                lift=tp/los if los else np.nan, lift_warstwy=tp/warstwy if warstwy else np.nan,
                koszt=3*(p-tp)+m-tp, koszt_ciszy=3*p)
