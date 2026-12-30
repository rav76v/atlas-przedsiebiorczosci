"""Interakcja Streamlit, z rzeczywistym API i niedostępnym portem."""

from streamlit.testing.v1 import AppTest


def nacisnij(at, etykieta):
    przycisk = next(b for b in at.button if b.label == etykieta)
    przycisk.click().run()
    assert not at.exception


def test_przeplyw_i_awaria(monkeypatch):
    at = AppTest.from_string("""
import streamlit as st
from laboratorium import prognozuj
prognozuj("1609132", st.write)
""", default_timeout=45).run()
    assert not at.exception
    nacisnij(at, "Prognozuj")
    assert not at.error
    wynik = at.session_state["predykcja"]
    assert at.session_state["czas_ms"] > 0
    assert round(wynik["prognozy"]["B_las"], 2) == 75.31
    assert not at.session_state["odslon"] and "y" not in wynik
    assert at.number_input[0].value == 4
    at.number_input[0].set_value(2).run()
    assert not at.exception and not at.session_state["odslon"]
    assert at.session_state["predykcja"] == wynik
    nacisnij(at, "Pokaż rzeczywisty wynik")
    assert at.session_state["odslon"]
    assert any("56" in m.value for m in at.markdown)
    assert at.number_input[0].value == 2
    at.number_input[0].set_value(3).run()
    assert not at.exception and at.session_state["odslon"]
    assert at.session_state["predykcja"] == wynik
    nacisnij(at, "Ukryj pomiar")
    assert not at.session_state["odslon"] and at.session_state["predykcja"] == wynik
    assert not any("Nowe rejestracje · 56" in m.value for m in at.markdown)
    monkeypatch.setenv("API_URL", "http://127.0.0.1:1")
    nacisnij(at, "Prognozuj")
    assert "Nie udało" in at.error[0].value
    assert "predykcja" not in at.session_state
    assert not at.session_state["odslon"]


def test_zmiana_modelu_czysci_prognoze_i_plan():
    at = AppTest.from_string("""
import streamlit as st
from laboratorium import prognozuj
prognozuj("1609132", st.write)
""", default_timeout=45).run()
    nacisnij(at, "Prognozuj")
    at.number_input[0].set_value(0).run()
    assert at.number_input[0].value == 0 and not at.session_state["odslon"]
    nacisnij(at, "Pokaż rzeczywisty wynik")
    at.selectbox[0].select("C_las").run()
    assert not at.exception and not at.number_input
    assert "predykcja" not in at.session_state and not at.session_state["odslon"]
    nacisnij(at, "Prognozuj")
    assert set(at.session_state["predykcja"]["prognozy"]) == {"C_las"}
    assert at.number_input[0].value == 4 and not at.session_state["odslon"]


def test_brak_pomiaru_i_zmiana_zadania():
    at = AppTest.from_string("""
import streamlit as st
from laboratorium import prognozuj
prognozuj("1018012", st.write)
""", default_timeout=45).run()
    assert not at.exception
    nacisnij(at, "Prognozuj")
    assert set(at.session_state["predykcja"]["prognozy"]) == {"B_las", "C_las", "B_boosting"}
    nacisnij(at, "Pokaż rzeczywisty wynik")
    assert any("Brak porównywalnego pomiaru" in w.value for w in at.warning)
    at.segmented_control[0].set_value("P003").run()
    assert not at.exception
    assert "predykcja" not in at.session_state and not at.session_state["odslon"]
    nacisnij(at, "Prognozuj")
    d = at.session_state["predykcja"]
    assert d["problem"] == "P003" and d["prog"] == 0.80
    assert d["top10"] == (d["miejsce"] <= 247)
    assert not at.session_state["odslon"]


def test_odwolanie_do_innej_gminy():
    at = AppTest.from_string("""
from streamlit import query_params, write
from laboratorium import prognozuj
prognozuj(query_params["teryt"], write)
""", default_timeout=45)
    at.query_params["teryt"] = "0201011"
    at.query_params["problem"] = "P001"
    at.run()
    assert not at.exception
    nacisnij(at, "Prognozuj")
    d = at.session_state["predykcja"]
    assert d["problem"] == "P001" and d["teryt"] == "0201011"
    nacisnij(at, "Pokaż rzeczywisty wynik")
    assert at.session_state["odslon"]
    at.query_params["teryt"] = "0201022"
    at.run()
    assert not at.exception
    assert "predykcja" not in at.session_state and not at.session_state["odslon"]
    nacisnij(at, "Prognozuj")
    assert at.session_state["predykcja"]["teryt"] == "0201022"
