# Test końcowy 2025 · zmiana stanu, rejestracje i ryzyko spadku JDG

**Żaden z pięciu modeli nie spełnił wszystkich kryteriów sukcesu ustalonych dla swojego zadania.** W każdym z trzech problemów o wyniku zdecydowało coś innego.

- **P001 · Zmiana liczby JDG.** W całej próbie las losowy wyraźnie poprawił wynik względem prognozy zerowej. W najmniejszych gminach ta prosta reguła okazała się dokładniejsza.
- **P002 · Nowe rejestracje.** W symulacji pracy biura rachunkowego las B pozwolił zaoszczędzić 34 900 zł w gminach do 20 tys. mieszkańców. W większych gminach zwiększył koszt o 76 100 zł.
- **P003 · Ryzyko spadku.** Przy ustalonym progu model nie wykrył żadnego spadku. Wśród 247 gmin wskazanych przez ranking potwierdzono 67 spadków. To dwa różne sposoby wykorzystania tej samej oceny ryzyka.

[Trzy notebooki i pliki wynikowe](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md) · [protokół sprzed otwarcia](PROTOKOL_TESTU_KONCOWEGO_2025.md) · [metodologia](METODOLOGIA.md) · [wiarygodność i zakres kontroli](POCHODZENIE_WYDANIA.md)

## Co porównujemy

Symuluję decyzję z **31 grudnia 2024 r.** Wszystkie cechy i wyniki użyte do treningu pochodzą z lat do 2023 r. włącznie. Każdy model uczył się na 24 640 przykładach. Skrót JDG oznacza w tym badaniu osoby fizyczne prowadzące działalność gospodarczą ujęte w statystykach REGON.

Jednorazowy test trzech zadań odbył się po odrębnej zgodzie na ocenę, 21 grudnia 2026 r. o **12:39:42 UTC**. Zamrożone prognozy `2025-v1` porównałem z danymi GUS BDL z wydania `bdl-v1` z 2 grudnia 2026 r. Na tym etapie nie uczyłem już modeli ani nie poprawiałem prognoz.

W walidacji każdy z czterech lat 2020–2023 ma taką samą wagę. Liczbę prognoz i wykrytych spadków sumuję. Test obejmuje jeden rok. W tabelach zaokrąglam wartości. [Pełne porównanie](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/porownanie.csv) i [98 wierszy metryk](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/miary.csv) zawierają też wyniki dla poszczególnych grup.

### Jak czytać miary błędu

- **MAE** mówi, o ile przeciętnie model pomylił się w jednej gminie, bez względu na kierunek pomyłki. Procentową poprawę obliczam ze wzoru `100 × (1 − MAE modelu / MAE reguły)`.
- **RMSE** silniej uwzględnia duże pomyłki. Wysokie RMSE przy niewielkim MAE zachęca do sprawdzenia, gdzie model pomylił się najbardziej.
- **R²** porównuje sumę kwadratów błędów z wynikiem uzyskanym przez przypisanie wszystkim gminom średniej z ocenianej próby. Wartość ujemna oznacza wynik gorszy od tego odniesienia.
- **Średni błąd i błąd sumy** zachowują znak różnicy „prognoza minus pomiar”. Wynik dodatni oznacza przeszacowanie. Przy sumowaniu zawyżone i zaniżone prognozy mogą się wzajemnie znosić.

### Dla ilu gmin można ocenić prognozę?

**Dla każdej metody udało się ocenić 2436 z 2477 gmin (98,34%).** Łącznie to 12 180 z 12 385 prognoz ML. Listę gmin z 2023 r. połączyłem z późniejszymi pomiarami według pełnego kodu TERYT. W P001 i P003 potrzebny był stan JDG na koniec 2024 i 2025 r. W P002 sprawdziłem ciągłość kodu również w 2024 r., choć do oceny potrzeba wyłącznie liczby rejestracji z 2025 r. Braków nie zastępowałem zerami.

| Przejście | Ubyło kodów | Przybyło | Skutek dla pierwotnej listy |
|---|---:|---:|---|
| 2023 → 2024 | 34 | 34 | 34 kodów brakuje w obu kolejnych latach |
| 2024 → 2025 | 7 | 9 | 7 kolejnych kodów brakuje w 2025 |

Wszystkie 41 braków wynika z przerwania ciągłości kodu TERYT. Nie ma dodatkowych braków wymaganych pomiarów. Nie dopisałem późniejszych kodów ani nie zgadywałem następstwa po nazwie. Sam ubytek kodu nie dowodzi likwidacji gminy. Bez niezależnej mapy ciągłości terytoriów nie rozstrzygam połączeń i zmian granic. Zachowany kod nie gwarantuje identycznego obszaru.

**Ograniczenie zaślepienia.** Podczas sprawdzania opisów administracyjnych przed otwarciem testu w wynikach wyszukiwania pojawił się pojedynczy przykład z wcześniejszego raportu jakości, dotyczący Supraśla (zmiana −1499 i saldo +3 w roku powstania Grabówki). Filtr lat przepuścił fragment bez oznaczenia roku. Nie zestawiono go wtedy z prognozą. Zdarzenie zgłoszono i zapisano przed oceną, dlatego nie można deklarować pełnego zaślepienia. Gminy nie wykluczono z powodu błędu. Protokół, kryteria, kandydaci, dane wejściowe i kolejność były już utrwalone. Wyniki uwzględniają zaplanowaną kontrolę wrażliwości na skoki powierzchni.

## P001 · o ile zmienił się stan JDG

Celem jest N(2025) − N(2024). Różnica stanów może odbiegać od salda rejestracji i wyrejestrowań. Ostatnia znana zmiana kończy się w 2023.

| Metoda | MAE wal. | MAE test | RMSE test | R² test | Śr. błąd | Mediana modułu | Znak wal. → test | Wykryte spadki wal. → test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Zero | 46,305 | 41,189 | 309,68 | −0,015 | −37,77 | 12,00 | 1,50 → 2,87% | 0 → 0 |
| Ostatnia | 20,924 | 19,060 | 92,25 | 0,910 | +4,40 | 10,00 | 87,36 → 74,55% | 57 → 64 |
| Średnia trzech | 23,442 | **15,946** | 53,04 | 0,970 | +7,39 | 9,33 | 87,21 → 79,72% | 41 → 23 |
| Las B, główny | 22,573 | 17,698 | 74,75 | 0,941 | +7,59 | 9,98 | 91,48 → 81,57% | 4 → 2 |

**Dlaczego las B nie spełnił obu kryteriów?** W całej próbie zmniejszył MAE o 57,03% względem prognozy zerowej przy wymaganym minimum 10% (w walidacji o 51,25%). Drugi warunek chronił najmniejsze gminy przed pogorszeniem wyniku. W tych samych 692 gminach do 5000 mieszkańców MAE wyniosło 6,39 dla prognozy zerowej i 8,80 dla lasu B. W żadnym z czterech lat walidacji nie wystąpiło takie pogorszenie.

| Ludność 2023 / kontrola | n | MAE zera | Ostatnia | Średnia trzech | Las B |
|---|---:|---:|---:|---:|---:|
| Do 5000 | 692 | 6,39 | 7,75 | 6,77 | 8,80 |
| 5001–20 000 | 1398 | 21,32 | 15,35 | 14,31 | 13,22 |
| 20 001–100 000 | 309 | 84,05 | 34,23 | 29,95 | 30,18 |
| Ponad 100 000 | 37 | 1084,92 | 243,97 | 132,36 | 248,97 |
| Pełna historia | 2401 | 41,43 | 19,01 | 15,85 | 17,73 |
| Po pominięciu skoków powierzchni | 2431 | 40,54 | 18,31 | 15,20 | 16,94 |

Jeżeli brakuje trzech kolejnych zmian do obliczenia średniej, stosuję ostatnią dostępną zmianę, a w razie jej braku przyjmuję zero. Spośród 35 gmin z niepełną historią w 15 brakowało również ostatniej zmiany.

Sprawdziłem, czy na kolejność metod wpływają gminy, których powierzchnia wzrosła lub zmalała o co najmniej 1% między 2024 a 2025 r. Dotyczyło to obu gmin o nazwie Chełm, Kamienicy, Supraśla i miasta Kołobrzeg. Po pominięciu tych pięciu przypadków kolejność według MAE pozostała taka sama. Samo odnotowanie zmiany powierzchni nie wyjaśnia przyczyny zmiany liczby JDG.

**Wniosek praktyczny.** Ostatnia zmiana, najlepsza w walidacji, tym razem ustąpiła lasowi i średniej trzech zmian. Widzę wartość prostych reguł jako punktu kontroli szacunków dla samorządu. Przy prognozie kierunku rozróżniam minus, zero i plus. Las pomylił się m.in. w Poznaniu (+1931), Gdańsku (+1663) i Supraślu (+1627, powierzchnia −34,28%). Mimo 81,57% trafnych znaków zidentyfikował zaledwie 2 z 381 spadków. Ostatnia zmiana wykryła 64, lecz dała 196 fałszywych wskazań. Sam znak prognozy jest słabym narzędziem ostrzegania.

## P002 · ile będzie nowych rejestracji

Przewiduję R(2025). Regułą jest R(2023). Suma pomiarów wynosi **286 861** na porównywalnej populacji. Nie przeskalowuję wyników do znanej sumy.

| Metoda | MAE wal. | MAE test | RMSE test | R² test | Śr. błąd | Suma prognoz | Różnica | Błąd sumy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R(2023) | 20,966 | **13,6059** | 58,38 | 0,9928 | +5,74 | 300 841 | +13 980 | +4,87% |
| Las B, główny | 19,192 | 14,1694 | 70,51 | 0,9895 | +4,61 | 298 102,16 | +11 241,16 | +3,92% |
| Las C | 19,386 | 14,1680 | 71,85 | 0,9891 | +5,59 | 300 488,97 | +13 627,97 | +4,75% |
| Gradient Boosting B | 19,461 | 15,5163 | 85,26 | 0,9847 | +7,68 | 305 580,16 | +18 719,16 | +6,53% |

| Model | Redukcja MAE wal. → test | Warunek ≥10% w teście | Maks. moduł błędu sumy w wal. | Limit 5% w teście | Oba w teście |
|---|---:|---|---:|---|---|
| Las B | +8,46% → −4,14% | nie | 15,53% | tak | nie |
| Las C | +7,54% → −4,13% | nie | 17,07% | tak | nie |
| Gradient Boosting B | +7,18% → −14,04% | nie | 14,75% | nie | nie |

Żaden model nie spełnił obu kryteriów także w walidacji. Błąd lasu B zmalał, ale błąd reguły zmalał jeszcze bardziej. Las C ma o około 0,0014 rejestracji niższy MAE od B. Ta drobna zmiana kolejności nie zmienia głównego wyboru ani nie dowodzi przewagi segmentacji.

### Wielkość gmin i koszt decyzji

| Ludność w 2023 | n | MAE reguły | Las B | Las C | Boosting B |
|---|---:|---:|---:|---:|---:|
| Do 5000 | 692 | 6,24 | 5,32 | 5,34 | 9,24 |
| 5001–20 000 | 1398 | 10,65 | 9,81 | 9,83 | 10,12 |
| 20 001–100 000 | 309 | 23,35 | 23,16 | 22,72 | 24,03 |
| Ponad 100 000 | 37 | 181,59 | 269,39 | 271,83 | 265,63 |

W hipotetycznym biurze 5% rynku oznacza jedno miejsce na każde rozpoczęte 20 rejestracji. Zaokrąglam w górę prognozę i pomiar po podzieleniu przez 20, osobno w każdej gminie. Koszt to 100 zł za miejsce nadmiarowe i 400 zł za brakujące. Oszczędność to koszt reguły minus koszt modelu.

| Metoda | Nadmiar | Niedobór | Koszt (zł) | Oszczędność (zł) |
|---|---:|---:|---:|---:|
| Reguła | 1176 | 487 | 312 400 | 0 |
| Las B | 1196 | 585 | 353 600 | −41 200 |
| Las C | 1251 | 524 | 334 700 | −22 300 |
| Boosting B | 1566 | 451 | 337 000 | −24 600 |

**Czy las B lepiej sprawdza się w mniejszych gminach?** Tę hipotezę postawiłem po analizie walidacji. W gminach do 20 tys. mieszkańców las B zmniejszył MAE względem reguły o 20,31%, 6,38%, 17,45% i 20,98% w kolejnych latach 2020–2023. W teście 2025 poprawa wyniosła **9,46%**, podczas gdy w większych gminach MAE wzrosło o 22,90%. Nawet w mniejszych gminach poprawa prognoz lokalnych wystąpiła przy większym błędzie sumy rejestracji. Główna ocena nadal obejmuje wszystkie porównywalne gminy.

| Grupa | n | Metoda | MAE | Poprawa | Błąd sumy | Nadmiar / niedobór | Koszt (zł) | Oszczędność (zł) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Do 20 tys. | 2090 | Reguła | 9,192 | — | +8,74% | 688 / 283 | 182 000 | — |
| Do 20 tys. | 2090 | Las B | 8,322 | +9,46% | +11,03% | 747 / 181 | 147 100 | +34 900 |
| Ponad 20 tys. | 346 | Reguła | 40,269 | — | +2,94% | 488 / 204 | 130 400 | — |
| Ponad 20 tys. | 346 | Las B | 49,491 | −22,90% | +0,36% | 449 / 404 | 206 500 | −76 100 |

**Diagnostyka dużych miast.** Przed otwarciem wyodrębniłem dziesięć największych gmin według ludności 2023. Ich udział w sumie bezwzględnych błędów lasu B to 21,53%, a w sumie kwadratów aż 90,61%. W tej dziesiątce MAE wynosi 743,09 wobec 489,10 reguły, choć błąd sumy lasu to tylko +0,07%. Warszawa (−2636), Łódź (+1352) i Poznań (+1065) pokazują, jak błędy mogą się znosić. W pozostałych 2426 gminach las ma MAE 11,16 wobec 11,65 reguły (+4,13% poprawy). Nawet tam poprawa nie osiąga 10%.

**Rekomendacja.** Przy planowaniu obsady pozostawiłbym regułę jako punkt wyjścia, z osobną kontrolą dużych miast. Dla mniejszych gmin las B daje użyteczny drugi szacunek. Nie przełożyłbym symulacji na obietnicę przychodu. Brakuje danych o klientach i rzeczywistych kosztach.

## P003 · automatyczny alarm

Spadek oznacza N(2025) < N(2024). Powtórzenie stanu z poprzedniego roku oraz wzrost należą do klasy 0. Wśród 2436 gmin z porównywalnym pomiarem odnotowano 381 spadków i 2055 pozostałych przypadków.

**Przy progu 0,80 las B bez wag nie wygenerował żadnego alarmu dla 2477 gmin.** Zmieścił się więc w limicie alarmów, ale przeoczył wszystkie 381 potwierdzonych spadków. W tabeli TN oznacza poprawny brak alarmu, FP fałszywy alarm, FN przeoczony spadek, a TP trafny alarm. Przy braku alarmów przyjmuję umownie zero dla precyzji i F1.

| Decyzja | TN | FP | FN | TP | Accuracy | Precision | Recall | F1 | Koszt łączny | Koszt/gminę wal. → test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bez alarmów | 2055 | 0 | 381 | 0 | 84,36% | 0 | 0 | 0 | 1143 | 0,2039 → 0,4692 |
| Ostatnia zmiana < 0 | 1859 | 196 | 317 | 64 | 78,94% | 24,62% | 16,80% | 0,200 | 1147 | 0,2260 → 0,4709 |
| Częstość, próg 1,01 | 2055 | 0 | 381 | 0 | 84,36% | 0 | 0 | 0 | 1143 | 0,2039 → 0,4692 |
| Las B, próg 0,80 | 2055 | 0 | 381 | 0 | 84,36% | 0 | 0 | 0 | 1143 | 0,2039 → 0,4692 |
| Znak lasu P001 | 2055 | 0 | 379 | 2 | 84,44% | 100% | 0,52% | 0,010 | 1137 | 0,2054 → 0,4667 |
| TOP 10% jako alarmy, hipotetycznie | 1879 | 176 | 314 | 67 | 79,89% | 27,57% | 17,59% | 0,215 | 1118 | patrz niżej |

Koszt wynosi (3 × FN + FP) / n. Odnoszę go do minimum z pierwszych trzech reguł. Znak P001 i lista nie uczestniczą w wyznaczaniu bazy. Ostatnia zmiana wskazała 268 gmin (10,82% wydanych, 260 alarmów i 10,67% wśród ocenionych), znak P001 tylko dwie (0,08% w obu zbiorach). Żadna procedura nie przekroczyła 20% wydanych wskazań.

| Warunek dla lasu B | Walidacja | Test | Ocena testu |
|---|---:|---:|---|
| Redukcja kosztu ≥10% | 0% | 0% | nie |
| Recall ≥70% | 0% | 0% | nie |
| Alarmy ≤20% | 0% | 0% | tak |

**Nie rekomenduję automatycznego alarmowania.** Wysoka accuracy przy zerowym recall to wynik dominacji klasy bez spadku. Znak lasu P001 jest trafny w dwóch wskazaniach, ale pozostawia 379 spadków bez ostrzeżenia.

### Czy skala ryzyka jest wiarygodna?

| Miara | Las B wal. | Las B test | Stała częstość wal. | Stała częstość test |
|---|---:|---:|---:|---:|
| ROC-AUC | 0,7034 | 0,6781 | 0,5000 | 0,5000 |
| Average Precision | 0,1324 | 0,2492 | 0,0680 | 0,1564 |
| Brier, mniej znaczy lepiej | 0,0683 | 0,1286 | 0,1008 | 0,1328 |
| Średnia ocen | 11,31% | 10,39% | 25,15% | 18,56% |
| Faktyczny udział spadków | 6,80% | 15,64% | 6,80% | 15,64% |

AP wzrosło przy znacznie częstszych spadkach, podczas gdy ROC-AUC spadło. Nie wnioskuję z samego AP o poprawie zdolności rozróżniania klas. Wskaźnik Briera mierzy średni kwadrat różnicy między oceną i etykietą 0/1.

| Przedział lasu B | n | Średnia ocen | Udział spadków |
|---|---:|---:|---:|
| [0,0–0,1) | 1311 | 5,28% | 9,92% |
| [0,1–0,2) | 891 | 14,17% | 20,88% |
| [0,2–0,3) | 211 | 23,45% | 26,07% |
| [0,3–0,4) | 19 | 33,86% | 47,37% |
| [0,4–0,5) | 3 | 43,92% | 33,33% |
| [0,5–0,6) | 1 | 50,95% | 0% |
| Cztery przedziały od 0,6 do 1 | 0 każdy | — | — |

W [pełnej tabeli](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/kalibracja.csv) każdy przedział ma szerokość 0,1, ostatni obejmuje 1. Dla stałej oceny wszystkie przypadki są w drugim przedziale. W dwóch najliczniejszych grupach lasu ryzyko jest zaniżone. W najwyższych przedziałach obserwacji jest za mało, by mówić o wiarygodnym prawdopodobieństwie.

### Dodatkowa analiza biznesowa · przegląd TOP 10%

Zachowałem 247 z 2477 miejsc (9,97%). Obowiązuje kolejność z zamrożenia, łącznie z remisami rozstrzygniętymi permutacją o ziarnie 2067. Nie uzupełniłem czterech braków. To Odrzywół (43), Sienno (214), Ciepielów (220) i Gowarczów (231). Z 243 ocenionych wskazań 67 było trafnych, a 176 chybionych. Wśród ocenionych gmin poza listą pozostało 314 spadków.

| Miara listy | Walidacja, suma czterech okien | Test |
|---|---:|---:|
| Miejsca / ocenione / trafienia | 988 / 983 / 153 | 247 / 243 / 67 |
| Precision w ocenionych miejscach | 15,56% | 27,57% |
| Recall wśród spadków | 22,90% | 17,59% |
| Oczekiwane trafienia, losowanie proste | 66,80 | 38,01 |
| Oczekiwane trafienia, te same wielkości | 87,73 | 43,31 |
| Koszt listy jako alarmów / koszt ciszy | 2375 / 2004 | 1118 / 1143 |

Tutaj dzielę sumy liczników przez sumy mianowników dla całego budżetu walidacji. [Wyniki roczne](../03_Problemy_biznesowe/wspolne/results/top10.csv) zachowuję oddzielnie. W teście 67/247 to **27,13%** potwierdzonych trafień w całym budżecie. Gdyby wszystkie cztery braki były trafieniami, górna granica wyniosłaby 71/247, czyli **28,74%**. To granice z powodu braków, bez interpretacji jako przedział ufności.

| Ludność 2023 | n | Spadki P | AP lasu | AUC | Koszt alarmu 0,80 na gminę | Miejsca ocenione | Trafienia | Losowo w warstwie |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Do 5000 | 692 | 177 | 0,298 | 0,564 | 0,767 | 116 | 38 | 29,67 |
| 5001–20 000 | 1398 | 178 | 0,220 | 0,687 | 0,382 | 76 | 20 | 9,68 |
| 20 001–100 000 | 309 | 25 | 0,259 | 0,728 | 0,243 | 48 | 8 | 3,88 |
| Ponad 100 000 | 37 | 1 | 1,000 | 1,000 | 0,081 | 3 | 1 | 0,08 |

W największej grupie miast jest tylko jeden spadek. Pozornie idealne AUC i AP są kruche. Wśród przeoczonych przypadków najniższe oceny miały Supraśl (0,0032), Miejsce Piastowe (0,0114) i wiejska Kościerzyna (0,0115). Starachowice z oceną 0,5095 otworzyły rozliczalną część listy bez faktycznego spadku.

**Porównanie z losowaniem bez zwracania.** Najpierw liczę 243 × 381 / 2436, następnie sumę iloczynów liczby ocenionych miejsc i udziału spadków w każdej klasie wielkości. Wynik to odpowiednio **1,76 i 1,55 razy** tyle trafień, ile oczekiwałbym przy losowaniu. Wielkość gmin tłumaczy część przewagi. To porównanie warunkowe wobec pokrycia. Nie testuję istotności. Hipotetyczny koszt listy jako alarmów wynosi 0,4589 na ocenioną gminę, tylko o 2,19% mniej niż przy braku alarmów. Listę wykorzystałbym do ustalenia kolejności ręcznej analizy, z kontrolą granic i lokalnego kontekstu. Nie zmieniam progu 0,80.

## Jak czytać wynik dla konkretnej gminy

W tabeli podaję prognozę lasu B i pomiar, a w P003 ocenę i miejsce w zamrożonym rankingu. Zachowuję nazwy i rodzaje z 2023.

| TERYT | Gmina | P001 prognoza → pomiar | P002 prognoza → pomiar | P003 ocena / miejsce |
|---|---|---:|---:|---:|
| 1609132 | Turawa | +21,29 → +22 | 75,31 → 56 | 0,0773 / 1529 |
| 0206011 | Karpacz | +16,65 → +2 | 51,00 → 36 | 0,1880 / 300 |
| 2211023 | Jastarnia | +13,10 → 0 | 39,01 → 30 | 0,2544 / 73 |
| 0201011 | Bolesławiec, miasto | +64,08 → +44 | 293,23 → 271 | 0,0248 / 2144 |
| 0201022 | Bolesławiec, wiejska | +44,22 → +67 | 138,11 → 136 | 0,0218 / 2166 |
| 1018012 | Bolesławiec, powiat wieruszowski | +13,55 → brak | 24,07 → brak | 0,1037 / 1097 |

W **Turawie** las B prognozował wzrost liczby JDG o 21,29, a liczba wpisów wzrosła o 22. Jednocześnie przewidział 75,31 nowych rejestracji wobec rzeczywistych 56. Zmiana stanu i liczba nowych wpisów odpowiadają na różne pytania. Dobre oszacowanie jednej wielkości nie gwarantuje równie dobrej prognozy drugiej.

W Karpaczu dokładniejsza była ostatnia zmiana (+2). Jastarnia trafiła do TOP 10%, lecz liczba JDG pozostała tam bez zmian. W mieście Bolesławiec rzeczywista liczba rejestracji odpowiadała 14 miejscom w symulacji biura rachunkowego. Las sugerował 15 miejsc, a prosta reguła 16. Dla Bolesławca o kodzie 1018012 zabrakło ciągłości kodu w obu późniejszych latach, więc prognoza pozostała bez oceny.

## Granice interpretacji

- Cztery okna walidacji i jeden test odpowiadają na pytanie o przyszłość znanych gmin. 2436 gmin nie zastępuje kolejnych niezależnych lat. Wyniki nie opisują nowych jednostek ani nierozliczonych prognoz.
- Opieram się na jednej potencjalnie zrewidowanej migawce, z założonym opóźnieniem publikacji. TERYT i powierzchnia nie dają pełnej porównywalności obszarów. Także częstość spadków wyraźnie zmieniła się między okresami.
- W prognozowaniu dopuściłem występowanie tych samych gmin w różnych latach i ograniczyłem test do 5 z 27 wariantów ML. Decyzje te podjąłem bez konsultacji z prowadzącym. Przy dosłownym odczytaniu wymogu rozłączności gmin i oceny wszystkich wariantów są to odstępstwa od zasad kursu. [Metodologia](METODOLOGIA.md) wyjaśnia wybór. Tolerancja 2% nie dowodzi równoważności statystycznej.
- Wynik 2025 opisuję bez ponownego wyboru procedur. Nie zmieniam zastosowania głównego, progów ani reguł sukcesu. Koszty są scenariuszami.
