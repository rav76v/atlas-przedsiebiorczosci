"""Czyszczenie dotyczy tylko rozpoznanych plików po walidacji."""

import importlib.util
from pathlib import Path

import pytest

SKRYPT = Path(__file__).with_name("odtworz.py")
spec = importlib.util.spec_from_file_location("odtworz", SKRYPT)
odtworz = importlib.util.module_from_spec(spec)
spec.loader.exec_module(odtworz)


@pytest.fixture
def przebieg(tmp_path, monkeypatch):
    monkeypatch.setattr(odtworz, "KATALOG", tmp_path)
    folder = tmp_path / "wal-20261228T120000000000-abcdefgh"
    (folder / "2020/P002/C_las").mkdir(parents=True)
    (folder / "2020/P002/C_las/metadata.json").write_text("{}")
    (folder / "rejestr.csv").write_text("rok_y")
    odtworz.zapisz(folder, "train", {})
    return folder


def test_tylko_wlasny_przebieg(przebieg):
    obcy = przebieg.parent / "inne.csv"
    obcy.write_text("zachowaj")
    odtworz.clean()
    assert not przebieg.exists()
    assert obcy.read_text() == "zachowaj"


@pytest.mark.parametrize("plik", ["notatki.md", "rejestr.csv", "2020/P002/C_las/metadata.json"])
def test_chroni_zmiany(przebieg, plik):
    (przebieg / plik).write_text("użytkownik")
    odtworz.clean()
    assert (przebieg / plik).read_text() == "użytkownik"


def test_chroni_dowiazania(przebieg):
    (przebieg / "link").symlink_to(przebieg.parent)
    odtworz.clean()
    assert (przebieg / "rejestr.csv").is_file()
