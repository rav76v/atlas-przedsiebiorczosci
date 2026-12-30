"""Powtarzam porównanie od bdl-v1 do dopasowania kandydata."""

import hashlib
import json
import pickle
import platform

import numpy as np
import pandas as pd
import sklearn
from threadpoolctl import threadpool_limits

from dane_p001 import CECHY, CFG, KLUCZ, MODUL, PANEL, podzial, przygotuj, wczytaj
from modele_p001 import dopasuj, ocen_rok, ranking, strojenie, wybierz, wybierz_lisc

WYNIKI = MODUL / "results"
LOKALNE = MODUL / "robocze"


def wykonaj(dane):
    if (set(dane.rok_y) != set(range(2014, 2024)) or dane.duplicated(KLUCZ).any()
            or (dane.rok_y - dane.rok != 2).any()):
        raise ValueError("Oczekuję unikalnych par z celami 2014–2023 i opóźnieniem dwóch lat.")
    prognozy, oceny, grupy = [], [], []
    with threadpool_limits(limits=1):
        proby = strojenie(dane)
        for rok in CFG["walidacja"]:
            prog, ocena, grupa = ocen_rok(*podzial(dane, rok), proby)
            prognozy.append(prog)
            oceny.extend(ocena)
            grupy.extend(grupa)
        roczne, grupy = pd.DataFrame(oceny), pd.DataFrame(grupy)
        tabela = ranking(roczne, grupy)
        nazwa = wybierz(tabela)
        wariant, algorytm = nazwa.split("_")
        lisc = wybierz_lisc(proby, wariant, algorytm)
        model, koszt = dopasuj(dane, wariant, algorytm, lisc)

    info = {
        "kandydat_ml": nazwa, "sukces": bool(tabela.at[nazwa, "sukces"]),
        "n": len(dane), "etykiety_do": int(dane.rok_y.max()), "test_wykonany": False,
        "lisc": lisc, "kolumny": CECHY[wariant], "parametry": model["model"].get_params(),
        "konfiguracja": CFG, "python": platform.python_version(),
        "numpy": np.__version__, "pandas": pd.__version__, "sklearn": sklearn.__version__,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(), **koszt,
    }
    tabele = {"strojenie": proby, "roczniki": roczne, "grupy": grupy,
              "ranking": tabela.reset_index(), "prognozy": pd.concat(prognozy, ignore_index=True)}
    return tabele, model, info


def zapisz(tabele, model, info, folder=LOKALNE):
    folder.mkdir(exist_ok=True, parents=True)
    for nazwa, tabela in tabele.items():
        tabela.to_csv(folder / f"{nazwa}.csv", index=False, float_format="%.12g")
    tekst = json.dumps(info, indent=2, ensure_ascii=False)
    (folder / "kandydat.json").write_text(tekst + "\n", encoding="utf-8")
    if folder == LOKALNE:
        (folder / "kandydat.pkl").write_bytes(pickle.dumps(model, protocol=5))


def sprawdz(tabele, info):
    pomin = {"sekundy", "sekundy_pred", "bajty"}
    for nazwa, tabela in tabele.items():
        wzor = pd.read_csv(WYNIKI / f"{nazwa}.csv", dtype={"teryt": "string"})
        pola = [c for c in wzor.columns if c not in pomin]
        pd.testing.assert_frame_equal(tabela[pola], wzor[pola], check_dtype=False,
                                      check_exact=False, rtol=1e-7, atol=1e-7)
    wzor = json.loads((WYNIKI / "kandydat.json").read_text(encoding="utf-8"))
    for pole in ("panel_sha256", "kolumny", "konfiguracja", "parametry", "kandydat_ml",
                 "sukces", "lisc", "n", "etykiety_do", "test_wykonany"):
        if info[pole] != wzor[pole]:
            raise ValueError(f"Niezgodność metadanych: {pole}")


def odtworz():
    tabele, model, info = wykonaj(przygotuj(wczytaj()))
    sprawdz(tabele, info)
    zapisz(tabele, model, info)
    return tabele, model, info


if __name__ == "__main__":
    tabele, _, info = odtworz()
    print(tabele["ranking"].round(3).to_string(index=False))
    print("Odtworzyłem prognozy i zapisałem lokalnie model", info["kandydat_ml"])
