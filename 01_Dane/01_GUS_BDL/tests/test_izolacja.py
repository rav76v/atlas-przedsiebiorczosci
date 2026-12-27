"""Warunki dla profilu rozwojowego. Zwykły Jupyter ma inny zakres danych."""

import hashlib
import json
import os
from pathlib import Path

import pytest

ROOT = Path("/workspace")
GUS = ROOT / "01_Dane/01_GUS_BDL"


@pytest.mark.skipif(not (ROOT / "raporty").is_dir(), reason="Tylko w profilu rozwojowym")
def test_widocznosc_danych():
    panel = GUS / "processed/bdl-v1/panel.csv"
    manifest = json.loads(panel.with_name("manifest.json").read_bytes())
    assert manifest["lata"] == list(range(2012, 2024))
    assert manifest["wiersze"] == 29_734
    assert hashlib.sha256(panel.read_bytes()).hexdigest() == manifest["panel_sha256"]
    assert os.statvfs(panel).f_flag & os.ST_RDONLY
    assert {p.name for p in (GUS / "notebooks").iterdir()} == {
        "08_Walidacja_jakosci_danych.ipynb"
    }
    for path in (GUS / "raw", GUS / "work", ROOT / "00_Infrastruktura",
                 ROOT / "03_Problemy_biznesowe/wspolne/ocena_2025",
                 ROOT / "03_Problemy_biznesowe/wspolne/zamrozenie",
                 ROOT / "02_Analiza_gospodarki/07_Segmentacja_gospodarcza",
                 ROOT / "modele_lokalne", ROOT / "_KURS_DS", ROOT / ".env"):
        assert not path.exists(), path
    assert "JUPYTER_TOKEN" not in os.environ
    assert os.environ.get("PGHOST") != "postgres"
