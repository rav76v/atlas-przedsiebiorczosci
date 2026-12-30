"""Sprawdzamy pełny panel GUS za lata 2012–2025 przed rozpoczęciem analizy.

Najpierw porównujemy plik z zapisem w manifeście wydania bdl-v1. Następnie
wczytujemy dane w Pandas i sprawdzamy, czy każdą gminę w danym roku opisuje
dokładnie jeden wiersz. Zwracamy też uwagę na zera na początku kodów TERYT.

Ten test jest częścią polecenia make test-dane.
"""

import hashlib
import json
from pathlib import Path

import pandas as pd

RELEASE = Path(__file__).resolve().parents[1] / "processed/bdl-v1"


def test_panel_contract():
    path = RELEASE / "panel.csv"
    manifest = json.loads((RELEASE / "manifest.json").read_bytes())
    # Porównujemy skrót obliczony z całej zawartości CSV z wartością
    # zapisaną w manifeście. Zmiana choćby jednej komórki zmieni skrót.
    with path.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == manifest["panel_sha256"]

    # Kod miasta Bolesławiec to "0201011". Po odczycie jako liczba
    # stracilibyśmy pierwsze zero i połączenie z inną tabelą mogłoby się nie udać.
    frame = pd.read_csv(path, dtype={k: "string" for k in ("teryt", "woj_kod", "powiat_kod")})

    # Sprawdzamy wymiary tabeli oraz opis jej 86 kolumn w manifeście.
    # Na tę liczbę składa się 8 pól opisowych, 75 wskaźników i 3 miary zmiany.
    assert frame.shape == (34690, 86)
    assert (manifest["rows"], manifest["columns"]) == frame.shape
    assert (len(manifest["keys"]), manifest["indicators"], len(manifest["derived"])) == (8, 75, 3)

    # Zbiór lat ujawni zarówno brak całego rocznika, jak i rok spoza zakresu.
    # Górna granica range jest wyłączona, więc ostatnim rokiem jest 2025.
    assert set(frame.rok) == set(range(2012, 2026))

    # Jedna gmina pojawia się w wielu latach. Błędem byłoby powtórzenie
    # tego samego kodu w tym samym roku. any() wykryje choćby jeden duplikat.
    assert not frame.duplicated(["teryt", "rok"]).any()

    # Kod musi mieć siedem cyfr. Ostatnia określa rodzaj gminy.
    # 1 oznacza gminę miejską, 2 wiejską, a 3 miejsko-wiejską.
    assert frame.teryt.str.fullmatch(r"[0-9]{6}[123]").all()

    # Dwie pierwsze cyfry wskazują województwo, a cztery pierwsze powiat.
    assert frame.teryt.str[:2].equals(frame.woj_kod)
    assert frame.teryt.str[:4].equals(frame.powiat_kod)

    # Na znanym przykładzie sprawdzamy, czy początkowe zero przetrwało odczyt.
    assert (frame.teryt == "0201011").any()
