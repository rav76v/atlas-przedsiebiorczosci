"""Sprawdzamy, czy kontrola jakości wykrywa błędy przed modelowaniem.

Punktem wyjścia jest panel z lat 2012–2023. Najpierw sprawdzamy poprawne
dane, a potem celowo zmieniamy małe kopie tabeli. Dla każdej zmiany wiemy,
która reguła powinna zatrzymać obliczenia. Oryginalny plik pozostaje bez zmian.

Osobno sprawdzamy kolejność lat w prognozie i filtrowanie archiwum GUS.
Testy z tego pliku uruchamia polecenie make test-jakosc.
"""

import sys
from pathlib import Path
from zipfile import ZipFile

import pandas as pd
import pytest

# Moduły kontroli jakości i filtrowania danych są w sąsiednim katalogu src.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from jakosc import raport, sprawdz_czas, wczytaj, wymagaj
from rozwoj import filtruj


# Pytest wczyta panel raz dla tego pliku i przekaże go do funkcji,
# które mają argument o nazwie panel.
@pytest.fixture(scope="module")
def panel():
    return wczytaj()


def test_wydanie(panel):
    assert panel.rok.max() == 2023 and len(panel) == 29734
    assert panel.teryt.str.startswith("0").any()
    r = raport(panel)
    # wymagaj() przerywa obliczenia przy błędzie krytycznym.
    # Ostrzeżenia są dopuszczalne, jeśli dotyczą znanych ograniczeń danych.
    wymagaj(r)
    assert set(r.wynik) == {"OK", "WARNING", "INFO"}

    # W 84 wierszach suma branż różni się od stanu ogółem.
    # Liczba 84 dotyczy wyłącznie danych rozwojowych z lat 2012–2023.
    assert r.set_index("kontrola").loc["Sekcje", "liczba"] == 84
    assert r.loc[r.wynik == "WARNING", "przyklady"].str.len().min() > 0

    # Pomijamy pierwszy wiersz. Test przechodzi, gdy kontrola pokrycia
    # zgłosi oczekiwany wyjątek po utracie jednej obserwacji.
    with pytest.raises(ValueError, match="Pokrycie"):
        wymagaj(raport(panel.iloc[1:]))


# Każda para poniżej to sposób zmiany danych i nazwa oczekiwanej kontroli.
# Pytest wykona ten sam test 12 razy. Na przykład pd.concat([d, d])
# powiela wiersze, więc powinna zareagować kontrola klucza gmina–rok.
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
    # Zmieniamy kopię pierwszych 12 wierszy. Ustawienie pelny=False wyłącza
    # sprawdzanie liczby gmin w roku, bo celowo pracujemy na małej próbce.
    r = raport(zmien(panel.head(12).copy()), pelny=False)
    # Sprawdzamy zarówno nazwę reguły, jak i to, czy błąd zatrzyma obliczenia.
    assert nazwa in set(r.loc[r.decyzja == "STOP", "kontrola"])
    with pytest.raises(ValueError, match="ERROR"):
        wymagaj(r)


def test_czas():
    # rok to rok danych wejściowych, a rok_y to rok prognozowanego wyniku.
    # Symulujemy trening na parze 2019 → 2021 oraz prognozę na 2023 r.
    # z danymi z 2021 r. Sprawdzamy wyłącznie daty, bez trenowania modelu.
    tr = pd.DataFrame(dict(rok=[2019], rok_y=[2021]))
    x = pd.DataFrame(dict(rok=[2021], rok_y=[2023]))
    sprawdz_czas(tr, x, 2023)

    # W kolejnych próbach do treningu trafia rok prognozy, w danych wejściowych
    # pojawia się odpowiedź y albo podajemy dane z 2022 r. zamiast z 2021 r.
    # Każda z tych trzech sytuacji powinna wywołać wyjątek.
    for t, w in [(x, x), (tr, x.assign(y=1)), (tr, x.assign(rok=2022))]:
        with pytest.raises(ValueError, match="ERROR"):
            sprawdz_czas(t, w, 2023)


def test_izolacja_archiwum(tmp_path):
    # tmp_path to osobny katalog tymczasowy przygotowany przez pytest.
    # Umieszczamy w nim małe archiwum z dwoma rocznikami zamiast pobierać dane.
    zrodlo, cel = tmp_path / "we.zip", tmp_path / "wy.zip"
    naglowek = b'Kod;"Rok";b;c;d;e\n'
    wiersz = b'01;"2023";1;2;3;4\n'
    with ZipFile(zrodlo, "w") as z:
        z.writestr("a", naglowek + wiersz + b'02;"2024";x;x;x;x\n')

    # Po filtrowaniu mają zostać wyłącznie nagłówek i wiersz z 2023 r.
    filtruj(zrodlo, cel)
    with ZipFile(cel) as z:
        assert z.read("a") == naglowek + wiersz


def test_montowanie_rozwojowe():
    from jakosc import PANEL

    # W katalogu danych mają być tylko wycinek i manifest. Pełny panel
    # mógłby być dostępny także w plikach roboczych po wykonaniu notebooków.
    if Path("/workspace/raporty").is_dir():
        assert not (PANEL.parents[2] / "raw").exists()
        assert not (PANEL.parents[2] / "notebooks/robocze/bdl-v1/panel.csv").exists()
        assert {p.name for p in PANEL.parent.iterdir()} == {"manifest.json", "panel.csv"}
