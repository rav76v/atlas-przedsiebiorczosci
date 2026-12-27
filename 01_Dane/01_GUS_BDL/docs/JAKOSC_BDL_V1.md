# Jakość i porównywalność panelu bdl-v1

**Jednostką jest cała gmina w danym roku.** Klucz składa się z siedmiocyfrowego TERC i roku. Wydanie zawiera 34 690 różnych kluczy, 2598 kodów w całym okresie i 2360 kodów obecnych w każdym z 14 lat. Rok 2012 wyznacza początek rocznej serii P3007. Łączenie zachowuje gminy z obserwowanym stanem przedsiębiorczości, ludności lub powierzchni. Wszystkie tak wybrane jednostki mają liczbę przedsiębiorców ogółem. Uwzględniono rodzaje 1, 2 i 3. Części miejskie i wiejskie gmin miejsko-wiejskich są już w wartości całej gminy.

| Rok | Gminy | Ten sam kod rok wcześniej w panelu | Ogółem różne od sumy sekcji stanu | Ogółem różne od sumy sekcji rejestracji / wykreśleń |
|---:|---:|---:|---:|---:|
| 2012 | 2479 | — | 0 | — |
| 2013 | 2479 | 2478 | 0 | — |
| 2014 | 2479 | 2473 | 0 | — |
| 2015 | 2478 | 2475 | 1 | — |
| 2016 | 2478 | 2473 | 0 | — |
| 2017 | 2478 | 2473 | 2 | — |
| 2018 | 2478 | 2471 | 15 | — |
| 2019 | 2477 | 2467 | 14 | 3 / 8 |
| 2020 | 2477 | 2473 | 14 | 4 / 3 |
| 2021 | 2477 | 2467 | 13 | 1 / 3 |
| 2022 | 2477 | 2467 | 13 | 2 / 8 |
| 2023 | 2477 | 2462 | 12 | 1 / 4 |
| 2024 | 2477 | 2443 | 12 | 0 / 0 |
| 2025 | 2479 | 2470 | 93 | 32 / 21 |

### Co mierzą stany i przepływy

P3007 mierzy stan osób fizycznych prowadzących działalność gospodarczą w REGON na koniec roku. Wybrano okres „rok”, a branża oznacza przeważającą działalność. GUS wyłącza osoby prowadzące wyłącznie indywidualne gospodarstwa rolne. P2823 i P2824 obejmują nowo zarejestrowane lub wyrejestrowane osoby fizyczne sektora prywatnego w roku. Katalog obejmuje różne poziomy od 2003 r.; w rzeczywistych eksportach gminnych dla tych dwóch zmiennych liczby zaczynają się w 2009 r. Obie kolumny są kompletne w całym panelu. Dotyczą zdarzeń rejestrowych. Zawieszenie działalności nie jest wyrejestrowaniem. [P3007](https://bdl.stat.gov.pl/bdl/metadane/cechy/3007) · [P2823](https://bdl.stat.gov.pl/bdl/metadane/cechy/2823) · [P2824](https://bdl.stat.gov.pl/bdl/metadane/cechy/2824)

P3940 i P3942 publikują również agregaty gminne, mimo że najniższy poziom wskazany w katalogu to miejscowość statystyczna. Wybrano formę „Osoby fizyczne prowadzące działalność gospodarczą”. Sekcje A–R są bezpośrednie. STU jest sumą grupy „S i T” oraz sekcji U, zgodnie z układem P3007. Wszystkie 38 kolumn przepływów ma komplet w 17 341 wierszach z lat 2019–2025. W każdym z tych wierszy ogółem z P3940 zgadza się z P2823, a ogółem z P3942 z P2824. Jest to empiryczna kontrola zgodności populacji i poziomu agregacji. Za lata 2012–2018 kolumny przepływów branżowych są puste. [P3940](https://bdl.stat.gov.pl/bdl/metadane/cechy/3940) · [P3942](https://bdl.stat.gov.pl/bdl/metadane/cechy/3942)

**Próba niezależna.** W powiecie bocheńskim sprawdzono 102 unikalne miejscowości statystyczne dla 2024 r. Przypisanie wykorzystuje jednostki nadrzędne BDL. Część miejską i wiejską Nowego Wiśnicza połączono w całą gminę. Porównano sumę stanu z P3254, oba przepływy ogółem i obie wartości sekcji F. Wszystkie 45 sum miało pełny skład i zgadzało się z wartością gminną. P3254 jest alternatywnym źródłem **stanu**. Do produkcji panelu użyto oficjalnych agregatów gminnych. Wynik jednej próby nie rozstrzyga kompletności wszystkich miejscowości Polski we wszystkich latach. [Wyniki 9 × 5](../processed/bdl-v1/proba_bochenska.csv) · [Metadane P3254](https://bdl.stat.gov.pl/bdl/metadane/cechy/3254)

**Sumy branżowe.** Odchylenia występują w 189 wierszach dla stanu, 43 dla rejestracji i 47 dla wyrejestrowań. Maksymalna różnica bezwzględna wynosi odpowiednio 16, 3 i 5. Zachowano wszystkie wartości; GUS wskazuje m.in. niepełność informacji o działalności przeważającej lub lokalizacji w rejestrze. Od 2025 r. obowiązuje PKD 2025, a w okresie przejściowym GUS prezentuje objęte tym opracowaniem agregaty wg PKD 2007, przekodowując działalności zgłoszone wg PKD 2025. Oznaczenia kolumn są spójne, lecz przekodowanie i brak danych o działalności mogą wpływać na porównania. Większej rozbieżności za 2025 r. nie przypisano automatycznie pojedynczej przyczynie. [Informacja GUS o przeliczaniu REGON](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/liczba-podmiotow-w-rejestrze-regon-tablice/)

### Dostępność i definicje dodatkowych wskaźników

Zakres lat w tabeli dotyczy panelu. Szczegółowe definicje wybranych wymiarów, identyfikatory poszczególnych sekcji, jednostki opracowania i oryginalne jednostki BDL podaje [słownik zmiennych](../processed/bdl-v1/slownik.csv). Dla przepływów „osoby” to liczebność nowo zarejestrowanych lub wyrejestrowanych osób fizycznych. Kwoty budżetowe i wynagrodzenia podano w złotych nominalnych.

| Podgrupa i identyfikatory | Definicja i okres | Pokrycie i ograniczenia |
|---|---|---|
| P1342 · 34038, 149, 152, 155 | Ludność na 31 XII, obie płcie. Wiek przedprodukcyjny do 17 lat, produkcyjny 18–59 lat u kobiet i 18–64 u mężczyzn, poprodukcyjny powyżej tych progów | 2012–2025, komplet. Suma trzech grup wieku zgadza się z ogółem. Od 2020 r. dane bilansowe uwzględniają NSP 2021; na styku 2019/2020 możliwa przerwa |
| P1944 · 10514 | Osoby zarejestrowane jako bezrobotne na koniec grudnia | 2012–2025, komplet. Iloraz przez ludność w wieku produkcyjnym opisuje udział w tej populacji. Oficjalna stopa bezrobocia ma inny mianownik |
| P1410 · 1 | Powierzchnia geodezyjna wg GUGiK w hektarach, stan 1 I | 2012–2025, komplet. Metody pomiaru i rewizje powierzchni mają znaczenie oprócz faktycznych zmian granic |
| P1350 · 1365224, 1365229, 1365234 | Zameldowania, wymeldowania i saldo migracji na pobyt stały ogółem w ciągu roku; obejmują ruch wewnętrzny i zagraniczny | 2012–2025. Za 2015 r. GUS wskazuje problemy z jakością migracji zagranicznych. Brak obu strumieni dla 2478 gmin. W saldzie 2449 braków i 29 źródłowych zer z atrybutem „z”. Wyłącz 2015 z porównań całkowitych migracji lub jawnie oznacz ten rok |
| P1873 · 68 | Przyrost naturalny w osobach w roku, urodzenia żywe minus zgony ogółem według USC | 2012–2025. Dopuszczalne liczby ujemne i zero |
| P4280 · 1650726 | Pracujący w gospodarce narodowej według miejsca zamieszkania, stan na koniec grudnia, obie płcie | 2022–2025, wszystkie gminy w tych latach. Starsze badania według miejsca pracy mają inną podstawę. Sprawdzona alternatywa P4283/1651761 ma poziom powiatowy |
| P2497 · 64428 | Średnie miesięczne wynagrodzenie brutto w roku w **powiecie**, przypisane każdej jego gminie. Zakres podmiotów: co najmniej 10 pracujących oraz sfera budżetowa niezależnie od wielkości | 2012–2025; dwa braki dla Jastrzębia-Zdroju (2022, 2023). Powtórzenie płacy w gminach jednego powiatu nie oznacza odrębnych pomiarów |
| P2621 · 76037, P2622 · 76070, P2633 · 76450 | Roczne wykonanie budżetu: dochody ogółem, dochody własne i wydatki majątkowe inwestycyjne, gminy łącznie z miastami na prawach powiatu | 2012–2025; po jednym braku w Boguszowie-Gorcach w 2019 r. Miasta na prawach powiatu wykonują także zadania powiatowe. Reforma finansowania JST od 2025 r. wpływa na porównywalność dochodów. Przed porównywaniem realnej siły nabywczej potrzebny jest deflator |

[Ludność i definicje wieku](https://bdl.stat.gov.pl/bdl/metadane/metryka/1342) · [Migracje i uwaga za 2015](https://bdl.stat.gov.pl/bdl/metadane/metryka/1350) · [Powierzchnia](https://bdl.stat.gov.pl/bdl/metadane/metryka/1410) · [Pracujący według miejsca zamieszkania](https://bdl.stat.gov.pl/bdl/metadane/metryka/4280) · [Reforma dochodów JST](https://www.gov.pl/web/finanse/szacunkowe-wykonanie-budzetu-panstwa-w-2025-r)

### Terytorium, odstające wartości i kompletność

Liczebności roczne zgadzają się z historią podziału administracyjnego GUS. Rozpoznano 32 092 pary kolejnych lat o tym samym siedmiocyfrowym kodzie. Nowy kod po zmianie rodzaju gminy otwiera nową serię. W 2025 r. wchodzi dziewięć kodów i znika siedem. Powstały m.in. Szczawa (1207132) i Grabówka (2002162). Dla dziewięciu nowych kodów pozostają puste dwie miary wymagające poprzedniego roku. W 2025 r. wszystkie 75 wskaźników jest dostępnych dla wszystkich 2479 gmin. [Historia podziału administracyjnego GUS](https://stat.gov.pl/statystyka-regionalna/jednostki-terytorialne/podzial-administracyjny-polski/) · [Zmiany terytorialne GUS za 2025, s. 13–17](https://stat.gov.pl/files/gfx/portalinformacyjny/en/defaultaktualnosci/3286/4/19/1/area_and_population_in_the_territorial_profile_2025.pdf#page=13)

**Przykład ryzyka dla prognozy.** Supraśl zachował kod 2002093. W roku utworzenia Grabówki stan przedsiębiorców Supraśla spadł o 1499, przy saldzie rejestracji +3. Reszta wynosi −1502. Zielona Góra w 2015 r. miała wzrost stanu o 2116, saldo +85 i resztę +2031. Takie przypadki pozostają w źródle. Przy 32 092 porównaniach reszta jest ujemna 19 114 razy, zerowa 2380 razy i dodatnia 10 598 razy. Obejmuje skutki przeniesień, zmian terytorialnych i korekt rejestru. W analizie branż dochodzą zmiany przeważającej działalności. Z samej reszty nie da się ustalić liczebności żadnej z tych przyczyn.

Wśród takich samych kodów odnotowano zmiany powierzchni m.in. dla 1633 gmin w 2022 r. i 823 w 2025 r. To sygnał do kontroli, także przy niewielkiej zmianie geodezyjnej. Plik zmian kodów nie jest pełną kartoteką zmian granic. Przed prognozą dla stałego obszaru potrzebna jest decyzja o przerwach lub harmonizacji z historycznymi zmianami TERYT/PRG. [Opis rejestru TERYT](https://eteryt.stat.gov.pl/eTeryt/rejestr_teryt/ogolna_charakterystyka_systemow_rejestru/ogolna_charakterystyka_systemow_rejestru.aspx)

Weryfikacja obejmuje pełny klucz, unikalność pomiaru w podgrupie, jednostkę, niedopuszczalne liczby ujemne dla liczebności, kontrolę sum wieku, salda migracji tam, gdzie dostępne są trzy składowe, oraz obie miary stan–saldo. Oznaczenie „M” sygnalizuje zmianę metodologiczną w 2014 r.; „x” oznacza brak informacji, tajemnicę lub pozycję niecelową; „z” może oznaczać uzasadnione zero bilansowe. Puste komórki i rzeczywiste zera zachowano osobno. [Atrybuty przypisane do komórek](../processed/bdl-v1/atrybuty.csv) · [Rozkład braków dla każdej cechy](../processed/bdl-v1/pokrycie.csv)

### Daty publikacji i test prognostyczny

**Rok 2025 był rokiem testowym.** Wykonano kontrole kluczy, jednostek, dostępności i zgodności ze źródłami. Panel jest migawką pobraną **2 grudnia 2026 r.** Za ten sam rok źródła ukazywały się w różnych terminach. Przykładowo GUS opublikował miesięczne tablice REGON za grudzień 2025 r. **12 stycznia 2026 r.**, w tym tablicę osób fizycznych wg gmin i sekcji. Portal BDL przy pobieraniu wskazywał aktualizacje m.in. **30 marca 2026 r.** dla P3940, **2 kwietnia** dla P2823/P2824/P3942, **19 maja** dla P1342 i **8 września** dla P2497. Pole `aktualizacja_api` w słowniku to ostatnia aktualizacja podgrupy wg API, która może różnić się od daty w interfejsie. Harmonogram zasilenia BDL podaje daty **planowane**. Pierwszej publikacji każdej historycznej komórki ani jej ówczesnej wartości nie ustalono. [Wydanie REGON za grudzień 2025](https://publikacje.new.stat.gov.pl/portal-publikacje/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2025) · [Stan zasilenia BDL](https://bdl.stat.gov.pl/bdl/pomoc/stanzasilenia?active=1)

**Informacja o dostępności.** W symulacji na 31 grudnia 2024 r. dopuszczono dane wejściowe i etykiety treningowe do 2023 r. To ograniczenie nie usuwa ryzyka późniejszych rewizji wartości historycznych. Przy interpretacji uwzględnij zmiany terytorialne, braki migracji w 2015 r., późny początek danych o pracujących i zmianę PKD w 2025 r. Odtworzenie pliku panelu pozostaje osobną kontrolą techniczną. Nie uruchamia jednorazowej oceny prognoz.

**Porównanie historyczne.** Za okres 2020–2024 potwierdzono ponownie zgodność wszystkich **284 855 wartości** istniejącego zbioru. Odtworzenie całego CSV z oryginalnych ZIP dało ten sam SHA-256. [Instrukcja odtworzenia](../README.md)
