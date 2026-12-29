# Środowisko analityczne Atlasu

Kod komórek wykonuje jądro Pythona w kontenerze `jupyter`. Przeglądarka wyświetla JupyterLab. Osobny serwer `postgres` udostępnia bazę danych. Obie usługi działają w lokalnej sieci projektu `atlas`.

## Nazwy środowisk

Nazwa projektu Compose to `atlas`. Domyślnie tworzy sieć `atlas_default`, kontenery `atlas-jupyter-1` i `atlas-postgres-1` oraz wolumen `atlas_pgdata`. Baza i użytkownik nazywają się `atlas`. Nazwa **Atlas JDG** opisuje pilotaż. [Aplikacja demonstracyjna](../05_Aplikacja/README.md) działa jako `atlas-demo` we własnej sieci. Polecenia `make up` i `make stop` dotyczą środowiska analitycznego, a `make demo` i `make demo-stop` dotyczą aplikacji.

Przed pracą na istniejącej bazie sprawdź nazwę wolumenu i zweryfikuj kopię zapasową. Zmiana zmiennych w `.env` nie zmienia ról ani nazw baz w istniejącym klastrze. Nie podłączaj dwóch instalacji do tych samych plików PostgreSQL.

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

## Jak sprawdzić dane i wyniki

Po pobraniu projektu można wykonać `make quick` bez startowania stałych usług. Polecenie sprawdza zapisane wyniki, przygotowuje wycinek 2012–2023 i porównuje raport 22 kontroli jakości ze wzorcem. Następnie próbuje zaimportować 29 734 wiersze do osobnego PostgreSQL w pamięci, wycofuje transakcję i sprawdza walidację modeli oraz zabezpieczenia prognoz. Potrzebne są także GNU `sha256sum` i `cmp`.

| Co chcesz sprawdzić? | Polecenie |
|---|---|
| Czy panel daje się odtworzyć z 15 archiwów GUS bez sieci? | `make sprawdz-bdl` |
| Czy raport jakości wycinka jest zgodny? | `make validate` |
| Jak reaguje walidacja na błędne dane i czy działa izolacja? | `make test-jakosc` |
| Czy próbny import jest zgodny z CSV? | `make sql` |
| Czy pełny panel i operacje w tymczasowych tabelach działają? | `make test-dane` |
| Czy wskaźniki i wyszukiwanie podobnych gmin działają? | `make test-analizy`, `make test-segmenty` |
| Czy wyniki roczne i wybór finalistów są spójne? | `make test-walidacja` |
| Czy prognozy i ich źródła zgadzają się z manifestem? | `make sprawdz-zamrozenie` |
| Czy zapisane wyniki są spójne z prognozami? | `make sprawdz-wyniki` |
| Czy działają lekcje o walidacji na danych do 2023 r.? | `make notebooki-rozwojowe` |
| Czy działają cztery lekcje o zamrożeniu i wynikach? | `make notebooki-wynikowe` |

Dwa ostatnie polecenia wykonują notebooki bez zapisywania ich na dysku. W [środowisku rozwojowym](../01_Dane/README.md) proces walidacji nie widzi prognoz końcowych ani późniejszych pomiarów. JupyterLab ma dostęp tylko do odczytu do [prognoz](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) i [wyników](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md). Pakiety modeli pozostają poza kontenerem.

## Zatrzymanie i powrót

Po zapisaniu notebooków uruchom `make stop`. Kolejny start wykonaj przez `make up`. Compose czeka na gotowość obu usług. Zatrzymanie zachowuje kontenery i wolumen. Przed użyciem drugiego klonu na tym samym komputerze rozdziel także nazwę projektu Compose i porty.

## Zależności

[Lista bezpośrednich zależności](config/requirements.in) opisuje potrzeby analizy. [Plik z wersjami i sumami](../requirements.txt) obejmuje także zależności pośrednie. [Dockerfile](../Dockerfile) wykorzystuje przypięty obraz i sprawdza sumy instalowanych pakietów. Pliki środowiska są częścią kontroli pochodzenia wydania.

## Odtwarzanie i aktualizacja środowiska

[Instrukcja uruchomienia](../INSTALL.md) prowadzi przez `make quick`, `make all` i pracę na osobnych portach. Compose buduje JupyterLab z [aktywnego Dockerfile](Dockerfile). [Plik w katalogu głównym](../Dockerfile) zachowuje treść objętą kontrolą pochodzenia modeli.

[Jak powstaje lista zależności](ZALEZNOSCI.md) wyjaśnia, kiedy uruchomić `make requirements` i dlaczego propozycję nowych wersji zapisujemy oddzielnie.
