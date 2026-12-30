# Jakość i porównywalność danych GUS · bdl-v1

W [panelu gmin](../processed/bdl-v1/panel.csv) mamy **34 690 wierszy za lata 2012–2025**. Każdy wiersz opisuje jedną gminę w jednym roku. Para `teryt` i `rok` jednoznacznie wskazuje obserwację.

**Liczbę nowych rejestracji w gminie możemy śledzić od 2012 r. Jeśli interesuje nas samo budownictwo, musimy zacząć od 2019 r.** To, które lata nadają się do porównania, zależy od wybranych wskaźników.

## Dostępność danych

| Co porównujemy | Lata w panelu | Na co zwrócić uwagę |
|---|---|---|
| Liczba przedsiębiorców ogółem i w 19 grupach PKD | 2012–2025 | Stan w rejestrze REGON na koniec roku obejmuje również [działalności zawieszone](../../00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md). |
| Rejestracje i wyrejestrowania ogółem | 2012–2025 | Liczymy zdarzenia w ciągu roku. Zawieszenie działalności nie oznacza wyrejestrowania. |
| Rejestracje i wyrejestrowania według branż | 2019–2025 | Wszystkie 38 kolumn ma komplet danych dla 17 341 par gmina–rok. Wcześniejsze pola pozostają puste. |
| Ludność, grupy wieku, powierzchnia, bezrobotni i przyrost naturalny | 2012–2025 | Dane są kompletne. Przy porównywaniu ludności w latach 2019 i 2020 trzeba uwzględnić zmianę podstawy obliczeń po spisie powszechnym. |
| Migracje | 2012–2025 | W 2015 r. brakuje zameldowań i wymeldowań dla wszystkich 2 478 gmin. Ten rok pomijam przy porównywaniu migracji ogółem. |
| Pracujący według miejsca zamieszkania | 2022–2025 | Starsze dane według miejsca pracy odpowiadają na inne pytanie. |
| Przeciętne wynagrodzenie brutto | 2012–2025 | To średnia dla powiatu. Brakuje dwóch wartości dla Jastrzębia-Zdroju za lata 2022 i 2023. |
| Dochody i wydatki inwestycyjne gmin | 2012–2025 | W 2019 r. w Boguszowie-Gorcach brakuje wszystkich trzech wartości budżetowych. |

**Puste pole i zero mają różne znaczenie.** Jeśli w kolumnie `rej_F` za 2018 r. widzimy puste pole, nie wiemy, ile działalności budowlanych zarejestrowano w tej gminie. Wpisanie zera sugerowałoby, że nie zarejestrowano żadnej.

[Słownik kolumn](../processed/bdl-v1/slownik.csv) · [Liczba dostępnych i brakujących wartości według roku](../processed/bdl-v1/pokrycie.csv) · [Oznaczenia GUS przy poszczególnych wartościach](../processed/bdl-v1/atrybuty.csv)

## Zmiany kodów i granic gmin

W ciągu 14 lat w panelu pojawiło się 2 598 różnych kodów gmin. Spośród nich 2 360 występuje w każdym roku. Liczbę przedsiębiorców rok do roku można zestawić dla **32 092 par kolejnych lat z tym samym kodem**. Przy takich porównaniach warto sprawdzić dwie sytuacje.

**Ta sama nazwa, nowy kod.** W 2024 r. Końskowola widnieje pod kodem `0614052`, a w 2025 r. pod kodem `0614053`. Zmienił się rodzaj gminy. W panelu nowy kod rozpoczyna osobną serię. Dlatego w 2025 r. mamy komplet 75 wskaźników dla wszystkich 2 479 gmin, ale dla dziewięciu nowych kodów nie wyliczamy wartości w kolumnach `zmiana_stanu` i `roznica_stan_saldo`.

**Ten sam kod, inne granice.** W 2025 r. z części gminy Supraśl powstała Grabówka. Supraśl zachował kod `2002093`. Liczba zarejestrowanych przedsiębiorców spadła o 1 499, choć zarejestrowano o trzy działalności więcej, niż wyrejestrowano. Sam spadek liczby wpisów mógłby więc prowadzić do błędnego wniosku o masowym zamykaniu firm.

[Zmiany kodów w panelu](../processed/bdl-v1/zmiany_kodow.csv) · [Historia podziału administracyjnego GUS](https://stat.gov.pl/statystyka-regionalna/jednostki-terytorialne/podzial-administracyjny-polski/) · [Zmiany terytorialne GUS za 2025, s. 13–17](https://stat.gov.pl/files/gfx/portalinformacyjny/en/defaultaktualnosci/3286/4/19/1/area_and_population_in_the_territorial_profile_2025.pdf#page=13)

<details>
<summary>Dobór gmin i obliczanie zmian rok do roku</summary>

W panelu uwzględniłem całe gminy miejskie, wiejskie i miejsko-wiejskie (rodzaje 1, 2 i 3 w systemie TERC). Części miejskiej i wiejskiej nie doliczam drugi raz. Do połączenia tablic wystarczała dostępność przynajmniej jednej z trzech wielkości – liczby przedsiębiorców, liczby ludności lub powierzchni. Wszystkie wybrane gminy mają podaną liczbę przedsiębiorców.

Od zmiany stanu odejmuję saldo rejestracji. W 19 114 przypadkach wynik był ujemny, w 2 380 wynosił zero, a w 10 598 był dodatni. W Zielonej Górze w 2015 r. stan wzrósł o 2 116 przy saldzie rejestracji +85. Różnica wyniosła więc +2 031. Poza zmianami granic na wynik mogą wpływać przeniesienia działalności i korekty rejestru, a w obrębie branż również zmiany działalności przeważającej. Z samej różnicy nie ustalimy udziału każdej z tych przyczyn.

Zmiana powierzchni przy tym samym kodzie jest wskazówką do sprawdzenia granic. Może też wynikać z korekty pomiaru geodezyjnego. W 2022 r. powierzchnia zmieniła się w 1 633 gminach, a w 2025 r. w 823. Porównanie dokładnie tego samego obszaru przez wiele lat wymagałoby dodatkowo sprawdzenia historii podziału terytorialnego i przebiegu granic.

[Opis rejestru TERYT](https://eteryt.stat.gov.pl/eTeryt/rejestr_teryt/ogolna_charakterystyka_systemow_rejestru/ogolna_charakterystyka_systemow_rejestru.aspx)

</details>

## Kontrola sum branżowych

W każdej gminie porównałem sumę 19 grup PKD z wartością ogółem opublikowaną przez GUS. W tabeli liczę wiersze, w których te liczby się różnią.

| Porównanie | Sprawdzone wiersze | Wiersze z różnicą | Największa różnica bezwzględna |
|---|---:|---:|---:|
| Stan na koniec roku | 34 690 | 189 | 16 |
| Nowe rejestracje | 17 341 | 43 | 3 |
| Wyrejestrowania | 17 341 | 47 | 5 |

Zachowałem zarówno oficjalną wartość ogółem, jak i liczby w poszczególnych branżach. Gdy suma jest niższa, nie ma podstaw, żeby przypisać brakujące osoby do wybranej branży.

**W 2025 r. różnice występują częściej.** W tym roku rozpoczęło się przejście na PKD 2025. W wykorzystanych zestawieniach GUS prezentował dane według PKD 2007, przeliczając nowe kody. Znaczenie mogą mieć też braki informacji o przeważającej działalności lub lokalizacji. Nie ustaliłem, w jakim stopniu każdy z tych czynników wpłynął na wynik. [Informacja GUS o przeliczaniu REGON](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/liczba-podmiotow-w-rejestrze-regon-tablice/)

<details>
<summary>Wyniki kontroli dla każdego roku (2012–2025)</summary>

Trzy ostatnie kolumny podają liczbę gmin, w których suma branż różni się od wartości ogółem. Kreska oznacza, że porównanie było niemożliwe.

| Rok | Gminy | Ten sam kod rok wcześniej | Stan | Rejestracje | Wyrejestrowania |
|---:|---:|---:|---:|---:|---:|
| 2012 | 2479 | — | 0 | — | — |
| 2013 | 2479 | 2478 | 0 | — | — |
| 2014 | 2479 | 2473 | 0 | — | — |
| 2015 | 2478 | 2475 | 1 | — | — |
| 2016 | 2478 | 2473 | 0 | — | — |
| 2017 | 2478 | 2473 | 2 | — | — |
| 2018 | 2478 | 2471 | 15 | — | — |
| 2019 | 2477 | 2467 | 14 | 3 | 8 |
| 2020 | 2477 | 2473 | 14 | 4 | 3 |
| 2021 | 2477 | 2467 | 13 | 1 | 3 |
| 2022 | 2477 | 2467 | 13 | 2 | 8 |
| 2023 | 2477 | 2462 | 12 | 1 | 4 |
| 2024 | 2477 | 2443 | 12 | 0 | 0 |
| 2025 | 2479 | 2470 | 93 | 32 | 21 |

</details>

<details>
<summary>Porównanie tablic GUS i sposób grupowania branż</summary>

- [P3007](https://bdl.stat.gov.pl/bdl/metadane/cechy/3007) zawiera stan na koniec roku według przeważającej działalności. GUS wyłącza osoby prowadzące wyłącznie indywidualne gospodarstwa rolne.
- [P2823](https://bdl.stat.gov.pl/bdl/metadane/cechy/2823) i [P2824](https://bdl.stat.gov.pl/bdl/metadane/cechy/2824) podają roczne liczby nowo zarejestrowanych i wyrejestrowanych osób fizycznych sektora prywatnego.
- [P3940](https://bdl.stat.gov.pl/bdl/metadane/cechy/3940) i [P3942](https://bdl.stat.gov.pl/bdl/metadane/cechy/3942) zawierają także podział według branż. Sekcje A–R wykorzystałem bez zmian. Grupę „S i T” połączyłem z sekcją U, aby uzyskać grupę STU zgodną z układem P3007.

Dla wszystkich 17 341 wierszy z lat 2019–2025 wartości **ogółem z dwóch różnych tablic** były zgodne dla rejestracji i wyrejestrowań. To osobna kontrola. Dwie tablice mogą podawać ten sam wynik ogółem, nawet jeśli suma szczegółowych kategorii w jednej z nich jest od niego mniejsza.

</details>

## Próba kontrolna w powiecie bocheńskim

Dla 2024 r. zsumowałem dane ze 102 miejscowości statystycznych i porównałem je z wynikami GUS dla dziewięciu całych gmin. W każdej sprawdziłem pięć wielkości. **Wszystkie 45 porównań dało zgodne wyniki.**

Przykład dla gminy wiejskiej Bochnia (`1201022`) pokazuje, jak wyglądała taka kontrola.

| Wskaźnik | Suma dla 31 miejscowości | Wynik GUS dla gminy |
|---|---:|---:|
| Przedsiębiorcy na koniec roku | 1 781 | 1 781 |
| Nowe rejestracje | 129 | 129 |
| Wyrejestrowania | 85 | 85 |
| Nowe rejestracje w budownictwie | 39 | 39 |
| Wyrejestrowania w budownictwie | 27 | 27 |

Próba obejmuje jeden powiat i jeden rok. W panelu dla całej Polski korzystam z wartości opublikowanych przez GUS dla gmin. Sumy dla miejscowości posłużyły do ich sprawdzenia.

[Wszystkie wyniki próby](../processed/bdl-v1/proba_bochenska.csv) · [Dane o przedsiębiorcach według miejscowości – P3254](https://bdl.stat.gov.pl/bdl/metadane/cechy/3254)

## Kontrola przed modelowaniem

W symulacji prognozy na 2025 r. przyjąłem datę decyzji **31 grudnia 2024 r.** Do przygotowania cech i treningu dopuściłem dane tylko do końca 2023 r. Dlatego [raport automatycznych kontroli](jakosc_rozwoj.csv) obejmuje **29 734 wiersze z lat 2012–2023**.

Każdy wiersz raportu CSV opisuje jedną kontrolę. Spośród 22 kontroli 16 zakończyło się wynikiem `OK`, 3 zwróciły `WARNING`, a 3 miały charakter informacyjny (`INFO`). Żadna nie zgłosiła błędu `ERROR`, który zatrzymałby obliczenia.

| Ostrzeżenie | Liczba wierszy panelu | Znaczenie dla analizy |
|---|---:|---|
| Luki źródła | 24 782 | W wierszu brakuje przynajmniej jednego pomiaru z udokumentowanego powodu. Jeśli analizujemy wyłącznie rejestracje ogółem, brak liczby pracujących nie przeszkadza w wykorzystaniu wiersza. |
| Sekcje | 84 | Suma 19 grup PKD różni się od liczby przedsiębiorców ogółem. Po doliczeniu 12 przypadków z 2024 r. i 93 z 2025 r. otrzymujemy 189 dla pełnego panelu. |
| Historia | 7 617 | Do obliczenia trzech kolejnych zmian potrzeba czterech rocznych stanów. Takiej historii brakuje m.in. na początku zbioru i po zmianie kodu gminy. |

Ten sam wiersz może wywołać kilka ostrzeżeń. Nie dodajemy tych trzech liczb, gdy chcemy ustalić, ilu obserwacji dotyczą ostrzeżenia.

<details>
<summary>Odczyt i odtworzenie raportu CSV</summary>

Kolumny `kontrola` i `warunek` opisują sprawdzaną regułę. W `wynik` znajdziemy status, a w `liczba` liczbę przypadków wskazanych przez tę regułę. Na przykład w wierszu „Lata” liczba 29 734 oznacza wszystkie dostępne obserwacje. Kolumna `przyklady` podaje wybrane pary kod–rok. Dwie ostatnie kolumny wyjaśniają wynik i wskazują, czy można kontynuować obliczenia.

Kontrolę uruchamiamy z katalogu głównego projektu.

```sh
make validate
```

[Skrypt kontroli jakości](../src/jakosc.py) zapisuje nowy raport w `01_Dane/01_GUS_BDL/work/raporty/jakosc.csv`. Następnie [Makefile](../../../Makefile) porównuje ten plik bajt po bajcie z `docs/jakosc_rozwoj.csv`. Ten drugi plik jest wzorcem, dlatego pozostawiam go bez ręcznych zmian.

[Notebook 08](../notebooks/08_Walidacja_jakosci_danych.ipynb) pokazuje na kopiach danych, jak działają kontrole m.in. po usunięciu wymaganej wartości lub powieleniu wiersza.

</details>

## Ograniczenia prognozy

Rok 2025 posłużył do jednorazowej oceny prognoz. [Pliki źródłowe](ZRODLO_I_LICENCJA.md) pobrano 2 grudnia 2026 r., więc także starsze roczniki mogą zawierać późniejsze korekty GUS. Pole `aktualizacja_api` w słowniku podaje datę aktualizacji całej podgrupy. Nie wiemy, kiedy po raz pierwszy opublikowano każdą wartość ani czy od tego czasu się zmieniła.

To ograniczenie dotyczy nawet poprawnie odtworzonego panelu. Możemy sprawdzić, czy dziś z tych samych plików uzyskamy identyczny wynik. Nie możemy zagwarantować, że dokładnie te wartości były dostępne w dniu podejmowania decyzji.

<details>
<summary>Definicje wskaźników i wyjątki ważne przy porównaniach</summary>

| Wskaźnik i podgrupa BDL | Szczegóły pomiaru |
|---|---|
| Ludność · P1342 | Stan na 31 grudnia. Wiek przedprodukcyjny obejmuje osoby do 17 lat, produkcyjny kobiety w wieku 18–59 lat i mężczyzn w wieku 18–64 lat, a poprodukcyjny osoby starsze. Suma trzech grup zgadza się z liczbą ludności. Od 2020 r. bilanse uwzględniają wyniki spisu z 2021 r. |
| Bezrobotni · P1944 | Osoby zarejestrowane na koniec grudnia. Dzieląc ich liczbę przez liczbę mieszkańców w wieku produkcyjnym, otrzymujemy udział w tej grupie. Oficjalna stopa bezrobocia ma inny mianownik. |
| Powierzchnia · P1410 | Powierzchnia geodezyjna w hektarach według stanu na 1 stycznia. |
| Migracje · P1350 | Zameldowania i wymeldowania na pobyt stały obejmują ruch krajowy i zagraniczny. W 2015 r. wystąpiły problemy z jakością danych o migracjach zagranicznych. W kolumnie salda jest 2 449 braków i 29 zer oznaczonych przez GUS literą `z`. Zachowałem to rozróżnienie. |
| Przyrost naturalny · P1873 | Liczba urodzeń żywych pomniejszona o liczbę zgonów w ciągu roku. Wartość ujemna jest prawidłowa, gdy zgonów było więcej niż urodzeń. |
| Pracujący · P4280 | Stan na koniec grudnia, według miejsca zamieszkania. W latach 2022–2025 dostępny dla wszystkich gmin. |
| Wynagrodzenia · P2497 | Przeciętne miesięczne wynagrodzenie brutto w powiecie. Pomiar obejmuje podmioty, w których pracuje co najmniej 10 osób oraz sferę budżetową niezależnie od wielkości. Powtórzenie tej wartości w kilku gminach nie daje kilku niezależnych pomiarów. |
| Finanse · P2621, P2622, P2633 | Roczne dochody ogółem, dochody własne i wydatki inwestycyjne. Miasta na prawach powiatu realizują również zadania powiatowe. Przy porównaniach z 2025 r. trzeba uwzględnić zmianę zasad finansowania samorządów. |

Wynagrodzenia i kwoty budżetowe podano w złotych nominalnych. Porównanie siły nabywczej w różnych latach wymaga uwzględnienia zmian cen.

W plikach GUS oznaczenie `M` wskazuje na zmianę metodologiczną w 2014 r., `x` może oznaczać m.in. brak informacji lub tajemnicę statystyczną, a `z` może oznaczać zero wynikające z bilansu.

[Ludność i definicje wieku](https://bdl.stat.gov.pl/bdl/metadane/metryka/1342) · [Migracje i uwaga za 2015](https://bdl.stat.gov.pl/bdl/metadane/metryka/1350) · [Powierzchnia](https://bdl.stat.gov.pl/bdl/metadane/metryka/1410) · [Pracujący według miejsca zamieszkania](https://bdl.stat.gov.pl/bdl/metadane/metryka/4280) · [Reforma dochodów JST](https://www.gov.pl/web/finanse/szacunkowe-wykonanie-budzetu-panstwa-w-2025-r)

</details>

<details>
<summary>Terminy publikacji i wcześniejsze kontrole wydania</summary>

GUS opublikował miesięczne tablice REGON za grudzień 2025 r. 12 stycznia 2026 r. W dniu pobrania plików w BDL widniały różne daty aktualizacji podgrup w 2026 r. Dla P3940 był to 30 marca, dla P2823, P2824 i P3942 – 2 kwietnia, dla P1342 – 19 maja, a dla P2497 – 8 września. Daty w interfejsie mogą się różnić od dat podanych przez API. Harmonogram BDL zawiera terminy planowane.

[Wydanie REGON za grudzień 2025](https://publikacje.new.stat.gov.pl/portal-publikacje/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2025) · [Stan zasilenia BDL](https://bdl.stat.gov.pl/bdl/pomoc/stanzasilenia?active=1)

Podczas przygotowania wydania porównano 284 855 wartości z wcześniejszym zbiorem za lata 2020–2024. Wszystkie były zgodne. Po odtworzeniu panelu z archiwów ZIP uzyskano także tę samą sumę kontrolną SHA-256. [Instrukcja odtworzenia](../README.md) opisuje kontrolę techniczną bez ponownego uruchamiania testu prognoz.

</details>

[Wróć do opisu panelu](../README.md) · [Otwórz raport automatycznych kontroli](jakosc_rozwoj.csv)
