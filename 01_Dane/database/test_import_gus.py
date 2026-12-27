"""Sprawdzam rzeczywisty import w prywatnym schemacie tymczasowym połączenia."""

import psycopg
import pytest

import import_gus


def test_import_and_retry():
    with psycopg.connect(autocommit=True) as conn:
        with pytest.raises(ValueError, match="Otwórz transakcję"):
            import_gus.import_panel(conn)
        with conn.transaction(force_rollback=True):
            # Nawet gdy w public istnieje już właściwy panel, test widzi
            # tylko swoje tabele. Po próbie PostgreSQL wycofa wszystkie zmiany.
            conn.execute("SET LOCAL search_path TO pg_temp")
            assert import_gus.import_panel(conn) is True
            assert import_gus.import_panel(conn) is False
            assert conn.execute("SELECT count(*) FROM gus_bdl_v1").fetchone() == (34690,)

            row = conn.execute(
                """
                SELECT woj_kod, powiat_kod, przedsiebiorcy, "stan_B", "rej_F", zmiana_stanu
                FROM gus_bdl_v1 WHERE teryt = '0201011' AND rok = 2012
                """
            ).fetchone()
            assert row == ("02", "0201", 2773, 0, None, None)

            # Zmieniam jedną liczbę w kopii testowej. Sama liczba wierszy
            # pozostałaby poprawna, a suma kontrolna musi wykryć różnicę.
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
    # Symuluję uszkodzony nagłówek już po kontroli pliku. PostgreSQL ma odrzucić
    # dane i wycofać także samo CREATE TABLE wykonane przed poleceniem COPY.
    data = import_gus.read_panel().replace(b"teryt,rok,", b"rok,teryt,", 1)
    monkeypatch.setattr(import_gus, "read_panel", lambda: data)
    with psycopg.connect(autocommit=True) as conn:
        conn.execute("SET search_path TO pg_temp")
        with pytest.raises(psycopg.errors.BadCopyFileFormat), conn.transaction():
            import_gus.import_panel(conn)
        assert conn.execute("SELECT to_regclass('gus_bdl_v1')").fetchone() == (None,)
