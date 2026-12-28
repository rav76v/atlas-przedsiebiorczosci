# Jednorazowy test końcowy P001–P003 za 2025 r.

**ZATWIERDZONY 21.12.2026 przez właściciela do treningu końcowego, wydania prognoz i formalnego zamrożenia.** Obowiązuje treść z commitu `aad8737`. Właściciel zaakceptował również udokumentowane ograniczenia bez konsultacji z prowadzącym. **Test pozostaje zamknięty.** Odczyt późniejszych pomiarów i ocena wymagają odrębnej, wyraźnej decyzji właściciela.

## Co ustalam przed poznaniem odpowiedzi

Prognozuję dla gmin znanych **31 grudnia 2024 r.** Ostatni zakładany dostępny rocznik to **2023**. Przyjmuję opóźnienie publikacji, więc nie wykorzystuję żadnych wartości ani kluczy z 2024 lub 2025 do wyboru populacji, tworzenia cech, uczenia, imputacji, progów czy rankingu. Symuluję decyzję na jednej, potencjalnie zrewidowanej migawce. Nie mam archiwalnych wersji każdej publikacji.

- Używam [GUS BDL bdl-v1](../01_Dane/01_GUS_BDL/README.md) z 02.12.2026. SHA-256 całego panelu według zapisanych metadanych to `54cd4850bfcbba28fbd57c1aa08f05619721089eb1cde8ead252ed1676d1fb94`. Wycinek 2012–2023 z nagłówkiem i oryginalnymi końcami linii ma 29 734 wiersze danych i SHA-256 `a1c6494c32966df1065fcc7c9dd3e21a4e677d559e226a38b54d92dc8a4f767d`. Skrót pliku odróżniam od skrótu tabeli po wczytaniu w pakiecie.
- Przyjmuję **2477 kodów TERYT** całych gmin w 2023, po jednym wierszu na kod. To przybliżenie informacji w dniu decyzji. Nie odtwarzam późniejszego wykazu administracyjnego. Trening z walidacją obejmuje porównywalne etykiety 2014–2023, 24 640 na problem, każda z wejściami kończącymi się dwa lata wcześniej (2012–2021). Rok 2024 nie jest dodatkowym rokiem treningu.
- [A2](METODOLOGIA.md) rozstrzygnął właściciel. Prognozuję dla znanych gmin. Kolejne okna czasowe dopuszczają ich wcześniejszą historię, więc nie zachowują literalnej rozłączności TERYT. Nie wprowadzam kontroli grupowej. A2 i kwalifikacja A3 są decyzjami właściciela bez konsultacji i bez potwierdzenia prowadzącego.
- Po zatwierdzeniu zapiszę wersję protokołu, commit, parametry, skróty kodu, YAML, danych, pakietów i bibliotek. Ponownie dopasuję każdy zatwierdzony Pipeline na całym dopuszczonym treningu. Utrwalę klucze, X, typy, prognozy, reguły, alarmy i kolejność wraz z sumami kontrolnymi przed dostępem do późniejszych roczników. Brak bazowego pomiaru, duplikat, naruszenie daty lub niezgodność sum zatrzymuje przebieg przed otwarciem. Nie usuwam gmin po cichu.
- Dopiero po osobnej zgodzie otworzę wyniki **jeden raz dla wszystkich problemów**. Zapiszę datę, wersje, zakres i kompletny raport, także wyniki niekorzystne. Po poznaniu testu nie wybieram ponownie modelu, cech, podgrupy, parametrów ani progu. W razie błędu ujawniam incydent i jego wpływ. Nie przedstawiam ponownej próby jako niezależnego testu.

## Od walidacji do ponownego treningu

| Cel | Ostatnie X do prognozy i ostatnia etykieta treningowa | Trening na problem | Wydane prognozy na procedurę | Ocenione |
|---|---:|---:|---:|---:|
| 2020 | 2018 | 12 345 | 2478 | 2463 |
| 2021 | 2019 | 14 805 | 2477 | 2463 |
| 2022 | 2020 | 17 268 | 2477 | 2457 |
| 2023 | 2021 | 19 731 | 2477 | 2452 |
| 2025, plan | 2023 | 24 640 | plan 2477 | jeszcze nieznane |

Do wyboru procedury potrzebowałem przykładów, których model w danym oknie nie znał. Po zatwierdzeniu listy połączę dostępny trening i wcześniejsze walidacje, każdą parę włączając tylko raz. Przybędzie 4909 par z etykietami 2022 i 2023 względem ostatniego okna. Od nowa nauczę także przekształcenia. Nie robię losowego podziału 80/20. Ocena niezależna będzie możliwa dzięki odłożeniu przyszłego roku. Prognoza walidacyjna pozostaje wynikiem z modelu uczonego w jej oknie.

## Kwalifikacja A3 po walidacji

21.12.2026 po zakończeniu walidacji, przed dostępem do testu, właściciel ustalił tolerancję 2%. Jest to decyzja projektowa bez wniosku o statystycznej równoważności. Nie wynika z kursu. Zachowuję pierwotne protokoły. Ze [zapisanych miar](../03_Problemy_biznesowe/wspolne/results/porownanie.csv) biorę średnią arytmetyczną czterech lat z równą wagą lat. [Kod](../03_Problemy_biznesowe/wspolne/finalisci.py) używa liczb dziesiętnych z pliku przed zaokrągleniem. Dla regresji dopuszczam MAE ≤ 1,02 × minimum ML. W P003 żaden wariant nie spełnił wszystkich kryteriów alarmowania, więc zachowuję wybór badawczy według AP i dopuszczam AP ≥ 0,98 × maksimum ML.

Porządkuję po MAE rosnąco lub AP malejąco. Przy dokładnym remisie decyduje rosnący identyfikator procedury z pliku. Biorę do trzech najlepszych spełniających warunek, bez uzupełniania. Strata to 100 × moduł różnicy / wynik najlepszego ML. Tylko jej prezentację zaokrąglam. Reguły odniesienia są poza konkursem ML. W P003 znak lasu P001 pozostaje porównaniem między zadaniami.

### P001 · MAE

| Model i identyfikator | Cechy | Średnia roczna | Strata | Test | Powód / rola |
|---|---|---:|---:|---|---|
| Random Forest (`B_las`) | B | 22.5726768827939275 | 0.000000% | tak | główny |
| Gradient Boosting (`B_boosting`) | B | 25.825441567777470 | 14.410186% | nie | poza 2% |
| Random Forest (`A_las`) | A | 28.7674071523196665 | 27.443490% | nie | poza 2% |
| Regresja liniowa (`B_regresja`) | B | 31.212572053959940 | 38.275900% | nie | poza 2% |
| Regresja liniowa (`A_regresja`) | A | 32.1325272014634345 | 42.351425% | nie | poza 2% |
| Gradient Boosting (`A_boosting`) | A | 34.1329515479733795 | 51.213574% | nie | poza 2% |

### P002 · MAE

| Model i identyfikator | Cechy | Średnia roczna | Strata | Test | Powód / rola |
|---|---|---:|---:|---|---|
| Random Forest (`B_las`) | B | 19.1915707180019135 | 0.000000% | tak | główny |
| Random Forest (`C_las`) | C | 19.385549668601747 | 1.010751% | tak | w granicy 2% |
| Gradient Boosting (`B_boosting`) | B | 19.46053502257431675 | 1.401471% | tak | w granicy 2% |
| Gradient Boosting (`C_boosting`) | C | 19.99165729747747625 | 4.168948% | nie | poza 2% |
| Random Forest (`A_las`) | A | 20.62330026439323725 | 7.460200% | nie | poza 2% |
| Gradient Boosting (`A_boosting`) | A | 21.20707664316361275 | 10.502037% | nie | poza 2% |
| Regresja liniowa (`B_regresja`) | B | 27.246881354040451 | 41.973170% | nie | poza 2% |
| Regresja liniowa (`C_regresja`) | C | 27.420065990326484 | 42.875570% | nie | poza 2% |
| Regresja liniowa (`A_regresja`) | A | 30.258702622678529 | 57.666629% | nie | poza 2% |

### P003 · AP

| Model i identyfikator | Cechy | Średnia roczna | Strata | Test | Powód / rola |
|---|---|---:|---:|---|---|
| Random Forest bez wag (`B_las_bez`) | B | 0.1324046816610085275 | 0.000000% | tak | główny |
| Random Forest z wagami (`B_las_wagi`) | B | 0.128459744948143675 | 2.979454% | nie | poza 2% |
| Regresja logistyczna z wagami (`B_logit_wagi`) | B | 0.12547661679912438 | 5.232492% | nie | poza 2% |
| Regresja logistyczna bez wag (`A_logit_bez`) | A | 0.1241209539955810025 | 6.256371% | nie | poza 2% |
| Regresja logistyczna bez wag (`B_logit_bez`) | B | 0.123957412532436675 | 6.379887% | nie | poza 2% |
| Regresja logistyczna z wagami (`A_logit_wagi`) | A | 0.12069451124827596 | 8.844227% | nie | poza 2% |
| Random Forest bez wag (`A_las_bez`) | A | 0.11178480720666126 | 15.573373% | nie | poza 2% |
| Random Forest z wagami (`A_las_wagi`) | A | 0.11081298449806038375 | 16.307352% | nie | poza 2% |
| Drzewo bez wag (`A_drzewo_bez`) | A | 0.10368848266200102875 | 21.688205% | nie | poza 2% |
| Drzewo z wagami (`B_drzewo_wagi`) | B | 0.10262246062043562875 | 22.493329% | nie | poza 2% |
| Drzewo bez wag (`B_drzewo_bez`) | B | 0.0967256231550111825 | 26.946977% | nie | poza 2% |
| Drzewo z wagami (`A_drzewo_wagi`) | A | 0.0870033499651058665 | 34.289824% | nie | poza 2% |

Do wspólnego otwarcia wchodzi **5 z 27** wariantów ML i wszystkie przewidziane poniżej odniesienia. Ograniczam ponowne dopasowanie o 22 warianty (Green IT, bez twierdzenia o proporcjonalnej oszczędności energii). Na walidacji porównałem wszystkie. Zakres testu jest węższy od literalnego odczytania wytycznej ze s. 14 o każdym modelu na tym samym teście. To ryzyko zaliczenia. Każdy z finalistów dostaje te same klucze i bazę w swoim zadaniu.

Wynik głównego modelu jest rozstrzygający dla oceny wyboru z walidacji. Dla pozostałych przedstawiam te same miary i warunki jako sprawdzenie stabilności. Jeśli inny finalista okaże się lepszy w tym roku, opiszę różnicę i konsekwencje biznesowe. Zachowuję głównych zwycięzców, cechy, hiperparametry, wagi, progi i kryteria sukcesu bez zmian.

## Stałe procedury i lista cech

Używam scikit-learn 1.10.0, Python 3.13.18, NumPy 2.5.5 i Pandas 3.1.2. Wszystkie lasy mają bootstrap, ziarno 42, jeden wątek i min_samples_split równy 2. Przed lasem dopasowuję mediany wyłącznie w treningu, bez skalowania. Pełne parametry i kolejność kolumn wskazuję w metadanych poniżej. Identyfikatory, przyszłe pola, rok i gotowe profile opisowe nie wchodzą do modelu.

Przez N oznaczam stan osób fizycznych prowadzących działalność w REGON (P3007/271512), przez R i W rejestracje i wyrejestrowania osób fizycznych sektora prywatnego (P2823/153362 i P2824/153390). Zestaw A w kolejności obejmuje N, R, W, ludność, ludność w wieku produkcyjnym, bezrobotnych, hektary i przyrost naturalny. Wielkość i rodzaj gminy ustalam w 2023 r. Dzielę ludność na cztery przedziały (0, 5000], (5000, 20 000], (20 000, 100 000] i powyżej 100 000.

### P001 · zmiana stanu

- Celem jest N(2025) − N(2024) w osobach. Nie muszę znać stanu z 2024, żeby prognozować samą różnicę. Zachowuję znak i pełną precyzję.
- [Las B](../03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/results/kandydat.json) to RandomForestRegressor, 32 drzewa, głębokość 10, liść min. 2, max_features 1,0, squared_error. **15 wejść** w kolejności zestawu A bez W, następnie R−W, ostatnia zmiana, średnia trzech kolejnych zmian, tempo, intensywności R i W względem poprzedniego N, N na 1000 i bezrobotni na 100 osób w wieku produkcyjnym.
- [Trzy odniesienia i kryteria](../03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/PROTOKOL.md) zachowuję. Są to zero, N(2023) − N(2022) jako dotychczasowa najlepsza metoda praktyczna oraz średnia zmian z końcem w 2021–2023. Przy niepełnym oknie czterech stanów stosuję ostatnią zmianę, w razie jej braku zero wyłącznie jako prognozę zastępczą. Oznaczam takie przypadki. Pokazuję też wynik dla pełnych historii.
- Sukces wymaga redukcji MAE o co najmniej 10% względem zera oraz MAE nie większego od MAE zera w gminach do 5000 mieszkańców. Oddzielnie podam, czy las pokonał ostatnią zmianę oraz średnią. Sukces względem zera nie przesądza o zastąpieniu lepszej reguły.
- Raportuję też medianę modułu błędu, zgodność znaku (minus, zero, plus) i wykryte spadki. Pokazuję wrażliwość po pominięciu zmian powierzchni co najmniej 1% co do modułu między 2024 i 2025.

### P002 · rejestracje

- Prognozuję R(2025) w rejestracjach. [Las B](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/results/kandydat.json) to RandomForestRegressor, 48 drzew, głębokość 12, liść min. 2, max_features 1,0, squared_error. Dolna granica prognozy wynosi zero. Nie zaokrąglam przed oceną.
- **19 wejść** to A, następnie zmiana R, średnia R z lat 2021–2023 (przy niepełnym oknie R z 2023), R na 1000, gęstość zaludnienia, udział wieku produkcyjnego, bezrobotni na 100 osób w wieku produkcyjnym, procentowe udziały sekcji F, G, I względem N, HHI i CR3 względem sumy 19 sekcji. Tak wygląda wariant B. Dolną granicę zero stosuję do wszystkich prognoz P002.
- **Las C** ma te same parametry lasu co B. [Kolejność wejść](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/src/dane_p002.py) to B rozszerzone o 19 procentowych udziałów PKD bez powtarzania F, G, I (35 kolumn). ColumnTransformer przekazuje 19 cech B po imputacji i trzy odległości do centrów (22 cechy). KMeans dopasowuję tylko do kompletnych udziałów w dopuszczonym treningu, od nowa w każdym oknie, a później tylko na 24 640 parach. Stosuję k-means++, 3 klastry, 20 inicjalizacji, do 300 iteracji, Lloyd, tol 0,0001 i ziarno 42. Do X prognozy stosuję wyłącznie transformację tego dopasowania.
- **Gradient Boosting B** używa B po medianach, bez skalowania. GradientBoostingRegressor ma 60 estymatorów, learning_rate 0,08, głębokość 3, liść min. 2, squared_error i ziarno 42. Pozostałe wartości domyślne i konstrukcję obu procedur zachowuję według [kodu](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/src/modele_p002.py) i [konfiguracji](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/config.yaml) dla podanych wersji bibliotek.
- [Sukces w całej porównywalnej populacji](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/PROTOKOL.md) wymaga redukcji MAE o co najmniej 10% względem R(2023) oraz bezwzględnego błędu sumy najwyżej 5% sumy zaobserwowanej. Publikuję również obie sumy oraz różnicę ze znakiem. Nie przeskalowuję prognoz znaną sumą.
- [Hipotezę eksploracyjną](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md#hipoteza-przed-testem) sformułowałem podczas walidacji. Sprawdzę, czy procentowa redukcja MAE do 20 000 włącznie jest dodatnia i większa niż powyżej 20 000. Główną hipotezę dotyczącą podgrup sprawdzę dla lasu B. Dla obu części podam n, MAE, poprawę, odchylenie sumy i koszt. Ten wynik nie zmienia głównej oceny ani populacji.
- Hipotetyczne biuro obsługuje 5% rynku. Osobno w każdej gminie zaokrąglam w górę 0,05 × prognozę i 0,05 × rzeczywiste R. Za każde nadmiarowe miejsce liczę 100 zł, za brakujące 400 zł. Pokazuję liczbę obu rodzajów pomyłek i koszt reguły minus koszt danego modelu. To scenariusz, bez danych o pozyskanych klientach.

### P003 · spadek

- Klasa 1 oznacza N(2025) < N(2024), równość daje 0. [Las B bez wag klas](../03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/results/kandydat.json) to RandomForestClassifier, 40 drzew, głębokość 10, liść min. 20, max_features sqrt, gini. **17 wejść** obejmuje B z P001 oraz liczbę spadków i odchylenie standardowe trzech kolejnych zmian (ddof=0). Brak okna pozostaje brakiem przed imputacją, keep_empty_features=True.
- Alarm przy ocenie ≥ **0,80**. [Odniesienia](../03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/PROTOKOL.md) to brak alarmów, ostatnia zmiana < 0 (bez historii brak alarmu) oraz częstość spadków w treningu z zachowanym progiem 1,01. Dodatkowo znak prognozy lasu P001 < 0, poza bazą kosztową. Nie dostrajam progu ani kalibracji.
- Pokazuję macierz (TN, FP, FN, TP), odsetek alarmów, accuracy, precision, recall, F1-score, dla ciągłych ocen również ROC-AUC, Average Precision, Brier, średnią ocen i częstość spadków. Kalibrację pokażę w dziesięciu równych przedziałach skali 0–1 (lewy brzeg włączony, ostatni obejmuje 1), z n, średnią ocen i faktyczną częstością. Nie obiecuję wiarygodnych prawdopodobieństw. Bez alarmów precision i F1 zapisuję umownie jako 0. Bez spadków recall i AP są nieokreślone, ROC-AUC wymaga obu klas.
- Koszt na gminę to (3 × FN + FP) / n. Sukces wymaga łącznie obniżki kosztu o ≥10% wobec najtańszej z trzech reguł przy dodatnim koszcie bazowym, recall ≥70% i alarmów ≤20% ocenianych. Pokazuję też liczbę i udział wszystkich wydanych alarmów oraz ewentualne przekroczenie budżetu w praktyce. Nie obcinam alarmów.
- **Lista do pogłębionej analizy** ma K = ⌊0,10 × liczba prognoz⌋, przy 2477 gminach 247 miejsc. Sortuję malejąco po wyniku, remisy według permutacji pozycji po rosnącym TERYT, NumPy default_rng z ziarnem 42 + rok celu. Zachowuję pełną kolejność sprzed oceny. Nie zastępuję brakujących gmin kolejnymi. Ranking nie zmienia decyzji progowej.
- Podaję K, m rozliczonych miejsc, K−m braków i t potwierdzonych trafień. Przy n ocenionych i P spadkach precyzja warunkowa to t/m, czułość t/P. Udział potwierdzonych trafień w budżecie t/K jest dolną granicą, górna to (t+K−m)/K. Oczekiwane trafienia wśród m rozliczalnych wskazań przy losowaniu bez zwracania to mP/n. Przy tej samej strukturze wielkości sumuję mᵢPᵢ/nᵢ po czterech niepustych grupach. Dzielę t przez każde oczekiwanie. Porównania są warunkowe względem pokrycia. Nie znam wyniku brakujących pozycji. Osobno pokażę hipotetyczny koszt potraktowania listy jako alarmów.

## Rozliczenie i wniosek

Do każdej wydanej listy dołączę pomiary lewostronnie. Wymagam tego samego kodu w 2023, 2024 i 2025 oraz obu stanów dla P001 i P003 lub R(2025) dla P002. W P002 sprawdzam w 2024 tylko ciągłość kodu i pomocniczo powierzchnię. Zmiany kodów, połączenia, likwidacje, przerwy i brak pomiaru rejestruję bez dopasowania po nazwie i bez zastępowania y zerem. Nowego kodu po 2023 nie dopisuję. Krótsza historia znanej gminy pozostaje oznaczona. Udokumentowaną nieporównywalność mimo tego samego kodu zapiszę z przyczyną niezależnie od błędu. Sama zmiana hektarów jest jedynie sygnałem. Bez mapy zmian nie ustalam przyczyny zniknięcia kodu.

W każdym problemie porównam wszystkie jego metody na tych samych ocenialnych kluczach. Podam liczebność, pokrycie, rejestr braków oraz wyniki ogółem i w czterech grupach wielkości. Dla obu regresji raportuję MAE, RMSE, R² i średni błąd (prognoza minus obserwacja). Redukcja procentowa to 100 × (1 − wynik / wynik odniesienia). Przy zerowym mianowniku, pustej grupie lub braku zmienności dla R² zaznaczę nieokreśloność danej miary. Wymaganego warunku z nieokreśloną miarą nie uznam za potwierdzony.

Mam jeden rok. W miejsce średniej rocznych miar wstawiam pojedynczą miarę za 2025, warunki dotyczące każdego roku sprawdzam w tym jednym roku. Nie łączę tego wyniku ze średnią walidacji ani nie traktuję gmin jako niezależnych powtórzeń roku. Pokażę kontekst czterech wcześniejszych lat, wpływ dużych błędów i ograniczenia pokrycia. Wynik może wpłynąć na rekomendację biznesową, nigdy na wybór modelu w tym badaniu.
