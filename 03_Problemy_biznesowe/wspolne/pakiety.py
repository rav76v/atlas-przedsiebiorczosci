"""Zaufany lokalny Pipeline i jawna metryka konkretnego podziału czasowego."""

import hashlib
import json
import pickle
import platform

import numpy as np
import pandas as pd
import sklearn

from wspolne.predykcja import (
    CECHY, KANDYDACI, MODULY, OBSZAR, decyzje, historia_do, przewiduj, wejscia,
)


def skrot(bajty):
    return hashlib.sha256(bajty).hexdigest()


def skrot_tabeli(d):
    return skrot(d.to_csv(index=False, lineterminator="\n").encode())


def wersje():
    moduly = ("predykcja", "pakiety", "czas", "zmiana", "wydanie", "finalisci")
    pliki = [OBSZAR / f"wspolne/{n}.py" for n in moduly]
    pliki.extend(OBSZAR.glob("P00[123]_*/src/*.py"))
    pliki.extend(OBSZAR.parent.glob("01_Dane/01_GUS_BDL/src/*.py"))
    analiza = OBSZAR.parent / "02_Analiza_gospodarki"
    for nr in ("01", "02", "03", "05", "06"):
        pliki.extend(analiza.glob(nr + "_*/01_JDG/src/*.py"))
    kod = {str(p.relative_to(OBSZAR.parent)): skrot(p.read_bytes()) for p in sorted(pliki)}
    konfiguracja = {k: skrot((p / "config.yaml").read_bytes()) for k, p in MODULY.items()}
    return dict(kod_sha256=skrot(json.dumps(kod, sort_keys=True).encode()),
                konfiguracja_sha256=konfiguracja, python=platform.python_version(),
                numpy=np.__version__, pandas=pd.__version__, sklearn=sklearn.__version__)


def zapisz(folder, problem, rok, model, historia, trening, x, nazwa=None, *, final=None, **decyzja):
    historia_do(historia, rok, koncowy=final is not None)
    if trening.rok_y.max() != rok - 2 or historia.rok.max() != rok - 2:
        raise ValueError("Sprawdź zakres danych treningowych i rocznik prognozy.")
    folder.mkdir(parents=True, exist_ok=final is None)
    dane = pickle.dumps(model, protocol=5)
    nazwa = nazwa or KANDYDACI[problem]
    pola = CECHY[problem][nazwa[0]]
    if list(model.feature_names_in_) != pola:
        raise ValueError("Niezgodny zestaw cech.")
    meta = dict(problem=problem, kandydat=nazwa, rok_y=rok,
                decyzja=f"{rok-1}-12-31", etykiety_do=rok-2, n_trening=len(trening),
                wydanie="bdl-v1", historia_sha256=skrot_tabeli(historia),
                kolumny=pola, typy=list(x[pola].dtypes.astype(str)),
                parametry=model["model"].get_params(), reguly=decyzja,
                model_sha256=skrot(dane), **wersje())
    if final is not None:
        meta["final"] = final
    opis = json.dumps(meta, sort_keys=True, indent=2, ensure_ascii=False).encode()
    (folder / "pipeline.pkl").write_bytes(dane)
    (folder / "metadata.json").write_bytes(opis)
    return skrot(opis)


def wczytaj_model(folder, identyfikator, historia):
    """Identyfikator pochodzi z zaufanego rejestru. Nie przyjmuję plików od klienta."""
    opis = (folder / "metadata.json").read_bytes()
    if skrot(opis) != identyfikator:
        raise ValueError("Niezgodna suma metadanych.")
    meta = json.loads(opis)
    rok = meta["rok_y"]
    h = historia_do(historia, rok, koncowy="final" in meta)
    if meta["etykiety_do"] != rok - 2 or meta["historia_sha256"] != skrot_tabeli(h):
        raise ValueError("Niezgodna historia lub data.")
    if any(meta[k] != v for k, v in wersje().items()):
        raise ValueError("Niezgodna konfiguracja, kod lub biblioteki.")
    dane = (folder / "pipeline.pkl").read_bytes()
    if skrot(dane) != meta["model_sha256"]:
        raise ValueError("Niezgodna suma modelu.")
    return pickle.loads(dane), meta


def prognozuj(pakiet, historia, kody=None):
    model, meta = pakiet
    problem = meta["problem"]
    x = wejscia(problem, historia, meta["rok_y"], kody, koncowy="final" in meta)
    nazwa = meta["kandydat"]
    pola = CECHY[problem][nazwa[0]]
    if pola != meta["kolumny"] or list(x[pola].dtypes.astype(str)) != meta["typy"]:
        raise ValueError("Niezgodny schemat cech.")
    wynik = przewiduj(problem, model, x, nazwa[0])
    return decyzje(problem, x, wynik, nazwa=nazwa, **meta["reguly"])
