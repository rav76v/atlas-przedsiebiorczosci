"""Testy importera na rzeczywistej bazie PostgreSQL i pełnym panelu GUS.

Sprawdzamy pierwszy import, ponowne uruchomienie oraz reakcję na zmianę
pojedynczej wartości, powtórzenie klucza i uszkodzenie nagłówka CSV.
Wszystkie operacje na tabelach wykonujemy w schemacie tymczasowym sesji.
Dzięki temu testy można powtarzać także po trwałym imporcie panelu.
"""

import psycopg
import pytest

import import_gus


def test_import_and_retry():
    """Ponowny import sprawdza tabelę bez dopisywania lub nadpisywania wierszy."""
    with psycopg.connect(autocommit=True) as conn:
        # pytest.raises sprawdza, czy wystąpi oczekiwany błąd. W tej próbie
        # celowo wywołujemy importer bez otwarcia wymaganej transakcji.
        with pytest.raises(ValueError, match="Otwórz transakcję"):
            import_gus.import_panel(conn)
        with conn.transaction(force_rollback=True):
            # Nawet gdy w public istnieje już właściwy panel, test widzi
            # tylko swoje tabele. Po próbie PostgreSQL wycofa wszystkie zmiany.
            conn.execute("SET LOCAL search_path TO pg_temp")
            # True oznacza utworzenie tabeli, a False potwierdzenie zgodności
            # istniejącej tabeli. Po dwóch wywołaniach mamy jeden komplet danych.
            assert import_gus.import_panel(conn) is True
            assert import_gus.import_panel(conn) is False
            assert conn.execute("SELECT count(*) FROM gus_bdl_v1").fetchone() == (34690,)

            # Dla Bolesławca sprawdzamy zera na początku kodów oraz różnicę
            # między zerem w sekcji B a brakiem danych o rejestracjach w sekcji F.
            # Zmiana stanu za 2012 r. też jest nieznana, bo panel zaczyna się w 2012 r.
            row = conn.execute(
                """
                SELECT woj_kod, powiat_kod, przedsiebiorcy, "stan_B", "rej_F", zmiana_stanu
                FROM gus_bdl_v1 WHERE teryt = '0201011' AND rok = 2012
                """
            ).fetchone()
            assert row == ("02", "0201", 2773, 0, None, None)

            # Zmieniamy jedną liczbę w kopii testowej. Importer ma wykryć
            # różnicę i pozostawić wpisaną przez nas wartość 1 bez zmian.
            conn.execute(
                "UPDATE gus_bdl_v1 SET przedsiebiorcy = 1 WHERE teryt = '0201011' AND rok = 2012"
            )
            with pytest.raises(ValueError, match="Zawartość tabeli różni się"):
                import_gus.import_panel(conn)
            assert conn.execute(
                "SELECT przedsiebiorcy FROM gus_bdl_v1 WHERE teryt = '0201011' AND rok = 2012"
            ).fetchone() == (1,)

            # Powtórzenie istniejącej pary kod–rok powinno naruszyć klucz główny.
            with pytest.raises(psycopg.errors.UniqueViolation), conn.transaction():
                conn.execute("INSERT INTO gus_bdl_v1 SELECT * FROM gus_bdl_v1 LIMIT 1")


def test_failed_copy_rolls_back_table(monkeypatch):
    """Błąd nagłówka podczas COPY ma wycofać również utworzenie tabeli."""
    # Zamieniamy miejscami dwie nazwy tylko w pamięci, po sprawdzeniu SHA-256.
    # monkeypatch podmienia funkcję na czas testu. Dzięki temu badamy reakcję
    # PostgreSQL na nagłówek, a oryginalny plik na dysku pozostaje bez zmian.
    data = import_gus.read_panel().replace(b"teryt,rok,", b"rok,teryt,", 1)
    monkeypatch.setattr(import_gus, "read_panel", lambda: data)
    with psycopg.connect(autocommit=True) as conn:
        conn.execute("SET search_path TO pg_temp")
        with pytest.raises(psycopg.errors.BadCopyFileFormat), conn.transaction():
            import_gus.import_panel(conn)
        # Po błędzie sprawdzamy, czy nie została nawet pusta tabela.
        assert conn.execute("SELECT to_regclass('gus_bdl_v1')").fetchone() == (None,)
