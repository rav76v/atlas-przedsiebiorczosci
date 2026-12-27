"""Od oceny ryzyka do decyzji. Nie odcinam nadmiarowych alarmów po walidacji."""

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, roc_auc_score

from dane_p003 import CFG

REGULY = ["brak", "ostatnia", "czestosc"]
PROGI = sorted({i / 100 for i in range(0, 101, CFG["krok_progu_pct"])} | {0.25, 1.01})


def miary(y, alarm):
    y, alarm = np.asarray(y), np.asarray(alarm)
    if (y.ndim != 1 or y.shape != alarm.shape or not len(y)
            or not np.isin(y, [0, 1]).all() or not np.isin(alarm, [0, 1]).all()):
        raise ValueError("Oczekuję zgodnych wektorów binarnych.")
    n = len(y)
    tp = int(((y == 1) & (alarm == 1)).sum())
    fp = int(((y == 0) & (alarm == 1)).sum())
    fn = int(y.sum()) - tp
    tn = n - tp - fp - fn
    return dict(n=n, tp=tp, fp=fp, fn=fn, tn=tn, alarmy=(tp + fp) / n,
                koszt=(CFG["koszt_fn"] * fn + CFG["koszt_fp"] * fp) / n,
                accuracy=(tp + tn) / n, precision=tp / (tp + fp) if tp + fp else 0,
                recall=tp / (tp + fn) if tp + fn else np.nan,
                f1=2 * tp / (2 * tp + fp + fn) if tp + fp + fn else 0)


def jakosc_skali(y, wynik):
    """Miary niezależne od progu. Brier liczę dla ocen z przedziału 0–1."""
    y, wynik = np.asarray(y), np.asarray(wynik)
    if not np.isfinite(wynik).all() or (wynik < 0).any() or (wynik > 1).any():
        raise ValueError("Wynik poza zakresem.")
    return dict(ap=average_precision_score(y, wynik) if y.sum() else np.nan,
                auc=roc_auc_score(y, wynik) if len(np.unique(y)) == 2 else np.nan,
                brier=np.mean((y - wynik) ** 2), sredni_wynik=wynik.mean(), odsetek=y.mean())


def wybierz_prog(roczniki):
    """Roczniki to pary (etykiety, wyniki) uzyskane poza treningiem w strojeniu."""
    if sorted(roczniki) != CFG["strojenie"]:
        raise ValueError("Próg ustalam wyłącznie na starszych rocznikach strojenia.")
    wiersze = []
    for prog in PROGI:
        m = [miary(y, wynik >= prog) for y, wynik in roczniki.values()]
        wiersze.append(dict(prog=prog, koszt=np.mean([w["koszt"] for w in m]),
                            recall=np.mean([w["recall"] for w in m]),
                            maks_alarmy=max(w["alarmy"] for w in m)))
    tabela = pd.DataFrame(wiersze)
    limit = tabela.loc[tabela.maks_alarmy <= CFG["limit_alarmow"]]
    cel = limit.loc[limit.recall >= CFG["min_czulosc"]]
    wybor = limit if cel.empty else cel
    prog = wybor.sort_values(["koszt", "recall", "prog"], ascending=[True, False, False]).iloc[0].prog
    tabela["wybrany"] = tabela.prog == prog
    return float(prog), tabela


def podsumuj(roczne):
    """Średnie z lat, limit w najgorszym roku, liczby przypadków łącznie."""
    g = roczne.groupby("model")
    if len(roczne) and any(sorted(x.rok_y) != CFG["walidacja"] for _, x in g):
        raise ValueError("Wymagam raz każdego roku walidacji na procedurę.")
    srednie = ["koszt", "recall", "precision", "f1", "accuracy", "alarmy", "ap", "auc", "brier"]
    r = g[srednie].mean()
    r["maks_alarmy"] = g.alarmy.max()
    r["bajty"] = g.bajty.mean()
    sumy = ["tp", "fp", "fn", "tn", "sekundy", "sekundy_pred"]
    r[sumy] = g[sumy].sum()
    baza = r.loc[REGULY, "koszt"].min()
    r["poprawa"] = 1 - r.koszt / baza if baza > 0 else np.nan
    r["sukces"] = (r.poprawa.ge(CFG["min_poprawa"] - 1e-12)
                   & r.recall.ge(CFG["min_czulosc"]) & r.maks_alarmy.le(CFG["limit_alarmow"]))
    return r.sort_values(["koszt", "model"])


def kandydat(tabela):
    ml = tabela.drop(index=REGULY + ["P001_las"])
    ok = ml.loc[ml.sukces]
    if ok.empty:
        return ml.sort_values(["ap", "koszt", "model"], ascending=[False, True, True]).index[0]
    return ok.sort_values(["koszt", "ap", "model"], ascending=[True, False, True]).index[0]


def miejsca(gminy, rok):
    """Pozycje od 1. Losuję rozstrzygnięcie remisów bez znajomości etykiet."""
    if gminy.teryt.duplicated().any() or gminy.wynik.isna().any():
        raise ValueError("Potrzebuję jednego wyniku na gminę.")
    d = gminy[["teryt", "wynik"]].sort_values("teryt").copy()
    d["remis"] = np.random.default_rng(CFG["ziarno"] + int(rok)).permutation(len(d))
    kolejnosc = d.sort_values(["wynik", "remis"], ascending=[False, True])
    return pd.Series(np.arange(1, len(d) + 1), index=kolejnosc.index).reindex(gminy.index)


def ocen_top(d):
    k = len(d) * CFG["top_pct"] // 100
    spadki = int(d.y.sum())
    tp = int(d.loc[d.miejsce <= k, "y"].sum())
    losowo = k * spadki / len(d)
    return dict(n=len(d), k=k, spadki=spadki, tp=tp, losowo=losowo,
                precision_k=tp / k if k else np.nan, recall_k=tp / spadki if spadki else np.nan,
                lift=tp / losowo if losowo else np.nan)
