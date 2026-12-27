# Od oryginalnego eksportu GUS do panelu gmin

Zaczynam od pytania, skąd wzięła się liczba **2773** dla miasta Bolesławiec na koniec 2012 r. Odszukam ją w oryginalnym ZIP, a potem sprawdzę, czy zachowała się po połączeniu danych w panelu. Na koniec porównam również cały zbiór, łącznie z pustymi komórkami.

## Jak wykonuję ćwiczenie

1. Korzystam z [instrukcji uruchomienia projektu](../../../README.md#pierwsze-uruchomienie). Jeśli środowisko jest już przygotowane, z głównego katalogu uruchamiam `make up`.
2. W [JupyterLab](http://127.0.0.1:8890/lab) otwieram `01_Dane/01_GUS_BDL/notebooks/`. Zaczynam od **01**. Czytam opis i wykonuję każdą komórkę za pomocą **Shift+Enter**. Całość jednej lekcji mogę powtórzyć przez **Kernel → Restart Kernel and Run All Cells**.
3. Wykonuję lekcje kolejno w osobnych jądrach. Po skończonej lekcji mogę zamknąć jądro, żeby zwolnić pamięć. Następna odczyta pliki z dysku. Po zmianie reguły w lekcji 04 powtarzam również 05, 06 i 07. Przy błędzie zatrzymuję się i sprawdzam pierwszy nieudany krok, ponieważ na dysku mogą jeszcze leżeć wyniki poprzedniej próby.

| Kolejność | Co robię | Co powinienem zobaczyć lub otrzymać |
|---|---|---|
| [01. Poznanie źródła danych](01_Poznanie_zrodla_danych.ipynb) | Rozróżniam REGON, CEIDG i KRS. Odczytuję TERC i PKD, sprawdzam P3007 oraz zmienną 271512. | Tabela 15 źródeł i `katalog_bdl.csv` z 75 wskaźnikami, ich identyfikatorami, adresami i latami. |
| [02. Pobieranie danych](02_Pobieranie_danych.ipynb) | Odtwarzam wybór w kreatorze, porównuję sumy ZIP i czytam rzeczywistą odpowiedź API. | 16 zgodnych archiwów i katalog `metadane/` potrzebny do 04. |
| [03. Poznanie danych surowych](03_Poznanie_danych_surowych.ipynb) | Badam strukturę CSV, powtórzenia i oznaczenia braków. | Dla pary `0201011` i 2012 znajduję 20 wierszy w P3007 i jeden pomiar „ogółem”. |
| [04. Czyszczenie i standaryzacja](04_Czyszczenie_i_standaryzacja.ipynb) | Filtruję jednostki i lata, zamieniam tekst na liczby, sprawdzam duplikaty, tworzę kolumny oraz STU. | W `tabele/` mam 15 tabel i słownik nazw. Do odczytu definicji używam `contract` z [build.py](../src/build.py). |
| [05. Integracja danych](05_Integracja_danych.ipynb) | Sprawdzam połączenia gmina–rok i powiat–rok, obie strony niedopasowań i sumy kontrolne wskaźników. | `polaczone.csv` z 83 kolumnami, `kontrola_polaczen.csv` i `niedopasowane_klucze.csv`. |
| [06. Budowa panelu](06_Budowa_panelu.ipynb) | Liczę trzy miary, zapisuję wynik, porównuję wartości, braki i wszystkie bajty ze wzorcem. | `panel.csv` o wymiarach 34 690 × 86, lata 2012–2025. |
| [07. Import do PostgreSQL](07_Import_do_PostgreSQL.ipynb) | Wczytuję własny CSV do tabeli tymczasowej, wykonuję SQL i wracam do Pandas. | `panel_z_postgresql.csv` zgodny ze wzorcem. Transakcja zostaje wycofana. |
| [08. Walidacja](08_Walidacja_jakosci_danych.ipynb) | Rozpoznaję błędy na kopiach i interpretuję ostrzeżenia. | 29 734 wiersze z lat 2012–2023 i sześć celowo błędnych przykładów. |

## Gdzie są wyniki

Wszystkie wymienione produkty zapisuję względem tego katalogu w `robocze/bdl-v1/` (około 44 MiB). To miejsce jest zapisywalne w kontenerze i pomijane przez Git. Ponowne wykonanie zastępuje moje produkty robocze. Jeżeli chcę zachować własny wariant wyniku, najpierw nadaję mu inną nazwę. [Archiwa](../raw/bdl-v1/) i [wydanie referencyjne](../processed/bdl-v1/) są zamontowane tylko do odczytu. Do budowy nie kopiuję wartości z gotowego panelu.

Przy gotowych obrazach Dockera i kopii repozytorium mogę wykonać całość bez internetu. W 02 przełącznik `pobierz_online` pozostawiam ustawiony na `False`. [Pobranie nowej edycji](../README.md#jak-pobrać-nową-edycję) wymaga osobnego katalogu i dostępu do serwisu GUS. Rok 2025 wykorzystuję jedynie do technicznej kontroli odtworzenia. [Ograniczenia wydania](../docs/JAKOSC_BDL_V1.md)

## Jak wykonać kontrole

Lekcje 01–07 korzystają z pełnego wydania. Po `make up` można wykonać je kolejno w nowych jądrach poleceniem `docker compose exec -T jupyter python 01_Dane/01_GUS_BDL/tests/wykonaj_notebooki.py`. [Skrypt](../tests/wykonaj_notebooki.py) porównuje oba pliki CSV ze wzorcem i nie zapisuje zmian w notebookach. [Instrukcja PostgreSQL](../../database/README.md) omawia transakcję.

Lekcja 08 jest samodzielna. Polecenie `make test-jakosc` sprawdza ją na odseparowanym wycinku danych.
