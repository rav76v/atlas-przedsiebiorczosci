"""Import panelu gmina–rok do PostgreSQL i porównanie wyniku z plikiem CSV.

Po uruchomieniu z terminala skrypt sprawdza gotowe wydanie bdl-v1.
Jeśli tabeli jeszcze nie ma, tworzy ją, wczytuje dane i porównuje eksport
z plikiem wejściowym. Domyślnie wycofuje całą próbę. Opcja --zapisz pozwala
zachować nową tabelę po pomyślnej kontroli.

Jeśli tabela już istnieje, skrypt sprawdza jej zawartość. W razie różnicy
zgłasza błąd i pozostawia dotychczasowe dane bez zmian.
"""

import argparse
import hashlib
import json
from pathlib import Path

import psycopg

# Ścieżki wyznaczamy względem tego pliku. Skrypt można więc uruchomić
# również z innego katalogu niż ten, w którym znajduje się importer.
HERE = Path(__file__).resolve().parent
RELEASE = HERE.parent / "01_GUS_BDL" / "processed" / "bdl-v1"
SCHEMA = HERE / "gus_bdl_v1.sql"


def read_panel():
    """Odczytujemy CSV i sprawdzamy jego sumę SHA-256 zapisaną w manifeście."""
    # Czytamy plik tylko raz. Do bazy przekażemy dokładnie te bajty,
    # które przeszły kontrolę, bez ponownego otwierania pliku.
    manifest = json.loads((RELEASE / "manifest.json").read_bytes())
    data = (RELEASE / "panel.csv").read_bytes()
    if hashlib.sha256(data).hexdigest() != manifest["panel_sha256"]:
        raise ValueError("Suma SHA-256 pliku panel.csv różni się od sumy w manifeście.")
    return data


def verify_panel(conn, data):
    """Porównujemy eksport całej tabeli z wejściowym CSV, łącznie z nagłówkiem."""
    # PostgreSQL nie gwarantuje kolejności wierszy bez ORDER BY.
    # W CSV najpierw zmienia się kod gminy, a po całym roczniku rok.
    query = """
        COPY (SELECT * FROM gus_bdl_v1 ORDER BY rok, teryt COLLATE "C")
        TO STDOUT WITH (FORMAT CSV, HEADER, ENCODING 'UTF8')
    """
    # COPY ... TO STDOUT przekazuje dane z bazy do Pythona w kolejnych
    # fragmentach. Obliczamy jeden skrót dla całego eksportu bez zapisu na dysk.
    digest = hashlib.sha256()
    with conn.cursor().copy(query) as export:
        for block in export:
            digest.update(block)
    if digest.digest() != hashlib.sha256(data).digest():
        raise ValueError(
            "Zawartość tabeli różni się od panel.csv. Przerywam bez nadpisywania danych."
        )


def import_panel(conn):
    """Tworzymy tabelę lub sprawdzamy dane zapisane przy poprzednim imporcie.

    True oznacza utworzenie tabeli w tej transakcji. False oznacza, że tabela
    już istniała i jej zawartość jest zgodna z CSV. O zatwierdzeniu transakcji
    decyduje kod wywołujący tę funkcję.
    """
    # Przy autocommit bez otwartej transakcji każde polecenie zatwierdziłoby
    # się osobno. Po błędzie COPY mogłaby wówczas pozostać pusta tabela.
    if conn.autocommit and conn.info.transaction_status == psycopg.pq.TransactionStatus.IDLE:
        raise ValueError("Otwórz transakcję przed importem, aby móc wycofać cały zapis.")
    data = read_panel()
    # Dwa jednoczesne uruchomienia muszą po kolei sprawdzić istnienie tabeli.
    # PostgreSQL zwolni blokadę po zatwierdzeniu lub wycofaniu transakcji.
    conn.execute("SELECT pg_advisory_xact_lock(hashtext('atlas.gus_bdl_v1'))")
    # to_regclass zwraca NULL, gdy pod wskazaną nazwą nie ma tabeli.
    # fetchone()[0] pobiera pierwsze pole jedynego wiersza, czyli True lub False.
    created = conn.execute("SELECT to_regclass('gus_bdl_v1') IS NULL").fetchone()[0]
    if created:
        # Najpierw tworzymy pustą tabelę według definicji z gus_bdl_v1.sql.
        # COPY ... FROM STDIN odbiera plik przez połączenie z Pythona.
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
    # Porównujemy dane zarówno po pierwszym imporcie, jak i przy każdej
    # kolejnej próbie. Taka sama liczba wierszy nie wyklucza zmiany wartości.
    verify_panel(conn, data)
    return created


def main():
    """Odczytujemy opcje z terminala i decydujemy, czy utrwalić wynik."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--zapisz", action="store_true", help="Zatwierdź pierwszy poprawny import w bazie."
    )
    args = parser.parse_args()
    # Parametry połączenia psycopg odczytuje ze zmiennych środowiskowych
    # kontenera JupyterLab. Nie wpisujemy tu adresu serwera ani hasła.
    with psycopg.connect(autocommit=True) as conn:
        # Bez --zapisz mamy force_rollback=True, więc wycofujemy także udaną
        # próbę. Błąd w bloku transakcji powoduje wycofanie w obu trybach.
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


# Notebook i testy mogą importować funkcje bez uruchamiania poleceń z main().
if __name__ == "__main__":
    main()
