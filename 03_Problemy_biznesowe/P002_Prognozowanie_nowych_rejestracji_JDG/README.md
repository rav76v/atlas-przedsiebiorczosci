# P002 · Prognozowanie nowych rejestracji JDG

**[Wynik testu 2025](../../README.md#co-pokazał-test).** Żaden z trzech modeli nie pokonał reguły w MAE. Kierunek hipotezy do 20 tys. potwierdził się w tym roku. Poniżej opisuję wcześniejszą walidację.

**Aktualizacja po audycie.** W [aktualnej walidacji](../wspolne/README.md) wydaję 9909 prognoz na procedurę, a 9835 mogę rozliczyć. Pozostałe 74 zachowuję w [rejestrze](../wspolne/results/braki.csv). Własne wyniki w `results/` i skrypt eksperymentu dokumentują pierwotną próbę. Wybór modelu i ocena sukcesu się nie zmieniły. Wydanie 2025-v1 z zamrożonymi prognozami jest odrębnym etapem.

**Ile nowych rejestracji osób fizycznych prowadzących działalność gospodarczą odnotuje REGON w gminie w kolejnym roku?** Biuro rachunkowe może użyć tej liczby do planowania terminów dla nowych klientów. Wynik dotyczy przedsiębiorczości rejestrowej. Wznowienie dotyczy istniejącego wpisu, a do zmiany stanu przyczyniają się również wykreślenia i zmiany adresów. Sam wpis nie potwierdza uzyskania przychodu.

**Wynik walidacji 2020–2023.** Najniższy średni roczny MAE uzyskał las losowy B. Wybrałem go jako głównego kandydata do testu. **Żaden model nie spełnił obu kryteriów.** Nie rekomenduję automatycznego planowania obsady. Rok 2024 pozostał poza treningiem.

[Protokół sprzed treningu](PROTOKOL.md) · [Karta danych i terminy publikacji](DANE.md) · [Konfiguracja](config.yaml) · [Pozostałe problemy](../README.md)

## Jak przejść przez badanie

Zacznij od zapisanych wyników. Po [uruchomieniu środowiska](../../README.md#pierwsze-uruchomienie) otwórz notebooki w JupyterLab. Części 01–03 i 06 można sprawdzić na danych rozwojowych bez uczenia modeli. **Części 04 i 05 zawierają trening** i do prezentacji wystarczą w nich zapisane wyniki.

1. [Co liczę i w jakim dniu podejmuję decyzję?](notebooks/01_Definicja_naplywu.ipynb) Łączę lata po TERYT i kontroluję liczebność.
2. [Jak różnią się gminy?](notebooks/02_EDA_rejestracji.ipynb) Oglądam rozkład rejestracji i duże miasta na treningu pierwszego podziału.
3. [Co mogę obliczyć z historii?](notebooks/03_Historia_i_baseline.ipynb) Sprawdzam wzory na przykładzie Bolesławca i liczę błąd powtórzenia ostatniego pomiaru.
4. [Czy dodatkowe cechy pomagają?](notebooks/04_Modele_i_walidacja.ipynb) Powtarzam treningi, strojenie, walidację, wybór i dopasowanie kandydata. Ta lekcja zajmuje najwięcej czasu.
5. [Co wynik oznacza dla biura?](notebooks/05_Bledy_i_plan_obslugi.ipynb) Korzystam z zapisanych prognoz. Ponownie uczę jeden las na potrzeby interpretacji prognozy walidacyjnej.
6. [Skala i zmiana](notebooks/06_Diagnostyka_skali_i_zmian.ipynb) Sprawdzam po walidacji częstość wygranych, wielkość gmin, błąd sumy i koszt obsady. Korzystam z gotowych prognoz.

### Sprawdzenie z terminala

Uruchom `make test-p002` w katalogu głównym. Polecenie sprawdzi jakość wycinka do 2023 r., zgodność cech i wyników, reguły kwalifikacji oraz obsługę zmian TERYT. Korzysta z zapisanych prognoz. Nie wymaga plików modeli.

[Skrypt historycznego eksperymentu](src/eksperyment.py) obejmuje także trening i zapis lokalnego pakietu. To osobna procedura. W tej części wydania nie uruchamiaj jej w kontenerze z wynikami zamontowanymi do odczytu. Pliki w `results/` pochodzą z pierwotnego przebiegu, a zapis po korekcie populacji znajdziesz we [wspólnej walidacji](../wspolne/README.md).

## Karta modelu

31 grudnia Y−1 prognozuję liczbę nowych rejestracji za Y. Cechy dotyczą s = Y−2 i wcześniejszych lat. Ostatnie etykiety treningowe pochodzą z Y−2. Na przykład przy prognozie 2023 ostatnia para treningowa łączy 2019 z 2021, a wejście do prognozy pochodzi z 2021. Ocenę ograniczam do porównywalnych kodów gmin. To symulacja na migawce bdl-v1, bez kompletu archiwalnych wersji GUS.

- **Próba.** 24 640 wierszy z wynikami 2014–2023. Wspólny [podział czasowy](../wspolne/czas.py) dał 9835 obserwacji walidacyjnych dla każdego rozwiązania. Dla gmin bez ciągłości kodu wynik nie jest sprawdzony.
- **Przetwarzanie.** A to osiem wskaźników GUS. B dodaje 11 cech z historii i analiz 02. C dodaje do B trzy odległości od centrów struktury branż. Imputację, skalowanie regresji i K-Means dopasowuję w [Pipeline](src/modele_p002.py) wyłącznie na treningu. Dolną granicą prognozy jest zero.
- **Wybór.** [Strojenie](results/strojenie.csv) na rocznikach 2017 i 2018 wybrało minimum 2 zamiast 12 obserwacji w liściu dla wszystkich par modelu drzewiastego i wariantu. W każdym późniejszym podziale ponownie uczę całą procedurę z ustalonymi parametrami.
- **Kandydat.** RandomForestRegressor, B, 19 cech, 48 drzew, głębokość do 12, minimum 2 w liściu, ziarno 42. Po walidacji dopasowałem go ponownie na całej próbie do Y = 2023. Metadane, kolumny w kolejności wejść, wersje i koszt zawiera [kandydat.json](results/kandydat.json). Nie wykorzystuję ponownego dopasowania do oceny historycznej.

### Czy warto dodawać cechy?

Średnia z czterech rocznych MAE w rejestracjach na gminę. Każdy rok ma tę samą wagę. Reguła odniesienia R(s) uzyskała **20,97**.

| Algorytm | A · podstawowe | B · dodatkowe wskaźniki | C · również odległości |
|---|---:|---:|---:|
| Regresja liniowa | 30,26 | 27,25 | 27,42 |
| Las losowy | 20,62 | **19,19** | 19,39 |
| Gradient boosting | 21,21 | 19,46 | 19,99 |

B pomógł we wszystkich trzech porównaniach z A. W C średni błąd wzrósł względem B. W walidacji 2023 losowe pomieszanie historii `typowe_rej` najsilniej pogorszyło wynik lasu B. Taka próba pokazuje zależność modelu od cechy. Nie rozstrzyga o jej samodzielnym wpływie.

| Rok Y | Gminy | MAE R(s) | MAE lasu B | Błąd sumy lasu B |
|---|---:|---:|---:|---:|
| 2020 | 2463 | 25,31 | 19,94 | +15,53% |
| 2021 | 2463 | 14,58 | 15,34 | +7,07% |
| 2022 | 2457 | 25,21 | 21,67 | −11,36% |
| 2023 | 2452 | 18,76 | 19,81 | −9,20% |

Poprawa MAE to **8,46%** przy wymaganych 10%. Po pominięciu pojedynczego roku wynosi od 2,96% do 12,52%. Bezwzględny błąd sumy przekracza 5% we wszystkich czterech latach. Średnie roczne RMSE rośnie ze 136,88 do 140,91. Duże miasta są szczególnie ryzykowne. Las uśrednia historyczne odpowiedzi i nie potrafi przewidzieć liczby większej od maksimum treningu. W 2023 r. dla Warszawy brakowało około 9316 rejestracji.

**Przykład decyzji.** Dla miasta Bolesławiec las na 2023 r. sugerowałby 13 terminów, a R(s) 15. Przy hipotetycznych 5% rynku 314 rejestracji odpowiada 16 terminom. Gdy brak miejsca kosztuje 400 zł, niedobór oznacza odpowiednio 1200 i 400 zł. Nadmiar oznacza niewykorzystane godziny. Założenia kosztowe i udział rynku pochodzą ze scenariusza. Przed rezerwacją obsady porównałbym obie liczby z możliwościami biura. [Sezonowość](../../01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md) i rzeczywista sprzedaż pozostają poza zakresem prognozy rocznej.

### Koszt i ślad obliczeń

W pierwszym przebiegu wykonałem 24 dopasowania strojenia, 36 walidacyjnych i jedno końcowe. Łącznie około 500 s w fit, z ograniczeniem do jednego wątku. Końcowy las zajął 6 317 314 bajtów. W walidacji boosting B zajmował średnio około 129 kB wobec 5910 kB lasu B, przy MAE większym o 0,27. Ograniczyłem siatkę i zapisałem predykcje, żeby nie powtarzać treningów do każdego wykresu. Czas zależy od obciążenia komputera. Nie mierzyłem energii.

[Ranking](results/ranking.csv) · [Metryki i koszty według lat](results/roczniki.csv) · [Prognozy poza treningiem](results/prognozy.csv) · [Środki klastrów według podziału](results/centra.csv)

W CSV zapisuję błąd jako prognozę minus wynik. Kolumna `bias` jest jego średnią, `blad_sumy` sumą, `blad_sumy_pct` jej procentem względem sumy rzeczywistej. Profil opisuje centrum właściwe dla podziału, więc przy interpretacji zawsze sprawdzam rok. Nie przenoszę przypisań z segmentacji opisowej z 2024 r.

## Hipoteza przed testem

W walidacji w 1658 z 2428 gmin z czterema wynikami las B miał mniejszy średni błąd. W 1089 wygrywał przez co najmniej trzy lata. Pierwsze porównanie uwzględnia wielkość pomyłek, drugie liczy wygrane.

W [diagnostyce po walidacji](notebooks/06_Diagnostyka_skali_i_zmian.ipynb) dla ludności do 20 tys. z roku s potwierdziłem niezależnie poprawy 20,31%, 6,38%, 17,45% i 20,98% oraz hipotetyczne oszczędności 23 400, 57 700, 100 700 i 36 900 zł. Łącznie 8459 par, poprawa średniej rocznych MAE 16,47%, oszczędność 218 700 zł. W dwóch latach grupa przekroczyła limit odchylenia sumy. W całej próbie nadal obowiązuje [pierwotny protokół](PROTOKOL.md) i brak sukcesu.

**Dodatkowa hipoteza eksploracyjna zapisana przed otwarciem testu.** Dla gmin o ludności od 1 do 20 000 włącznie w s = Y−2 względna redukcja MAE lasu B wobec R(s) będzie dodatnia i większa niż w pozostałych gminach. Przy jednorazowej ocenie obu metod na tych samych kodach pokażę liczebności, MAE, redukcję względem dodatniej bazy, odchylenie sumy i koszty w obu grupach. Nie zmieniam kandydata, progów ani zakresu głównej oceny. Jeden rok daje ograniczoną weryfikację. Przed specjalizacją usługi dla biur na małych rynkach potrzebne byłyby rzeczywiste koszty i konwersja.

## Po zaliczeniu

Rozważę prognozę dwuetapową. Najpierw oszacuję łączny napływ w kraju, później udziały gmin, które muszą być nieujemne i sumować się do jedności. Ich iloczyny dadzą prognozy lokalne zgodne z łączną prognozą. Ujednolicę zakres kraju i gmin przy zmianach TERYT. Sprawdzę historycznie dostępne dane makroekonomiczne, podatkowe, o rynku pracy, dotacjach i kosztach prowadzenia działalności. Obie części trzeba ocenić na prognozach spoza treningu, z uwzględnieniem publikacji. Prawdziwa suma użyta po fakcie w lekcji 06 służy wyłącznie diagnozie. Nie wdrożyłem tego rozwiązania.
