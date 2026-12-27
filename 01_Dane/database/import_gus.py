"""Wczytuję wydanie bdl-v1 do PostgreSQL i sprawdzam zgodność z plikiem CSV."""

import argparse
import hashlib
import json
from pathlib import Path

import psycopg

HERE = Path(__file__).resolve().parent
RELEASE = HERE.parent / "01_GUS_BDL" / "processed" / "bdl-v1"
SCHEMA = HERE / "gus_bdl_v1.sql"


def read_panel():
    """Sprawdzam tę samą zawartość, którą przekażę do COPY."""
    manifest = json.loads((RELEASE / "manifest.json").read_bytes())
    data = (RELEASE / "panel.csv").read_bytes()
    if hashlib.sha256(data).hexdigest() != manifest["panel_sha256"]:
        raise ValueError("Suma SHA-256 pliku panel.csv różni się od sumy w manifeście.")
    return data


def verify_panel(conn, data):
    """Porównuję z CSV wszystkie kolumny oraz wiersze ułożone jak w wydaniu."""
    # PostgreSQL nie gwarantuje kolejności wierszy bez ORDER BY.
    # W CSV najpierw zmienia się kod gminy, a po całym roczniku rok.
    query = """
        COPY (SELECT * FROM gus_bdl_v1 ORDER BY rok, teryt COLLATE "C")
        TO STDOUT WITH (FORMAT CSV, HEADER, ENCODING 'UTF8')
    """
    digest = hashlib.sha256()
    with conn.cursor().copy(query) as export:
        for block in export:
            digest.update(block)
    if digest.digest() != hashlib.sha256(data).digest():
        raise ValueError(
            "Zawartość tabeli różni się od panel.csv. Przerywam bez nadpisywania danych."
        )


def import_panel(conn):
    """Tworzę tabelę w bieżącym schemacie lub sprawdzam poprzedni import.

    Wywołujący otwiera transakcję i decyduje o jej zatwierdzeniu.
    Zwracam True, jeśli w tej transakcji utworzyłem nową tabelę.
    """
    if conn.autocommit and conn.info.transaction_status == psycopg.pq.TransactionStatus.IDLE:
        raise ValueError("Otwórz transakcję przed importem, aby móc wycofać cały zapis.")
    data = read_panel()
    # Dwa jednoczesne uruchomienia muszą po kolei sprawdzić istnienie tabeli.
    # PostgreSQL zwolni blokadę po zatwierdzeniu lub wycofaniu transakcji.
    conn.execute("SELECT pg_advisory_xact_lock(hashtext('atlas.gus_bdl_v1'))")
    created = conn.execute("SELECT to_regclass('gus_bdl_v1') IS NULL").fetchone()[0]
    if created:
        conn.execute(SCHEMA.read_text(encoding="utf-8"))
        # HEADER MATCH sprawdza każdą nazwę i pozycję w nagłówku.
        # Puste pole CSV poza cudzysłowem zostanie wczytane jako SQL NULL.
        with conn.cursor().copy(
            "COPY gus_bdl_v1 FROM STDIN WITH (FORMAT CSV, HEADER MATCH, ENCODING 'UTF8')"
        ) as copy:
            copy.write(data)
    else:
        # Podczas porównania inne sesje mogą czytać tabelę, ale muszą
        # zaczekać z zapisem do zakończenia tej transakcji.
        conn.execute("LOCK TABLE gus_bdl_v1 IN SHARE MODE")
    verify_panel(conn, data)
    return created


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--zapisz", action="store_true", help="Zatwierdź pierwszy poprawny import w bazie."
    )
    args = parser.parse_args()
    with psycopg.connect(autocommit=True) as conn:
        with conn.transaction(force_rollback=not args.zapisz):
            conn.execute("SET LOCAL search_path TO public, pg_temp")
            created = import_panel(conn)
            count = conn.execute("SELECT count(*) FROM gus_bdl_v1").fetchone()[0]

    print(f"Sprawdziłem {count} wierszy. Eksport z PostgreSQL jest identyczny z panel.csv.")
    if not created:
        print("Tabela public.gus_bdl_v1 już zawiera to wydanie. Pominąłem ponowny zapis.")
    elif args.zapisz:
        print("Zapisałem tabelę public.gus_bdl_v1.")
    else:
        print("Wycofałem próbę. Aby utrwalić wynik, uruchom polecenie z opcją --zapisz.")


if __name__ == "__main__":
    main()
