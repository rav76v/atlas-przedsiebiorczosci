# PostgreSQL w Atlasie

W pierwszym notebooku odczytaliśmy z pliku CSV **34 690 wierszy**. Tymczasem po uruchomieniu PostgreSQL możemy zobaczyć w bazie **0 tabel**. Gdzie się podziały dane?

Nadal są w pliku. Polecenie `make up` uruchamia serwer PostgreSQL i JupyterLab. To my decydujemy, kiedy zaimportować panel do bazy i czy zachować go tam na stałe.

W Atlasie przewidziałem miejsce na dane, które z czasem będą się zmieniać. Gdy gmina opublikuje przetarg, a tydzień później zmieni termin składania ofert, chciałbym móc odtworzyć obie wersje ogłoszenia. W pierwszej wersji projektu zaczynamy od prostszego pytania. Czy po przeniesieniu danych GUS z CSV do PostgreSQL odczytamy dla tej samej gminy i tego samego roku dokładnie te same wartości?

## Jak sprawdzić, co już mamy w bazie?

W terminalu, w katalogu głównym projektu, uruchom środowisko i sprawdź stan usług. Jeżeli obie już działają, wystarczy drugie polecenie.

```sh
make up
make status
```

Gdy przy usłudze `postgres` pojawi się `healthy`, otwórz konsolę PostgreSQL. Poniższe polecenie zakłada domyślne ustawienia z pliku `.env`.

W powłoce Bash zapis `${ATLAS_PROJECT:-atlas}` wybiera nazwę projektu z ustawień terminala. Jeśli jej nie ustawisz, polecenie użyje domyślnej nazwy `atlas`.

```sh
docker compose -p "${ATLAS_PROJECT:-atlas}" -f compose.yaml exec postgres psql -U atlas -d atlas
```

Nazwa `atlas` występuje tu trzy razy. Za pierwszym razem wybieramy projekt Dockera (`-p`), za drugim użytkownika bazy (`-U`), a za trzecim samą bazę (`-d`). Fragment `exec postgres psql` uruchamia program `psql` w działającym kontenerze usługi `postgres`.

**Od tej chwili wpisujemy polecenia w konsoli `psql`.** Zacznijmy od sprawdzenia, z którą bazą się połączyliśmy.

```sql
SELECT current_database();
```

Przy domyślnych ustawieniach zobaczymy `atlas`. Teraz policzmy tabele w schemacie `public`. Schemat pozwala grupować tabele w obrębie jednej bazy. To właśnie w `public` zapisujemy panel GUS na stałe.

```sql
SELECT count(*) FROM pg_tables WHERE schemaname = 'public';
```

W świeżo utworzonej bazie spodziewamy się wyniku `0`. Jeśli są już jakieś tabele, sprawdźmy, czy wśród nich jest nasz panel.

```sql
SELECT to_regclass('public.gus_bdl_v1');
```

Jeśli tabela istnieje, zobaczymy jej nazwę. Puste pole w domyślnym widoku `psql` oznacza tutaj `NULL` – PostgreSQL nie znalazł tabeli o tej nazwie.

## Dlaczego po udanym imporcie tabela może zniknąć?

Przy pierwszym imporcie chcę sprawdzić, czy liczby się zgadzają, a kody gmin zachowały początkowe zera. Mogę wczytać dane, zadać bazie kilka pytań i na końcu wycofać wszystkie zmiany. W SQL taki zestaw operacji wykonujemy w ramach **transakcji**.

| Sposób pracy | Z jakich danych korzystamy? | Co zostaje w bazie po zakończeniu? |
|---|---|---|
| `make sql` | 29 734 wiersze z lat 2012–2023 w osobnej usłudze `postgres-proba` | Próba kończy się wycofaniem zmian. Główna baza pozostaje bez zmian. |
| [Notebook 07](../../01_Dane/01_GUS_BDL/notebooks/07_Import_do_PostgreSQL.ipynb) | Pełny panel zbudowany w notebookach 01–06 | Po porównaniu danych z CSV wycofujemy utworzenie tabeli tymczasowej. |
| [Skrypt importu](../../01_Dane/database/import_gus.py) bez dodatkowych opcji | Gotowy panel z lat 2012–2025 | Przy pierwszym imporcie sprawdzamy dane i wycofujemy zapis. |
| Ten sam skrypt z opcją `--zapisz` | Gotowy panel z lat 2012–2025 | Po pomyślnym imporcie tabela `public.gus_bdl_v1` pozostaje w bazie. |

Jeżeli chcesz wykonać import, wpisz w konsoli `psql` polecenie `\q` i naciśnij Enter. Wrócisz do terminala. W [instrukcji importu danych GUS](../../01_Dane/database/README.md) znajdziesz oba warianty uruchomienia skryptu.

## Wracamy do Bolesławca

Jeśli tabela `public.gus_bdl_v1` jest już w bazie, możemy powtórzyć w SQL ćwiczenie z [pierwszego notebooka](../notebooks/00_Sprawdzenie_srodowiska.ipynb). W konsoli `psql` wpisz całe poniższe zapytanie. Dla czytelności rozłożyłem je na trzy wiersze. Średnik na końcu zamyka zapytanie.

```sql
SELECT gmina, teryt, rok, przedsiebiorcy
FROM public.gus_bdl_v1
WHERE teryt = '0201011' AND rok = 2012;
```

| gmina | teryt | rok | przedsiebiorcy |
|---|---|---:|---:|
| Bolesławiec | `0201011` | 2012 | 2773 |

Wynik możemy porównać z tym, co odczytaliśmy w Pandas. Liczba przedsiębiorców jest taka sama, a kod miasta zachował pierwsze zero. Kod zapisaliśmy w apostrofach, bo w [definicji tabeli](../../01_Dane/database/gus_bdl_v1.sql) ma typ tekstowy. Rok jest liczbą.

Po zakończeniu pracy wpisz `\q`. Zamkniesz konsolę, a serwer PostgreSQL nadal będzie działał.

## Dlaczego do tej samej bazy prowadzą dwa adresy?

| Skąd nawiązujemy połączenie? | Adres przy domyślnych ustawieniach |
|---|---|
| Z programu uruchomionego na komputerze, np. DBeaver | `127.0.0.1:55433` |
| Z notebooka w kontenerze JupyterLab | `postgres:5432` |

W notebooku `127.0.0.1` prowadzi do kontenera, w którym działa Python. Żeby dotrzeć do bazy w drugim kontenerze, używamy nazwy usługi `postgres`. [Docker Compose](../../compose.yaml) przekazuje potrzebne ustawienia do JupyterLab, więc w notebooku możemy połączyć się z bazą bez wpisywania hasła do kodu.

```python
import psycopg

with psycopg.connect() as polaczenie:
    wynik = polaczenie.execute("SELECT current_database()").fetchone()
    print(wynik[0])
```

To samo pytanie zadaliśmy wcześniej w konsoli. Teraz odpowiedź `atlas` powinniśmy zobaczyć pod komórką notebooka. Przykład połączenia za pomocą SQLAlchemy znajdziesz w [teście infrastruktury](../tests/test_foundation.py).

## Co zastaniemy po ponownym uruchomieniu?

PostgreSQL przechowuje pliki bazy w wolumenie Dockera `atlas_pgdata`. Gdy zapiszemy panel na stałe, po `make stop` i kolejnym `make up` możemy od razu wrócić do zapytania o Bolesławiec. Ponowny import będzie zbędny.

Warto pamiętać o dwóch rzeczach. Po pierwsze, przed utratą samego wolumenu chroni nas osobna kopia zapasowa. Po drugie, przy pierwszym uruchomieniu z pustym wolumenem PostgreSQL tworzy bazę i użytkownika według ustawień z `.env`. Późniejsza zmiana hasła w samym pliku nie zmieni hasła zapisanego w bazie.

[Powrót do instrukcji uruchomienia Atlasu](../README.md) · [Dane GUS i import do PostgreSQL](../../01_Dane/database/README.md)
