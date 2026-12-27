"""Uruchomienie, kontrola powtórzenia i lokalny zapis kandydata."""

import hashlib
import json
import pickle
import platform
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from threadpoolctl import threadpool_limits

from dane_p002 import MODUL, PANEL, WEJSCIA, przygotuj, wczytaj
from modele_p002 import CFG, dopasuj, ranking, strojenie, walidacja, wybierz_lisc

WYNIKI = MODUL / "results"
LOKALNE = MODUL / "robocze"


def wykonaj(dane):
    if dane.rok_y.max() != max(CFG["walidacja"]):
        raise ValueError("Oczekuję danych kończących się na ostatnim roku walidacji.")
    with threadpool_limits(limits=1):
        proby = strojenie(dane)
        oceny, prognozy, centra = walidacja(dane, proby)
        tabela = ranking(oceny)
        nazwa = tabela.drop(index="baseline").index[0]
        wariant, algorytm = nazwa.split("_")
        lisc = wybierz_lisc(proby, wariant, algorytm)
        finalny, koszt = dopasuj(dane, wariant, algorytm, lisc)

    info = {
        "kandydat_ml": nazwa, "sukces": bool(tabela.at[nazwa, "sukces"]),
        "lisc": lisc, "etykiety_do": int(dane.rok_y.max()), "n": len(dane),
        "kolumny": WEJSCIA[wariant], "parametry": finalny["model"].get_params(),
        "konfiguracja": CFG, "python": platform.python_version(),
        "sklearn": sklearn.__version__, "pandas": pd.__version__, "numpy": np.__version__,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "test_wykonany": False, **koszt,
    }
    tabele = {"strojenie": proby, "roczniki": oceny, "ranking": tabela.reset_index(),
              "prognozy": prognozy, "centra": centra.reset_index(drop=True)}
    return tabele, finalny, info


def zapisz(tabele, model, info, folder=LOKALNE):
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    for nazwa, tabela in tabele.items():
        tabela.to_csv(folder / f"{nazwa}.csv", index=False, float_format="%.10g")
    (folder / "kandydat.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n")
    # Plik binarny zostaje u mnie. W Git przechowuję jego przepis, parametry i wyniki.
    if folder == LOKALNE:
        (folder / "kandydat.pkl").write_bytes(pickle.dumps(model, protocol=5))


def sprawdz(tabele, info):
    for nazwa, tabela in tabele.items():
        wzorzec = pd.read_csv(WYNIKI / f"{nazwa}.csv", dtype={"teryt": "string"})
        # Sekundy i liczba bajtów mogą się zmienić wraz ze środowiskiem.
        pola = [c for c in wzorzec.columns if c not in ("sekundy", "bajty")]
        pd.testing.assert_frame_equal(tabela[pola], wzorzec[pola], check_dtype=False,
                                      check_exact=False, rtol=1e-7, atol=1e-7)
    wzorzec = json.loads((WYNIKI / "kandydat.json").read_text())
    for k in ("panel_sha256", "konfiguracja", "kandydat_ml", "lisc", "n", "sukces"):
        if info[k] != wzorzec[k]:
            raise ValueError(f"Niezgodność metadanych: {k}")


def odtworz():
    tabele, model, info = wykonaj(przygotuj(wczytaj()))
    sprawdz(tabele, info)
    zapisz(tabele, model, info)
    return tabele, model, info


if __name__ == "__main__":
    wyniki, _, meta = odtworz()
    print(wyniki["ranking"].round(3).to_string(index=False))
    print("Odtworzyłem prognozy i zapisałem lokalnie model", meta["kandydat_ml"])
