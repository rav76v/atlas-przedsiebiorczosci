# Atlas Przedsiębiorczości w Polsce

**Analiza i prognozowanie przedsiębiorczości w polskich gminach z wykorzystaniem Data Science i Machine Learning.**

Czy model uczenia maszynowego potrafi lepiej przewidzieć zmianę liczby przedsiębiorców niż prosta średnia z trzech lat? Jak rozpoznać gminy, które warto przeanalizować dokładniej? Projekt łączy analizę lokalnych gospodarek z oceną prognoz w warunkach zbliżonych do rzeczywistej decyzji.

## Od lokalnego rynku do decyzji

Dwa pytania porządkują Atlas. **Co wyróżnia gospodarkę gminy?** Porównujemy strukturę branż, specjalizacje i tempo zmian. **Które decyzje można oprzeć na prognozie?** Sprawdzamy między innymi, czy przewidywana liczba rejestracji pozwoli zaplanować pracę biura rachunkowego.

Wersja 1.0 obejmuje **34 690 obserwacji gmina–rok z lat 2012–2025**. Bank Danych Lokalnych GUS pozwala połączyć statystyki REGON z informacjami o ludności, powierzchni, rynku pracy i finansach gmin. Badamy osoby fizyczne prowadzące działalność gospodarczą, w tym działalności zawieszone. Liczba wpisów nie mówi, ile firm faktycznie działa każdego dnia.

[Co mierzą dane GUS](01_Dane/README.md) · [Źródło i licencja CC BY 4.0](01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md) · [Aktywność a zawieszenia](01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md)

[![Atlas JDG z porównaniem województw i wskaźnikami dla Polski](04_Prezentacja_projektu/zrzuty/glowna.png)](04_Prezentacja_projektu/README.md)

## Kierunki rozwoju

W wersji 1.0 badamy gminy. Wersja 2.0 mogłaby pokazać także uczestników rynku i ich relacje. Czy tam, gdzie przybywa wykonawców, pojawiają się nowe zamówienia i oferty pracy? Wersja 3.0 to pomysł na zestawienie zmian lokalnych z inflacją, stopami procentowymi i koniunkturą. Oba rozszerzenia wymagają dodatkowych danych.

[Od gmin do relacji gospodarczych](docs/KONCEPCJA_PROJEKTU.md) · [14 koncepcji biznesowych](03_Problemy_biznesowe/P000_Koncepcje/README.md)

## Poznaj gospodarkę gmin

W 2024 r. na 1000 mieszkańców Polski przypadało **100,23** przedsiębiorcy w rejestrze. Mediana dla gmin wyniosła **77,34**. [Przewodnik po czternastu notebookach](02_Analiza_gospodarki/README.md) wyjaśnia różnicę i prowadzi przez strukturę branżową, zmiany w czasie, specjalizacje oraz zależności społeczno-gospodarcze.

Na początek sprawdź, [jak dodatnie saldo rejestracji może towarzyszyć spadkowi stanu](02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/README.md). Funkcje liczące wskaźniki przetestujesz przez `make test-analizy` bez uruchamiania treningu.

**Która gmina najbardziej przypomina Karpacz?** Gdy porównujemy branże, jest to Zakopane. Gdy porównujemy dynamikę, jest to Radłów. Pod względem otoczenia społeczno-gospodarczego najbliższa jest Wisła. [Segmentacja i podobne gminy](02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md) pokazują, dlaczego kryterium podobieństwa trzeba wybrać przed wyszukiwaniem.

## Trzy pytania o gminę

| Problem | Pytanie | Zastosowanie |
|---|---|---|
| [P001](03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/README.md) | O ile zmieni się liczba osób prowadzących działalność? | Ocena kierunku zmian lokalnego rynku |
| [P002](03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) | Ile pojawi się nowych rejestracji? | Planowanie obsługi klientów biura rachunkowego |
| [P003](03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/README.md) | Jakie jest ryzyko spadku liczby przedsiębiorców? | Wybór gmin do pogłębionej analizy |

### Co pokazała walidacja 2020–2023

**Zmiana liczby JDG.** W [P001](03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/README.md) las losowy B uzyskał średni roczny MAE 22,57 osoby. Spełnił oba kryteria względem założenia zerowej zmiany (46,31), ale powtórzenie ostatniej dostępnej zmiany dało mniejszy błąd (20,92).

**Nowe rejestracje.** Czy biuro rachunkowe może zaplanować obsadę na podstawie prognoz?

W [walidacji P002](03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) las losowy B obniżył średni roczny błąd bezwzględny z 20,97 do 19,19 rejestracji na gminę. Poprawa **8,46%** była mniejsza od wymaganych 10%. W 2020 r. błąd sumy wyniósł +15,53% przy limicie ±5% w każdym roku. Te wyniki nie uzasadniają automatycznego planowania obsady.

**Ryzyko spadku.** W [P003](03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/README.md) przy progu 0,80 las bez wag klas nie zgłosił żadnego alarmu i przeoczył 668 spadków. W rankingu TOP 10% odnotowano 153 spadki na 983 ocenione wskazania. Lista może pomóc w wyborze gmin do rozmów. Nie spełnia warunków automatycznego alarmowania.

[Jak dzielimy dane w czasie](docs/METODOLOGIA.md) · [Porównaj trzy zadania](03_Problemy_biznesowe/README.md) · [Prześledź prognozę dla Turawy](03_Problemy_biznesowe/wspolne/README.md#sprawdzam-turawę)

## Co pokazał test

W symulacji decyzji z 31 grudnia 2024 r. wykorzystano dane dostępne do 2023 r. Dla każdej metody wydano prognozy na 2025 r. dla 2477 gmin. Porównywalny pomiar udało się uzyskać dla 2436 z nich.

**Żaden z pięciu finalistów nie spełnił wszystkich kryteriów biznesowych.** Warto przyjrzeć się trzem różnym powodom.

| Zadanie | Wynik w 2025 r. | Znaczenie dla odbiorcy |
|---|---|---|
| [Zmiana stanu](03_Problemy_biznesowe/wspolne/ocena_2025/notebooks/01_P001_zmiana.ipynb) | Średnia trzech ostatnich zmian dała mniejszy średni błąd bezwzględny niż las B (15,95 wobec 17,70 osoby). | Prosta reguła wystarczyła do uzyskania najmniejszego błędu. Las B przegrał z prognozą zera w najmniejszych gminach. |
| [Nowe rejestracje](03_Problemy_biznesowe/wspolne/ocena_2025/notebooks/02_P002_rejestracje.ipynb) | Błąd sumy krajowej lasu B wyniósł +3,92%, ale średni błąd dla gminy był o 4,14% większy niż przy powtórzeniu liczby rejestracji z 2023 r. | Przy planowaniu obsady liczy się miejsce wystąpienia błędu. Korzyść w gminach do 20 tys. mieszkańców dotyczy dodatkowej analizy. |
| [Ryzyko spadku](03_Problemy_biznesowe/wspolne/ocena_2025/notebooks/03_P003_ryzyko.ipynb) | Przy progu 0,80 model nie zgłosił żadnego alarmu. W pierwszych 247 miejscach rankingu potwierdzono 67 spadków na 243 porównywalne wyniki. | W losowaniu o tej samej strukturze wielkości gmin oczekiwano około 43 trafień. Ranking może wskazać, od których gmin zacząć przegląd. |

To jeden rok dla gmin ze znaną historią. [Pełny raport](docs/WYNIKI_TESTU_KONCOWEGO_2025.md) pokazuje też koszty, największe błędy i ograniczenie zaślepienia. [Prognozy i ranking](03_Problemy_biznesowe/wspolne/zamrozenie/README.md) zapisano przed oceną zgodnie z [protokołem](docs/PROTOKOL_TESTU_KONCOWEGO_2025.md).

## Karta danych i modeli w skrócie

- **Dane.** [Bank Danych Lokalnych GUS](https://bdl.stat.gov.pl/bdl/start) udostępnia zestawienia gminne. W panelu jest 86 kolumn, w tym 75 wskaźników źródłowych. [Słownik](01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) obejmuje m.in. 19 grup branżowych, strukturę wieku i migracje. Wynagrodzenie dotyczy powiatu. Wskaźniki mają różne okresy dostępności.
- **Modele.** Dla znanych gmin porównano m.in. regresję, lasy losowe i boosting w czterech oknach czasowych. Głównymi kandydatami są lasy B. W P002 do testu trafiły też las C i Gradient Boosting B. W P003 las bez wag klas ma próg 0,80. [Metadane pięciu modeli](03_Problemy_biznesowe/wspolne/zamrozenie/2025-v1/manifest.json) dokumentują wydanie.
- **Zastosowanie.** Prognozy służą do historycznego porównania decyzji. Nie potwierdzono trafności dla niewidzianych gmin ani kolejnych lat. Ranking pomaga ustalić kolejność przeglądu, a decyzje o zatrudnieniu wymagają danych o lokalnych klientach.

## Atlas JDG

W [aplikacji Streamlit](05_Aplikacja/README.md) można porównać gminy, wywołać pięć modeli przez FastAPI i odsłonić rzeczywisty wynik po obejrzeniu prognozy. Sprawdź, co łączy Karpacz z Zakopanem, ile rejestracji przewidywały modele dla Turawy i dlaczego Jastarnia trafiła do TOP 10% bez alarmu.

Jeśli masz [lokalne pakiety modeli](03_Problemy_biznesowe/wspolne/zamrozenie/README.md), uruchom `make demo` i otwórz [Atlas JDG](http://127.0.0.1:8502). Aplikacja działa niezależnie od JupyterLab i PostgreSQL. Pakiety są dostępne osobno od autora. Bez nich zacznij od [wyników i wykresów](03_Problemy_biznesowe/wspolne/ocena_2025/README.md).

## Pierwsze uruchomienie

Zapisane wykresy i tabele możesz przeglądać bez instalacji. Zacznij od [przewodnika po danych](01_Dane/README.md) lub [trzech lekcji o prognozach](03_Problemy_biznesowe/wspolne/ocena_2025/README.md).

Aby uruchomić JupyterLab i PostgreSQL, przygotuj Docker z Compose, GNU Make i Python 3.11+. W katalogu głównym wykonaj

```sh
make test-infra
```

[Instrukcja środowiska](00_Infrastruktura/README.md) opisuje logowanie, kontrole i zatrzymanie usług. `make quick` osobno sprawdza dane, próbny import SQL, walidację i zapisane wyniki bez uczenia modeli.

[Instrukcja instalacji](INSTALL.md) opisuje także **`make all`** od lokalnych archiwów GUS do walidacji. [Architektura](docs/ARCHITEKTURA.md) rozdziela środowisko badawcze i aplikację. Dwa rozszerzenia end-to-end to [automatyczna walidacja jakości danych](01_Dane/01_GUS_BDL/src/jakosc.py) przed modelowaniem oraz [interfejs Streamlit](05_Aplikacja/README.md) wykonujący predykcję przez API.

[Scenariusz pokazu](04_Prezentacja_projektu/README.md) · [Przewodnik po projekcie zaliczeniowym](docs/WYMAGANIA_ZALICZENIOWE.md)

## Autor i wykorzystane narzędzia

**Rafał Sawicki** · projekt zaliczeniowy z Data Science. Określiłem zakres badań i zatwierdzałem decyzje metodologiczne, wybór modeli i zasady testu. Z ChatGPT omawiałem pytania badawcze, hipotezy i interpretację wyników. Codex współprojektował rozwiązania, tworzył kod, notebooki, testy i dokumentację oraz wykonywał obliczenia.

[Pochodzenie danych, kodu i wyników](docs/POCHODZENIE_WYDANIA.md)
