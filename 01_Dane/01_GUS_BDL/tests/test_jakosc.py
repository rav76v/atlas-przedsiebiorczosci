"""Błędy w małych kopiach i kontrola czasu bez korzystania z testu końcowego."""

import sys
from pathlib import Path
from zipfile import ZipFile

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from jakosc import raport, sprawdz_czas, wczytaj, wymagaj
from rozwoj import filtruj


@pytest.fixture(scope="module")
def panel():
    return wczytaj()


def test_wydanie(panel):
    assert panel.rok.max() == 2023 and len(panel) == 29734
    assert panel.teryt.str.startswith("0").any()
    r = raport(panel)
    wymagaj(r)
    assert set(r.wynik) == {"OK", "WARNING", "INFO"}
    assert r.set_index("kontrola").loc["Sekcje", "liczba"] == 84
    assert r.loc[r.wynik == "WARNING", "przyklady"].str.len().min() > 0
    with pytest.raises(ValueError, match="Pokrycie"):
        wymagaj(raport(panel.iloc[1:]))


@pytest.mark.parametrize("zmien,nazwa", [
    (lambda d: pd.concat([d, d]), "Klucz"),
    (lambda d: d.assign(teryt="201011"), "TERYT"),
    (lambda d: d.assign(teryt=d.teryt.astype(int)), "Typy"),
    (lambda d: d.assign(powiat_kod="9911"), "TERYT"),
    (lambda d: d.drop(columns="rok"), "Schemat"),
    (lambda d: d.assign(rejestracje=-1), "Zakres"),
    (lambda d: d.assign(rejestracje=1.5), "Zakres"),
    (lambda d: d.assign(bezrobotni=float("nan")), "Kompletność"),
    (lambda d: d.assign(rok=2024), "Czas"),
    (lambda d: d.assign(powierzchnia_ha=0), "Mianowniki"),
    (lambda d: d.assign(saldo_rejestracji=d.saldo_rejestracji + 1), "saldo_rejestracji"),
    (lambda d: d.assign(zmiana_stanu=1), "zmiana_stanu"),
])
def test_zatrzymanie(panel, zmien, nazwa):
    r = raport(zmien(panel.head(12).copy()), pelny=False)
    assert nazwa in set(r.loc[r.decyzja == "STOP", "kontrola"])
    with pytest.raises(ValueError, match="ERROR"):
        wymagaj(r)


def test_czas():
    tr = pd.DataFrame(dict(rok=[2019], rok_y=[2021]))
    x = pd.DataFrame(dict(rok=[2021], rok_y=[2023]))
    sprawdz_czas(tr, x, 2023)
    for t, w in [(x, x), (tr, x.assign(y=1)), (tr, x.assign(rok=2022))]:
        with pytest.raises(ValueError, match="ERROR"):
            sprawdz_czas(t, w, 2023)


def test_izolacja_archiwum(tmp_path):
    zrodlo, cel = tmp_path / "we.zip", tmp_path / "wy.zip"
    naglowek = b'Kod;"Rok";b;c;d;e\n'
    wiersz = b'01;"2023";1;2;3;4\n'
    with ZipFile(zrodlo, "w") as z:
        z.writestr("a", naglowek + wiersz + b'02;"2024";x;x;x;x\n')
    filtruj(zrodlo, cel)
    with ZipFile(cel) as z:
        assert z.read("a") == naglowek + wiersz


def test_montowanie_rozwojowe():
    from jakosc import PANEL

    # Sprawdzam rzeczywiste montowania tylko w wariancie Make/Compose.
    if Path("/workspace/raporty").is_dir():
        assert not (PANEL.parents[2] / "raw").exists()
        assert not (PANEL.parents[2] / "notebooks/robocze/bdl-v1/panel.csv").exists()
        assert {p.name for p in PANEL.parent.iterdir()} == {"manifest.json", "panel.csv"}
