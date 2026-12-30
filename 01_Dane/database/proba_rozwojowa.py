"""Próbny import danych rozwojowych do PostgreSQL uruchamiany przez make sql.

W środowisku rozwojowym pod ścieżką wydania znajduje się panel z lat
2012–2023. Korzystamy z tego samego importera co dla pełnego zbioru,
ale w osobnej bazie postgres-proba. Po wycofaniu transakcji sprawdzamy,
czy tabela tymczasowa rzeczywiście zniknęła.
"""

import json

import psycopg

from import_gus import RELEASE, import_panel

# W pełnym panelu są też lata 2024 i 2025. Sprawdzamy manifest przed
# otwarciem połączenia, żeby wykryć uruchomienie w niewłaściwym środowisku.
if json.loads((RELEASE / "manifest.json").read_text()).get("lata") != list(range(2012, 2024)):
    raise SystemExit("Użyj make sql w środowisku rozwojowym.")

with psycopg.connect(autocommit=True) as conn:
    with conn.transaction(force_rollback=True):
        # pg_temp to prywatny schemat tej sesji. Ustawienie SET LOCAL
        # obowiązuje wyłącznie do końca bieżącej transakcji.
        conn.execute("SET LOCAL search_path TO pg_temp")
        if not import_panel(conn):
            raise ValueError("Oczekuję nowej tabeli tymczasowej.")
        # Importer już porównał eksport z CSV. Dodatkowo sprawdzamy
        # liczbę par gmina–rok i najnowszy rocznik w tabeli.
        n, rok = conn.execute("SELECT count(*), max(rok) FROM gus_bdl_v1").fetchone()
        if (n, rok) != (29734, 2023):
            raise ValueError("Niezgodne pokrycie w PostgreSQL.")

    # Jesteśmy już poza transakcją, ale nadal w tym samym połączeniu.
    # Gdy tabela zniknęła, to_regclass zwraca SQL NULL, czyli w Pythonie None.
    if conn.execute("SELECT to_regclass('pg_temp.gus_bdl_v1')").fetchone()[0]:
        raise ValueError("Pozostała tabela próbna.")
print(f"PostgreSQL i CSV zgodne, {n} wierszy do {rok}. Wycofałem transakcję.")
