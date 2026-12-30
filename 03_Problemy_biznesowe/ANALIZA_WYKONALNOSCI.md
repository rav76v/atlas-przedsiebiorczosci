# Analiza wykonalności prognoz na podstawie panelu GUS

> **Etap planowania · 17 grudnia 2026 r.** Poniżej zachowuję założenia i obliczenia sprzed treningu. W tabeli podziałów test 2025 figuruje jako zamknięty, bo taki był jego status w dniu analizy. [Wspólne reguły](wspolne/README.md) opisują ostateczny przebieg walidacji, a [raport końcowy](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md) zawiera późniejszą ocenę.

Na początku sprawdziłem trzy rzeczy. Czy potrafię obliczyć wynik dla każdej gminy? Czy mam wystarczająco długą historię, żeby wyznaczyć cechy dostępne przed prognozą? Jak dobrze poradzi sobie najprostsza reguła?

| Liczba obserwacji | Jak ją rozumieć |
|---:|---|
| 27 068 | Wstępna kontrola z ośmioma cechami i wynikami z lat 2014–2024. |
| 24 640 | Po wyłączeniu 2428 obserwacji z wynikiem za 2024 r. pozostają lata 2014–2023. Na tym zbiorze można przeprowadzić trening końcowy. |
| 12 345 | Część tej historii dostępna do treningu przy pierwszej prognozie walidacyjnej na 2020 r. |

Każdy z trzech [problemów](README.md) spełniał wymagania dotyczące liczby obserwacji i cech. Wybrałem kolejność **P002 → P001 → P003**. Najpierw można zbadać zdarzenia rejestrowane wprost, potem różnicę dwóch stanów, a na końcu rozpoznać jej ujemny znak. Na tym etapie sprawdziłem rozkłady i proste reguły bez trenowania modeli.

## 1. Kiedy miałbym wydać prognozę?

Przyjąłem roboczo decyzję **na koniec 31 grudnia roku `t`**, przed rozpoczęciem prognozowanego roku `Y = t+1`. Wynik dotyczy jednego roku. Najnowszy rocznik wejść w tej symulacji to `s = t−1 = Y−2`. Między pomiarem wejść i rokiem wyniku są dwa lata, bo publikacja następuje z opóźnieniem.

Przykład dla prognozy na 2023 r. wydanej 31 grudnia 2022 r.

| Co sprawdzam | Jakich lat używam |
|---|---|
| Osiem wejść dla jednej gminy | 2021, o ile wszystkie były już opublikowane |
| Ostatni dopuszczalny rok wyniku w treningu | 2021, pod tym samym warunkiem |
| Zmiana i jej kierunek w P001 i P003 | Porównam stany 2023 i 2022 dopiero po publikacji |
| Rejestracje w P002 | Rozliczę liczbę za cały rok 2023 po publikacji |

Skąd takie przesunięcie? [GUS ogłosił informację REGON za grudzień 2023 dopiero 11 stycznia 2024](https://stat.gov.pl/kalendarium/11-01-2024.html). [Publikację ludnościową według stanu na koniec 2023 r. ujęto w kwietniowym kalendarium 2024](https://stat.gov.pl/kalendarium/04-2024.html). To przykłady terminów różnych publikacji. Nie ustalają dat pierwszego udostępnienia konkretnych komórek BDL.

**Warunek uczciwej symulacji.** [Wydanie bdl-v1](../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md) to migawka z 2 grudnia 2026 r. Pole `aktualizacja_api` w [słowniku](../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) opisuje aktualizację serii. Samo opóźnienie o rok nie usuwa ryzyka późniejszych korekt. Przed treningiem dla każdej cechy i etykiety zanotuję rok pomiaru, datę publikacji, źródło potwierdzenia i wersję dostępną w dniu decyzji. Jeśli brakuje potwierdzenia, cofnę wejście do udokumentowanego rocznika lub je pominę i przeliczę liczebności. Bez dawnych wersji wynik będzie dotyczył symulacji na zrewidowanych danych. Dla kontroli przesunąłem wszystkie wejścia jeszcze o rok, do `Y−3`. Przy ciągłości kodu przez cztery lata pozostało 24 535 przykładów. To pokazuje zapas liczebności, ale nie rozstrzyga dat publikacji.

## 2. Co dokładnie przewiduję?

`N` oznacza `przedsiebiorcy` w REGON, `R` to `rejestracje` osób fizycznych sektora prywatnego. Każdy pomiar dotyczy całej gminy o tym samym tekstowym kodzie TERYT. Wyniki poniżej policzyłem na wspólnych 27 068 obserwacjach dla lat docelowych 2014–2024.

| Problem i cel `y` | Co pokazały obliczenia | Konsekwencja dla oceny |
|---|---|---|
| [P001 · Zmiana](P001_Prognozowanie_zmiany_liczby_JDG/README.md) · `N(Y) − N(t)` | Q1 = 2, mediana = 12, Q3 = 27 osób. Zakres od −2391 do +16 058. W 572 przypadkach stan się nie zmienił. | Duże miasta i zmiany obszaru mogą zdominować RMSE. Pokażę też MAE według wielkości gmin. MAPE jest problematyczne przy zerowych zmianach. |
| [P002 · Rejestracje](P002_Prognozowanie_nowych_rejestracji_JDG/README.md) · `R(Y)` | Q1 = 27, mediana = 47, Q3 = 94. Zakres 1–29 639. W tej próbie brak zer. | Przewiduję roczny napływ wpisów. Przyszłe zero nadal jest dopuszczalne. Mały błąd sumy krajowej może ukryć duże błędy lokalne. |
| [P003 · Spadek](P003_Ryzyko_spadku_liczby_JDG/README.md) · 1, gdy `N(Y) < N(t)`, w przeciwnym razie 0 | 4913 spadków (18,15%) i 22 155 pozostałych przypadków. Wśród spadków 528 dotyczy jednej osoby. | Remis zaliczam do klasy 0. Brak stanu wyklucza nadanie etykiety. Trzeba ustalić, czy każdy mały spadek uzasadnia interwencję. |

W P001 różnica z dwóch stanów była zgodna z `zmiana_stanu` dla wszystkich wybranych par. Znak tej samej różnicy daje P003. W dniu decyzji stan `N(t)` może być jeszcze nieznany. Da się przewidywać bezpośrednio zmianę lub jej znak i później je rozliczyć. Do X nie dopiszę `N(t)`. Zmiana względna `100 × y / N(t)` jest policzalna ex post (najmniejsza podstawa wynosi 32), ale bez znanego `N(t)` nie przeliczę takiej prognozy na osoby w chwili decyzji.

## 3. Ile obserwacji rzeczywiście zostaje?

Z [panelu](../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) wybrałem lata 2012–2024, czyli **32 211** unikalnych par gmina–rok. Łączyłem dokładne lata według kodu. Przesunięcie o jeden wiersz bez kontroli roku mogłoby przeskoczyć lukę.

| Etap | P001 i P003 | P002 |
|---|---:|---:|
| Możliwe etykiety za lata 2013–2024 przed doborem X | 29 622 pary stanów | 29 732 przepływy |
| Etykiety za lata 2014–2024, dla których rok `s` mieści się już w panelu | 27 144 | 27 253 |
| Etykieta i osiem kompletnych wejść z `s` dla tego samego kodu | **27 068** | **27 068** |
| Jak wyżej, z wynikami tylko do 2023 r. | **24 640** | **24 640** |

P002 wymaga tylko kodu w `s` oraz `Y`. Sprawdziłem to oddzielnie. W tym wydaniu wszystkie 27 068 dopasowań mają też stan w `t`. Dla P001 i P003 brak poprzedniego stanu usuwa najpierw 109 z 27 253 wierszy, a brak wcześniejszego wejścia kolejne 76. Wspólna próba obejmuje **2533 różne kody**. Te same gminy powtarzają się w czasie, a jedna gmina może zmienić kod.

**Kontrola z perspektywy dnia decyzji.** W latach wejściowych 2012–2022 było 27 257 obserwacji. Dla 189 nie znalazłem pełnego dopasowania w przyszłości. To osobny mianownik przy ocenie dostępności usługi. Do wyboru gmin przed prognozą nie wolno używać wiedzy o przyszłym zniknięciu kodu. Przy rozliczeniu pokażę osobno niedopasowania, bez wpisywania zer.

W 1926 z 27 068 przypadków powierzchnia między `t` i `Y` zmieniła się mimo zachowania kodu. Sam rok 2022 odpowiada za 1626 takich przypadków. Zmiana pomiaru geodezyjnego również może wpływać na wynik. Mechaniczne odrzucenie każdej różnicy pozostawiłoby 25 142 wiersze. Proponuję osobny przekrój błędów po poznaniu wyniku, bez używania przyszłej powierzchni jako cechy lub filtra prognozy.

## 4. Dobór cech i długość dostępnej historii

**Wariant kontrolny dla wszystkich trzech problemów.** Użyłem ośmiu liczbowych kolumn z roku `s`. Każda ma zmienność już w pierwszym treningu i żadna nie ma braków w panelu do 2024 r. Klucz, rok, nazwy gmin, rodzaj i etykieta nie wchodzą do tej ósemki.

| Grupa | Kolumny X | Co opisują |
|---|---|---|
| REGON | `przedsiebiorcy`, `rejestracje`, `wyrejestrowania` | Skalę i ruch w rejestrze przed decyzją |
| Ludność | `ludnosc`, `wiek_prod`, `przyrost_naturalny` | Wielkość i strukturę populacji oraz bilans urodzeń i zgonów |
| Otoczenie | `bezrobotni`, `powierzchnia_ha` | Liczbę zarejestrowanych bezrobotnych i rozmiar gminy |

To sprawdzenie dostępności. Kilka pól może mierzyć głównie wielkość gminy. Dopiero walidacja pokaże przydatność każdego z nich.

### Jak dodatkowe cechy zmieniają liczebność próby

Każdy wiersz sprawdziłem niezależnie. Wymagam kompletności wskazanych pól w roku wejścia. Liczb z różnych wierszy nie sumuję.

| Wariant | Wyniki do 2024 | Do 2023 | Wniosek |
|---|---:|---:|---|
| 8 wspólnych pól i trzy gotowe wskaźniki z 02 | 27 068 | 24 640 | Dodatnie mianowniki. Wskaźniki są zależne algebraicznie. |
| Pełne listy 10 pól z README P001 lub P003 | 24 535 | 22 117 | `zmiana_stanu` w roku `s` wymaga jeszcze roku `s−1`. |
| Pełna lista 10 pól z README P002 | 9800 | 7372 | `rej_F` jest od 2019 r., pierwszy rok celu to 2021. Dla walidacji na 2023 r. trening miałby tylko 2463 wiersze, a przy wcześniejszych podziałach z tabeli poniżej byłby pusty. |
| 8 pól i obowiązkowe `pracujacy_grudzien` | 2428 | 0 | Seria zaczyna się w 2022 r. Zostaje jeden rok celu. |
| 8 pól i oba strumienie migracji | 24 600 | 22 172 | Brak obu strumieni w 2015 r. usuwa cały wynik za 2017 r. |
| Komplet wszystkich pól w roku wejściowym | 2417 | 0 | Globalne `dropna()` pozbawiłoby nas wieloletniego treningu. |

Dodatkowe kontrole na wariancie podstawowym do 2024 r. pokazały, że `stan_F` zachowuje wszystkie wiersze. Wymaganie płacy powiatowej lub osobno kompletu trzech pól budżetowych pozostawia po 27 067. Płaca jest wspólna dla gmin powiatu. W starszych danych zwrócę uwagę na zmianę podstawy bilansowania ludności 2019/2020, a w przyszłej ocenie na zmianę PKD i porównywalność finansów JST. Braków etykiety, niedostępnych roczników i nieznanych kodów nie zastępuję zerami.

### Co może wnieść obszar 02?

[Trzy istniejące wskaźniki](../02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/README.md) mogę policzyć dla każdego dopuszczonego wiersza. JDG na km² da się odtworzyć z dwóch pozostałych miar. Nie liczę tej zależności jako trzech niezależnych źródeł informacji.

| Problem | Cecha do rozważenia w 02 | Co sprawdzę przed użyciem |
|---|---|---|
| P001 | Poprzednia zmiana stanu, saldo na 100 osób ze stanu poprzedniego, udział budownictwa `stan_F / N` | Ciągłość lat i dodatnią podstawę. Saldo wpisów może różnić się od zmiany stanu. |
| P002 | Liczba rejestracji na 1000 mieszkańców, średnia rejestracji z lat `s−2…s`, gęstość zaludnienia | Trzy kolejne lata historii pozostawiają 22 016 przykładów do 2024 r. Warianty porównam na tej samej próbie. |
| P003 | Liczba wcześniejszych spadków, względna wielkość ostatniej zmiany, zmienność historycznego salda | Trzy zmiany wymagają czterech kolejnych stanów. Progi i statystyki porównawcze ustalę na treningu. |

## 5. Jak sprawdzę prognozę bez podglądania przyszłości?

Każdy podział zawiera wszystkie kwalifikujące się gminy danego roku. Trening zaczyna się w 2014 r. i kończy na wyniku z `Y−2`. Rok `Y−1` pomijam w etykietach treningowych, bo zakładam, że w dniu decyzji nie znam jeszcze jego pełnego wyniku. To samo ograniczenie obowiązuje przy późniejszym strojeniu na starszych podziałach.

| Rok wyniku | Ostatni rok X i etykiet treningowych | Wiersze treningowe | Wiersze do oceny | Spadki P003 | P001 MAE przy zmianie 0 | P002 MAE przy `R(s)` |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 2018 | 12 345 | 2463 | 65 (2,64%) | 46,19 | 25,31 |
| 2021 | 2019 | 14 805 | 2463 | 116 (4,71%) | 48,96 | 14,58 |
| 2022 | 2020 | 17 268 | 2457 | 220 (8,95%) | 45,98 | 25,21 |
| 2023 | 2021 | 19 731 | 2452 | 267 (10,89%) | 44,09 | 18,76 |
| 2024, wyłącznie kontrola wykonalności | 2022 | 22 188 | 2428 | 339 (13,96%) | — | — |
| 2025, test zamknięty w dniu analizy | 2023 | 24 640 | nie sprawdzałem | — | — | — |

**Dlaczego walidację kończę na 2023 r.?** Przy prognozie na 2025 r. wydanej 31 grudnia 2024 r. nie mogę uzależnić doboru modelu, progu ani cech od pełnego wyniku za 2024 r. Użyłem go do kontroli wykonalności i znamy już jego EDA. To ograniczenie badania retrospektywnego. Proponuję oprzeć wybór wyłącznie na walidacji 2020–2023. Potem ponownie dopasować zamrożoną procedurę na kwalifikujących się wynikach do 2023 r. i jeden raz ocenić wybrane rozwiązania na 2025 r. Zmiana daty decyzji wymaga przeliczenia tej tabeli.

**Powtarzające się gminy.** W 2023 r. 2438 z 2452 kodów z walidacji występowało już w treningu. To odpowiada prognozie przyszłości znanych gmin. Dla oceny transferu na nowe tereny proponuję uzupełniająco odłożyć całe powiaty, wykluczyć ich gminy z treningu we wszystkich latach i zachować odcięcie czasowe. Zmiany kodów i powiązania terytorialne trzeba wtedy sprawdzić przed przypisaniem grup. Z prowadzącym uzgodnię, jak udokumentować oba sprawdzenia.

### Proste reguły i planowane modele

MAE to średnia wielkość pomyłki bez względu na znak, w osobach na gminę. Każdemu z czterech roczników walidacji nadaję równą wagę. Wartości policzyłem przed zaokrągleniem. Cele mają różne skale. Niższe MAE w P002 nie oznacza przewagi nad P001. Odwołuję się do regresji, klasyfikacji, metod zespołowych i podziału w czasie z lekcji 20, 21, 23 i 38.

| Problem | Kontrola bez uczenia | Algorytmy do porównania po wyborze | Jak ocenić przydatność |
|---|---|---|---|
| P001 | Zawsze prognozuję zmianę 0. Średnia rocznych MAE to **46,31**. | Regresja liniowa, las losowy, gradient boosting dla regresji | MAE, RMSE, średni błąd ze znakiem i trafność kierunku przy jawnej regule dla zera |
| P002 | Powtarzam ostatnie dostępne `R(s)`. Średnia rocznych MAE to **20,97**. | Regresja liniowa, las losowy, gradient boosting dla regresji | MAE i RMSE, błąd sumy rejestracji dla planowania obsady, osobno błędy małych gmin |
| P003 | Zawsze „brak spadku” daje 93,21% trafności i **0% czułości** na 9835 przypadkach walidacji. Dla prawdopodobieństwa punktem odniesienia będzie udział spadków z danego treningu. | Regresja logistyczna, drzewo decyzyjne, las losowy | Czułość, precyzja, F1, macierz pomyłek i koszt przeoczeń oraz fałszywych alarmów. Przy ryzyku procentowym także kalibracja. |

W P003 w latach 2014–2017 udział spadków wynosił **36,86%**, w latach 2018–2024 **7,40%**. Reguła bez alarmów przeoczyłaby wszystkie **668** spadków w walidacji. Próg trzeba uzgodnić z odbiorcą na podstawie kosztów i liczby możliwych kontroli, a później oceniać osobno w każdym roku. Jeśli powstanie P001, dołączę alarm przy ujemnej prognozie regresji na tych samych gminach.

## 6. Wspólne przygotowanie danych i ocena błędów

1. Przygotuję jedną kontrolę kodu, roku, daty publikacji i wersji danych. Wspólne klucze i [funkcję wskaźników z 02](../02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/src/wskazniki_jdg.py) wykorzystam w każdym wariancie. Etykiety będę tworzył oddzielnie. Kolumny z `Y`, w tym `zmiana_stanu`, saldo i branżowe składniki rejestracji, pozostają poza X.
2. Uzgodnię te same roczniki, porównywalne zbiory gmin i sposób raportowania błędów. Braki wejść, kodowanie, skalowanie, selekcję i ewentualne wagi klas ustalę wyłącznie w treningu danego podziału. Zachowam czas obliczeń i rozmiar modeli dla Green IT.
3. Najpierw porównam błędy według rodzaju i wielkości gminy. Później mogę dodać [segmenty gospodarcze](../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md). Podział z 2024 r. pozostaje materiałem referencyjnym. W każdym podziale czasowym dopasuję skalowanie i k-średnich tylko na treningu. Walidacyjne gminy przypiszę do najbliższego ustalonego środka. Numer grupy to kategoria. Ward wymagałby osobnej reguły przypisania nowych obserwacji.
4. Jeśli segmentacja powstanie, na identycznych wierszach porównam dane GUS (A), GUS i wskaźniki z 02 (B), a następnie B z segmentem (C). Dzięki temu sprawdzę, ile wnosi każdy dodatek. Test końcowy otworzę dopiero po wyborze wariantu.

## 7. Uzasadnienie kolejności realizacji

| Kryterium | 1. P002 | 2. P001 | 3. P003 |
|---|---|---|---|
| Wartość biznesowa | Ile nowych klientów może wymagać obsługi? Potrzebne osobne założenie o udziale rynku. | Gdzie rośnie lub maleje baza potencjalnych klientów i o ile? | Które gminy sprawdzić w pierwszej kolejności przy ograniczonym czasie? |
| Trudność | Najmniejsza. Jeden roczny przepływ, duże różnice skali. | Średnia. Różnica stanów, ruchy administracyjne i duże skrajne błędy. | Największa. Zmienna częstość spadków, kalibracja i próg alarmu. |
| Jakość danych | Pełna historia ogółem. Krótka historia branżowa. | Konieczne dwa porównywalne stany. Korekty rejestru wpływają na cel. | Dziedziczy ograniczenia P001. Spadek o jedną osobę też daje alarm. |
| Zaliczenie | 8 cech i 27 068 wierszy. Łatwo pokazać błąd w liczbie rejestracji. | To samo minimum spełnione. Dobra demonstracja analizy reszt i kierunku. | To samo minimum spełnione. Wymaga wiarygodnej wyceny obu pomyłek. |
| Wartość edukacyjna | Od prostej reguły do regresji, uczciwa ocena nowych cech. | Praca ze zmianami, skalą i niestabilnością granic. | Porównanie klasyfikacji z regresją, skutki różnych progów. |
| Możliwe zastosowanie biznesowe | Planowanie oferty dla rozpoczynających działalność | Monitorowanie wielkości rynków lokalnych | Lista ostrzeżeń do ręcznej weryfikacji |

**Gdybym miał czas na jeden problem, wybrałbym P002 bez obowiązkowego `rej_F`.** Odbiorcy łatwo pokazać, ile rejestracji wynosi pomyłka względem ostatniej dostępnej liczby. Pełna historia pozwala sprawdzić kilka roczników. P001 daje następnie osobną odpowiedź o zmianie stanu i przygotowuje pary dla P003. P003 zostawiłbym na koniec, bo zyskuje bezpośrednie porównanie z P001. Każdy z problemów może być samodzielny. Trzy wymagane algorytmy porównam w obrębie wybranego problemu.

## Jak odtworzyłem kontrolę liczebności

W Pythonie z Pandas, z katalogu głównego projektu, można powtórzyć poniższe obliczenia bez bazy i wcześniejszych notebooków. Przecięcie zbiorów kluczy wymaga obecności tego samego kodu w dokładnie wskazanych latach. Dla kontroli używam wspólnej próby. Przesunięcie służy wyłącznie dopasowaniu lat.

```python
import pandas as pd

x = ["przedsiebiorcy", "rejestracje", "wyrejestrowania", "ludnosc",
     "wiek_prod", "bezrobotni", "powierzchnia_ha", "przyrost_naturalny"]
klucz = ["teryt", "rok"]
d = pd.read_csv("01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
                dtype={"teryt": "string"}).query("2012 <= rok <= 2024")
assert not d.duplicated(klucz).any()

# Rok w kluczu oznacza teraz rok wyniku. Dodaję 1 lub 2 do roku pomiaru.
def klucze(pola, przesuniecie):
    tabela = d.dropna(subset=pola)
    return set(zip(tabela["teryt"], tabela["rok"] + przesuniecie))

wynik = klucze(["przedsiebiorcy", "rejestracje"], 0)
poprzedni = klucze(["przedsiebiorcy"], 1)
for pola in [x, x + ["zmiana_stanu"], x + ["rej_F"], x + ["pracujacy_grudzien"]]:
    zgodne = wynik & poprzedni & klucze(pola, 2)
    print(pola[-1], len(zgodne), sum(rok <= 2023 for _, rok in zgodne))
# Kontroluję dwa proste punkty odniesienia i liczbę spadków w walidacji.
dane = d.set_index(klucz)
wspolne = wynik & poprzedni & klucze(x, 2)
for rok in range(2020, 2024):
    kody = sorted(g for g, r in wspolne if r == rok)
    biezace = dane.xs(rok, level="rok").loc[kody]
    wczesniejsze = dane.xs(rok - 2, level="rok").loc[kody]
    zmiana = biezace["zmiana_stanu"]
    blad = biezace["rejestracje"] - wczesniejsze["rejestracje"]
    print(rok, len(kody), (zmiana < 0).sum(), zmiana.abs().mean(), blad.abs().mean())
```
