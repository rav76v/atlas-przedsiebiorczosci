# Atlas Przedsiębiorczości w Polsce

**Jak zmienia się przedsiębiorczość w polskich gminach i które zmiany potrafimy przewidzieć?**

W 2017 r. w Poznaniu do rejestru REGON wpisano 5 670 osób prowadzących działalność gospodarczą, a wykreślono 5 382. Saldo wyniosło **+288**. Tymczasem na koniec roku w rejestrze było **o 88 przedsiębiorców mniej** niż rok wcześniej. Jak to możliwe?

W Atlasie sprawdzisz, jak często zdarzają się takie sytuacje, znajdziesz gminy podobne do swojej i porównasz prognozy z rzeczywistymi zmianami.

[Co dzieje się w gminach?](#co-dzieje-się-w-gminach) · [Trzy problemy biznesowe](#trzy-pytania-o-gminę) · [Wyniki 2025](#co-pokazał-test) · [Demo](#atlas-jdg) · [Uruchomienie](#pierwsze-uruchomienie)

**[Uruchom Atlas JDG online](https://45.83.41.133/)**

**Poznaj Atlas bez instalacji** · [Przewodnik HTML](https://45.83.41.133/materialy/Atlas_podglad.html) · [Streszczenie na jednej stronie](https://45.83.41.133/materialy/Atlas_streszczenie.pdf) · [Slajdy z ćwiczeniem](https://45.83.41.133/materialy/Atlas_prezentacja.html) · [13 slajdów w PDF](https://45.83.41.133/materialy/Atlas_prezentacja.pdf)

Ile miejsc dla nowych klientów przygotować w biurze rachunkowym w Turawie? Otwórz slajdy HTML i wybierz **Ćwiczenie z Turawy**. Żeby przechodzić z przewodnika do pozostałych materiałów bez internetu, pobierz wszystkie cztery pliki z [katalogu materiałów](04_Prezentacja_projektu/) do jednego katalogu lokalnego. [Opis materiałów i zrzuty ekranu](04_Prezentacja_projektu/README.md) · [Źródła wyników ze slajdów](04_Prezentacja_projektu/KONCEPCJA_PREZENTACJI.md)

## Od gminy do gospodarki kraju

Docelowo Atlas ma pokazywać, **gdzie powstają firmy, z kim współpracują i jak zmienia się ich otoczenie**. Punktem wyjścia jest gmina. Porównania między gminami, powiatami i województwami pozwolą sprawdzić, które zjawiska mają zasięg lokalny, a które widać w całym kraju.

Projekt ma dwie części. W [analizie gospodarki](02_Analiza_gospodarki/README.md) badamy strukturę branżową, porównujemy gminy i formułujemy hipotezy. W [problemach biznesowych](03_Problemy_biznesowe/README.md) sprawdzamy, czy ta wiedza pozwala podjąć lepszą decyzję i ile może kosztować pomyłka.

| Wersja | Zakres | Przykładowe pytanie |
|---|---|---|
| **1.0 · Pilotaż** | Osoby fizyczne prowadzące działalność, dane GUS, porównania gmin i prognozy roczne | Ile nowych działalności może pojawić się w gminie w przyszłym roku? |
| **2.0 · Plan rozwoju** | Spółki i inne organizacje, powiązania z samorządami, sezonowość. Rozważane źródła to CEIDG, KRS, BZP, TED i ePraca. | Jaka część wartości zamówień publicznych trafia do wykonawców z regionu? |
| **3.0 · Kierunek badań** | Lokalna gospodarka na tle inflacji, stóp procentowych, kosztów energii i krajowej koniunktury | Które branże i gminy reagują najwcześniej na spowolnienie w kraju? |

## Atlas 1.0 i jego dane

**Dlaczego GUS?** Początkowo planowałem skorzystać z raportów CEIDG. Trudno było jednak ocenić, czy w czasie przewidzianym na pilotaż uda się z nich odtworzyć pełną historię rejestracji dla wszystkich gmin. Wybrałem Bank Danych Lokalnych GUS, ponieważ udostępnia gotowe zestawienia gminne. Dzięki nim mogłem połączyć statystyki rejestru REGON z informacjami o mieszkańcach, rynku pracy i finansach samorządów.

W pilotażu skrót **JDG** oznacza osoby fizyczne prowadzące działalność gospodarczą ujęte w statystykach REGON. Stan na koniec roku obejmuje także działalności zawieszone. GUS wyłącza z tej miary osoby prowadzące wyłącznie indywidualne gospodarstwa rolne. Z danych zbiorczych nie da się ustalić, czy konkretna firma miała klientów albo osiągała przychody.

### Karta danych

**2012–2025 · 34 690 obserwacji · 86 kolumn · 19 grup branżowych**

Jeden wiersz opisuje **jedną gminę w jednym roku**. Kluczem jest para `teryt` i `rok`. Panel zawiera 8 pól identyfikacyjnych, 75 wskaźników źródłowych i 3 miary wyliczone w projekcie.

| Co opisujemy | Jakie informacje mamy | Co możemy zbadać |
|---|---|---|
| Przedsiębiorczość | Stan na koniec roku, rejestracje i wyrejestrowania w ciągu roku | Czy przyrostowi liczby wpisów towarzyszy duża rotacja przedsiębiorców? |
| Branże | Liczebność 19 grup PKD, od 2019 r. również rejestracje i wyrejestrowania w grupach | Czy gmina specjalizuje się w jednej branży? |
| Ludność i przestrzeń | Powierzchnia, liczba mieszkańców, trzy grupy wieku, migracje, przyrost naturalny | Jak porównać małą gminę wiejską z dużym miastem? |
| Rynek pracy | Bezrobotni zarejestrowani, od 2022 r. pracujący według miejsca zamieszkania w grudniu, przeciętne wynagrodzenie brutto w **powiecie** | Czy w gminach z wyższym udziałem bezrobotnych jest mniej JDG na mieszkańca? |
| Finanse gminy | Dochody ogółem i własne, wydatki inwestycyjne | Czy gminy o podobnej liczbie mieszkańców różnią się pod względem dochodów własnych i liczby JDG? |

Dane pochodzą z [Banku Danych Lokalnych GUS](https://bdl.stat.gov.pl/bdl/start). Eksporty i metadane pozyskano 2 grudnia 2026 r. na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl).

[Skrypt pobierający](01_Dane/01_GUS_BDL/src/download.cjs) obsługuje kreator eksportów BDL, a [skrypt metadanych](01_Dane/01_GUS_BDL/src/metadata.py) korzysta z API. [Kod budowy panelu](01_Dane/01_GUS_BDL/src/build.py) łączy 15 eksportów, ujednolica kody gmin i grupy PKD oraz oblicza zmianę stanu, saldo rejestracji i różnicę między nimi.

Dane o migracjach za 2015 r. są niepełne. Zmiany granic mogą zaburzyć porównanie lat nawet przy zachowaniu tego samego kodu gminy. Przed modelowaniem **22 automatyczne kontrole** sprawdzają m.in. kompletność, zakresy i spójność danych. Błędy krytyczne zatrzymują obliczenia.

[Panel CSV](01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) · [Słownik wskaźników](01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Jakość i ograniczenia](01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md) · [Źródło i licencja](01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md)

## Co dzieje się w gminach?

**Skąd różnica w Poznaniu?** Saldo uwzględnia rejestracje i wyrejestrowania. Na stan mogą wpływać również przeniesienia działalności, zmiany granic i korekty rejestru. W latach 2012–2024 w polskich gminach odnotowano **1 406 przypadków**, w których mimo dodatniego salda liczba przedsiębiorców spadła. Z samych sum nie da się ustalić, co dokładnie wydarzyło się w Poznaniu. To ważne przy [wyborze celu prognozy](02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/README.md).

**Czy typowa gmina wygląda jak Polska w miniaturze?** W 2024 r. w kraju przypadało **100,23 JDG na 1 000 mieszkańców**. W połowie gmin wskaźnik nie przekraczał **77,34**. Duże miasta mają większy wpływ na wskaźnik krajowy. Podobną różnicę widać w [strukturze branżowej](02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/README.md). W kraju najwięcej osób zajmowało się handlem i naprawami, a w największej liczbie gmin dominowało budownictwo.

**Która gmina najbardziej przypomina Karpacz?** Jeśli porównamy udziały branż, najbliżej Karpacza jest **Zakopane**. Gdy weźmiemy pod uwagę dynamikę rozwoju, na pierwszym miejscu znajdzie się **Radłów**, a gdy porównamy otoczenie społeczno-gospodarcze, będzie to **Wisła**. [Trzy segmentacje i wyszukiwarka podobieństw](02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md) pomagają dobrać punkt odniesienia do pytania.

**Dlaczego warto przyjrzeć się Jastarni?** W 2024 r. model regresji zaniżył liczbę JDG na 1 000 mieszkańców we wszystkich 41 gminach z grupy wyróżniającej się zakwaterowaniem i gastronomią. Według [miesięcznych tablic REGON](01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md) w Jastarni w lipcu było 838 niezawieszonych działalności, a w grudniu 277. To przykład sezonowości. Jej wpływ na błędy modelu pozostaje otwartym pytaniem.

[Przejdź do sześciu analiz i 14 notebooków](02_Analiza_gospodarki/README.md), w tym badań [koncentracji i specjalizacji](02_Analiza_gospodarki/05_Koncentracja_i_specjalizacja/01_JDG/README.md) oraz [zależności społeczno-gospodarczych](02_Analiza_gospodarki/06_Zaleznosci_spoleczno_gospodarcze/01_JDG/README.md).

## Trzy pytania o gminę

| Zadanie | Co przewidujemy na 2025 r.? | Kto może wykorzystać wynik? |
|---|---|---|
| [P001 · Zmiana stanu](03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/README.md) | O ile zmieni się stan JDG między końcem 2024 a końcem 2025 r.? | Samorząd oceniający skalę zmian na lokalnym rynku |
| [P002 · Nowe rejestracje](03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) | Ile działalności zostanie zarejestrowanych w ciągu roku? | Biuro rachunkowe planujące obsługę nowych klientów |
| [P003 · Ryzyko spadku](03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/README.md) | W których gminach stan JDG będzie niższy niż rok wcześniej? | Regionalny zespół wybierający gminy do pogłębionej analizy |

### Czy lepsza znajomość gminy pomaga prognozować?

Porównajmy wyniki lasu losowego dla trzech zestawów cech w zadaniu P002. Średni błąd bezwzględny (**MAE**) mówi, o ile rejestracji przeciętnie myliła się prognoza, niezależnie od kierunku. Tabela pokazuje średnią z czterech rocznych MAE za lata 2020–2023.

| Co wiedział model o gminie? | MAE w rejestracjach na gminę |
|---|---:|
| Prosta reguła · powtórzenie ostatniej dostępnej liczby rejestracji | 20,97 |
| Las losowy A · 8 wskaźników GUS | 20,62 |
| Las losowy B · dodatkowo 11 cech, w tym historyczna średnia rejestracji | **19,19** |
| Las losowy C · dodatkowo odległości od trzech typowych profili branżowych | 19,39 |

Historia rejestracji okazała się szczególnie przydatna. Segmentacja pomogła znaleźć gminy podobne do Karpacza, ale dodanie informacji o profilach branżowych do wariantu B nie poprawiło prognoz w walidacji.

### Jak oceniłem skuteczność modeli?

Chciałem sprawdzić, jak trafnie modele przewidują zmiany w gminach, których historię już znają. Dlatego wybrałem walidację czasową. Pierwsza prognoza dotyczyła 2020 r., a każda kolejna, aż do 2023 r., uwzględniała o rok dłuższą historię. Taki sposób oceny nie pozwala określić skuteczności modeli w gminach, których dane nigdy nie trafiły do treningu.

Na podstawie wyników walidacji zatwierdziłem wybór pięciu finalistów spośród **27 wariantów** modeli regresyjnych i klasyfikacyjnych. Każdy z pięciu modeli wytrenowano ponownie na 24 640 obserwacjach. Prognozy i zasady ich oceny zapisano przed porównaniem z rzeczywistymi wynikami za 2025 r.

W symulacji jako dzień sporządzenia prognozy przyjąłem **31 grudnia 2024 r.** Ponieważ GUS publikuje dane z opóźnieniem, za ostatni dostępny rocznik uznałem **2023**. Dane za 2024 r. posłużyły do opisu gmin i późniejszego ustalenia rzeczywistej zmiany w P001 i P003. Nie weszły do prognoz. GUS może korygować wcześniejsze dane, dlatego symulacja tylko przybliża ówczesne warunki.

[Metodologia](docs/METODOLOGIA.md) · [Wybór modeli i reguły porównania](03_Problemy_biznesowe/wspolne/README.md)

## Co pokazał test

W jednorazowym teście za **2025 r.** każda metoda dała prognozy dla 2 477 gmin. Wyniki można było porównać z rzeczywistymi danymi dla 2 436 gmin. W pozostałych 41 przypadkach zabrakło wymaganej ciągłości kodu TERYT.

**Żaden z pięciu modeli nie spełnił wszystkich kryteriów biznesowych swojego zadania.** Sprawdźmy, kiedy wystarcza prosta reguła, a kiedy model może pomóc w podjęciu decyzji.

### Karta modeli i ograniczenia zastosowań

| Zadanie i finaliści | Wynik testu | Wniosek dla użytkownika |
|---|---|---|
| **P001** · las losowy B | MAE wyniósł 17,70 osoby. Średnia z trzech historycznych zmian osiągnęła 15,95. | Przy ocenie skali zmian warto zacząć od prostej średniej. |
| **P002** · lasy losowe B i C oraz Gradient Boosting B | MAE wyniósł odpowiednio 14,17, 14,17 i 15,52 rejestracji. Powtórzenie wyniku z 2023 r. dało 13,61. | W całej próbie prosta reguła była dokładniejsza. Wielkość gminy zmienia ocenę przydatności modelu. |
| **P003** · las losowy B bez wag klas | Przy progu 0,80 model nie zgłosił żadnego alarmu. W rzeczywistości odnotowano 381 spadków. | Automatyczne alarmowanie zawiodło. Przy ograniczonym czasie analityka warto sprawdzić ranking. |

**P002 · Dla kogo prognoza była dokładniejsza?** W 2 090 gminach do 20 tys. mieszkańców las B zmniejszył MAE o **9,46%** względem prostej reguły. W 346 większych gminach zwiększył go o **22,90%**. Przewaga modelu w mniejszych gminach była widoczna już podczas walidacji i powtórzyła się w teście. To dodatkowa hipoteza sformułowana podczas walidacji. Kryteria sukcesu dotyczą całej badanej populacji.

**P003 · Co daje ranking?** Z pierwszych 247 gmin na liście można było ocenić 243. Wśród nich odnotowano **67 spadków**. Gdyby gminy wybrać losowo, zachowując te same proporcje w poszczególnych grupach wielkości, można by oczekiwać około **43 trafień**. Ranking pomaga ustalić, od których gmin zacząć analizę. Poza listą pozostało jednak 314 gmin ze spadkiem.

## Atlas JDG

### Dwa niezależne środowiska

Chciałem, żeby z wyników Atlasu mogła korzystać także osoba, która nie zna Pythona ani metod uczenia maszynowego. Dlatego rozdzieliłem pracę nad modelami od korzystania z nich.

- W **środowisku analityczno-badawczym** można pozyskiwać i przygotowywać dane, prowadzić analizy, porównywać modele i je trenować.
- W **środowisku użytkowym** wystarczy przeglądarka, żeby porównać gminy i uzyskać prognozę z wytrenowanego modelu.

Oba środowiska łączy [pakiet wdrożeniowy](INSTALL.md#demo-na-innym-komputerze) z modelami, ich konfiguracją i danymi wejściowymi. Aplikacja korzysta z niego oraz z wyników zapisanych w repozytorium. Działa bez środowiska treningowego, JupyterLab i PostgreSQL. Ten podział umożliwił wdrożenie środowiska użytkowego na serwerze Kamatera bez instalowania środowiska badawczego. [Publiczna aplikacja Atlas JDG](https://45.83.41.133/) działa w dwóch kontenerach Docker, za pośrednictwem Nginx z szyfrowanym połączeniem HTTPS. [Kod przygotowania wdrożenia](05_Aplikacja/wdrozenie/).

### Jak działa aplikacja

[![Atlas JDG z porównaniem województw i wskaźnikami dla Polski](04_Prezentacja_projektu/zrzuty/glowna.png)](05_Aplikacja/README.md)

W Atlasie JDG możesz obejrzeć profil gminy, znaleźć podobne gminy i porównać prognozy z rzeczywistymi wynikami.

Wybierz gminę i zadanie, a następnie kliknij „Prognozuj”. Interfejs **Streamlit** prześle zapytanie do **FastAPI**. **Pydantic** sprawdzi poprawność danych wejściowych, a wytrenowany model obliczy prognozę. Gdy zechcesz ją zweryfikować, kliknij „Pokaż rzeczywisty wynik”.

### Przykład z Turawy

[Wykonaj prognozę i symulację biznesową w aplikacji](https://45.83.41.133/prognoza?teryt=1609132&problem=P002).

Biuro rachunkowe zakłada, że obsłuży 5% nowo zarejestrowanych przedsiębiorców. Rezerwuje jedno miejsce na każde rozpoczęte 20 rejestracji. Ile miejsc powinno przygotować?

| Podstawa decyzji | Rejestracje | Miejsca |
|---|---:|---:|
| Ostatni dostępny rocznik | 66 | 4 |
| Prognoza lasu losowego B | 75,31 | 4 |
| Pomiar za 2025 r. | 56 | 3 |

Prosta reguła dała dokładniejszą prognozę, ale w obu przypadkach biuro zarezerwowałoby cztery miejsca. Wystarczyłyby trzy. Przy założonym koszcie 100 zł za niewykorzystane miejsce biuro straciłoby **100 zł** niezależnie od wybranej metody. Udział w rynku i koszt miejsca to założenia symulacji.

## Pierwsze uruchomienie

**Bez instalacji:** [otwórz publiczną aplikację](https://45.83.41.133/) w przeglądarce internetowej.

Poniższe instrukcje dotyczą uruchomienia projektu na własnym komputerze.

**Instrukcje instalacji** · [Linux](INSTALL.md) · [Windows 11 z Ubuntu w WSL 2](INSTALL_WINDOWS.md) · [Windows 11 w PDF](Atlas_Instrukcja_Windows.pdf)

Projekt sprawdzono na Linuksie. Instrukcja dla Windows czeka na próbę na tym systemie.

Zapisane wyniki można czytać bez instalacji. Zacznij od [analizy gmin](02_Analiza_gospodarki/README.md) albo [prognozy nowych rejestracji](03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md).

Do pracy w notebookach potrzebujesz Dockera z Compose v2, GNU Make i Pythona 3.11+. W katalogu głównym pobranego repozytorium uruchom poniższe polecenie.

```sh
make test-infra
```

Polecenie uruchamia JupyterLab i PostgreSQL w oddzielnych kontenerach oraz sprawdza połączenie z bazą. Otwórz [JupyterLab](http://127.0.0.1:8890/lab), użyj wartości `JUPYTER_TOKEN` z lokalnego pliku `.env` i wybierz [notebook 00](00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb). Usługi zatrzymasz przez `make stop`.

**Jak sprawdzić wyniki?** Otwórz [raport z testu 2025](docs/WYNIKI_TESTU_KONCOWEGO_2025.md) lub wykonaj `make quick`, żeby sprawdzić zapisane wyniki i dane bez treningu. Polecenie `make all` odtwarza pracę od archiwów GUS do walidacji za lata 2020–2023. [Instrukcja dla Linuksa](INSTALL.md) opisuje oba warianty.

**Jak uruchomić demo lokalnie?** [Atlas JDG](05_Aplikacja/README.md) korzysta z pięciu modeli. Pobierz [Atlas-2025-v1.zip](https://github.com/rav76v/atlas-przedsiebiorczosci/releases/download/v1.0.0/Atlas-2025-v1.zip) z [GitHub Releases](https://github.com/rav76v/atlas-przedsiebiorczosci/releases/tag/v1.0.0). Po [sprawdzeniu i rozpakowaniu paczki](INSTALL.md#demo-na-innym-komputerze) uruchom `make demo` i otwórz [prognozę dla Turawy](http://127.0.0.1:8502/prognoza?teryt=1609132&problem=P002). Bez paczki możesz skorzystać z [ćwiczenia z zapisanymi prognozami](04_Prezentacja_projektu/Atlas_prezentacja.html).

Trzy rozszerzenia end-to-end to [automatyczna kontrola jakości danych](01_Dane/01_GUS_BDL/notebooks/08_Walidacja_jakosci_danych.ipynb) przed modelowaniem, [interfejs Streamlit połączony z API](docs/ARCHITEKTURA.md) oraz [publiczne wdrożenie aplikacji w chmurze](https://45.83.41.133/).

[Konfiguracja środowiska](00_Infrastruktura/README.md) · [Od eksportów GUS do panelu](01_Dane/01_GUS_BDL/notebooks/README.md) · [Praca z PostgreSQL](01_Dane/database/README.md) · [Porównanie zadań](03_Problemy_biznesowe/README.md) · [Kierunki rozwoju](docs/KONCEPCJA_PROJEKTU.md) · [Weryfikacja wyników](docs/POCHODZENIE_WYDANIA.md)

## Autorstwo i wykorzystanie AI

**Rafał Sawicki** · projekt zaliczeniowy z Data Science.

Pomysł na Atlas zrodził się z dwóch pytań. Czym różnią się lokalne gospodarki i kiedy prognoza pomaga podjąć decyzję biznesową? Wybrałem gminę jako jednostkę badania, bo średnia dla powiatu może ukryć różnice między sąsiednimi gminami. W pierwszej wersji ograniczyłem badanie do osób fizycznych prowadzących działalność gospodarczą.

Zdecydowałem się na walidację czasową dla znanych gmin. Zatwierdziłem kryteria sukcesu, wybór finalistów, zamrożenie prognoz i jednorazowe otwarcie testu za 2025 r.

Postawiłem hipotezę, że w gminach turystycznych sezonowe zawieszanie działalności może częściowo wyjaśniać różnicę między liczbą wpisów a liczbą aktywnych firm. Dane roczne nie pozwalają ustalić skali tego zjawiska. Zwróciłem też uwagę na ograniczenia prognoz. W modelach brakuje informacji o innych podmiotach, w tym spółkach, oraz o sytuacji makroekonomicznej, np. inflacji i stopach procentowych.

Wykorzystanie AI. Z ChatGPT omawiałem koncepcję i interpretację wyników oraz przygotowywałem materiały, a Codex współtworzył rozwiązania techniczne, pisał i sprawdzał kod, uruchamiał uzgodnione eksperymenty oraz wspierał obsługę systemu kontroli wersji Git, w tym przygotowywanie, opisywanie i publikowanie commitów w repozytorium GitHub.

Repozytorium zawiera uporządkowane wydanie wcześniejszego projektu badawczego. [Pochodzenie danych, kodu i wyników](docs/POCHODZENIE_WYDANIA.md).
