# Od tablic GUS do panelu polskich gmin

Na koniec 2012 roku w mieście Bolesławiec w rejestrze REGON figurowały **2 773 osoby fizyczne prowadzące działalność gospodarczą**. W eksporcie GUS dla tego miasta i roku znajdziemy **20 wierszy**. Jeden podaje wynik ogółem, a pozostałe 19 pokazuje podział na branże. Gdybyśmy dodali wszystkie wartości, policzylibyśmy przedsiębiorców dwukrotnie.

W Atlasie te 20 wartości trafia do osobnych kolumn w **jednym wierszu dla gminy i roku**. Ten sam układ powtarza się dla kolejnych gmin i lat. Tak powstaje panel, w którym możemy porównać Bolesławiec z innymi miastami albo prześledzić jego historię od 2012 do 2025 roku.

[Otwórz panel CSV](processed/bdl-v1/panel.csv) · [Sprawdź znaczenie kolumn](processed/bdl-v1/slownik.csv) · [Przejdź do notebooków](notebooks/README.md) · [Jak działają skrypty?](src/README.md)

## Dane z Banku Danych Lokalnych

W [Banku Danych Lokalnych (BDL)](https://bdl.stat.gov.pl/bdl/start) Główny Urząd Statystyczny publikuje dane m.in. dla gmin i powiatów. Do Atlasu wybrałem **75 wskaźników z 15 podgrup BDL**. Zacząłem od 2012 r., bo wtedy w podgrupie P3007 zaczyna się roczna seria danych o przedsiębiorcach według branż.

| Obszar | Dane wykorzystane w Atlasie |
|---|---|
| Przedsiębiorczość | Liczba osób fizycznych prowadzących działalność gospodarczą w REGON, nowe rejestracje i wyrejestrowania, ogółem i w 19 grupach PKD |
| Ludność i powierzchnia | Liczba mieszkańców ogółem i w trzech grupach wieku ekonomicznego, powierzchnia w hektarach |
| Zmiany ludności | Zameldowania, wymeldowania, saldo migracji i przyrost naturalny |
| Rynek pracy | Bezrobotni zarejestrowani, pracujący według miejsca zamieszkania oraz przeciętne wynagrodzenie brutto w powiecie |
| Finanse gminy | Dochody ogółem, dochody własne i wydatki inwestycyjne |

[Skrypt pobierający](src/download.cjs) obsługuje kreator eksportu BDL. W [katalogu danych źródłowych](raw/bdl-v1/) jest 15 eksportów CSV w archiwach ZIP. Szesnaste archiwum zawiera pobrane [przez API GUS](src/metadata.py) opisy zmiennych i dane do kontroli wyników.

Źródło danych – GUS, Bank Danych Lokalnych, 2 grudnia 2026 r. [Źródło i warunki wykorzystania danych (CC BY 4.0)](docs/ZRODLO_I_LICENCJA.md)

## Budowa panelu krok po kroku

W [ośmiu notebookach](notebooks/README.md) można odtworzyć wszystkie etapy na plikach z repozytorium.

1. **Wybór i pobranie danych (01–02).** Sprawdzamy definicje wskaźników i filtry. Wyniku dla Bolesławca szukamy pod numerem zmiennej GUS `271512`.
2. **Porządkowanie tablic (03–04).** Rozdzielamy wyniki ogółem i według branż. Dla gmin miejsko-wiejskich wybieramy całą gminę, żeby nie doliczyć ponownie części miejskiej i wiejskiej.
3. **Łączenie danych (05).** Wiersze łączymy po kodzie gminy i roku. Kod wczytujemy jako tekst, aby zachować początkowe zero w `0201011`. Wynagrodzenia przypisujemy według powiatu i roku.
4. **Zapis panelu (06).** Do 8 kolumn opisujących gminę i rok oraz 75 wskaźników dodajemy 3 miary zmiany. Gotowe wydanie `bdl-v1` ma **34 690 wierszy i 86 kolumn**.
5. **PostgreSQL (07).** Wczytujemy plik CSV do tabeli tymczasowej, odczytujemy dane przez SQL i porównujemy wyniki. Na koniec wycofujemy transakcję.
6. **Walidacja (08).** Przed modelowaniem sprawdzamy braki, duplikaty i sumy branż na wydzielonych danych z lat 2012–2023 (29 734 wiersze).

## Trzy miary zmiany

Stan rejestru mierzymy na koniec roku, a rejestracje i wyrejestrowania liczymy przez cały rok. Różnicę dobrze widać na przykładzie Supraśla.

| Kolumna | Sposób obliczenia | Supraśl w 2025 r. |
|---|---|---:|
| `zmiana_stanu` | Stan na koniec roku minus stan na koniec poprzedniego roku dla tego samego kodu gminy | −1 499 |
| `saldo_rejestracji` | Rejestracje minus wyrejestrowania w ciągu roku | +3 |
| `roznica_stan_saldo` | Zmiana stanu minus saldo rejestracji | −1 502 |

W 2025 r. z części gminy Supraśl powstała gmina Grabówka. Kod Supraśla pozostał ten sam, ale zmieniły się granice. Spadek o 1 499 wpisów nie oznacza więc zamknięcia tylu firm. Z samej tabeli nie da się ustalić, jaka część różnicy wynika ze zmiany granic.

## Ograniczenia danych

- **Brak pomiaru a zero.** Rejestracje i wyrejestrowania według branż są dostępne od 2019 r., a pracujący według miejsca zamieszkania od 2022 r. Puste pola z wcześniejszych lat wyjaśniają [raport pokrycia](processed/bdl-v1/pokrycie.csv) i [oznaczenia GUS](processed/bdl-v1/atrybuty.csv).
- **Zmiany kodów.** Spośród 2 598 kodów gmin w panelu 2 360 występuje we wszystkich 14 latach. Gdy brakuje [tego samego kodu rok wcześniej](processed/bdl-v1/zmiany_kodow.csv), zmiana stanu pozostaje pusta.
- **Zawieszenia.** Stan REGON obejmuje również działalności zawieszone. Znaczenie daty pomiaru pokazuje [porównanie ośmiu gmin](../00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md).

[Raport jakości](docs/JAKOSC_BDL_V1.md) opisuje także braki w danych o migracjach, zmiany klasyfikacji PKD i różnice między sumą branż a liczbą przedsiębiorców ogółem.

## Kontrola i odtworzenie danych

W [próbie z powiatu bocheńskiego](processed/bdl-v1/proba_bochenska.csv) sumy dla miejscowości zgadzały się z wynikami GUS dla całych gmin we wszystkich 45 porównaniach (9 gmin × 5 wskaźników za 2024 r.).

Pełny panel można odtworzyć bez internetu. W katalogu głównym projektu uruchom polecenie (wymaga Pythona 3.11 lub nowszego).

```sh
make sprawdz-bdl
```

[Skrypt](src/reproduce.py) sprawdza sumy kontrolne, buduje panel w katalogu tymczasowym, powtarza próbę bocheńską i porównuje siedem plików z zapisanym wydaniem. Oryginały pozostają bez zmian.

<details>
<summary>Szybka kontrola plików i uruchomienie bez Make</summary>

Jeśli chcesz tylko sprawdzić, czy zawartość 16 archiwów i 7 plików wynikowych zgadza się z [zapisanymi sumami SHA-256](SHA256SUMS), wykonaj w katalogu głównym projektu poniższe polecenie.

```sh
(cd 01_Dane/01_GUS_BDL && sha256sum --check --strict SHA256SUMS)
```

Pełną procedurę odtwarzania możesz też uruchomić bezpośrednio w Pythonie.

```sh
python3 01_Dane/01_GUS_BDL/src/reproduce.py
```

</details>

### Plik SHA256SUMS

Plik zawiera sumy kontrolne wszystkich 16 archiwów źródłowych
oraz 7 plików powstałych w wyniku przetwarzania danych.

Każdy wiersz odpowiada jednemu plikowi i zawiera dwa elementy:

- sumę kontrolną SHA-256 – ciąg 64 znaków szesnastkowych
  obliczony na podstawie zawartości pliku,
- względną ścieżkę do tego pliku.

Nawet niewielka zmiana zawartości pliku, np. zmiana jednej
wartości w panel.csv, powoduje w praktyce zmianę jego sumy
kontrolnej.

Dzięki temu możemy automatycznie sprawdzić, czy dane
wykorzystywane podczas kolejnych analiz są identyczne
z tymi, na których oparto pierwotne badania i trenowano modele.

Zgodność sum kontrolnych potwierdza integralność plików.
Poprawność merytoryczną danych sprawdzamy osobno.

## Jak pobrać nową edycję

<details>
<summary>Pobieranie z serwisu GUS i budowa panelu w osobnym katalogu</summary>

GUS może korygować dane historyczne. Każde pobranie zapisuj w osobnym katalogu. Jeśli `work/nowa-edycja` już istnieje, zmień nazwę we wszystkich poleceniach. Uruchom je w katalogu głównym projektu na komputerze z dostępem do internetu, Node.js, npm i Pythonem 3.11 lub nowszym.

```sh
mkdir -p 01_Dane/01_GUS_BDL/work/nowa-edycja/tools
npm install --prefix 01_Dane/01_GUS_BDL/work/nowa-edycja/tools playwright@1.66.0
01_Dane/01_GUS_BDL/work/nowa-edycja/tools/node_modules/.bin/playwright install chromium
NODE_PATH="$PWD/01_Dane/01_GUS_BDL/work/nowa-edycja/tools/node_modules" node 01_Dane/01_GUS_BDL/src/download.cjs 01_Dane/01_GUS_BDL/work/nowa-edycja/raw
python3 01_Dane/01_GUS_BDL/src/metadata.py 01_Dane/01_GUS_BDL/work/nowa-edycja/meta
python3 01_Dane/01_GUS_BDL/src/build.py 01_Dane/01_GUS_BDL/work/nowa-edycja/raw 01_Dane/01_GUS_BDL/work/nowa-edycja/meta 01_Dane/01_GUS_BDL/work/nowa-edycja/panel
```

[Konfiguracja pobierania](src/sources.json) określa podgrupy i filtry. [Skrypt budowy panelu](src/build.py) uwzględnia lata 2012–2025. Samo ponowne pobranie danych nie rozszerzy tego zakresu. Przed porównaniem wydań sprawdź definicje wskaźników i roczniki w [wykazie źródeł wydania bdl-v1](processed/bdl-v1/manifest.json).

</details>

[Przewodnik po danych](../README.md) · [Pierwszy notebook](notebooks/01_Poznanie_zrodla_danych.ipynb) · [Import do PostgreSQL](../database/README.md)
