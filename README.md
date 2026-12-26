# Atlas Przedsiębiorczości w Polsce

**Analiza i prognozowanie przedsiębiorczości w polskich gminach z wykorzystaniem Data Science i Machine Learning.**

Czy model uczenia maszynowego potrafi lepiej przewidzieć zmianę liczby przedsiębiorców niż prosta średnia z trzech lat? Jak rozpoznać gminy, które warto przeanalizować dokładniej? Projekt łączy analizę lokalnych gospodarek z oceną prognoz w warunkach zbliżonych do rzeczywistej decyzji.

> **Wydanie w przygotowaniu.** Badania i jednorazowy test 2025 zostały zakończone. Na tym etapie można uruchomić środowisko analityczne i obejrzeć wyniki notebooka 00. Dane i aplikacja będą włączane w kolejnych etapach.

## Pierwsze uruchomienie

Z Dockerem, Compose, GNU Make i Pythonem 3.11+ uruchom w katalogu projektu

```sh
make test-infra
make status
```

[Instrukcja środowiska](00_Infrastruktura/README.md) wyjaśnia logowanie do JupyterLab i połączenie z PostgreSQL. [Notebook 00](00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb) pokazuje, jak sprawdzić wymiary panelu, kody TERYT oraz dostępność pomiarów. Zapisane wyniki można czytać bez Dockera. Do ponownego wykonania komórek potrzebny będzie panel z kolejnego etapu. Usługi zatrzymasz przez `make stop`.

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
