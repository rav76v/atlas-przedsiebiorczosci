"""Szybka kontrola segmentów z 2024 r. bez ponownego trenowania modeli.

Sprawdzamy sumę kontrolną pliku, przypisania i nazwy profili. Następnie
wyszukujemy gminy podobne do Karpacza. W wariancie A wystarczą do tego
udziały branżowe obliczone bezpośrednio z panelu.
"""

import hashlib
import sys
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from badanie import WYNIK, wczytaj
from segmentacja import NAZWY, cechy, podobne, przeksztalc


@pytest.fixture(scope="module")
def segmenty():
    tabela = pd.read_csv(WYNIK, dtype={"teryt": "string"}).set_index("teryt")
    assert tabela.index.is_unique
    return tabela


def test_pokrycie_i_nazwy(segmenty):
    # Suma kontrolna wykryje również zmianę kodowania lub kolejności wierszy pliku.
    assert hashlib.sha256(WYNIK.read_bytes()).hexdigest() == (
        "c4c8a7d8a7b9d0d934be01f977677c017ceb97da300345ed9f75f41ca2f38395"
    )
    assert len(segmenty) == 2477 and segmenty.rok.eq(2024).all()
    assert segmenty.index.str.fullmatch(r"[0-9]{6}[123]").all()
    # W B brak pełnej historii dla 73 gmin. Flaga dostępności musi odpowiadać obecności kodu.
    for wariant, liczba in [("A", 2477), ("B", 2404), ("C", 2477)]:
        kody = segmenty[wariant]
        assert kody.notna().sum() == liczba
        assert kody.notna().equals(segmenty["dostepny_" + wariant])
        assert kody.dropna().isin(NAZWY).all()
        assert kody.map(NAZWY).equals(segmenty["profil_" + wariant])
    assert segmenty.A.value_counts().to_dict() == {"A1": 1081, "A2": 1355, "A3": 41}


def test_podobienstwo_karpacza(segmenty):
    # W wariancie A miarą są odległości między udziałami, bez skalowania i centroidów.
    x = przeksztalc(cechy(wczytaj(), 2024, "A"), "A")
    assert x.index.equals(segmenty.index)
    # Do wyszukania sąsiadów wystarcza macierz X, dlatego nie tworzymy tu modelu K-Means.
    podzialy = {"A": SimpleNamespace(X=x)}
    wynik = podobne("0206011", "A", podzialy, segmenty)
    assert list(wynik.gmina[:2]) == ["Karpacz", "Zakopane"]
    assert len(wynik) == 6 and wynik.index.is_unique
    assert wynik.odleglosc.iloc[0] == 0 and wynik.odleglosc.is_monotonic_increasing
    # Usunięcie początkowego zera zmienia identyfikator. Taki kod powinien zostać odrzucony.
    with pytest.raises(ValueError, match="Nieznany TERYT"):
        podobne("206011", "A", podzialy, segmenty)
