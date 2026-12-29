# Od danych GUS do panelu gmin

W 2013 r. w Bolesławcu zarejestrowano 362 osoby prowadzące działalność gospodarczą, a wyrejestrowano 296. Saldo wyniosło **+66**, choć liczba przedsiębiorców w rejestrze wzrosła tylko o **59**. Skąd ta różnica?

W kolejnych notebookach odszukamy oryginalne pomiary, połączymy dane o przedsiębiorcach z informacjami o gminach i sprawdzimy, co możemy wywnioskować z tych liczb. Przykład Bolesławca prześledzimy od eksportu GUS aż do odczytu w PostgreSQL.

## Jak zacząć

Po [przygotowaniu środowiska](../../../INSTALL.md) uruchom `make up` w katalogu głównym projektu. W [JupyterLab](http://127.0.0.1:8890/lab) otwórz `01_Dane/01_GUS_BDL/notebooks/`. Jeśli zmieniłeś port JupyterLab, użyj wartości `JUPYTER_PORT` z lokalnej konfiguracji.

- **Do czytania** wystarczą wyniki zapisane pod komórkami. Najkrótsza ścieżka prowadzi przez notebooki 03, 05 i 06.
- **Do odtworzenia panelu** wykonaj notebooki 01–07 po kolei, każdy od pierwszej komórki. Użyj **Shift+Enter** lub **Kernel → Restart Kernel and Run All Cells**. Kolejne etapy przekazują sobie pliki zapisane na dysku.
- **Do kontroli danych przed modelowaniem** możesz od razu otworzyć notebook 08. W JupyterLab notebook wybiera z pełnego panelu lata 2012–2023. W profilu `rozwoj` ma dostęp wyłącznie do tego wycinka.

## Kolejne etapy

| Notebook | Co sprawdzamy | Wynik |
|---|---|---|
| [01. Źródło danych](01_Poznanie_zrodla_danych.ipynb) | Kogo obejmują statystyki i jak odróżnić miasto od gminy wiejskiej o tej samej nazwie? | `katalog_bdl.csv` z opisem 75 wskaźników z 15 podgrup |
| [02. Pobieranie](02_Pobieranie_danych.ipynb) | Jaką rolę pełnią kreator BDL, Playwright i API GUS? | 16 sprawdzonych archiwów i katalog `metadane/` potrzebny w 04 |
| [03. Surowe dane](03_Poznanie_danych_surowych.ipynb) | Dlaczego dla jednej gminy i roku mamy 20 wierszy w P3007? | 2773 osoby ogółem w mieście Bolesławiec na koniec 2012 r. |
| [04. Czyszczenie i standaryzacja](04_Czyszczenie_i_standaryzacja.ipynb) | Które jednostki zostawić, jak odróżnić brak od zera i jak zamienić branże w kolumny? | 15 tabel i słownik nazw w `tabele/` |
| [05. Integracja](05_Integracja_danych.ipynb) | Jak dołączyć dane gminne i powiatowe bez powielania wierszy? | `polaczone.csv` z 83 kolumnami oraz dwa raporty połączeń |
| [06. Budowa panelu](06_Budowa_panelu.ipynb) | Czym różni się zmiana stanu od salda rejestracji? | `panel.csv` z lat 2012–2025, 34 690 wierszy i 86 kolumn |
| [07. PostgreSQL](07_Import_do_PostgreSQL.ipynb) | Czy po imporcie i eksporcie zachowamy kody, wartości oraz braki? | `panel_z_postgresql.csv` identyczny z plikiem wejściowym. Transakcja zostaje wycofana. |
| [08. Walidacja jakości](08_Walidacja_jakosci_danych.ipynb) | Kiedy zatrzymać obliczenia, a kiedy wystarczy wyjaśnić ostrzeżenie? | 22 kontrole dla 29 734 wierszy oraz sześć prób na celowo zmienionych kopiach |

## Pliki robocze i wzorzec

Notebooki 01–07 korzystają z [archiwów GUS](../raw/bdl-v1/) zapisanych w projekcie. Przy gotowym środowisku można pracować bez internetu. W notebooku 02 pozostaw `pobierz_online = False`. [Instrukcja pozyskania nowej edycji](../README.md) przyda się przy aktualizacji źródeł.

Pliki robocze trafiają do `robocze/bdl-v1/` w katalogu notebooków i zajmują około 44 MiB. Git pomija ten katalog. Ponowne wykonanie komórek zastępuje wcześniejsze pliki robocze. Jeżeli zmienisz regułę w 04, powtórz też 05–07. Po błędzie zacznij od komórki, która go zgłosiła, ponieważ na dysku mogą jeszcze znajdować się wyniki poprzedniej próby.

W notebooku 06 porównujemy własny panel z [wydaniem wzorcowym](../processed/bdl-v1/). W 07 sprawdzamy dodatkowo zapis i odczyt przez bazę. [Dokumentacja PostgreSQL](../../database/README.md) opisuje różnicę między próbą i trwałym importem.

Pełny zakres lat służy tu do technicznej kontroli odtworzenia. Do prognozowania obowiązuje osobny [podział danych w czasie](../../../docs/METODOLOGIA.md). [Raport jakości](../docs/JAKOSC_BDL_V1.md) wyjaśnia ograniczenia poszczególnych wskaźników.

## Automatyczne wykonanie

Po `make up` można wykonać notebooki 01–07 z katalogu głównego projektu jednym poleceniem.

W powłoce Bash zapis `${ATLAS_PROJECT:-atlas}` wybiera nazwę projektu z ustawień terminala. Jeśli jej nie ustawisz, polecenie użyje domyślnej nazwy `atlas`.

```sh
docker compose -p "${ATLAS_PROJECT:-atlas}" exec -T jupyter python 01_Dane/01_GUS_BDL/tests/wykonaj_notebooki.py
```

[Skrypt](../tests/wykonaj_notebooki.py) uruchamia każdy notebook w osobnym jądrze i porównuje oba pliki CSV ze wzorcem. Nie zapisuje zmian w plikach `.ipynb`.

Osobne polecenie `make test-jakosc` sprawdza jakość i izolację danych rozwojowych oraz wykonuje notebook 08.
