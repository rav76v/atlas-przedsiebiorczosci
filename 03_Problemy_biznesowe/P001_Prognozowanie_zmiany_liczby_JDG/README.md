# P001 · Prognozowanie zmiany liczby JDG

**[Wynik testu 2025](../../README.md#co-pokazał-test).** Las B pokonał ostatnią zmianę, lecz pogorszył wynik zera w najmniejszych gminach. Poniżej opisuję wcześniejszą walidację.

**Aktualizacja po audycie.** W [aktualnej walidacji](../wspolne/README.md) wydaję 9909 prognoz na procedurę, a 9835 mogę rozliczyć. Pozostałe 74 zachowuję w [rejestrze](../wspolne/results/braki.csv). Własne wyniki w `results/` i skrypt eksperymentu dokumentują pierwotną próbę. Wybór modelu i ocena sukcesu się nie zmieniły. Oryginalny protokół i wyniki walidacji poniżej opisują etap przed zamrożeniem.

[Problemy biznesowe](../README.md) · [Protokół sprzed treningu](PROTOKOL.md) · [Wyniki wszystkich metod](results/ranking.csv)

**O ile zmieni się w gminie liczba osób fizycznych prowadzących działalność według REGON?** W walidacji lat 2020–2023 najmniejszy średni roczny błąd dało powtórzenie ostatniej dostępnej zmiany. Wśród modeli ML najlepiej wypadł las losowy z historią gminy. Oba wyniki dotyczą przedsiębiorczości rejestrowej. Wpis może pozostać w rejestrze podczas zawieszenia.

## Decyzja i interpretacja

Samorząd planuje dyżury doradcze. Przeszacowanie wzrostu grozi niewykorzystaną obsadą, niedoszacowanie kolejkami, a przeoczenie ubytku może opóźnić sprawdzenie problemów gminy. W Bolesławcu na 2023 r. reguła sugerowała +68, las +85, rzeczywista zmiana wyniosła +74. Taki wynik uzasadnia sprawdzenie obłożenia dyżurów. Nie daje przelicznika na liczbę klientów.

**Do planowania skali w całej próbie wybrałbym ostatnią zmianę.** W gminach do 5 tys. mieszkańców las B wypada lepiej, co warto obserwować przy późniejszej weryfikacji. Nie przełączam metody według grupy po walidacji. Prognozy lasu wykryły tylko 4 z 668 spadków i dały 26 fałszywych alarmów. Przy 9020 wzrostach na 9835 par ponad 91% trafnych znaków nie wystarcza do wczesnego ostrzegania. W [P003](../P003_Ryzyko_spadku_liczby_JDG/README.md) sprawdziłem na tych samych gminach i latach klasyfikację oraz ranking TOP 10%.

## Jak sprawdzić wyniki

W [JupyterLab](../../README.md#pierwsze-uruchomienie) otwórz zapisane lekcje. Pierwsze trzy korzystają z roczników rozwojowych. **Lekcje 04 i 05 przy ponownym wykonaniu uczą modele**. Do prezentacji otwórz ich zachowane wyniki. W części 05 znajdziesz interpretację błędów.

1. [Pary lat i cel](notebooks/01_Pary_lat_i_cel.ipynb) · 24 640 obserwacji, klucze TERYT oraz kontrola powierzchni.
2. [EDA zmian](notebooks/02_EDA_zmian.ipynb) · 12 345 par treningowych z lat 2014–2018, rozkłady, saldo i powtarzalność.
3. [Cechy i baseline](notebooks/03_Cechy_i_baseline.ipynb) · ręczny przykład, okna, trzy porównywalne reguły.
4. [Regresja i walidacja](notebooks/04_Regresja_i_walidacja.ipynb) · ponowny trening, strojenie, koszt i porównanie wyników z Git.
5. [Błędy i interpretacja](notebooks/05_Bledy_i_interpretacja.ipynb) · kierunek, grupy, permutacje, wkład cech w Bolesławcu i porównanie z P002. Odtwarzam tylko las P001 dla walidacji 2023.

W katalogu głównym uruchom `make test-walidacja`, aby sprawdzić zapisane wyniki wszystkich trzech problemów. Polecenie `make notebooki-rozwojowe` wykonuje w pamięci wyłącznie lekcje bez dopasowania modeli, w osobnej usłudze z danymi do 2023 r.

Poniższy opis dotyczy oryginalnego eksperymentu. Jego skrypt wymaga treningu i lokalnego katalogu do zapisu. Nie jest częścią tych dwóch poleceń.

[Skrypt](src/eksperyment_p001.py) sprawdza pięć tabel, w tym [prognozy każdej gminy](results/prognozy.csv), przy tolerancji względnej i bezwzględnej 1e−7. Kontroluje też parametry i sumę kontrolną panelu. Pomija różnice czasu i rozmiaru. Wyniki powtórki i dopasowany model zapisuje wyłącznie w lokalnym `robocze/`. Nie nadpisuje danych ani wyników referencyjnych.

## Czego model nie mógł wiedzieć

Dla roku Y liczę **y = N(Y) − N(Y−1)** w osobach. Znam różnice z dawnych par, więc 31 grudnia Y−1 prognozuję bezpośrednio zmianę, choć nie znam jeszcze ostatecznego N(Y−1). Procent względem tego stanu, saldo z Y oraz zmiana powierzchni w parze służą wyłącznie do opisu po fakcie. Nie przypisuję znikającym kodom utraty wszystkich wpisów.

- [Łączę stany](../wspolne/zmiana.py) po tym samym TERYT w s = Y−2, Y−1 i Y. Próbę da się potwierdzić dopiero po fakcie. Kod może pozostać ten sam mimo zmiany granic. Po pominięciu 60 par ze zmianą powierzchni o co najmniej 1% kolejność najlepszych metod się utrzymała.
- [Cechy](src/dane_p001.py) i etykiety treningowe kończą się najpóźniej w s. Dlatego ostatnie wejścia **treningowe** pochodzą z Y−4. Odtwarzam warunki na jednej migawce bdl-v1 z [ograniczeniami publikacji i rewizji](../P002_Prognozowanie_nowych_rejestracji_JDG/DANE.md). Rozwój omija rok 2024.
- A ma osiem pomiarów GUS. B ma 15 cech, w tym historię, intensywności i proporcje. Saldo wraz z rejestracjami zastępuje parę przepływów. Przy 84 niepełnych oknach w walidacji zastępuję średnią ostatnią znaną zmianą, w razie jej braku zerem. Na 9751 pełnych oknach nadal wygrywa ostatnia zmiana. Pozostałe braki uzupełniam medianami treningu. Pomijam segmenty z 2024.
- [Pipeline](src/modele_p001.py) uczę od początku w każdym podziale. Dla drzew [stroję wielkość liścia](results/strojenie.csv) na 2017 i 2018. Na obu zestawach wygrało minimum 2 zamiast 12. Regresja liniowa korzysta dodatkowo ze skalowania.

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

W [P002](../P002_Prognozowanie_nowych_rejestracji_JDG/README.md) las obniżył błąd wobec powtórzenia rejestracji o 8,46%. Zysk względem powtórzenia jest więc większy w P002. Sama różnica MAE między rejestracjami i zmianą stanu nie mierzy trudności zadań.

**Green IT.** Przy ziarnie 42 i jednym wątku 16 dopasowań strojenia, 24 walidacji i jedno końcowe zajęły łącznie ok. 45 s samego treningu w przebiegu referencyjnym. [Kandydat ML](results/kandydat.json) to 32 drzewa o głębokości do 10, dopasowane do wyników 2014–2023, 507 455 bajtów. Wersje i [konfigurację](config.yaml) zachowuję do późniejszego testu. Reguła historyczna nie wymaga treningu. Czasy zależą od sprzętu i nie są pomiarem energii.
