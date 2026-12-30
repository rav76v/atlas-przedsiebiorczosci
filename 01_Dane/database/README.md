# Panel gmina–rok w PostgreSQL

W [notebooku 06](../01_GUS_BDL/notebooks/06_Budowa_panelu.ipynb) powstał plik CSV. Możemy go od razu wczytać do Pandas. Po co więc w Atlasie baza danych?

Dziś porównujemy gminy na podstawie jednego wydania danych GUS. W kolejnych wersjach Atlasu chciałbym śledzić również zmiany w rejestrach przedsiębiorców, nowe ogłoszenia o pracy i zamówienia publiczne. Te informacje pojawiają się w różnym czasie. Baza pozwoli przechowywać historię zmian i wybierać do analizy konkretny obszar, okres lub grupę podmiotów.

W wersji 1.0 zaczynamy od jednej tabeli `gus_bdl_v1`. Ma taki sam układ jak [panel.csv](../01_GUS_BDL/processed/bdl-v1/panel.csv). Dzięki temu możemy sprawdzić, czy po przejściu przez PostgreSQL zachowaliśmy wszystkie wartości, kody gmin i braki danych.

## Trzy sposoby sprawdzenia importu

| Co chcemy zrobić | Skąd pochodzą dane | Co zostaje po próbie |
|---|---|---|
| Prześledzić import krok po kroku w [notebooku 07](../01_GUS_BDL/notebooks/07_Import_do_PostgreSQL.ipynb) | Własny CSV z notebooka 06, 34 690 wierszy z lat 2012–2025 | Plik `panel_z_postgresql.csv` w katalogu roboczym. Tabela tymczasowa znika. |
| Sprawdzić dane przed modelowaniem poleceniem `make sql` | Wycinek rozwojowy, 29 734 wiersze z lat 2012–2023 | Po kontroli tabela znika, a osobna usługa `postgres-proba` zostaje zatrzymana. |
| Sprawdzić pełne wydanie za pomocą [import_gus.py](import_gus.py) | Gotowy panel z katalogu `processed/bdl-v1/`, 34 690 wierszy | Domyślnie skrypt wycofuje utworzenie tabeli. Opcja `--zapisz` pozwala ją zachować. |

Jeżeli po udanej próbie otworzysz bazę i nie znajdziesz w niej nowej tabeli, wszystko przebiegło zgodnie z planem. W trakcie transakcji można wczytać dane, wykonać zapytania i sprawdzić wynik, a na końcu wycofać wszystkie zmiany w bazie.

## Próba z terminala

Po [przygotowaniu środowiska](../../INSTALL.md) wykonaj polecenia w głównym katalogu projektu. Poniższe przykłady zakładają, że baza i jej użytkownik noszą domyślną nazwę `atlas`.

W powłoce Bash zapis `${ATLAS_PROJECT:-atlas}` wybiera nazwę projektu z ustawień terminala. Jeśli jej nie ustawisz, polecenie użyje domyślnej nazwy `atlas`.

```sh
make up
docker compose -p "${ATLAS_PROJECT:-atlas}" exec -T jupyter python 01_Dane/database/import_gus.py
```

Skrypt działa w kontenerze JupyterLab i korzysta z jego ustawień połączenia. Nie trzeba otwierać notebooka ani wpisywać hasła do kodu.

Do sprawdzenia danych rozwojowych wystarczy osobne polecenie.

```sh
make sql
```

Najpierw wykonywana jest walidacja jakości danych. Następnie [proba_rozwojowa.py](proba_rozwojowa.py) sprawdza zakres lat w manifeście, uruchamia importer w osobnej bazie i kontroluje liczbę wierszy oraz ostatni rocznik. Po wycofaniu transakcji skrypt sprawdza jeszcze w tym samym połączeniu, czy tabela zniknęła.

## Trwały zapis pełnego panelu

Jeśli chcesz później samodzielnie wykonywać zapytania SQL na pełnym panelu, dodaj opcję `--zapisz`.

```sh
docker compose -p "${ATLAS_PROJECT:-atlas}" exec -T jupyter python 01_Dane/database/import_gus.py --zapisz
```

Po udanym pierwszym imporcie tabela `public.gus_bdl_v1` pozostanie w [wolumenie PostgreSQL](../../00_Infrastruktura/database/README.md). Jeżeli tabela już istnieje, importer sprawdzi jej zawartość w obu trybach.

- Przy zgodności z CSV pominie ponowny zapis.
- Przy różnicy zgłosi błąd i pozostawi dotychczasowe dane bez zmian.

Dwie równoczesne próby importu wykonają się kolejno. Druga poczeka, aż pierwsza zakończy transakcję.

## Bolesławiec w dwóch kolejnych latach

Po trwałym zapisie otwórz konsolę PostgreSQL. Przy domyślnej nazwie bazy i użytkownika służy do tego polecenie poniżej.

```sh
docker compose -p "${ATLAS_PROJECT:-atlas}" exec postgres psql -U atlas -d atlas
```

W konsoli wykonaj zapytanie dla miasta Bolesławiec. Kod gminy zapisujemy w pojedynczych cudzysłowach jako tekst. Podwójne cudzysłowy w nazwach kolumn branżowych zachowują wielkie litery.

```sql
SELECT rok, przedsiebiorcy, "stan_B", "rej_F" IS NULL AS brak_rej_f, zmiana_stanu, saldo_rejestracji
FROM public.gus_bdl_v1
WHERE teryt = '0201011' AND rok IN (2012, 2013)
ORDER BY rok;
```

| Rok | Przedsiębiorcy | Stan w sekcji B | Brak danych o rejestracjach w F | Zmiana stanu | Saldo rejestracji |
|---|---:|---:|---|---:|---:|
| 2012 | 2773 | 0 | tak | brak | 56 |
| 2013 | 2832 | 0 | tak | +59 | +66 |

W konsoli `psql` wartość prawdziwa w kolumnie `brak_rej_f` pojawi się jako `t`. W polu zmiany stanu za 2012 r. domyślnie zobaczymy puste miejsce.

- **Zero** w sekcji B oznacza, że na koniec roku w tej branży nie było zarejestrowanych przedsiębiorców z badanej grupy.
- **Brak pomiaru** w `"rej_F"` wynika z tego, że liczba rejestracji według branż jest dostępna w panelu dopiero od 2019 r.
- **Brak danych o zmianie stanu** za 2012 r. ma inną przyczynę. Do obliczenia tej zmiany potrzebowalibyśmy także stanu na koniec 2011 r.

W 2013 r. stan wzrósł o 59 osób, a saldo rejestracji wyniosło +66. To te same wyniki, które otrzymaliśmy w Pandas. Z konsoli `psql` wyjdziesz poleceniem `\q`.

## Jak importer sprawdza cały zbiór

Przykład jednej gminy pomaga zrozumieć dane. Do kontroli wszystkich 86 kolumn służą cztery kroki.

1. **Plik wejściowy.** Skrypt porównuje sumę SHA-256 pliku CSV z wartością w [manifeście wydania](../01_GUS_BDL/processed/bdl-v1/manifest.json).
2. **Pierwszy zapis.** [Definicja tabeli](gus_bdl_v1.sql) określa typy kolumn i klucz główny `(teryt, rok)`. Polecenie `COPY` z opcją `HEADER MATCH` sprawdza nazwy i kolejność kolumn przed wczytaniem danych.
3. **Odczyt.** PostgreSQL eksportuje zawartość tabeli w kolejności rosnącej według roku i kodu gminy. Bez `ORDER BY` kolejność wierszy mogłaby się różnić od kolejności w CSV.
4. **Porównanie.** Python oblicza sumę SHA-256 eksportu i porównuje ją z sumą pliku wejściowego. Taka kontrola wykryje także zmianę jednej liczby przy zachowaniu wszystkich 34 690 wierszy.

Polecenie `make test-dane` obejmuje również [testy importera](test_import_gus.py). Na tabelach tymczasowych sprawdzamy m.in. powtórny import, zmianę jednej wartości, zduplikowany klucz i nieprawidłowy nagłówek CSV.
