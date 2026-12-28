# P003 · Ryzyko spadku liczby JDG

**[Wynik testu 2025](../../README.md#co-pokazał-test).** Las nie zgłosił alarmów. Lista 247 miejsc dała 67 trafień na 243 ocenione wskazania. Poniżej opisuję wcześniejszą walidację.

**Aktualizacja po audycie.** W [aktualnej walidacji](../wspolne/README.md) wydaję 9909 prognoz na procedurę, a 9835 mogę rozliczyć. Pozostałe 74 zachowuję w [rejestrze](../wspolne/results/braki.csv). Własne wyniki w `results/` i skrypt eksperymentu dokumentują pierwotną próbę. Wybór modelu i ocena sukcesu się nie zmieniły. Oryginalny protokół i wyniki walidacji poniżej opisują etap przed zamrożeniem.

[Problemy biznesowe](../README.md) · [Protokół sprzed treningu](PROTOKOL.md) · [Wyniki 12 procedur i 4 porównań](results/ranking.csv)

**Czy potrafię wskazać gminy, w których w kolejnym roku zmniejszy się liczba osób z działalnością w REGON?** W czterech walidacjach żaden model nie spełnił trzech kryteriów jednocześnie. Nie rekomenduję automatycznego alarmu. Widzę częściową przydatność rankingu do planowania rozmów z gminami. Była to hipoteza do sprawdzenia na odłożonym roku.

## Dlaczego klasyfikacja po P001

W [P001](../P001_Prognozowanie_zmiany_liczby_JDG/README.md) las B trafiał w jeden z trzech kierunków średnio w 91,48% przypadków rocznie. Tutaj pytam wyłącznie o spadek. Łącznie 9167 z 9835 par nie miało ubytku. Odpowiedź „brak spadku” dałaby 93,21% poprawnych decyzji i pominęłaby wszystkie spadki. Znak prognozy zmiany nie określa prawdopodobieństwa.

Dla instytucji regionalnej fałszywy alarm kosztuje czas pracownika, a przeoczenie może opóźnić diagnozę. Ustaliłem przed treningiem hipotetyczny koszt **(3 × FN + FP) / n**. Sukces wymagał spadku średniego rocznego kosztu o ≥10% względem najlepszej prostej reguły, średniej czułości ≥70% oraz alarmów dla ≤20% gmin w każdym roku. Koszty i limity są założeniami pilotażu, bez potwierdzenia przez odbiorcę.

## Co pokazały alarmy

Liczby zdarzeń sumuję po latach 2020–2023. Koszt i czułość uśredniam po czterech latach z równą wagą. Liczba alarmów to TP + FP.

| Reguła lub model | Alarmy | TP | FN | FP | Średnia czułość | Koszt |
|---|---:|---:|---:|---:|---:|---:|
| Brak alarmów | 0 | 0 | 668 | 0 | 0% | 0,2039 |
| Częstość z treningu, próg wyłączający | 0 | 0 | 668 | 0 | 0% | 0,2039 |
| Ostatnia znana zmiana < 0 | 445 | 57 | 611 | 388 | 8,96% | 0,2260 |
| Znak lasu B z P001 | 30 | 4 | 664 | 26 | 0,64% | 0,2054 |
| Regresja logistyczna A z wagami | 145 | 28 | 640 | 117 | 3,27% | 0,2073 |
| Las B z wagami | 1 | 1 | 667 | 0 | 0,09% | 0,2036 |
| Las B bez wag | 0 | 0 | 668 | 0 | 0% | 0,2039 |

Najniższy koszt osiągnął las B z wagami. Poprawa to tylko ok. 0,15%. Nawet największa liczba trafień wśród modeli przy ustalonych progach (28) jest mniejsza niż 57 dla reguły historycznej. Reguła zużywa jednak więcej czasu i kosztuje więcej. W [tabeli grup](results/grupy.csv) pokazuję wszystkie modele według wielkości i rodzaju gmin oraz osobny przekrój do 20 tys. mieszkańców.

**Kandydat badawczy** zgodnie z regułą na wypadek niepowodzenia to las B bez wag o najwyższym średnim Average Precision (0,1324, dla stałej oceny 0,0680). Średnie ROC-AUC wyniosło 0,7034. Próg 0,80 z lat 2017–2018 nie dał żadnego alarmu. Nawet przy 0,50 wszystkie osiem alarmów było fałszywych. Przy 0,10 średnia czułość wzrosłaby do 73,76%, ale w jednym roku do sprawdzenia byłoby 80,27% gmin. [Innych progów](results/progi.csv) użyłem tylko do porównania.

Udział spadków mocno się zmieniał. W 2020 średni wynik lasu B bez wag wyniósł 0,168 przy częstości 0,026. W 2023 wynosił 0,072 przy częstości 0,109. Wagi zwiększyły średni błąd Briera z 0,0683 do 0,0938. Nie podaję ocen jako wiarygodnych indywidualnych prawdopodobieństw. Próg wyznaczony na starszych latach źle przeniósł się na kolejne.

## Co daje lista TOP 10%

K obliczam w chwili prognozy, przed poznaniem ciągłości TERYT. Przy remisie stosuję [pierwotną regułę](PROTOKOL.md). Zachowuję pozycje, również gdy nie mogę rozliczyć części wskazań. Dla tej samej liczby rozliczonych miejsc porównuję trafienia z losowaniem zwykłym i zachowującym liczby wskazań w grupach wielkości.

| Rok | K | Rozliczone | Wykryte / spadki | Precyzja rozliczonych | Czułość | Losowo | Według wielkości |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 247 | 245 | 16 / 65 | 6,53% | 24,62% | 6,47 | 6,82 |
| 2021 | 247 | 247 | 27 / 116 | 10,93% | 23,28% | 11,63 | 17,03 |
| 2022 | 247 | 246 | 52 / 220 | 21,14% | 23,64% | 22,03 | 28,76 |
| 2023 | 247 | 245 | 58 / 267 | 23,67% | 21,72% | 26,68 | 35,12 |

W [nowym rozliczeniu](../wspolne/results/top10.csv) trafiłem 153 razy na 983 ocenialne miejsca z 988. Oczekiwania wynoszą 66,80 i 87,73. [Historyczne 982 miejsca](results/top10.csv) obejmowały tylko ocenialne kody. Koszt potraktowania listy jako alarmów na znanych wynikach wzrósł z 2374 do 2375 wobec 2004 przy milczeniu. Ranking może pomóc zaplanować z góry ustaloną liczbę rozmów. Nie zastępuje kryteriów alarmu.

## Jak sprawdzić wyniki

W [JupyterLab](../../README.md#pierwsze-uruchomienie) otwórz zapisane lekcje. Pierwsze trzy korzystają z roczników rozwojowych. **Lekcje 04 i 05 przy ponownym wykonaniu uczą modele**. Do prezentacji otwórz ich zachowane wyniki. W części 05 znajdziesz interpretację błędów.

1. [Etykieta i porównanie z P001](notebooks/01_Etykieta_spadku.ipynb) · pytanie biznesowe, ciągłość i definicja spadku.
2. [EDA klas](notebooks/02_EDA_klas.ipynb) · wielkość ubytków, rodzaje gmin i powtarzalność.
3. [Cechy i baseline](notebooks/03_Cechy_i_baseline.ipynb) · przykład ręczny, okna i proste reguły.
4. [Walidacja i próg](notebooks/04_Walidacja_i_prog.ipynb) · pełna powtórka, wagi, precision, recall, F1, ROC, PR, kalibracja i Green IT.
5. [Alarmy i porównanie z P001](notebooks/05_Alarmy_i_porownanie_z_P001.ipynb) · przykłady, ranking, ważność cech i rozłożenie oceny jednej gminy na wkłady.

W katalogu głównym uruchom `make test-walidacja`, aby sprawdzić zapisane wyniki wszystkich trzech problemów. Polecenie `make notebooki-rozwojowe` wykonuje w pamięci wyłącznie lekcje bez dopasowania modeli, w osobnej usłudze z danymi do 2023 r.

Poniższy opis dotyczy oryginalnego eksperymentu. Jego skrypt wymaga treningu i lokalnego katalogu do zapisu. Nie jest częścią tych dwóch poleceń.

[Skrypt](src/eksperyment_p003.py) porównuje dziewięć tabel z Git i parametry kandydata. Dla liczb stosuję tolerancję względną 1e−7 i bezwzględną 1e−9. Pomijam czas i rozmiar. Powtórkę i plik modelu zapisuję lokalnie w `robocze/`. Nie nadpisuję wzorców.

## Dane i granice badania

- [Próba](src/dane_p003.py) obejmuje 24 640 obserwacji z celami 2014–2023. JDG oznacza osoby fizyczne prowadzące działalność według REGON (P3007, 271512), również potencjalnie zawieszone. Tylko N(Y) < N(Y−1) daje 1. Spadek o jedną osobę (121 z 668) ma tę samą klasę co ubytek o 193. Zmiana rejestru nie przesądza o kondycji gospodarki.
- 31 grudnia Y−1 zakładam dostępność cech i etykiet treningowych najwyżej do s = Y−2. [Ograniczenia dat publikacji i rewizji](../P002_Prognozowanie_nowych_rejestracji_JDG/DANE.md) pozostają. Wymagam tego samego TERYT w trzech latach. Porównywalność potwierdzam po fakcie. Przy 60 parach ze zmianą powierzchni o co najmniej 1% widzę 7 spadków. Nie usuwam ich i nie używam tego sygnału jako cechy. Dane za 2024 służą wyłącznie późniejszej ocenie.
- [Modele](src/modele_p003.py) korzystają z 8 cech A lub 17 cech B. Dodałem do B z P001 liczbę ujemnych zmian i odchylenie trzech zmian. Uczę przetwarzanie i wagi w każdym treningu osobno. [Strojenie](results/strojenie.csv) i [dobór progu](results/dobor_progu.csv) używają prognoz spoza treningu za lata 2017–2018. Ocenę zapisuję [rocznie](results/roczniki.csv) i [dla każdej pary](results/wyniki.csv). W tym drugim pliku brak, ostatnia oraz P001_las to decyzje binarne, czestosc to udział treningowy. Pozostałe oceny odnoszą się do klasy 1.
- [Green IT](config.yaml) obejmuje ograniczenie do dwóch ustawień parametru, jeden wątek obliczeń i ponowne użycie ocen dla wielu progów. 48 dopasowań strojenia, 48 walidacji i jedno końcowe zajęły ok. 23,35 s samego treningu w przebiegu referencyjnym. Nie mierzyłem energii. [Kandydat](results/kandydat.json) ma 40 drzew, głębokość do 10, minimum 20 w liściu, ziarno 42 i rozmiar 2 166 739 bajtów. Dopasowanie do etykiet 2014–2023 nie służy do oceny lat, które już widziało.
