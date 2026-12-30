# Od pobrania danych GUS do kontroli panelu

W [panelu](../processed/bdl-v1/panel.csv) dla miasta Bolesławiec w 2012 r. znajdziemy **2 773 przedsiębiorców**. Żeby prześledzić, skąd wzięła się ta liczba, potrzebujemy dwóch informacji. W pliku CSV szukamy pomiaru dla gminy o kodzie `0201011`. Z opisu zmiennej GUS `271512` dowiadujemy się, że chodzi o liczbę osób fizycznych prowadzących działalność gospodarczą ogółem na koniec roku.

## Dwie drogi pobierania danych

Oba skrypty korzystają z [sources.json](sources.json). Ten plik zawiera ustawienia dla 15 podgrup Banku Danych Lokalnych. Pierwszy wpis dotyczy właśnie przedsiębiorców.

```json
{
  "3007": {
    "route": "25/439/3007",
    "filters": ["rok", "*"]
  }
}
```

**[download.cjs](download.cjs) obsługuje kreator eksportu GUS.** Skrypt w JavaScript uruchamia przeglądarkę Chromium przez Playwright. Z pola `route` buduje adres strony, zaznacza wszystkie dostępne lata, a następnie wybiera pozycje z kolejnych list. W tym przykładzie `rok` oznacza pomiar roczny, a `*` zaznacza wszystkie pozycje na liście branż, łącznie z wynikiem ogółem. Skrypt włącza kolumnę z kodem jednostki i pobiera plik CSV w archiwum ZIP.

**[metadata.py](metadata.py) wysyła zapytania bezpośrednio do API GUS.** Python odczytuje z konfiguracji numery podgrup. Dla każdej pobiera opis i wykaz zmiennych, w tym ich identyfikatory oraz jednostki miary. Tą samą drogą pobiera dane dla miejscowości z powiatu bocheńskiego, potrzebne do niezależnego sprawdzenia wyników gmin.

Warto zajrzeć do dwóch funkcji w tym skrypcie.

- `fetch()` zapisuje odpowiedź API w pliku JSON. Jeśli plik już istnieje, funkcja odczytuje go z dysku. Dzięki temu po przerwaniu pobierania można je wznowić.
- `pages()` łączy odpowiedzi podzielone na strony. Przy limicie 100 pozycji lista 102 miejscowości wymaga dwóch zapytań. Na koniec funkcja porównuje liczbę różnych identyfikatorów z liczbą pozycji podaną przez GUS.

Do pracy z wydaniem `bdl-v1` wystarczą [zapisane archiwa](../raw/bdl-v1/). [Instrukcja pobrania nowej edycji](../README.md#jak-pobrać-nową-edycję) przyda się przy aktualizacji danych.

## Budowa jednego wiersza w panelu

W [build.py](build.py) warto prześledzić cztery funkcje w kolejności, w której dane trafiają do tabeli.

| Funkcja | Co robi |
|---|---|
| `contract()` i `metric()` | Łączą opisy z API z nazwami kolumn Atlasu. Dla rocznego wyniku ogółem z podgrupy P3007 wybierają nazwę `przedsiebiorcy`. |
| `read_sources()` | Czyta pliki CSV bezpośrednio z archiwów ZIP. Sprawdza kody, jednostki miary i powtórzone pomiary. Funkcja pomocnicza `number()` rozróżnia zero i brak danych. |
| `build()` | Zbiera pomiary dla tej samej gminy i roku, dołącza wynagrodzenie z właściwego powiatu i oblicza trzy miary zmiany. |

Dla Bolesławca kluczem jest para `("0201011", 2012)`. Kod zachowujemy jako tekst, żeby nie zgubić początkowego zera. W tablicy P3007 pod tym kluczem mamy 20 pomiarów. Wynik ogółem trafia do kolumny `przedsiebiorcy`, a 19 wartości branżowych do osobnych kolumn od `stan_A` do `stan_STU`. Zsumowanie wszystkich 20 wartości oznaczałoby podwójne policzenie tych samych osób.

## Siedem plików wynikowych

Pierwszych sześć plików zapisuje `build.py`. Siódmy powstaje podczas kontroli w [verify.py](verify.py) z opcją `--pilot-csv`.

| Plik | Kiedy się przydaje |
|---|---|
| [panel.csv](../processed/bdl-v1/panel.csv) | Gdy chcemy analizować gminy. Każdy z 34 690 wierszy zawiera 8 pól identyfikacyjnych i opisowych, 75 wskaźników oraz 3 miary zmiany. |
| [slownik.csv](../processed/bdl-v1/slownik.csv) | Gdy chcemy ustalić definicję wskaźnika, jego jednostkę, identyfikator GUS i dostępne lata. |
| [atrybuty.csv](../processed/bdl-v1/atrybuty.csv) | Gdy interesuje nas oznaczenie, które GUS przypisał do konkretnego pomiaru. Skrypt zapisuje niepuste atrybuty razem z kodem jednostki, rokiem i nazwą zmiennej. |
| [pokrycie.csv](../processed/bdl-v1/pokrycie.csv) | Gdy sprawdzamy, dla ilu gmin znamy dany wskaźnik w wybranym roku i w ilu wierszach go brakuje. |
| [zmiany_kodow.csv](../processed/bdl-v1/zmiany_kodow.csv) | Gdy szukamy kodów, które pojawiły się lub zniknęły od poprzedniego roku. Zmiany granic mogą też wystąpić przy niezmienionym kodzie. |
| [manifest.json](../processed/bdl-v1/manifest.json) | Gdy chcemy ustalić, z jakich eksportów powstał panel, lub sprawdzić roczne statystyki i sumy kontrolne. |
| [proba_bochenska.csv](../processed/bdl-v1/proba_bochenska.csv) | Gdy porównujemy sumy dla miejscowości z danymi całych gmin. Dziewięć gmin i pięć wskaźników daje 45 porównań za 2024 r. |

## Kontrola pełnego panelu i danych do modelowania

[reproduce.py](reproduce.py) odtwarza wszystkie siedem plików za lata **2012–2025** w katalogu tymczasowym. Najpierw sprawdza sumy kontrolne, potem uruchamia budowę i weryfikację, a na końcu porównuje każdy plik z zapisanym wydaniem bajt po bajcie.

[rozwoj.py](rozwoj.py) przygotowuje **29 734 wiersze z lat 2012–2023**. Taki zakres przyjęto w symulacji prognozy na 2025 r. Skrypt może wybrać roczniki z gotowego panelu lub dodatkowo odtworzyć je z archiwów i porównać obie wersje.

[jakosc.py](jakosc.py) sprawdza ten wycinek przed modelowaniem. Przykładowo brak rejestracji według branż przed 2019 r. jest znanym ograniczeniem źródła. Powtórzenie tej samej pary gmina–rok zmieniłoby wagę obserwacji w modelu, dlatego zatrzymuje obliczenia.

| Polecenie z katalogu głównego | Zakres kontroli |
|---|---|
| `make sprawdz-bdl` | Odtworzenie pełnego wydania z lokalnych archiwów, bez pobierania nowych danych. |
| `make data` | Przygotowanie danych z lat 2012–2023 z archiwów i porównanie ich z wycinkiem gotowego panelu. |
| `make validate` | Wykonanie 22 kontroli i porównanie raportu z [wzorcem](../docs/jakosc_rozwoj.csv). |
| `make test-dane` | Sprawdzenie [pełnego panelu](../tests/test_panel.py) i próbnego importu do PostgreSQL. |
| `make test-jakosc` | [Testy na uszkodzonych kopiach](../tests/test_jakosc.py), [kontrola izolacji danych](../tests/test_izolacja.py) i wykonanie notebooka 08. |

W [manifeście wydania modeli 2025-v1](../../../03_Problemy_biznesowe/wspolne/zamrozenie/2025-v1/manifest.json) zapisano sumy kontrolne sześciu plików Python z tego katalogu i konfiguracji `sources.json`. Kontrola obejmuje całą treść plików, również komentarze. Polecenie `make sprawdz-zamrozenie` pozwala sprawdzić zgodność kodu i prognoz z zapisanym wydaniem.

[Notebooki 01–08](../notebooks/README.md) · [Raport jakości](../docs/JAKOSC_BDL_V1.md) · [Powrót do opisu danych GUS](../README.md)
