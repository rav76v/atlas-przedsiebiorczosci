# PostgreSQL jako usługa

Baza `atlas_jdg` działa we własnym kontenerze. Jej pliki znajdują się w wolumenie `atlas-jdg_pgdata`. Wolumen pozwala ponownie uruchomić kontener z tym samym klastrem. Kopia zapasowa będzie potrzebna także na wypadek utraty samego wolumenu.

Przy domyślnych ustawieniach otwieram konsolę SQL z katalogu głównego projektu.

```sh
docker compose -p atlas-jdg -f compose.yaml exec postgres psql -U atlas_jdg -d atlas_jdg
```

W konsoli sprawdzam nazwę bazy oraz liczbę tabel widocznych w schemacie `public`. Każde polecenie `SELECT` odczytuje jedną informację.

```sql
SELECT current_database();
SELECT count(*) FROM pg_tables WHERE schemaname = 'public';
```

Po pierwszej konfiguracji oczekuję nazwy `atlas_jdg` i wyniku `0`. Wynik zerowy oznacza, że mam działające połączenie z pustym schematem. Po utworzeniu tabel ta liczba będzie już inna. Konsolę zamykam przez `\q`.

W kontenerze Jupyter mogę użyć `psycopg.connect()` lub `create_engine("postgresql+psycopg://")`. Oba sposoby wykorzystują parametry przekazane przez Compose. Przy pierwszym uruchomieniu PostgreSQL zapisuje ustawienia użytkownika w klastrze. Zmiana samego pliku `.env` po inicjalizacji może prowadzić do rozbieżności z hasłem zapisanym w bazie.

## Dlaczego dwa adresy?

W kontenerze Jupyter adres `127.0.0.1` prowadzi do tego samego kontenera. Do bazy łączę się więc przez nazwę usługi `postgres` na porcie 5432. Klient uruchomiony na komputerze korzysta z lokalnego portu 55433. [Instrukcja uruchomienia](../README.md) opisuje oba połączenia.
