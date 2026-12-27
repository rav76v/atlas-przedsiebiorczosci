# Wskaźniki z obszaru 06 do sprawdzenia w kolejnych badaniach

[Powrót do analizy](README.md) · [Wzory w Pythonie](src/wskazniki_spoleczne.py) · [Słownik GUS](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**Jak czytam tabelę.** L to ludność, N to stan osób prowadzących działalność według REGON, S to suma 19 grup PKD. Podaję lata analizowane w bdl-v1, z wyłączeniem 2025 r. Znak „od” oznacza pierwszy możliwy rocznik w tym panelu. Braki pozostają brakami. Kolumny P to propozycje, jaką informację sprawdziłbym dla zmiany stanu (P001), liczby rejestracji (P002) i spadku (P003). Przydatność każdej cechy pozostaje otwarta.

## Cechy otoczenia

| Cecha | Wzór i interpretacja | Historia do 2024 | Segmentacja | P001 | P002 | P003 | Ograniczenia i dostępność |
|---|---|---|---|---|---|---|---|
| `wiek_przed_pct` | 100 × wiek_przed / L, udział osób przed wiekiem produkcyjnym | od 2012 | profil rodzin | struktura popytu | popyt na usługi | zmiany demografii | Razem z kolejnymi dwiema daje 100%. Potrzebny opublikowany bilans ludności. |
| `wiek_prod_pct` | 100 × wiek_prod / L, udział wieku produkcyjnego | od 2012 | potencjalne zasoby pracy | tło tempa | baza potencjalnych wejść | porównanie grup wieku | Wspólny mianownik z J. Wiek nie mówi o aktywności zawodowej. |
| `wiek_po_pct` | 100 × wiek_po / L, udział wieku poprodukcyjnego | od 2012 | starzenie ludności | zmiany popytu | struktura klientów | presja demograficzna | Dane o mieszkańcach nie określają wieku właścicieli firm. |
| `bezrobotni_na_100_prod` | 100 × bezrobotni / wiek_prod, liczba zarejestrowanych bezrobotnych względem grupy wieku | od 2012 | rynek pracy | otoczenie zmian | sytuacja przy wejściu | tło spadków | Inna podstawa niż stopa bezrobocia. Oba składniki muszą być dostępne. |
| `pracujacy_na_100` | 100 × pracujacy_grudzien / L, pracujący mieszkańcy na 100 osób | od 2022 | aktywność mieszkańców | krótki wariant | krótki wariant | krótki wariant | Tylko trzy roczniki. Sprawdziłbym osobno, bez wypełniania starszych lat zerami. |
| `migracje_na_1000` | 1000 × saldo_migracji / L, przewaga napływu lub odpływu | od 2012 bez 2015 | kierunek migracji | zmiana lokalnego rynku | nowe potrzeby | odpływ | Brak pełnych strumieni w 2015. Nie znam salda przyszłego roku. |
| `przyrost_na_1000` | 1000 × przyrost_naturalny / L, urodzenia minus zgony na 1000 | od 2012 | ruch naturalny | zmiana bazy ludności | tło popytu | ubytek ludności | Współzależność z wiekiem. Potrzebny pełny rocznik. |
| `dochody_na_os` | dochody_zl / L, budżet w zł na mieszkańca | od 2012¹ | skala budżetu | tło fiskalne | zasoby lokalne | wahania finansów | Wpływ transferów i wspólnego mianownika z J. |
| `wlasne_na_os` | dochody_wlasne_zl / L, własne zł na mieszkańca | od 2012¹ | baza dochodów | lokalna skala dochodów | tło rynku | zmiana zasobów | Możliwa odwrotna zależność z J. Wspólny licznik z udziałem własnych. |
| `wlasne_pct` | 100 × dochody_wlasne_zl / dochody_zl, udział własnych | od 2012¹ | struktura finansów | kontekst wzrostu | profil rynku | tło zmian | Zależy także od transferów. Nie używam sprawozdań z przyszłości. |
| `inwestycje_na_os` | wydatki_inwest_zl / L, inwestycje w zł na mieszkańca | od 2012¹ | skala inwestycji | kontekst rozbudowy | popyt lokalny | wahania wydatków | Jedna inwestycja może zmienić ranking małej gminy. Liczy się wykonanie budżetu. |
| `placa_powiat_zl` | jedna kwota brutto na powiat i rok, bez sumowania kopii | od 2012² | otoczenie powiatu | rynek pracy | alternatywa zatrudnienia | regionalne tło | Nie przypisuję poziomu płac gminie. W 06 porównuję tylko z 1000 × ΣN / ΣL w powiecie. |

¹ Brak finansów Boguszowa-Gorc w 2019 r. Kwoty nominalne, różne zadania miast na prawach powiatu. Sprawozdanie za dany rok może być opublikowane później.

² Brak Jastrzębia-Zdroju za 2022 i 2023 r. Sprawdzam pokrycie i termin publikacji powiatowej.

## Wskaźniki wykorzystane ponownie

| Cecha | Wzór i interpretacja | Historia do 2024 | Segmentacja | P001 | P002 | P003 | Ograniczenia i ryzyko wycieku |
|---|---|---|---|---|---|---|---|
| `jdg_na_1000` | 1000 × N / L, nasycenie | od 2012 | poziom J | punkt wyjścia | skala rynku | punkt wyjścia | Tylko znany stan. Końcowe N ujawnia odpowiedź w P001 i P003. |
| `gestosc_zaludnienia` | 100 × L / powierzchnia_ha, osoby na km² | od 2012 | zagęszczenie | skala przestrzenna | otoczenie klientów | profil lokalny | Silny związek z rodzajem gminy, sprawdzam zmiany powierzchni. |
| `tempo_pct` | 100 × (N / N poprzednie − 1), zmiana roczna | od 2013 | dynamika | poprzedni trend | tempo rynku | wcześniejsze spadki | Kolejne lata tego samego TERYT. Tempo z roku wyniku zawiera odpowiedź. |
| `rejestracje_na_100`, `wyrejestrowania_na_100`, `zdarzenia_na_100` | 100 × wejścia, wyjścia lub ich suma / poprzednie N, intensywność przepływów | od 2013 | rotacja | kierunek przepływów | wcześniejsze rejestracje | presja wyjść | Do P002 nie wolno podać rejestracji z roku wyniku. Rotacja dubluje składniki. |
| `zmiennosc_tempa_3l` | odchylenie trzech temp, dzielnik 3, w p.p. | od 2015 | stabilność | zmienność | otoczenie wejść | ryzyko wahań | Cztery kolejne stany, okno kończę przed rokiem wyniku. Wrażliwość na małe N. |
| `hhi`, `cr3_pct` | suma kwadratów udziałów w S i 100 × suma trzech największych udziałów, koncentracja | od 2012 | zróżnicowanie | struktura wyjściowa | profil branż | wrażliwość na zmiany | Zależność od S i rodzaju gminy. Używam tylko znanych stanów branż. |
| `lq_J`, `lq_I` | udział sekcji w S / analogiczny udział krajowy, specjalizacja | od 2012 | profil branżowy | specjalizacja | rynek branżowy | zależność od branży | Małe liczebności. Odniesienie krajowe musi być znane w dniu decyzji. |

**Przed prognozą** ustalę dzień decyzji. Dla każdej kolumny sprawdzę faktyczną datę publikacji składników i rewizje, także dla roczników historycznych. Przy braku potwierdzenia cofnę wejście do pewnego wydania lub pominę je. Rok w panelu jest okresem pomiaru. Samo przesunięcie o jeden wiersz nie gwarantuje dostępności danych.

**W walidacji czasowej** dobór cech, ewentualną imputację, skalowanie i późniejszą segmentację dopasuję wyłącznie na treningu danego podziału. Nie przenoszę dopasowań, reszt ani podziałów wyznaczonych na całym 2024 r. do wcześniejszych lat. Sprawdzę ciągłość TERYT, zmiany granic oraz różnicę w bilansowaniu ludności po spisie. Wnioski z korelacji traktuję jako pytania do sprawdzenia.
