"""Sprawdzamy, do jakich danych ma dostęp kontener rozwojowy.

W tym środowisku analizujemy lata 2012–2023. Gdyby z kontenera można było
otworzyć pełny panel lub wyniki testu końcowego, łatwo byłoby przypadkowo
użyć informacji z przyszłości. Dlatego sprawdzamy także katalogi i pliki,
które powinny pozostać poza zasięgiem tego kontenera.

Polecenie make test-jakosc uruchamia test w profilu rozwojowym Docker Compose.
"""

import hashlib
import json
import os
from pathlib import Path

import pytest

ROOT = Path("/workspace")
GUS = ROOT / "01_Dane/01_GUS_BDL"


# Po obecności katalogu /workspace/raporty rozpoznajemy profil rozwojowy.
# Poza tym profilem pytest oznaczy test jako pominięty.
@pytest.mark.skipif(not (ROOT / "raporty").is_dir(), reason="Tylko w profilu rozwojowym")
def test_widocznosc_danych():
    panel = GUS / "processed/bdl-v1/panel.csv"
    manifest = json.loads(panel.with_name("manifest.json").read_bytes())

    # Najpierw sprawdzamy opis wycinka w manifeście, a potem zgodność
    # zawartości pliku CSV z sumą kontrolną zapisaną w tym manifeście.
    assert manifest["lata"] == list(range(2012, 2024))
    assert manifest["wiersze"] == 29_734
    assert hashlib.sha256(panel.read_bytes()).hexdigest() == manifest["panel_sha256"]

    # ST_RDONLY oznacza system plików zamontowany tylko do odczytu.
    # Sprawdzamy ustawienie bez próby nadpisania panelu.
    assert os.statvfs(panel).f_flag & os.ST_RDONLY

    # Spośród notebooków GUS udostępniamy tu wyłącznie kontrolę jakości.
    # Równość zbiorów wykryje też każdy dodatkowy plik w tym katalogu.
    assert {p.name for p in (GUS / "notebooks").iterdir()} == {
        "08_Walidacja_jakosci_danych.ipynb"
    }

    # Sprawdzamy m.in. surowe dane, segmentację opisową z 2024 r.
    # i wyniki testu z 2025 r. Przy błędzie assert pokaże konkretną ścieżkę.
    for path in (GUS / "raw", GUS / "work", ROOT / "00_Infrastruktura",
                 ROOT / "03_Problemy_biznesowe/wspolne/ocena_2025",
                 ROOT / "03_Problemy_biznesowe/wspolne/zamrozenie",
                 ROOT / "02_Analiza_gospodarki/07_Segmentacja_gospodarcza",
                 ROOT / "modele_lokalne", ROOT / "_KURS_DS", ROOT / ".env"):
        assert not path.exists(), path

    # Do tej pracy zbędny jest token JupyterLab. Połączenie z bazą nie może
    # wskazywać usługi postgres używanej w podstawowym środowisku.
    assert "JUPYTER_TOKEN" not in os.environ
    assert os.environ.get("PGHOST") != "postgres"
