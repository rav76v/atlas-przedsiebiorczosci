# P003 · Ryzyko spadku liczby JDG

[Problemy biznesowe](../README.md) · [Protokół sprzed treningu](PROTOKOL.md) · [Wyniki 12 wariantów i 4 porównań](results/ranking.csv)

**Którym gminom warto przyjrzeć się w pierwszej kolejności?** Zespół regionalny ma czas na rozmowy tylko z częścią samorządów. Może reagować po przekroczeniu ustalonego progu ryzyka albo zacząć od gmin z najwyższą oceną modelu. Te dwa sposoby wykorzystania klasyfikatora prowadzą do różnych decyzji.

## Dlaczego klasyfikacja po P001

W [P001](../P001_Prognozowanie_zmiany_liczby_JDG/README.md) przewidywałem wielkość zmiany. W P003 tę samą różnicę zamieniam na etykietę. Klasa **1** oznacza spadek choćby o jedną osobę, a **0** obejmuje wzrost i brak zmiany. Wśród 9835 ocenionych obserwacji walidacyjnych było 668 spadków. Gdyby model zawsze odpowiadał „brak spadku”, uzyskałby **93,21% poprawnych odpowiedzi i przeoczyłby wszystkie spadki**.

Dlatego oddzielnie oceniam trzy właściwości klasyfikatora.

| Pytanie | Jak czytam wynik |
|---|---|
| Czy gminy ze spadkiem znajdują się wysoko na liście? | Average Precision (AP) podsumowuje precyzję przy kolejnych przyrostach czułości. Dla zespołu ważna jest też liczba trafień w TOP 10%. |
| Czy można ufać wartościom ocen? | Sprawdzam kalibrację. Jeśli gminy otrzymują ocenę około 0,20, oczekuję spadku mniej więcej w co piątej z nich. |
| Co da próg alarmowy? | Liczę wykryte spadki (TP), przeoczenia (FN) i fałszywe alarmy (FP). Czułość to część wszystkich spadków, które udało się wykryć. Precyzja mówi, jaka część ocenionych wskazań była trafna. |

Porównałem regresję logistyczną, drzewo decyzyjne i las losowy. Dla każdego algorytmu sprawdziłem dwa zestawy cech i dwa warianty wag klas. Daje to **12 wariantów ML**. Wagi zmieniają znaczenie pomyłek podczas uczenia. Próg decyduje o tym, kiedy wytrenowany model wywoła alarm.

Dla instytucji regionalnej fałszywy alarm kosztuje czas pracownika, a przeoczenie może opóźnić diagnozę. Przed treningiem przyjąłem, że przeoczenie kosztuje trzy razy tyle co fałszywy alarm. Koszt na gminę wynosi **(3 × FN + FP) / n**, gdzie `n` to liczba ocenionych gmin w roku. Sukces wymagał spadku średniego rocznego kosztu o ≥10% względem najlepszej prostej reguły, średniej czułości ≥70% oraz alarmów dla ≤20% gmin w każdym roku. Koszty i limity są założeniami pilotażu, bez potwierdzenia przez odbiorcę.

## Co pokazały alarmy w walidacji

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

Najniższy koszt w walidacji miał las B z wagami. Poprawa to tylko ok. 0,15%. Nawet największa liczba trafień wśród modeli przy ustalonych progach (28) jest mniejsza niż 57 dla reguły historycznej. Reguła zużywa jednak więcej czasu i kosztuje więcej. W [tabeli grup](results/grupy.csv) pokazuję wszystkie modele według wielkości i rodzaju gmin oraz osobny przekrój do 20 tys. mieszkańców.

Ponieważ żaden model nie spełnił trzech kryteriów, zgodnie z protokołem wybrałem do testu **las B bez wag klas**. Miał najwyższe średnie Average Precision (0,1324, dla stałej oceny 0,0680). Średnie ROC-AUC wyniosło 0,7034. Próg 0,80 z lat 2017–2018 nie dał żadnego alarmu. Nawet przy 0,50 wszystkie osiem alarmów było fałszywych. Przy 0,10 średnia czułość wzrosłaby do 73,76%, ale w jednym roku do sprawdzenia byłoby 80,27% gmin. [Innych progów](results/progi.csv) użyłem tylko do porównania.

Udział spadków mocno się zmieniał. W 2020 średni wynik lasu B bez wag wyniósł 0,168 przy częstości 0,026. W 2023 wynosił 0,072 przy częstości 0,109. Wagi zwiększyły średni błąd Briera z 0,0683 do 0,0938. Nie podaję ocen jako wiarygodnych indywidualnych prawdopodobieństw. Próg wyznaczony na starszych latach źle przeniósł się na kolejne.

## Co daje lista TOP 10% w walidacji

Liczbę miejsc K obliczam w chwili prognozy, przed poznaniem ciągłości TERYT. Przy remisie stosuję [pierwotną regułę](PROTOKOL.md). Zachowuję pozycje, również gdy nie mogę rozliczyć części wskazań. Dla tej samej liczby rozliczonych miejsc porównuję trafienia z losowaniem zwykłym i zachowującym liczby wskazań w grupach wielkości.

| Rok | K | Rozliczone | Wykryte / spadki | Precyzja rozliczonych | Czułość | Losowo | Według wielkości |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 247 | 245 | 16 / 65 | 6,53% | 24,62% | 6,47 | 6,82 |
| 2021 | 247 | 247 | 27 / 116 | 10,93% | 23,28% | 11,63 | 17,03 |
| 2022 | 247 | 246 | 52 / 220 | 21,14% | 23,64% | 22,03 | 28,76 |
| 2023 | 247 | 245 | 58 / 267 | 23,67% | 21,72% | 26,68 | 35,12 |

W [nowym rozliczeniu](../wspolne/results/top10.csv) trafiłem 153 razy na 983 ocenialne miejsca z 988. Oczekiwania wynoszą 66,80 i 87,73. [Historyczne 982 miejsca](results/top10.csv) obejmowały tylko ocenialne kody. Koszt potraktowania listy jako alarmów na znanych wynikach wzrósł z 2374 do 2375 wobec 2004 przy braku alarmów. Ranking może pomóc zaplanować z góry ustaloną liczbę rozmów. Nie zastępuje kryteriów alarmu.

## Test 2025

Spośród 2436 gmin z porównywalnym pomiarem w 381 odnotowano spadek. Przy ustalonym progu 0,80 las B bez wag nie zgłosił ani jednego alarmu. Trafność wyniosła 84,36%, a czułość 0%. **Model nie spełnił warunków automatycznego alarmowania.**

Na potrzeby ręcznego przeglądu zachowałem pierwsze 247 miejsc rankingu. Dla czterech gmin nie było porównywalnego pomiaru. Nie zastępowałem ich kolejnymi gminami z listy.

| Jak oceniam te same 67 trafień | Obliczenie | Wynik |
|---|---|---:|
| Precyzja listy | 67 trafień na 243 ocenione wskazania | **27,57%** |
| Czułość listy | 67 wykrytych spośród 381 spadków | **17,59%** |

Przy losowym wyborze z zachowaniem struktury wielkości gmin oczekiwalibyśmy około 43 trafień. Ranking może więc pomóc ustalić kolejność rozmów. Poza listą pozostało jednak **314 spadków**.

W teście AP wzrosło z 0,1324 do 0,2492. Jednocześnie udział spadków wzrósł ze średnio 6,80% rocznie do 15,64%. Przy częstszej klasie dodatniej rośnie też punkt odniesienia dla AP. Sam wzrost tej miary nie wystarcza do stwierdzenia, że model lepiej rozróżnia gminy. ROC-AUC spadło z 0,7034 do 0,6781.

[Notebook z oceną P003](../wspolne/ocena_2025/notebooks/03_P003_ryzyko.ipynb)

## Dane i granice badania

- [Próba](src/dane_p003.py) obejmuje 24 640 obserwacji z celami 2014–2023. JDG oznacza osoby fizyczne prowadzące działalność według REGON (P3007, 271512), również potencjalnie zawieszone. Tylko N(Y) < N(Y−1) daje 1. Spadek o jedną osobę (121 z 668) ma tę samą klasę co ubytek o 193. Zmiana rejestru nie przesądza o kondycji gospodarki.
- 31 grudnia Y−1 zakładam dostępność cech i etykiet treningowych najwyżej do s = Y−2. [Ograniczenia dat publikacji i rewizji](../P002_Prognozowanie_nowych_rejestracji_JDG/DANE.md) pozostają. Wymagam tego samego TERYT w trzech latach. Porównywalność potwierdzam po fakcie. Przy 60 parach ze zmianą powierzchni o co najmniej 1% widzę 7 spadków. Nie usuwam ich i nie używam tego sygnału jako cechy. Dane za 2024 służą wyłącznie późniejszej ocenie.
- [Modele](src/modele_p003.py) korzystają z 8 cech A lub 17 cech B. Dodałem do B z P001 liczbę ujemnych zmian i odchylenie trzech zmian. W najwcześniejszych próbach strojenia dla tych dwóch cech brakowało pełnej historii. Stała wartość zastępcza pozwala zachować układ kolumn, ale wtedy nie pomaga rozróżniać gmin. Przetwarzanie i wagi dopasowuję w każdym treningu osobno. [Strojenie](results/strojenie.csv) i [dobór progu](results/dobor_progu.csv) używają prognoz spoza treningu za lata 2017–2018. Ocenę zapisuję [rocznie](results/roczniki.csv) i [dla każdej pary](results/wyniki.csv). W tym drugim pliku brak, ostatnia oraz P001_las to decyzje binarne, czestosc to udział treningowy. Pozostałe oceny odnoszą się do klasy 1.
- [Green IT](config.yaml) obejmuje ograniczenie do dwóch ustawień parametru, jeden wątek obliczeń i ponowne użycie ocen dla wielu progów. 48 dopasowań strojenia, 48 walidacji i jedno końcowe zajęły ok. 23,35 s samego treningu w przebiegu referencyjnym. Nie mierzyłem energii. [Kandydat](results/kandydat.json) ma 40 drzew, głębokość do 10, minimum 20 w liściu, ziarno 42 i rozmiar 2 166 739 bajtów. Dopasowanie do etykiet 2014–2023 nie służy do oceny lat, które już widziało.

## Jak sprawdzić wyniki

W [JupyterLab](../../README.md#pierwsze-uruchomienie) możesz przejrzeć zapisane wyniki. Notebooki 01–03 można wykonać bez uczenia modeli. **Ponowne uruchomienie 04 i 05 obejmuje trening.**

1. [Etykieta i porównanie z P001](notebooks/01_Etykieta_spadku.ipynb) · pytanie biznesowe, ciągłość i definicja spadku.
2. [EDA klas](notebooks/02_EDA_klas.ipynb) · wielkość ubytków, rodzaje gmin i powtarzalność.
3. [Cechy i baseline](notebooks/03_Cechy_i_baseline.ipynb) · przykład ręczny, okna i proste reguły.
4. [Walidacja i próg](notebooks/04_Walidacja_i_prog.ipynb) · pełna powtórka, wagi, precision, recall, F1, ROC, PR, kalibracja i Green IT.
5. [Alarmy i porównanie z P001](notebooks/05_Alarmy_i_porownanie_z_P001.ipynb) · przykłady, ranking, ważność cech i rozłożenie oceny jednej gminy na wkłady.

W katalogu głównym uruchom `make test-walidacja`, aby sprawdzić zapisane wyniki wszystkich trzech problemów. Polecenie `make notebooki-rozwojowe` wykonuje w pamięci wyłącznie notebooki bez trenowania modeli, w osobnej usłudze z danymi do 2023 r.

Oryginalny skrypt eksperymentu wymaga treningu i lokalnego katalogu do zapisu. Oba powyższe polecenia działają bez tego skryptu.

[Skrypt](src/eksperyment_p003.py) porównuje dziewięć tabel z Git i parametry kandydata. Dla liczb stosuję tolerancję względną 1e−7 i bezwzględną 1e−9. Pomijam czas i rozmiar. Powtórkę i plik modelu zapisuję lokalnie w `robocze/`. Nie nadpisuję wzorców.

## Jak czytać pliki z wynikami

Lokalny katalog `results/` dokumentuje pierwotny eksperyment. W [wersji po kontroli kodów TERYT](../wspolne/README.md) każda metoda daje 9909 prognoz walidacyjnych. Dla 9835 można obliczyć błąd. [Pozostałe 74](../wspolne/results/braki.csv) mają prognozę, ale brakuje porównywalnego pomiaru. Wybór kandydata ML pozostał taki sam.

[Podsumowanie testu](../../README.md#co-pokazał-test) · [Pełny raport z oceny prognoz na 2025 r.](../../docs/WYNIKI_TESTU_KONCOWEGO_2025.md)
