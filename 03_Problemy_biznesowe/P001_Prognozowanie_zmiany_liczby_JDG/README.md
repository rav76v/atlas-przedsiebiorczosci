# P001 · Prognozowanie zmiany liczby JDG

[Problemy biznesowe](../README.md) · [Protokół sprzed treningu](PROTOKOL.md) · [Wyniki wszystkich metod](results/ranking.csv)

**O ile zmieni się liczba przedsiębiorców w gminie?** Samorząd planuje dyżury doradców. Prognoza pomaga wskazać gminy, w których warto sprawdzić obłożenie punktów obsługi. Liczby wpisów w REGON nie można wprost przeliczyć na wizyty. W rejestrze pozostają również osoby, które zawiesiły działalność.

W 2023 r. liczba przedsiębiorców w Bolesławcu (gmina miejska) wzrosła o 74. Powtórzenie ostatniej znanej zmiany dawało +68, a las losowy +85. Obydwie prognozy trafnie wskazały wzrost. Pierwsza pomyliła się o **6 osób**, druga o **11**. Taką bezwzględną różnicę liczę dla każdej gminy. Średnia tych różnic to MAE.

## Czego model nie mógł wiedzieć

W tym zadaniu regresji przewiduję bezpośrednio roczną zmianę `y = N(Y) − N(Y−1)`. Symbol `N` oznacza liczbę osób fizycznych prowadzących działalność według REGON na koniec roku. Przy prognozie na 2025 r. żaden ze stanów potrzebnych do obliczenia rzeczywistej zmiany nie był wejściem modelu. Historia kończyła się w 2023 r.

- **Dane.** [Łączę stany](../wspolne/zmiana.py) po kodzie TERYT. Dla roku prognozy `Y` ostatni dostępny rocznik to `s = Y−2`. Stan z roku `Y−1` oraz informacje o późniejszych zmianach powierzchni wykorzystuję dopiero przy ocenie. [Karta danych](../P002_Prognozowanie_nowych_rejestracji_JDG/DANE.md) wyjaśnia ryzyko rewizji GUS.
- **[Cechy](src/dane_p001.py).** Wariant A ma osiem pomiarów GUS. W B jest 15 cech, m.in. ostatnia zmiana i średnia z trzech zmian. W 84 przypadkach walidacyjnych brakuje pełnej historii. Wtedy zamiast średniej przyjmuję ostatnią znaną zmianę, a jeśli jej też brakuje, zero. Na 9751 pełnych oknach wciąż najlepiej wypada ostatnia zmiana.
- **Uczenie.** Porównuję regresję liniową, las losowy i gradient boosting. W każdym podziale [Pipeline](src/modele_p001.py) wyznacza mediany do uzupełniania braków na treningu. W regresji liniowej dopasowuje też skalowanie. Dla drzew [porównałem](results/strojenie.csv) minimum 2 i 12 obserwacji w liściu na latach 2017–2018. Na obu zestawach cech wygrała wartość 2.

## Co pokazały cztery walidacje

MAE liczę w osobach. Każdy rok ma tę samą wagę. [Roczniki](results/roczniki.csv) zawierają też RMSE, R², medianę błędu bezwzględnego, obciążenie i kierunek. [Grupy](results/grupy.csv) wyznaczam według ludności oraz rodzaju gminy w s.

| Metoda | 2020 | 2021 | 2022 | 2023 | Średnia | Do 5 tys. |
|---|---:|---:|---:|---:|---:|---:|
| Brak zmiany | 46,19 | 48,96 | 45,98 | 44,09 | 46,31 | 8,79 |
| Ostatnia zmiana | 15,94 | 23,43 | 22,54 | 21,78 | **20,92** | 7,59 |
| Średnia z trzech zmian | 29,01 | 21,46 | 21,53 | 21,77 | 23,44 | 6,75 |
| Las A | 29,50 | 29,09 | 30,64 | 25,84 | 28,77 | 5,92 |
| Las B | 23,79 | 20,81 | 22,88 | 22,81 | **22,57** | 6,56 |

W najmniejszych gminach las B uzyskał kolejno 5,71, 6,09, 7,08 i 7,35 wobec 9,98, 9,33, 8,27 i 7,59 dla zera. W żadnym z tych lat nie pogorszył wyniku. W 2023 przewaga była już mała.

**Kryteria P001 spełnione w walidacji.** Las B obniżył MAE wobec zera o 51,25% przy wymaganych 10% i nie pogorszył średniej w najmniejszych gminach. Progi dotyczą projektu. Wobec ostatniej zmiany błąd wzrósł o 7,88%. Las wygrał z nią tylko w 2021. Pominięcie 2020 odwraca ten ostatni wniosek dla średniej, więc cztery roczniki nie rozstrzygają trwałości przewagi.

## Decyzja i interpretacja

W walidacji las B spełnił oba warunki w porównaniu z założeniem braku zmiany. Sprawdzenie mocniejszego punktu odniesienia zmieniło jednak rekomendację. **Powtórzenie ostatniej zmiany** dawało mniejszy błąd niż każdy z modeli ML. Po pominięciu 60 par ze zmianą powierzchni o co najmniej 1% kolejność najlepszych metod pozostała taka sama.

W walidacji [P002](../P002_Prognozowanie_nowych_rejestracji_JDG/README.md) las poprawił wynik powtórzenia rejestracji o 8,46%. Tutaj historia okazała się trudniejsza do pobicia. Ograniczenia regresji widać też przy ocenie kierunku. W walidacji las B rozpoznał tylko 4 z 668 spadków. To punkt wyjścia do [klasyfikacji w P003](../P003_Ryzyko_spadku_liczby_JDG/README.md).

## Test 2025

| Metoda | MAE w walidacji | MAE w teście | MAE w teście do 5 tys. mieszkańców |
|---|---:|---:|---:|
| Brak zmiany | 46,31 | 41,19 | **6,39** |
| Ostatnia znana zmiana | **20,92** | 19,06 | 7,75 |
| Średnia trzech zmian | 23,44 | **15,95** | 6,77 |
| Las losowy B | 22,57 | 17,70 | 8,80 |

**Wynik ogólny ukrył stratę w najmniejszych gminach.** Las B obniżył MAE względem zera o 57,03% w całej próbie. W 692 najmniejszych gminach pomylił się jednak średnio o 8,80 osoby wobec 6,39 dla zera. Drugi warunek sukcesu nie został spełniony. Średnia trzech zmian wygrała w tym roku, ale jeden pomiar nie wystarcza do zmiany rekomendacji na kolejne lata.

[Notebook z oceną P001](../wspolne/ocena_2025/notebooks/01_P001_zmiana.ipynb)

**Green IT.** Przy ziarnie 42 i jednym wątku 16 dopasowań strojenia, 24 walidacji i jedno końcowe zajęły łącznie ok. 45 s samego treningu w przebiegu referencyjnym. [Kandydat ML](results/kandydat.json) to 32 drzewa o głębokości do 10, dopasowane do wyników 2014–2023, 507 455 bajtów. Wersje i [konfigurację](config.yaml) zapisałem przed testem. Reguła historyczna nie wymaga treningu. Czasy zależą od sprzętu i nie są pomiarem energii.

## Jak sprawdzić wyniki

W [JupyterLab](../../README.md#pierwsze-uruchomienie) możesz przejrzeć zapisane wyniki. Notebooki 01–03 można wykonać bez uczenia modeli. **Ponowne uruchomienie 04 i 05 obejmuje trening.**

1. [Pary lat i cel](notebooks/01_Pary_lat_i_cel.ipynb) · 24 640 obserwacji, klucze TERYT oraz kontrola powierzchni.
2. [EDA zmian](notebooks/02_EDA_zmian.ipynb) · 12 345 par treningowych z lat 2014–2018, rozkłady, saldo i powtarzalność.
3. [Cechy i baseline](notebooks/03_Cechy_i_baseline.ipynb) · ręczny przykład, okna, trzy porównywalne reguły.
4. [Regresja i walidacja](notebooks/04_Regresja_i_walidacja.ipynb) · ponowny trening, strojenie, koszt i porównanie wyników z Git.
5. [Błędy i interpretacja](notebooks/05_Bledy_i_interpretacja.ipynb) · kierunek, grupy, permutacje, wkład cech w Bolesławcu i porównanie z P002. Odtwarzam tylko las P001 dla walidacji 2023.

W katalogu głównym uruchom `make test-walidacja`, aby sprawdzić zapisane wyniki wszystkich trzech problemów. Polecenie `make notebooki-rozwojowe` wykonuje w pamięci wyłącznie notebooki bez trenowania modeli, w osobnej usłudze z danymi do 2023 r.

Oryginalny skrypt eksperymentu wymaga treningu i lokalnego katalogu do zapisu. Oba powyższe polecenia działają bez tego skryptu.

[Skrypt](src/eksperyment_p001.py) sprawdza pięć tabel, w tym [prognozy każdej gminy](results/prognozy.csv), przy tolerancji względnej i bezwzględnej 1e−7. Kontroluje też parametry i sumę kontrolną panelu. Pomija różnice czasu i rozmiaru. Wyniki powtórki i dopasowany model zapisuje wyłącznie w lokalnym `robocze/`. Nie nadpisuje danych ani wyników referencyjnych.

## Jak czytać pliki z wynikami

Lokalny katalog `results/` dokumentuje pierwotny eksperyment. W [wersji po kontroli kodów TERYT](../wspolne/README.md) każda metoda daje 9909 prognoz walidacyjnych. Dla 9835 można obliczyć błąd. [Pozostałe 74](../wspolne/results/braki.csv) mają prognozę, ale brakuje porównywalnego pomiaru. Wybór kandydata ML pozostał taki sam.

[Podsumowanie testu](../../README.md#co-pokazał-test) · [Pełny raport z oceny prognoz na 2025 r.](../../docs/WYNIKI_TESTU_KONCOWEGO_2025.md)
