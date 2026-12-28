# P003 · zasady zapisane przed pierwszym treningiem

## Decyzja

31 grudnia Y−1 zespół regionalny typuje gminy do rozmowy i sprawdzenia danych. Badam przedsiębiorczość rejestrową. Wynik 1 przypisuję, gdy liczba osób w REGON na koniec Y jest mniejsza niż na koniec Y−1. Przy równości wpisuję 0. Alarm nie rozstrzyga o przyczynie zmiany ani o potrzebie interwencji.

Przejmuję [próbę i daty P001](../P001_Prognozowanie_zmiany_liczby_JDG/PROTOKOL.md). Używam tylko bdl-v1. Wymagam tego samego TERYT w s = Y−2, Y−1 i Y. To kontrola po fakcie. Pola z dwóch ostatnich lat służą wyłącznie do oceny. W treningu są etykiety do s i ich wejścia do Y−4. Walidacja obejmuje pełne roczniki 2020–2023. Znane wyniki P001 są motywacją, więc to walidacja rozwojowa. Nie znam wszystkich historycznych wersji i dat publikacji. Pomijam 2024 i nie otwieram 2025.

## Uczenie i wybór progu

1. A to osiem cech GUS z P001. B to jego piętnaście cech i dwie z trzech kolejnych zmian do s, liczba spadków oraz odchylenie standardowe zmian. Brak pełnego okna pozostaje brakiem w tych dwóch cechach. W każdym treningu osobno dopasuję mediany, dla regresji także skalowanie. Wyłączam identyfikatory, przyszłe pola i segmenty 2024.
2. Porównuję regresję logistyczną (C), drzewo i las (głębokość), każdorazowo bez wag i z wagami balanced. [Konfiguracja](config.yaml) zawiera dwa ustawienia na rodzinę. Dla każdej z 12 procedur wybieram parametr o większym średnim Average Precision (AP) na 2017 i 2018 z treningami do 2015 i 2016. Przy remisie wybieram mniejszy parametr. AP ocenia uporządkowanie przed wyborem progu. Wczesne treningi nie mają jeszcze trzech pełnych zmian, więc brakujące w całości kolumny pozostawię ze stałą zastępczą 0. To ograniczenie strojenia.
3. Na tych samych dwóch historycznych prognozach spoza treningu wybieram próg oddzielnie dla każdej procedury. Alarmuję przy wyniku ≥ próg. Sprawdzę 0–1 co 0,02, dodatkowo 0,25 (koszt przy wiarygodnej kalibracji) i 1,01 (brak alarmów). Odrzucam progi przekraczające 20% gmin w którymkolwiek z dwóch lat. Jeśli da się osiągnąć średnią czułość 70% w limicie, ograniczam wybór do takich progów. W przeciwnym razie pozostawiam wszystkie mieszczące się w limicie. Minimalizuję średni koszt, potem preferuję większą czułość, potem wyższy próg. Nie przycinam listy po fakcie. Te same parametry i progi obowiązują we wszystkich czterech ocenach. Osobno pokażę próg 0,5. Sprawdzę Brier score i kalibrację w przedziałach. Bez dodatkowego dopasowania kalibracji traktuję wynik jako ocenę ryzyka.
4. Odniesienia to brak alarmów, ujemna ostatnia znana zmiana (przy braku historii brak alarmu) oraz częstość spadków w danym treningu z progiem dobranym tak jak wyżej. Koszt odniesienia to najniższa średnia roczna jednej z trzech reguł. Osobno sprawdzę znak zapisanej prognozy lasu B z P001. Znak nie jest prawdopodobieństwem.

## Co uznam za sukces

Hipotetyczny koszt na gminę wynosi (3 × FN + FP) / n. Spotkanie bez potrzeby kosztuje jednostkę, przeoczenie trzy. Dla kosztu, czułości, precyzji, F1, accuracy, ROC-AUC, AP i błędu Brier liczę średnią arytmetyczną wyników rocznych z równą wagą lat. Liczby TP, FP, TN, FN sumuję. Przy braku alarmów zapisuję precyzję i F1 jako 0. W podgrupie bez spadków czułość jest nieokreślona. ROC-AUC wymaga obu klas.

**Łączne warunki** to obniżenie średniego kosztu o co najmniej 10% względem dodatniego najlepszego odniesienia, średnia czułość ≥70% oraz najwyżej 20% alarmów w każdym roku. Wśród spełniających wybieram najniższy koszt, potem wyższe AP. Jeśli nikt nie przejdzie, nie rekomenduję automatycznych alarmów. Jako kandydata badawczego zachowam model o najwyższym średnim AP, potem najniższym koszcie. Dalsze remisy rozstrzyga nazwa procedury alfabetycznie. Do przyszłego testu dopasuję wybraną procedurę na etykietach 2014–2023 z zachowaniem progu. Pokażę też pomyłki i znaczenie cech na walidacji 2023 oraz koszt obliczeń.

## Dodatkowy ranking

Dla wybranego modelu w każdym roku ustawiam wyniki malejąco. Przy remisie decyduje losowa kolejność nadana przed sortowaniem po wyniku po uporządkowaniu kodów TERYT rosnąco (NumPy default_rng, ziarno 42 + rok, permutacja pozycji). Przyjmuję K = część całkowita z n × 10 / 100. Mierzę trafienia, precyzję, czułość i iloraz trafień do oczekiwanych K × liczba spadków / n przy losowaniu bez zwracania. Ranking nie zmienia alarmów, kryteriów ani doboru procedury.
