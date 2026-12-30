# 01. Dane Atlasu

Na koniec 2024 roku w mieście Bolesławiec w rejestrze REGON figurowały **3 492 osoby fizyczne prowadzące działalność gospodarczą**. Po przeliczeniu tej wartości na 1 000 mieszkańców możemy porównać Bolesławiec z dużo większym Wrocławiem czy mniejszą Gromadką.

W [pliku `panel.csv`](01_GUS_BDL/processed/bdl-v1/panel.csv) każdy wiersz opisuje **jedną gminę w jednym roku**. Wydanie `bdl-v1` obejmuje całą Polskę i lata **2012–2025**. To **34 690 wierszy i 86 kolumn**.

[Przegląd źródeł](00_Przeglad_zrodel/README.md) · [Słownik kolumn](01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Przejdź do notebooków](01_GUS_BDL/notebooks/README.md) · [Sprawdź źródło i licencję](01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md)

## Zakres pierwszej wersji

Początkowo planowałem sięgnąć bezpośrednio do CEIDG. W dostępnych raportach brakowało części danych, a na zebranie pełnej historii wpisów miałem ograniczony czas. Do porównania gmin wybrałem [Bank Danych Lokalnych GUS](https://bdl.stat.gov.pl/bdl/start). W jednym miejscu znalazłem zarówno statystyki REGON, jak i informacje o mieszkańcach, rynku pracy i finansach gmin.

W projekcie używam skrótu **JDG** dla osób fizycznych prowadzących działalność gospodarczą ujętych w tych statystykach. Rejestr obejmuje także działalności zawieszone. W miejscowościach turystycznych ma to szczególne znaczenie, co dobrze widać w [porównaniu sezonu letniego i zimowego](00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md).

## Jak czytać 86 kolumn

Na każdy wiersz składa się **8 pól identyfikacyjnych i opisowych, 75 wskaźników z GUS oraz 3 miary zmiany** obliczone w projekcie. Gminę i rok rozpoznajemy po parze `teryt` i `rok`. Dzięki temu odróżniamy miasto Bolesławiec (`0201011`) od gminy wiejskiej o tej samej nazwie (`0201022`).

| Obszar | Dane w panelu |
|---|---|
| Przedsiębiorczość | Stan rejestru na koniec roku oraz liczba rejestracji i wyrejestrowań w ciągu roku, ogółem i w 19 grupach PKD |
| Ludność i powierzchnia | Liczba mieszkańców ogółem i w trzech grupach wieku ekonomicznego, powierzchnia gminy w hektarach |
| Zmiany ludności | Zameldowania, wymeldowania, saldo migracji i przyrost naturalny |
| Rynek pracy | Bezrobotni zarejestrowani, pracujący według miejsca zamieszkania oraz przeciętne wynagrodzenie brutto **w powiecie** |
| Finanse gminy | Dochody ogółem, dochody własne i wydatki inwestycyjne |

Najwięcej miejsca zajmują branże. **19 grup × 3 pomiary daje 57 kolumn.** Litera na końcu nazwy wskazuje sekcję PKD. Przykładowo A obejmuje rolnictwo, leśnictwo, łowiectwo i rybactwo. Sekcje S, T i U występują łącznie jako `STU`.

| Kolumna | Znaczenie | Miasto Bolesławiec, 2024 |
|---|---|---:|
| `stan_A` | Liczba wpisów w sekcji A na koniec roku | 28 |
| `rej_A` | Nowe rejestracje w sekcji A w ciągu roku | 2 |
| `wyr_A` | Wyrejestrowania z sekcji A w ciągu roku | 3 |

Dane o rejestracjach i wyrejestrowaniach ogółem mamy od 2012 roku, a w podziale na branże od 2019 roku. Dane o pracujących według miejsca zamieszkania zaczynają się w 2022 roku. **Puste pole oznacza brak pomiaru.** Dostępność poszczególnych wskaźników można sprawdzić w [zestawieniu rocznym](01_GUS_BDL/processed/bdl-v1/pokrycie.csv).

## Zmiana liczby wpisów a saldo rejestracji

Wróćmy do Bolesławca i spójrzmy na wszystkie branże łącznie. Na koniec 2023 roku w rejestrze było 3 366 osób, a rok później 3 492. W ciągu 2024 roku odnotowano 320 rejestracji i 197 wyrejestrowań.

| Miara | Obliczenie | Wynik |
|---|---:|---:|
| Zmiana stanu (`zmiana_stanu`) | 3 492 − 3 366 | +126 |
| Saldo rejestracji (`saldo_rejestracji`) | 320 − 197 | +123 |
| Różnica (`roznica_stan_saldo`) | 126 − 123 | +3 |

W Bolesławcu różnica wynosi zaledwie trzy wpisy. Z samego panelu nie ustalimy, skąd się wzięła. Przy zmianach granic gmin rozbieżności bywają znacznie większe. Przykłady z Supraśla i Zielonej Góry opisuje [raport jakości](01_GUS_BDL/docs/JAKOSC_BDL_V1.md).

## Od danych GUS do analizy

1. **Pierwszy podgląd.** [Notebook 00](../00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb) otwiera gotowy CSV w Pandas. Można od razu obejrzeć dane bez importowania ich do bazy.
2. **Budowa panelu.** W [notebookach 01–06](01_GUS_BDL/notebooks/README.md) przechodzimy od oryginalnych eksportów GUS przez czyszczenie i łączenie tablic do gotowego zbioru. Po drodze śledzimy znany już z notebooka 00 wynik dla Bolesławca z 2012 roku – 2 773 osoby.
3. **PostgreSQL.** [Notebook 07](01_GUS_BDL/notebooks/07_Import_do_PostgreSQL.ipynb) korzysta z pliku przygotowanego w notebooku 06. Po sprawdzeniu importu wycofuje zapis. [Instrukcja importu](database/README.md) opisuje również trwały zapis w bazie.
4. **Kontrola jakości.** [Notebook 08](01_GUS_BDL/notebooks/08_Walidacja_jakosci_danych.ipynb) pokazuje, jak przed modelowaniem wykryć m.in. powtórzone wiersze, brakujące roczniki i rozbieżności między sumą branż a liczbą wpisów ogółem.

<details>
<summary>Odtwarzanie danych i kontrole w terminalu</summary>

Polecenia uruchamiamy w katalogu głównym projektu. [Pełny panel](01_GUS_BDL/README.md) obejmuje lata 2012–2025. W symulacji prognozy na 2025 rok do przygotowania cech i treningu dopuściliśmy dane tylko do końca 2023 roku. Ten [wycinek](01_GUS_BDL/src/rozwoj.py) liczy 29 734 wiersze.

| Polecenie | Działanie |
|---|---|
| `make sprawdz-bdl` | Odtwarza pełne wydanie z lokalnych archiwów GUS i porównuje pliki z zapisanym wydaniem. |
| `make data` | Odtwarza z archiwów wycinek za lata 2012–2023. |
| `make validate` | Porównuje raport 22 kontroli z [raportem referencyjnym](01_GUS_BDL/docs/jakosc_rozwoj.csv). |
| `make sql` | Po walidacji wykonuje [próbny import](database/proba_rozwojowa.py) do osobnej bazy w pamięci i wycofuje transakcję. |
| `make test-jakosc` | Sprawdza reakcję na błędne dane i wykonuje notebook 08 w izolacji. |
| `make notebooki-rozwojowe` | Uruchamia [11 notebooków](01_GUS_BDL/tests/notebooki_rozwojowe.py) w osobnych jądrach bez ponownego trenowania modeli. |

Profil `rozwoj` udostępnia wyłącznie wcześniejsze roczniki panelu. W zwykłym JupyterLab notebook 08 ogranicza lata w kodzie. [Zasady przygotowania prognoz](../03_Problemy_biznesowe/wspolne/README.md) opisują podział danych w czasie.

W raporcie dla lat 2012–2023 odnotowano 16 wyników `OK`, 3 ostrzeżenia, 3 komunikaty informacyjne i 0 błędów. Ostrzeżenia dotyczą braków historycznych, sum branż i krótkiej historii części kodów gmin. Błąd krytyczny zatrzymuje obliczenia. Przy odtwarzaniu wydania sprawdzamy również zgodność raportu z zapisanym wzorcem.

</details>

## Dalszy rozwój Atlasu

W kolejnych wersjach planuję uwzględnić spółki (KRS), zamówienia publiczne (BZP i TED) oraz oferty pracy (ePraca). Chciałbym m.in. sprawdzić, czy w gminach, w których przybywa przetargów budowlanych, rośnie też liczba ofert pracy w budownictwie.

[Przejdź do analizy gospodarki](../02_Analiza_gospodarki/README.md) · [Wróć do strony głównej Atlasu](../README.md)

## Jak rozszerzyć obraz lokalnego rynku

Dziś porównujemy gminy z [BDL](01_GUS_BDL/README.md). Czy tam, gdzie przybywa działalności budowlanych, rośnie też liczba zamówień na roboty i ofert pracy? Takie pytanie wymagałoby [dodatkowych źródeł](00_Przeglad_zrodel/README.md). Najpierw trzeba dobrać [reguły łączenia zdarzeń](integracja/README.md), a potem określić, co ma przedstawiać [zbiór przekazany odbiorcy](exports/README.md).
