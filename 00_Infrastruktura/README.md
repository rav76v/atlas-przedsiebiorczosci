# Środowisko analityczne Atlasu

Kod komórek wykonuje jądro Pythona w kontenerze `jupyter`. Przeglądarka wyświetla JupyterLab. Osobny serwer `postgres` udostępnia bazę danych. Obie usługi działają w lokalnej sieci projektu `atlas`.

## Nazwy środowisk

Nazwa projektu Compose to `atlas`. Domyślnie tworzy sieć `atlas_default`, kontenery `atlas-jupyter-1` i `atlas-postgres-1` oraz wolumen `atlas_pgdata`. Baza i użytkownik nazywają się `atlas`. Nazwa **Atlas JDG** opisuje pilotaż. Dla niezależnego środowiska demonstracyjnego zarezerwowano nazwę `atlas-demo`.

### Przejście z wcześniejszej wersji

Przy nowym klonie ten punkt można pominąć. Przy aktualizacji istniejącej kopii zatrzymaj poprzednie usługi, aby zwolnić porty, i zachowaj dotychczasowe ustawienia w bezpiecznym miejscu. Przed pierwszym startem sprawdź w lokalnym `.env` wartości `POSTGRES_DB=atlas` i `POSTGRES_USER=atlas`. Inicjalizator nigdy nie nadpisuje istniejącego pliku.

Zmiana nazwy projektu Compose tworzy odrębny wolumen. Dawny wolumen pozostaje na dysku. Jeżeli zawiera własne dane, wykonaj i zweryfikuj ich kopię przed przeniesieniem. Zmiana zmiennych w pliku konfiguracyjnym nie zmienia ról ani nazw baz we wcześniej utworzonym klastrze. Nie podłączaj obu instalacji do tych samych plików PostgreSQL.

## Pierwsze uruchomienie

Przygotuj Docker Engine z Compose v2 lub nowszym, GNU Make i Python 3.11+. Pierwsza budowa wymaga dostępu do obrazów i pakietów Pythona. Zwykłym użytkownikiem z dostępem do Dockera, w katalogu głównym klonu, wykonaj

```sh
make help
make setup
make test-infra
make status
```

[Skrypt inicjalizacji](config/init_env.py) tworzy prywatny plik `.env` z tokenem JupyterLab i oddzielnym hasłem do bazy. Polecenie `make setup` zachowuje istniejący plik. Przed pierwszym startem sprawdź porty w [szablonie](../.env.example). Jeśli któryś jest zajęty, zmień odpowiednią wartość w lokalnym `.env`. Nie kopiuj ustawień z innej instalacji.

`make test-infra` uruchamia usługi, sprawdza zależności przez `pip check` i wykonuje [dwa testy](tests/test_foundation.py). Pierwszy importuje biblioteki. Drugi sprawdza nazwę bazy oraz odpowiedź na `SELECT 1`. Pusta baza może poprawnie przejść oba testy. Stan `healthy` oznacza gotowość usług do pracy.

## Jak połączyć się z usługami

| Usługa | Z komputera przy domyślnych ustawieniach | Z sieci Compose |
|---|---|---|
| JupyterLab | [Otwórz JupyterLab](http://127.0.0.1:8890/lab) | `jupyter:8888` |
| PostgreSQL | `127.0.0.1:55433` | `postgres:5432` |

Przy pierwszym logowaniu odczytaj lokalnie wartość `JUPYTER_TOKEN` z `.env` i wklej ją do pola logowania. Nie dołączaj tokenu do adresu URL, zrzutu ekranu ani zgłoszenia błędu. Więcej o [połączeniu SQL i trwałości danych](database/README.md).

## Ćwiczenie z panelem

Otwórz [notebook 00](notebooks/00_Sprawdzenie_srodowiska.ipynb). Najpierw obejrzyj zapisane wyniki. Dlaczego kod miasta Bolesławiec zaczyna się zerem? Dlaczego w kolumnie `pracujacy_grudzien` liczba niepustych pomiarów za 2021 r. wynosi zero?

Wybierz **Run → Run All Cells**. Compose udostępnia pełny panel [bdl-v1](../01_Dane/01_GUS_BDL/README.md) tylko do odczytu. W katalogu danych zapisywalny jest podkatalog notebooków. [Lekcje 01–06](../01_Dane/01_GUS_BDL/notebooks/README.md) tworzą własne pliki w ignorowanym katalogu `robocze/` i na końcu porównują je ze wzorcem.

Wymiary 34 690 × 86 dotyczą całego panelu. Widok rozwojowy 2012–2023 ma 29 734 wiersze i służy innym kontrolom. Notebook czyta CSV niezależnie od połączenia SQL.

## Zatrzymanie i powrót

Po zapisaniu notebooków uruchom `make stop`. Kolejny start wykonaj przez `make up`. Compose czeka na gotowość obu usług. Zatrzymanie zachowuje kontenery i wolumen. Przed użyciem drugiego klonu na tym samym komputerze rozdziel także nazwę projektu Compose i porty.

## Zależności

[Lista bezpośrednich zależności](config/requirements.in) opisuje potrzeby analizy. [Plik z wersjami i sumami](../requirements.txt) obejmuje także zależności pośrednie. [Dockerfile](../Dockerfile) wykorzystuje przypięty obraz i sprawdza sumy instalowanych pakietów. Pliki środowiska są częścią kontroli pochodzenia wydania.
