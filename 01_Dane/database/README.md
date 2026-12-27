# Pierwszy import panelu gmina–rok do PostgreSQL

W [lekcji 07](../01_GUS_BDL/notebooks/07_Import_do_PostgreSQL.ipynb) korzystam z CSV zbudowanego samodzielnie w [lekcjach 01–06](../01_GUS_BDL/notebooks/README.md). Wykonuję `COPY` do tabeli w `pg_temp`, sprawdzam Bolesławiec, porównuję cały eksport i wycofuję transakcję. Ta próba jest oddzielona od schematu `public`. Opisany poniżej importer w terminalu działa niezależnie od notebooków i czyta [referencyjny panel.csv](../01_GUS_BDL/processed/bdl-v1/panel.csv).

## Jak uruchomić próbę

W głównym katalogu projektu uruchamiam obie usługi zgodnie z [instrukcją startu](../../README.md#pierwsze-uruchomienie). Do wykonania próby wystarczy jedno polecenie.

```sh
docker compose -p atlas exec -T jupyter python 01_Dane/database/import_gus.py
```

[Skrypt](import_gus.py) korzysta z połączenia skonfigurowanego w kontenerze Jupyter. Tabela i wiersze powstają w jednej transakcji. Przy pierwszej próbie mogę odczytać wszystkie 34 690 wierszy, po czym PostgreSQL wycofuje utworzenie tabeli i zapis danych. W ten sposób sprawdzam cały proces przed podjęciem decyzji o utrwaleniu wyniku.

## Jak zatwierdzić zapis

Dodanie opcji `--zapisz` zatwierdza poprawny import w bazie projektu. Polecenie wykonuję w terminalu, niezależnie od uruchamiania notebooka.

```sh
docker compose -p atlas exec -T jupyter python 01_Dane/database/import_gus.py --zapisz
```

Po pierwszym zapisie tabela `public.gus_bdl_v1` pozostaje w wolumenie PostgreSQL. Ponowne uruchomienie sprawdza istniejącą tabelę. Przy identycznej zawartości wyświetla potwierdzenie i pomija zapis. Przy różnicy przerywa operację i zachowuje dotychczasowe wiersze. Gdy dwie osoby uruchomią importer jednocześnie, druga transakcja czeka na zakończenie pierwszej. [Konfiguracja serwera i wolumenu](../../00_Infrastruktura/database/README.md)

## Dlaczego jedna tabela

W pierwszej wersji chcę móc porównać każdy wiersz i każdą kolumnę z CSV. Zachowuję kolejność oraz nazwy wszystkich 86 pól. W [definicji tabeli](gus_bdl_v1.sql) można prześledzić ich typy. Skrypt tworzy tabelę automatycznie w czasie pierwszego importu.

| Przykład | Typ w PostgreSQL | Uzasadnienie |
|---|---|---|
| `teryt`, `woj_kod`, `powiat_kod` | `text` | Dla Bolesławca potrzebuję kodów `0201011`, `02` i `0201`. Zera z lewej strony są częścią identyfikatora. |
| `rok` | `smallint` | To liczba całkowita. W tym wydaniu dopuszczam roczniki 2012–2025. |
| `przedsiebiorcy`, `"stan_B"`, `"rej_F"` | `integer` | Liczę osoby lub zdarzenia. W polach z brakami dopuszczam `NULL` i zachowuję zaobserwowane zera. |
| `placa_powiat_zl` i trzy kolumny budżetowe | `numeric(18, 2)` | Dwa miejsca po przecinku pozwalają przechować kwotę co do grosza. |
| `zmiana_stanu`, `saldo_rejestracji`, `roznica_stan_saldo` | `integer` | Różnica może być ujemna. Obliczenie zmiany stanu wymaga poprzedniej obserwacji. |

Klucz główny to para `(teryt, rok)`. Gmina może pojawić się w wielu latach, ale w jednym roczniku chcę ją mieć w tabeli tylko raz. Przy analizie zmian granic potrzebna będzie jeszcze osobna ocena porównywalności obszaru.

## Jak sprawdzam wynik

1. Obliczam sumę SHA-256 wejściowego CSV i porównuję ją z [manifestem](../01_GUS_BDL/processed/bdl-v1/manifest.json).
2. Przy pierwszym imporcie używam polecenia `COPY` z opcją `HEADER MATCH`. PostgreSQL sprawdza, czy nagłówek CSV odpowiada nazwom i kolejności kolumn w tabeli. Dane trafiają do bazy przez połączenie z Pythona.
3. Eksportuję wszystkie kolumny w kolejności rosnącej według roku i kodu gminy. Bez `ORDER BY` kolejność zwracanych wierszy może być inna niż w pliku.
4. Porównuję sumy SHA-256 obu wersji CSV. Dzięki temu wykryję także różnicę w pojedynczej komórce, przy której liczba wierszy pozostałaby taka sama. Dla bdl-v1 oczekuję `54cd4850bfcbba28fbd57c1aa08f05619721089eb1cde8ead252ed1676d1fb94`.

Po zatwierdzeniu zapisu mogę też otworzyć konsolę poleceniem `docker compose -p atlas exec postgres psql -U atlas -d atlas` i powtórzyć przykład z notebooka.

```sql
SELECT teryt, rok, gmina, przedsiebiorcy, "stan_B", "rej_F" IS NULL AS brak_rejestracji_f
FROM public.gus_bdl_v1
WHERE teryt = '0201011' AND rok = 2012;
```

Oczekuję jednego wiersza z liczbą 2773, zerem w polu `"stan_B"` i wynikiem prawda dla braku pomiaru rejestracji w branży F. W nazwach kolumn branżowych używam cudzysłowów, żeby PostgreSQL zachował wielkie litery.

[Testy importera](test_import_gus.py) używają tabel tymczasowych. Mogę sprawdzić w nich powtórny zapis, zmianę jednej wartości, zduplikowany klucz i błąd nagłówka bez ingerowania w tabelę roboczą.
