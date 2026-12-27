"""Odcięcie historii, zgodność walidacji i późniejsze rozliczenie."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from wspolne.predykcja import (
    CECHY, LATA, d2, lista_krajowa, m1, m2, m3, wejscia,
)
from wspolne.finalisci import finalisci
from wspolne.pakiety import prognozuj, wczytaj_model, zapisz
from wspolne.rozliczenie import ocen_liste, rozlicz
from wspolne.wydanie import PROBA, TUTAJ, metadane

TURAWA = "1609132"


@pytest.fixture(scope="module")
def panel():
    return d2.wczytaj()


@pytest.mark.parametrize("problem", CECHY)
def test_cechy_przed_i_po_odcieciu(problem, panel):
    pary = PROBA[problem](panel)
    for rok in LATA:
        # Nie ma celu, kolumny kontrolnej ani nawet kluczy z dwóch późniejszych lat.
        h = panel[panel.rok <= rok - 2].drop(columns="zmiana_stanu")
        x = wejscia(problem, h, rok)
        assert "y" not in x and len(x) == (panel.rok == rok - 2).sum()
        pd.testing.assert_frame_equal(x, wejscia(problem, panel.assign(y=999), rok),
                                      check_exact=True)
        wzor = pary[pary.rok_y == rok].set_index("teryt")
        for pola in CECHY[problem].values():
            pd.testing.assert_frame_equal(x.set_index("teryt").loc[wzor.index, pola],
                                          wzor[pola], check_exact=True)


@pytest.mark.parametrize("problem,nazwa", [(p, n) for p in CECHY for n in finalisci(p)])
def test_pakiet_i_pojedyncza_gmina(problem, nazwa, panel, tmp_path):
    h = panel[panel.rok <= 2021]
    tr = PROBA[problem](h)
    # Mała próba do testu zapisu. Pełne dopasowania sprawdza wydanie.py.
    tr = tr.groupby("rok_y").head(90)
    x = wejscia(problem, h, 2023)
    info = metadane(problem)
    reguly = {}
    if problem == "P003":
        model, _ = m3.dopasuj(tr, nazwa, info["wybor"][nazwa]["parametr"])
        reguly = dict(prog=info["prog"], czestosc=tr.y.mean())
    else:
        modul = m1 if problem == "P001" else m2
        model, _ = modul.dopasuj(tr, *nazwa.split("_"), info["lisc"])
    ident = zapisz(tmp_path, problem, 2023, model, h, tr, x, nazwa=nazwa, **reguly)
    pakiet = wczytaj_model(tmp_path, ident, h)
    bez_y = h.drop(columns="zmiana_stanu")
    jedna = prognozuj(pakiet, bez_y, TURAWA)
    grupa = prognozuj(pakiet, bez_y, [TURAWA, "0201011"])
    wszystkie = prognozuj(pakiet, panel)
    pola = x[CECHY[problem][nazwa[0]]]
    oczekiwane = model.predict_proba(pola)[:, 1] if problem == "P003" else model.predict(pola)
    np.testing.assert_array_equal(wszystkie[nazwa], oczekiwane)
    for wybor in [jedna, grupa]:
        podzbior = wszystkie[wszystkie.teryt.isin(wybor.teryt)].reset_index(drop=True)
        pd.testing.assert_frame_equal(wybor, podzbior, check_exact=True)
    assert len(jedna) == 1 and len(grupa) == 2 and "miejsce" not in jedna
    with pytest.raises(ValueError, match="TERYT"):
        prognozuj(pakiet, bez_y, "9999992")
    with pytest.raises(ValueError, match="historia"):
        wczytaj_model(tmp_path, ident, h.iloc[1:])
    with pytest.raises(ValueError, match="metadanych"):
        wczytaj_model(tmp_path, "obca wersja", h)
    with pytest.raises(ValueError, match="schemat"):
        prognozuj(pakiet, bez_y.astype({"ludnosc": float}), TURAWA)
    (tmp_path / "pipeline.pkl").write_bytes(b"uszkodzony")
    with pytest.raises(ValueError, match="suma modelu"):
        wczytaj_model(tmp_path, ident, h)


@pytest.mark.parametrize("problem", CECHY)
def test_nowy_kod_i_zmiany(problem, panel):
    p = panel[panel.teryt == TURAWA].copy()
    pierwszy = p[p.rok == 2021]
    x = wejscia(problem, pierwszy, 2023)
    assert len(x) == 1 and not x.pelna_historia.item()
    if problem == "P002":
        assert x.typowe_rej.item() == x.rejestracje.item()
    else:
        assert x.ostatnia.item() == x.srednia_3.item() == 0
    z = x[["teryt", "rok", "rok_y"]]
    # Zmiana numeru lub włączenie do innej gminy. Obca jednostka nie dziedziczy y.
    zmiana = p.copy()
    zmiana.loc[zmiana.rok == 2023, "teryt"] = "9999992"
    assert rozlicz(problem, z, zmiana).powod.item() == "brak kodu w Y"
    assert rozlicz(problem, z, pierwszy).y.isna().all()
    assert rozlicz(problem, z, p[p.rok != 2022]).powod.item() == "brak kodu w Y−1"
    pole = "rejestracje" if problem == "P002" else "przedsiebiorcy"
    p[pole] = p[pole].astype(float)
    p.loc[p.rok == 2023, pole] = np.nan
    wynik = rozlicz(problem, z, p)
    assert wynik.y.isna().all() and wynik.powod.item() == "brak pomiaru celu"
    p.loc[p.rok == 2023, pole] = 0
    p.loc[p.rok == 2023, "powierzchnia_ha"] *= 2
    wynik = rozlicz(problem, z, p)
    assert wynik.skok_ha.item() and wynik.y.notna().all()
    for powod in ["połączenie", "likwidacja", "nieporównywalna zmiana granic"]:
        wynik = rozlicz(problem, z, p, {TURAWA: powod})
        assert wynik.powod.item() == powod and wynik.y.isna().all()


def test_budzet_bez_dobierania():
    z = pd.DataFrame(dict(teryt=range(20), rok_y=2023, B_las_bez=np.arange(20)/20,
                          wielkosc=["mała"] * 10 + ["duża"] * 10))
    lista = lista_krajowa(z)
    wynik = ocen_liste(lista.assign(y=[0]*18 + [1, np.nan]))
    assert wynik["k"] == 2 and wynik["rozliczone"] == wynik["braki"] == 1
    assert wynik["tp"] == wynik["precision"] == 1
    assert wynik["losowo"] == pytest.approx(1/19)
    assert wynik["warstwowo"] == pytest.approx(1/9)
    with pytest.raises(ValueError):
        ocen_liste(lista.iloc[:-1].assign(y=1))
    with pytest.raises(ValueError):
        lista_krajowa(z.assign(y=1))


def test_blokada_roku(panel):
    for rok in (2024, 2025):
        with pytest.raises(ValueError):
            d2.wczytaj(rok)
        with pytest.raises(ValueError):
            wejscia("P002", panel, rok)


def test_wydane_listy_i_rejestr(panel):
    katalog = TUTAJ / "results"
    lista = pd.read_csv(katalog / "prognozy.csv", dtype={"teryt": "string"})
    braki = pd.read_csv(katalog / "braki.csv", dtype={"teryt": "string"})
    top = pd.read_csv(katalog / "top10.csv", index_col="rok_y")
    assert len(lista) == 9909 and "y" not in lista
    assert len(braki) == 3 * 74
    assert top.k.sum() == 988 and top.rozliczone.sum() == 983 and top.tp.sum() == 153
    for rok, z in lista.groupby("rok_y"):
        assert set(z.teryt) == set(panel.loc[panel.rok == rok - 2, "teryt"])
        assert z.miejsce.equals(lista_krajowa(z).miejsce)
        for problem in CECHY:
            d = rozlicz(problem, z, panel)
            rejestr = braki[(braki.rok_y == rok) & (braki.problem == problem)]
            assert d.set_index("teryt").powod.dropna().to_dict() == dict(
                zip(rejestr.teryt, rejestr.powod))
            if problem == "P003":
                for nazwa, wartosc in ocen_liste(d).items():
                    assert top.at[rok, nazwa] == pytest.approx(wartosc)
                assert (d.B_las_bez.ge(0.80) == d.alarm).all()
