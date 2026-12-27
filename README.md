# Atlas Przedsiębiorczości w Polsce

**Analiza i prognozowanie przedsiębiorczości w polskich gminach z wykorzystaniem Data Science i Machine Learning.**

Czy model uczenia maszynowego potrafi lepiej przewidzieć zmianę liczby przedsiębiorców niż prosta średnia z trzech lat? Jak rozpoznać gminy, które warto przeanalizować dokładniej? Projekt łączy analizę lokalnych gospodarek z oceną prognoz w warunkach zbliżonych do rzeczywistej decyzji.

> **Wydanie w przygotowaniu.** Dostępne są środowisko analityczne, panel GUS i notebooki 00–06. Badania i jednorazowy test 2025 zostały zakończone. Kolejne etapy udostępnią wyniki i aplikację.

## Pierwsze uruchomienie

Zacznij od [notebooka 00](00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb) lub [przewodnika po danych](01_Dane/README.md). Zapisane wyniki można czytać bez Dockera.

Do samodzielnego wykonania ćwiczeń przygotuj Docker z Compose, GNU Make i Python 3.11+. Z katalogu głównego projektu uruchom

```sh
make test-infra
make status
```

[Instrukcja środowiska](00_Infrastruktura/README.md) wyjaśnia logowanie do JupyterLab i połączenie z PostgreSQL. Otwórz [lekcje 01–06](01_Dane/01_GUS_BDL/notebooks/README.md), aby prześledzić drogę od 15 eksportów GUS do jednego panelu. Usługi zatrzymasz przez `make stop`.

## Odtworzenie i sprawdzenie

```sh
make sprawdz-bdl
```

Do tej kontroli wystarcza GNU Make i Python 3.11+. Skrypt wykorzystuje archiwa z Git i w katalogu tymczasowym buduje siedem plików. Sprawdza 45 sum kontrolnych w próbie gmin, a następnie porównuje każdy odtworzony plik z wydaniem. Działa bez pobierania danych i bez uruchamiania modeli.

[GUS BDL, dane z 2 grudnia 2026 r.](01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md) · [Jakość i porównywalność](01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md) · [Co zmieniają zawieszenia działalności](01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md)

## Trzy pytania o gminę

| Problem | Pytanie | Zastosowanie |
|---|---|---|
| P001 | O ile zmieni się liczba osób prowadzących działalność? | Ocena kierunku zmian lokalnego rynku |
| P002 | Ile pojawi się nowych rejestracji? | Planowanie obsługi klientów biura rachunkowego |
| P003 | Jakie jest ryzyko spadku liczby przedsiębiorców? | Wybór gmin do pogłębionej analizy |

**Atlas JDG** to aplikacja do przeglądania profili gmin, porównywania ich i sprawdzania prognoz historycznych. Źródłem danych jest Bank Danych Lokalnych GUS. Badana populacja obejmuje osoby fizyczne prowadzące działalność gospodarczą, w tym działalności zawieszone. Liczba wpisów nie mówi, ile firm faktycznie działa każdego dnia.

## Co pokazał test

W symulacji decyzji z 31 grudnia 2024 r. wykorzystano dane dostępne do 2023 r. Dla każdej metody wydano prognozy na 2025 r. dla 2477 gmin. Porównywalny pomiar udało się uzyskać dla 2436 z nich.

Żaden z pięciu finalistów ML nie spełnił wszystkich kryteriów swojego zadania. W P003 przy progu 0,80 model nie zgłosił żadnego alarmu. Wśród 243 ocenionych gmin z pierwszej dziesiątej części rankingu 67 odnotowało spadek. To przykład, dlaczego warto oddzielnie oceniać decyzję alarmową i kolejność wskazań do analizy.

## Pochodzenie i udział AI

Wydanie powstało na podstawie wcześniejszego projektu badawczego. Właściciel określił zakres projektu i zatwierdzał decyzje metodologiczne, wybór finalistów, zamrożenie prognoz oraz otwarcie testu. W dyskusji nad problemami, hipotezami i interpretacją korzystał z ChatGPT. Codex uczestniczył w projektowaniu rozwiązań, tworzył kod, notebooki, testy i dokumentację, wykonywał obliczenia oraz przygotowywał commity.

Historia tego repozytorium pokazuje prace nad wydaniem zaliczeniowym i portfolio. Oryginalna historia badań pozostaje w prywatnym archiwum.

[Historia badań i zakres kontroli wydania](docs/POCHODZENIE_WYDANIA.md)
