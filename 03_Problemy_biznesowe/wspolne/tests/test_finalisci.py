"""Granice kwalifikacji i ochrona dopasowania."""

import hashlib
import sys
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from wspolne import wydanie
from wspolne.finalisci import WYNIKI, finalisci, kwalifikuj, tabela


def test_wybrani():
    # Chronię także pozostałe pełne wyniki, z których wyliczam granicę.
    assert hashlib.sha256(WYNIKI.read_bytes()).hexdigest() == (
        "cf0b773f20baff44bfa61c54b4cf6e19b6baf77ebfcd8f143516b1b6f06db0e5"
    )
    assert len(list(tabela())) == 27
    assert finalisci("P001") == ["B_las"]
    assert finalisci("P002") == ["B_las", "C_las", "B_boosting"]
    assert finalisci("P003") == ["B_las_bez"]
    assert next(tabela())["wynik"] == Decimal("22.5726768827939275")


@pytest.mark.parametrize("p,granica,poza", [
    ("P001", "0.51", "0.51000000000001"), ("P003", "0.49", "0.48999999999999"),
])
def test_granica_i_remis(p, granica, poza):
    wyniki = dict.fromkeys(["D", "C", "B"], Decimal(granica))
    wyniki.update(A=Decimal("0.5"), E=Decimal(poza))
    rows = list(kwalifikuj(wyniki, p))
    assert [w["model"] for w in rows if w["finalista"]] == list("ABC")
    assert rows[-2]["powod"] == "poza pierwszą trójką"
    assert rows[-1]["powod"] == "poza 2%"


def test_kontrola_przed_dopasowaniem(monkeypatch, tmp_path):
    h = wydanie.d2.wczytaj(2018)
    h.loc[h.index[0], "ludnosc"] = 0
    monkeypatch.setattr(wydanie, "procedury", lambda *a: pytest.fail("za późno"))
    with pytest.raises(ValueError, match="Mianowniki"):
        wydanie.wydaj("P002", 2020, h, tmp_path)
    assert not list(tmp_path.iterdir())
