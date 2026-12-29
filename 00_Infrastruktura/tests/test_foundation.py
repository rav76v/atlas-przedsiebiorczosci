"""Sprawdzam, czy środowisko Atlasu jest gotowe do pracy z notebookami.

Z katalogu głównego projektu uruchamiam polecenie make test-infra.
Po uruchomieniu usług i sprawdzeniu zależności pakietów (pip check)
pytest wykonuje w kontenerze JupyterLab obie funkcje o nazwach
zaczynających się od test_.

Pierwszy test sprawdza import bibliotek, a drugi połączenie z PostgreSQL.
Do tych testów nie trzeba jeszcze wczytywać danych GUS.
"""

from sqlalchemy import create_engine, text


def test_course_environment():
    from importlib import import_module

    # Używamy nazw z instrukcji import. Na przykład pakiet scikit-learn
    # instalujemy pod pełną nazwą, ale w Pythonie importujemy go jako sklearn.
    for module in ("numpy", "pandas", "matplotlib", "seaborn", "scipy", "sklearn",
                   "jupyterlab", "sqlalchemy", "psycopg", "pytest"):
        # import_module("pandas") działa tu podobnie do import pandas.
        # Jeśli import się nie uda, wyjątek przerwie test i pytest pokaże błąd.
        import_module(module)


def test_postgres_connection():
    import os

    # SQLAlchemy korzysta ze sterownika psycopg. Adres bazy, port, nazwę bazy,
    # użytkownika i hasło sterownik odczytuje ze zmiennych przekazanych przez Compose.
    engine = create_engine("postgresql+psycopg://")

    # Dopiero connect() nawiązuje połączenie. Po wyjściu z bloku with
    # połączenie wraca do puli, którą zarządza SQLAlchemy.
    with engine.connect() as conn:
        # text() przygotowuje zapytanie SQL, a scalar() zwraca jedną wartość.
        # Porównujemy nazwę bazy podaną przez serwer z nazwą z konfiguracji.
        assert conn.scalar(text("select current_database()")) == os.environ["PGDATABASE"]

        # SELECT 1 powinno zwrócić liczbę 1. Zapytanie działa nawet w bazie bez tabel.
        assert conn.scalar(text("select 1")) == 1

    # Po teście zamykamy połączenia, które pozostały w puli.
    engine.dispose()
