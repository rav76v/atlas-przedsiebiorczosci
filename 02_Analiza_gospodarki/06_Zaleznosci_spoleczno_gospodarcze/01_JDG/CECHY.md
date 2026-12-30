# Wskaźniki społeczno-gospodarcze i ich zastosowanie

[Analiza JDG](README.md) · [Funkcje w Pythonie](src/wskazniki_spoleczne.py) · [Słownik danych GUS](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

W Bolesławcu w 2024 r. było 433 zarejestrowanych bezrobotnych. Dzieląc 433 przez liczbę osób w wieku produkcyjnym (20 444) i mnożąc przez 100, otrzymujemy **2,12**. Względem wszystkich 36 795 mieszkańców wynik wyniósłby **1,18**. Obliczenia dotyczą tego samego miasta, ale odpowiadają na różne pytania. Dlatego przy każdej cesze podaję sposób jej obliczenia.

W tabelach **L** oznacza liczbę mieszkańców, **N** liczbę osób fizycznych prowadzących działalność według REGON, a **S** sumę liczebności w 19 grupach PKD. Podaję pierwszy możliwy rok obliczeń w panelu do 2024 r. Brak danych lub niedodatni mianownik oznacza brak wskaźnika.

## Ludność i rynek pracy

| Kolumna | Obliczenie | Od roku |
|---|---|---:|
| `wiek_przed_pct` | 100 × ludność w wieku przedprodukcyjnym / L | 2012 |
| `wiek_prod_pct` | 100 × ludność w wieku produkcyjnym / L | 2012 |
| `wiek_po_pct` | 100 × ludność w wieku poprodukcyjnym / L | 2012 |
| `bezrobotni_na_100_prod` | 100 × zarejestrowani bezrobotni / ludność w wieku produkcyjnym | 2012 |
| `pracujacy_na_100` | 100 × pracujący według miejsca zamieszkania w grudniu / L | 2022 |
| `migracje_na_1000` | 1000 × saldo migracji / L | 2012, z pominięciem 2015 |
| `przyrost_na_1000` | 1000 × (urodzenia żywe − zgony) / L | 2012 |
| `gestosc_zaludnienia` | 100 × L / powierzchnia w hektarach, czyli osoby na km² | 2012 |

- Trzy udziały wieku sumują się do 100%. Znając dwa, można wyliczyć trzeci. Struktura wieku mieszkańców nie mówi, ile lat mają właściciele firm.
- Wskaźnik bezrobotnych ma inny mianownik niż oficjalna stopa bezrobocia. Pracujących liczymy według miejsca zamieszkania, także wtedy, gdy dojeżdżają do pracy w innej gminie.
- W 2015 r. brakuje pełnych danych o zameldowaniach i wymeldowaniach. Pomijam cały rocznik w obliczeniach migracji. Przed 2022 r. pozostawiam puste wartości dla pracujących.

## Finanse i płace

| Kolumna | Obliczenie lub źródło | Od roku |
|---|---|---:|
| `dochody_na_os` | Dochody ogółem gminy / L, zł na mieszkańca | 2012 |
| `wlasne_na_os` | Dochody własne gminy / L, zł na mieszkańca | 2012 |
| `wlasne_pct` | 100 × dochody własne / dochody ogółem | 2012 |
| `inwestycje_na_os` | Wydatki inwestycyjne gminy / L, zł na mieszkańca | 2012 |
| `placa_powiat_zl` | Przeciętne wynagrodzenie brutto w powiecie, jedna wartość na powiat i rok | 2012 |

Dochody własne na osobę mówią, jaką kwotą w przeliczeniu na mieszkańca dysponuje samorząd. Ich udział w budżecie zależy także od pozostałych dochodów, w tym transferów. Jedna duża inwestycja może wyraźnie zmienić pozycję małej gminy w rankingu wydatków.

Kwoty są nominalne. Miasta na prawach powiatu wykonują także zadania powiatowe. W panelu brakuje danych finansowych dla Boguszowa-Gorc w 2019 r. oraz płac dla Jastrzębia-Zdroju w latach 2022–2023. W analizie płac każdemu powiatowi przypisujemy jedną wartość wynagrodzenia i liczymy dla niego 1000 × ΣN / ΣL.

## Przedsiębiorczość, dynamika i branże

| Kolumna | Obliczenie | Od roku |
|---|---|---:|
| `jdg_na_1000` | 1000 × N / L, w notebookach oznaczane jako J | 2012 |
| `tempo_pct` | 100 × (N / N z poprzedniego roku − 1) | 2013 |
| `rejestracje_na_100` | 100 × rejestracje / N z poprzedniego roku | 2013 |
| `wyrejestrowania_na_100` | 100 × wyrejestrowania / N z poprzedniego roku | 2013 |
| `zdarzenia_na_100` | Suma obu powyższych wskaźników, czyli rotacja | 2013 |
| `zmiennosc_tempa_3l` | Odchylenie standardowe trzech kolejnych rocznych temp zmian w p.p., z dzielnikiem 3 | 2015 |
| `hhi` | Suma kwadratów udziałów 19 grup PKD w S, udziały zapisane jako ułamki | 2012 |
| `cr3_pct` | 100 × suma trzech największych udziałów w S | 2012 |
| `lq_J`, `lq_I` | Udział branży w gminie podzielony przez jej udział w kraju, oba liczone względem odpowiedniego S | 2012 |

Do trzech rocznych zmian potrzeba czterech kolejnych stanów dla tego samego TERYT. Nadal warto sprawdzić, czy nie zmieniły się granice gminy. W małej gminie kilka wpisów potrafi mocno zmienić zarówno tempo wzrostu, jak i specjalizację branżową.

## Od wskaźnika do cechy modelu

W [modelu opisowym C](notebooks/03_Modele_opisowe.ipynb) zmienną objaśnianą jest `jdg_na_1000`. Model uwzględnia udział ludności w wieku produkcyjnym, logarytm gęstości o podstawie 2, dwa oznaczenia rodzaju gminy, liczbę bezrobotnych na 100 osób w wieku produkcyjnym, saldo migracji na 1000 mieszkańców i udział dochodów własnych. Łącznie daje to siedem kolumn wejściowych.

Poniższe przykłady pokazują **możliwe zastosowania** wskaźników. Dokładne zestawy wejściowe zależą od konkretnego eksperymentu.

| Zadanie | Co warto sprawdzić | Na co uważać |
|---|---|---|
| [Segmentacja](../../07_Segmentacja_gospodarcza/01_JDG/README.md) | Podobieństwo struktury branżowej, tempa rozwoju lub otoczenia | Silnie powiązane kolumny mogą nadać jednej właściwości zbyt dużą wagę. |
| P001, zmiana liczby JDG | Wcześniejsze zmiany, migracje i rotacja | Końcowy stan N jest częścią obliczanej odpowiedzi. |
| P002, nowe rejestracje | Historia rejestracji, skala rynku i profil branżowy | Rotacja z roku prognozy zawiera liczbę rejestracji, którą próbujemy przewidzieć. |
| P003, ryzyko spadku | Wcześniejsze spadki, zmienność i sytuacja na rynku pracy | Tempo zmian z roku prognozy zdradza, czy wystąpił spadek. |

**Rok pomiaru i data publikacji to dwie różne informacje.** W [problemach biznesowych](../../../03_Problemy_biznesowe/README.md) najpierw ustalamy dzień prognozy. W symulacji na koniec 2024 r. ostatnim rocznikiem wejściowym był 2023. Niepełna historia publikacji i rewizji GUS ogranicza możliwość odtworzenia stanu wiedzy z tamtego dnia.

W każdym podziale czasowym parametry uzupełniania braków, skalowania i segmentacji, jeśli są potrzebne, wyznaczamy na danych treningowych. Gotowe segmenty i reszty regresji z przekroju 2024 r. pozostają w analizie opisowej.
