from sqlalchemy import create_engine, text


def test_course_environment():
    from importlib import import_module

    for module in ("numpy", "pandas", "matplotlib", "seaborn", "scipy", "sklearn",
                   "jupyterlab", "sqlalchemy", "psycopg", "pytest"):
        import_module(module)


def test_postgres_connection():
    import os

    # Sterownik odczytuje parametry połączenia ze zmiennych środowiskowych.
    # SELECT 1 pozwala sprawdzić odpowiedź serwera nawet w pustej bazie.
    engine = create_engine("postgresql+psycopg://")
    with engine.connect() as conn:
        assert conn.scalar(text("select current_database()")) == os.environ["PGDATABASE"]
        assert conn.scalar(text("select 1")) == 1
    engine.dispose()
