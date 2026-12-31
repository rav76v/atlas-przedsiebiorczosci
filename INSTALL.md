# Uruchomienie Atlasu

Do czytania [wyników](docs/WYNIKI_TESTU_KONCOWEGO_2025.md), [notebooków](03_Problemy_biznesowe/wspolne/ocena_2025/README.md) i [obejrzenia ekranów](04_Prezentacja_projektu/README.md) wystarczy przeglądarka. Wybierz niżej ścieżkę odpowiednią do celu.

Na komputerze z Windows 11 skorzystaj z [instrukcji dla Ubuntu w WSL 2](INSTALL_WINDOWS.md) lub [pobierz wersję PDF](Atlas_Instrukcja_Windows.pdf).

## Przygotowanie

Przykłady dotyczą Linuksa z Bash, Git, GNU Make, GNU coreutils, Pythonem 3.11+ i Docker Engine z Compose v2. Pierwsze budowanie obrazów wymaga dostępu do rejestru i pakietów Pythona. Archiwa GUS są w repozytorium. Poniższe polecenie pobiera główną gałąź `main`.

```sh
git clone --branch main https://github.com/rav76v/atlas-przedsiebiorczosci.git atlas_przedsiebiorczosci
cd atlas_przedsiebiorczosci
make help
make sprawdz-wyniki
```

Ostatnie polecenie sprawdza zamrożenie, sumy SHA-256 i zapisane rozliczenie bez otwierania procedury testowej. Nie wymaga Dockera ani plików modeli. Przy błędzie sum sprawdź wersję plików i sposób pobrania. Zachowaj oryginalny manifest.

## Szybki przegląd dla prowadzącego

```sh
make quick
make test-infra
```

Pierwsze polecenie sprawdza dane, próbny import w odrębnej instancji PostgreSQL, walidację i zapisane wyniki bez treningu. Drugie uruchamia JupyterLab i PostgreSQL oraz sprawdza ich współpracę. Adres i sposób logowania opisuje [instrukcja środowiska](00_Infrastruktura/README.md). Ustawienia tworzy `make setup`, wywoływane automatycznie. Zachowaj lokalny plik `.env` dla siebie. Po pracy zapisz notebooki i wykonaj `make stop`. Dane w wolumenie pozostaną dostępne.

## Odtworzenie eksperymentu na danych rozwojowych

Wykonaj **raz** `make all`. To droga od lokalnych archiwów przez kontrolę jakości i próbę SQL do odtworzenia prognoz walidacyjnych i porównania raportów. Nie trzeba przedtem wykonywać każdego etapu oddzielnie. Pełne odtworzenie zajmuje więcej czasu niż kontrola zapisanych wyników. Nie pobiera nowych danych, nie stroi modeli, nie uczy ponownie pakietów 2025-v1 i nie powtarza testu końcowego.

| Jeśli chcesz wykonać część procesu | Polecenie i wynik |
|---|---|
| Odtworzyć dane z archiwów | `make data` sprawdza wycinek rozwojowy 2012–2023. |
| Sprawdzić dane przed treningiem | `make validate` przygotowuje wycinek z panelu i porównuje raport ze wzorcem. `make sql` dodaje próbny import. |
| Uzyskać prognozy walidacyjne | `make train` po walidacji danych tworzy osobny przebieg z modelami dla kolejnych okien. |
| Ocenić prognozy | `make evaluate` wymaga ukończonego treningu. Czyta ostatni przebieg, sprawdza sumy i porównuje wynik. Przy powtórzeniu kontroluje istniejące raporty. |
| Zwolnić miejsce po obliczeniach | `make clean` usuwa wyłącznie rozpoznane, niezmienione produkty przebiegów walidacji. Pomija uszkodzone lub uzupełnione o obce pliki. |

Każdy przebieg trafia do osobnego podkatalogu `03_Problemy_biznesowe/wspolne/robocze/walidacja/`. [Skrypt](03_Problemy_biznesowe/wspolne/odtworz.py) rejestruje w `przebieg.json` etap, czas UTC, wersje i sumy plików. Zobacz `porownanie.csv`, `prognozy.csv`, `braki.csv` i `top10.csv`. Odtwarzane są cztery okna walidacji 2020–2023 według [wspólnej procedury](03_Problemy_biznesowe/wspolne/README.md). Dla wartości liczbowych dopuszczono tolerancję względną i bezwzględną 10⁻⁷. Zestawienia historycznych poszukiwań wariantów pozostają wynikami referencyjnymi.

## Demo na innym komputerze

Pobierz [Atlas-2025-v1.zip](https://github.com/rav76v/atlas-przedsiebiorczosci/releases/download/v1.0.0/Atlas-2025-v1.zip) z [GitHub Releases · v1.0.0](https://github.com/rav76v/atlas-przedsiebiorczosci/releases/tag/v1.0.0). Wybierz ten plik w sekcji **Assets**. Archiwa z samym kodem źródłowym nie zawierają modeli. Paczka do [Atlasu JDG](05_Aplikacja/README.md) zawiera pięć modeli, ich konfigurację, dane wejściowe i zamrożone prognozy. Do przeglądania wyników nie musisz jej pobierać.

Pliki pickle mogą wykonać kod podczas wczytywania. Korzystaj z oficjalnego wydania i sprawdź SHA-256 przed rozpakowaniem. Uruchom poniższe polecenia w czystym klonie, podając własną ścieżkę do pobranego pliku. Zatrzymaj się przy błędzie.

```sh
pakiet="$HOME/Downloads/Atlas-2025-v1.zip"
suma=bf247a6190506c6fab8f277cc028fd5a687cec4753d05ac6de213f39c4253318
printf '%s  %s\n' "$suma" "$pakiet" | sha256sum -c - &&
    test ! -e modele_lokalne &&
    python3 -m zipfile -e "$pakiet" . &&
    make demo
```

Jeśli masz już katalog `modele_lokalne`, nie rozpakowuj do niego kolejnej kopii. Dla sprawdzonej wersji z podkatalogami `2025-v1/wejscie` i `2025-v1/wydanie` wykonaj bezpośrednio `make demo`. Skrypt porówna dane i pięć pakietów z manifestem przed uruchomieniem API.

Otwórz [Turawę w P002](http://127.0.0.1:8502/prognoza?teryt=1609132&problem=P002), naciśnij **Prognozuj**, a potem **Pokaż rzeczywisty wynik**. `make demo-status` pokazuje stan usług, `make demo-test` sprawdza modele i interfejs. Zakończ przez `make demo-stop`.

## Dwie kopie na jednym komputerze

Przed pierwszym uruchomieniem drugiej kopii wybierz unikalne nazwy i wolne porty. Utrzymuj te ustawienia także podczas zatrzymywania usług w tym samym terminalu.

```sh
export ATLAS_PROJECT=atlas-drugi ATLAS_DEMO_PROJECT=atlas-drugi-demo
export PG_PORT=56483 JUPYTER_PORT=18940 ATLAS_PORT=18542
```

Nazwy projektów rozdzielają sieci i wolumeny. Zmiana samego portu nie wystarczy. Adres w odnośnikach do demo dostosuj do `ATLAS_PORT`. Informacje o aktualizacji bibliotek są w [instrukcji make requirements](00_Infrastruktura/ZALEZNOSCI.md).
