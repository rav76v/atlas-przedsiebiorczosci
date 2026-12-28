# Atlas Przedsiębiorczości w Polsce

**Analiza i prognozowanie przedsiębiorczości w polskich gminach z wykorzystaniem Data Science i Machine Learning.**

Czy model uczenia maszynowego potrafi lepiej przewidzieć zmianę liczby przedsiębiorców niż prosta średnia z trzech lat? Jak rozpoznać gminy, które warto przeanalizować dokładniej? Projekt łączy analizę lokalnych gospodarek z oceną prognoz w warunkach zbliżonych do rzeczywistej decyzji.

> **Wydanie w przygotowaniu.** Dostępne są środowisko analityczne, panel GUS, import do PostgreSQL, notebooki 00–08, sześć analiz gospodarki, wspólne reguły prognozowania i walidacja trzech zadań. Badania i jednorazowy test 2025 zostały zakończone. Do przeniesienia pozostały m.in. zamrożone prognozy, pełny zapis testu i aplikacja.

## Pierwsze uruchomienie

Zacznij od [notebooka 00](00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb) lub [przewodnika po danych](01_Dane/README.md). Zapisane wyniki można czytać bez Dockera.

Do samodzielnego wykonania ćwiczeń przygotuj Docker z Compose, GNU Make i Python 3.11+. Z katalogu głównego projektu uruchom

```sh
make test-infra
make status
```

[Instrukcja środowiska](00_Infrastruktura/README.md) wyjaśnia logowanie do JupyterLab i połączenie z PostgreSQL. Otwórz [lekcje 01–08](01_Dane/01_GUS_BDL/notebooks/README.md), aby prześledzić drogę od 15 eksportów GUS do jednego panelu. Usługi zatrzymasz przez `make stop`.

## Kontrola danych przed modelowaniem

| Polecenie | Co sprawdza |
|---|---|
| `make validate` | 22 reguły dla lat 2012–2023 i porównanie raportu z oryginałem |
| `make test-jakosc` | Błędne kopie danych, izolację i ćwiczenie 08 w osobnym jądrze |
| `make sql` | Po walidacji próbny import 29 734 wierszy w osobnej bazie w pamięci |
| `make test-dane` | Pełny panel i próbne operacje SQL w tymczasowych tabelach |

[Opis rozdzielenia środowisk](01_Dane/README.md) · [Próba importu i zasady trwałego zapisu](01_Dane/database/README.md)

## Odtworzenie i sprawdzenie

```sh
make sprawdz-bdl
```

Do tej kontroli wystarcza GNU Make i Python 3.11+. Skrypt wykorzystuje archiwa z Git i w katalogu tymczasowym buduje siedem plików. Sprawdza 45 sum kontrolnych w próbie gmin, a następnie porównuje każdy odtworzony plik z wydaniem. Działa bez pobierania danych i bez uruchamiania modeli.

[GUS BDL, dane z 2 grudnia 2026 r.](01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md) · [Jakość i porównywalność](01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md) · [Co zmieniają zawieszenia działalności](01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md)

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

**Atlas JDG** to aplikacja do przeglądania profili gmin, porównywania ich i sprawdzania prognoz historycznych. Źródłem danych jest Bank Danych Lokalnych GUS. Badana populacja obejmuje osoby fizyczne prowadzące działalność gospodarczą, w tym działalności zawieszone. Liczba wpisów nie mówi, ile firm faktycznie działa każdego dnia.

### Co pokazała walidacja 2020–2023

**Zmiana liczby JDG.** W [P001](03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/README.md) las losowy B uzyskał średni roczny MAE 22,57 osoby. Spełnił oba kryteria względem założenia zerowej zmiany (46,31), ale powtórzenie ostatniej dostępnej zmiany dało mniejszy błąd (20,92).

**Nowe rejestracje.** Czy biuro rachunkowe może zaplanować obsadę na podstawie prognoz?

W [walidacji P002](03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) las losowy B obniżył średni roczny błąd bezwzględny z 20,97 do 19,19 rejestracji na gminę. Poprawa **8,46%** była mniejsza od wymaganych 10%. W 2020 r. błąd sumy wyniósł +15,53% przy limicie ±5% w każdym roku. Te wyniki nie uzasadniają automatycznego planowania obsady.

**Ryzyko spadku.** W [P003](03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/README.md) przy progu 0,80 las bez wag klas nie zgłosił żadnego alarmu i przeoczył 668 spadków. W rankingu TOP 10% odnotowano 153 spadki na 983 ocenione wskazania. Lista może pomóc w wyborze gmin do rozmów. Nie spełnia warunków automatycznego alarmowania.

[Jak dzielimy dane w czasie](docs/METODOLOGIA.md) · [Porównaj trzy zadania](03_Problemy_biznesowe/README.md) · [Prześledź prognozę dla Turawy](03_Problemy_biznesowe/wspolne/README.md#sprawdzam-turawę)

| Polecenie | Kontrola bez ponownego uczenia modeli |
|---|---|
| `make test-segmenty` | Przypisania z 2024 r., braki historii i wyszukanie sąsiada Karpacza |
| `make test-p002` | Jakość danych 2012–2023, przygotowanie cech, walidacja P002 i reguły wspólne |
| `make test-walidacja` | Kontrole P002 i wspólne, P001, P003 oraz porównanie 140 wyników rocznych |
| `make notebooki-rozwojowe` | 11 lekcji w osobnych jądrach na danych do 2023 r. bez nadpisywania notebooków |

## Co pokazał test

W symulacji decyzji z 31 grudnia 2024 r. wykorzystano dane dostępne do 2023 r. Dla każdej metody wydano prognozy na 2025 r. dla 2477 gmin. Porównywalny pomiar udało się uzyskać dla 2436 z nich.

Żaden z pięciu finalistów ML nie spełnił wszystkich kryteriów swojego zadania. W P003 przy progu 0,80 model nie zgłosił żadnego alarmu. Wśród 243 ocenionych gmin z pierwszej dziesiątej części rankingu 67 odnotowało spadek. To przykład, dlaczego warto oddzielnie oceniać decyzję alarmową i kolejność wskazań do analizy.

## Pochodzenie i udział AI

Wydanie powstało na podstawie wcześniejszego projektu badawczego. Właściciel określił zakres projektu i zatwierdzał decyzje metodologiczne, wybór finalistów, zamrożenie prognoz oraz otwarcie testu. W dyskusji nad problemami, hipotezami i interpretacją korzystał z ChatGPT. Codex uczestniczył w projektowaniu rozwiązań, tworzył kod, notebooki, testy i dokumentację, wykonywał obliczenia oraz przygotowywał commity.

Historia tego repozytorium pokazuje prace nad wydaniem zaliczeniowym i portfolio. Oryginalna historia badań pozostaje w prywatnym archiwum.

[Historia badań i zakres kontroli wydania](docs/POCHODZENIE_WYDANIA.md)
