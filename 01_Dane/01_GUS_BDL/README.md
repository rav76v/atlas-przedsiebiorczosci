# BDL GUS · od eksportu do panelu gmin

Wydanie **bdl-v1** obejmuje lata 2012–2025. Jeden wiersz odpowiada jednej gminie w jednym roku. W całym okresie występuje 2598 kodów, z czego 2360 ma obserwacje we wszystkich 14 latach. Mapa podziału administracyjnego zmieniała się w czasie.

[Źródło, licencja i pochodzenie plików](docs/ZRODLO_I_LICENCJA.md) · [Manifest podgrup i adresów GUS](processed/bdl-v1/manifest.json) · [Raport jakości](docs/JAKOSC_BDL_V1.md)

[Sześć lekcji w Pandas](notebooks/README.md) · [Dlaczego wpisy w REGON mogą obejmować zawieszone działalności](../00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md)

## Jak czytam to wydanie

Najpierw zaglądam do [słownika](processed/bdl-v1/slownik.csv). Dla wybranej kolumny sprawdzam, co mierzy, w jakiej jednostce i od kiedy są dostępne wartości. Na przykład w kolumnie `przedsiebiorcy` znajduje się liczba osób na koniec roku. W `rejestracje` liczę zdarzenia z całego roku. Te dwie liczby odpowiadają na różne pytania.

W [raporcie pokrycia](processed/bdl-v1/pokrycie.csv) szukam brakujących pomiarów. Dla przepływów według branż mam dane od 2019 r. Puste pole w roku 2018 oznacza brak pomiaru, więc wpisanie zera sugerowałoby bez podstaw, że w danej gminie nikt nie zarejestrował działalności w tej branży.

**Panel** ma 34 690 obserwacji i 86 kolumn, w tym 8 identyfikacyjnych, 75 wskaźników źródłowych i 3 miary zmiany. Plik `panel.csv` ma 10 045 603 B i SHA-256 `54cd4850bfcbba28fbd57c1aa08f05619721089eb1cde8ead252ed1676d1fb94`. Kody TERYT, województwa i powiatu należy czytać jako tekst. [Notebook 00](../../00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb) pokazuje przykład. [Panel CSV](processed/bdl-v1/panel.csv)

[Zmiany kodów](processed/bdl-v1/zmiany_kodow.csv) pomagają rozpoznać przerwy w historii gmin. [Atrybuty GUS](processed/bdl-v1/atrybuty.csv) ułatwiają interpretację pustych pól. Wynagrodzenia pochodzą z powiatu. Wartość przypisana gminie opisuje jej otoczenie.

## Jak sprawdzam odtwarzalność

Do szybkiego porównania 16 archiwów i 7 plików przetworzonych z [listą sum](SHA256SUMS) używam w katalogu głównym repozytorium polecenia

```sh
(cd 01_Dane/01_GUS_BDL && sha256sum --check --strict SHA256SUMS)
```

Dłuższa próba dodatkowo sprawdza, czy kod z archiwów surowych tworzy te same tabele. Praca przebiega w katalogu tymczasowym i nie uruchamia żadnego modelu.


Z katalogu repozytorium uruchom `python3 01_Dane/01_GUS_BDL/src/reproduce.py` (Python 3.11+). Skrypt sprawdza oryginalne sumy, rozpakowuje metadane do nowego katalogu tymczasowego, buduje panel, weryfikuje roczniki, klucze i 45 sum próby oraz porównuje wszystkie pliki z wydaniem. Działa też w kontenerze Jupyter. Poprzednie porównanie 284 855 wartości jest historycznym wynikiem z raportu jakości.

Suma SHA-256 jest skrótem wyliczonym z zawartości pliku. Zgodność z zapisaną sumą pozwala sprawdzić, czy pracuję na tej samej wersji danych. Osobno kontroluję sens połączenia danych. W próbie z powiatu bocheńskiego zestawiam sumy dla miejscowości z gotowymi wartościami GUS dla całych gmin. Dziewięć gmin i pięć sprawdzanych wielkości daje 45 porównań. [Wyniki próby kontrolnej](processed/bdl-v1/proba_bochenska.csv)

## Jak pobrać nową edycję

To opcjonalna procedura pozyskania nowego materiału. Do pracy z Atlasem wystarczają archiwa z Git. Poniższe polecenia kontaktują się z zewnętrznymi usługami i nie wchodzą w skład odtworzenia offline.

Do pobrania przez kreator BDL potrzebne są Node.js, Playwright i Chromium. Do metadanych oraz budowy wystarczy Python 3.11+. Poniższe polecenia wykonaj z katalogu repozytorium na hoście z tymi narzędziami. Użyj świeżego katalogu dla każdej edycji. Pobieranie zależy od dostępności publicznego serwisu i interfejsu GUS. Ewentualne różnice po rewizjach pozostają częścią nowej edycji.

```sh
mkdir -p 01_Dane/01_GUS_BDL/work/nowa-edycja/tools
npm install --prefix 01_Dane/01_GUS_BDL/work/nowa-edycja/tools playwright@1.66.0
01_Dane/01_GUS_BDL/work/nowa-edycja/tools/node_modules/.bin/playwright install chromium
NODE_PATH="$PWD/01_Dane/01_GUS_BDL/work/nowa-edycja/tools/node_modules" node 01_Dane/01_GUS_BDL/src/download.cjs 01_Dane/01_GUS_BDL/work/nowa-edycja/raw
python3 01_Dane/01_GUS_BDL/src/metadata.py 01_Dane/01_GUS_BDL/work/nowa-edycja/meta
python3 01_Dane/01_GUS_BDL/src/build.py 01_Dane/01_GUS_BDL/work/nowa-edycja/raw 01_Dane/01_GUS_BDL/work/nowa-edycja/meta 01_Dane/01_GUS_BDL/work/nowa-edycja/panel
```

Filtry podgrup są w `01_Dane/01_GUS_BDL/src/sources.json`. Obecny kod buduje lata 2012–2025. Nowe pobranie wymaga osobnego sprawdzenia zakresu i definicji, zanim nada mu się nowy numer wydania.
