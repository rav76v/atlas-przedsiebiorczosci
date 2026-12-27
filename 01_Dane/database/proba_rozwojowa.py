"""Porównuję z PostgreSQL wyłącznie wycinek rozwojowy, bez trwałego zapisu."""

import json

import psycopg

from import_gus import RELEASE, import_panel

if json.loads((RELEASE / "manifest.json").read_text()).get("lata") != list(range(2012, 2024)):
    raise SystemExit("Użyj make sql w środowisku rozwojowym.")
with psycopg.connect(autocommit=True) as conn:
    with conn.transaction(force_rollback=True):
        conn.execute("SET LOCAL search_path TO pg_temp")
        if not import_panel(conn):
            raise ValueError("Oczekuję nowej tabeli tymczasowej.")
        n, rok = conn.execute("SELECT count(*), max(rok) FROM gus_bdl_v1").fetchone()
        if (n, rok) != (29734, 2023):
            raise ValueError("Niezgodne pokrycie w PostgreSQL.")
    if conn.execute("SELECT to_regclass('pg_temp.gus_bdl_v1')").fetchone()[0]:
        raise ValueError("Pozostała tabela próbna.")
print(f"PostgreSQL i CSV zgodne, {n} wierszy do {rok}. Wycofałem transakcję.")
