# Test końcowy 2025 · zmiana stanu, rejestracje i ryzyko spadku JDG

**Żaden z pięciu finalistów nie spełnił kompletu przypisanych mu warunków biznesowych.** W P001 dobry wynik ogólny ukrył stratę w najmniejszych gminach. W P002 oszczędność w mniejszych gminach nie pokryła strat w większych. W P003 wynik zależał od tego, jak wykorzystano ocenę ryzyka. Próg nie wykrył żadnego spadku. Uporządkowanie gmin pomogło natomiast wybrać przypadki do przeglądu.

[Trzy lekcje i pliki wynikowe](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md) · [protokół sprzed otwarcia](PROTOKOL_TESTU_KONCOWEGO_2025.md) · [metodologia](METODOLOGIA.md) · [wiarygodność i zakres kontroli](POCHODZENIE_WYDANIA.md)

## Co porównujemy

21.12.2026 o **12:39:42 UTC** po odrębnej zgodzie właściciela otworzyłem jednocześnie test dla P001–P003. Porównuję zamrożone prognozy 2025-v1 z pomiarami GUS BDL bdl-v1 z wydania 02.12.2026. JDG oznacza tu osoby fizyczne prowadzące działalność według REGON. Symulowana decyzja przypada na 31.12.2024. Wszystkie cechy i etykiety treningowe kończą się najpóźniej w 2023. Każdy model wytrenowano wcześniej na 24 640 parach. W tym etapie nie uczyłem modeli i nie poprawiałem prognoz.

W walidacji podaję średnie z czterech rozszerzających się okien z równą wagą lat 2020–2023. Liczebności i liczby wykryć sumuję. W teście mam jeden rok. Redukcja MAE to 100 × (1 − MAE metody / MAE reguły). Średni błąd i błąd sumy mają znak prognoza minus pomiar. Zaokrąglam prezentację. [Pełna precyzja porównania](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/porownanie.csv) i [98 wierszy metryk](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/miary.csv) obejmują też miary w grupach.

**Pokrycie wyniosło 2436 z 2477 gmin (98,34%) dla każdej procedury.** Spośród 12 385 prognoz ML oceniłem 12 180. Do list z 2023 dołączyłem pomiary po dokładnym TERYT. Dla P001 i P003 wymagam obu stanów N, dla P002 rejestracji R z 2025 i ciągłości kodu także w 2024. Nie wykorzystuję R z 2024. Nie zastępuję brakujących wartości zerem.

| Przejście | Ubyło kodów | Przybyło | Skutek dla pierwotnej listy |
|---|---:|---:|---|
| 2023 → 2024 | 34 | 34 | 34 kodów brakuje w obu kolejnych latach |
| 2024 → 2025 | 7 | 9 | 7 kolejnych kodów brakuje w 2025 |

Wszystkie 41 braków wynika z ciągłości kodu. Nie ma dodatkowych braków wymaganych pomiarów. Nie dopisałem późniejszych kodów ani nie zgadywałem następstwa po nazwie. Sam ubytek kodu nie dowodzi likwidacji gminy. Bez niezależnej mapy ciągłości terytoriów nie rozstrzygam połączeń i zmian granic. Zachowany kod nie gwarantuje identycznego obszaru.

**Ograniczenie zaślepienia.** Podczas sprawdzania opisów administracyjnych przed otwarciem testu w wynikach wyszukiwania pojawił się pojedynczy przykład z wcześniejszego raportu jakości, dotyczący Supraśla (zmiana −1499 i saldo +3 w roku powstania Grabówki). Filtr lat przepuścił fragment bez oznaczenia roku. Nie zestawiono go wtedy z prognozą. Zdarzenie zgłoszono i zapisano przed oceną, dlatego nie można deklarować pełnego zaślepienia. Gminy nie wykluczono z powodu błędu. Protokół, kryteria, kandydaci, dane wejściowe i kolejność były już utrwalone. Wyniki uwzględniają zaplanowaną kontrolę wrażliwości na skoki powierzchni.

## P001 · o ile zmienił się stan JDG

Celem jest N(2025) − N(2024). Różnica stanów może odbiegać od salda rejestracji i wyrejestrowań. Ostatnia znana zmiana kończy się w 2023.

| Metoda | MAE wal. | MAE test | RMSE test | R² test | Śr. błąd | Mediana modułu | Znak wal. → test | Wykryte spadki wal. → test |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Zero | 46,305 | 41,189 | 309,68 | −0,015 | −37,77 | 12,00 | 1,50 → 2,87% | 0 → 0 |
| Ostatnia | 20,924 | 19,060 | 92,25 | 0,910 | +4,40 | 10,00 | 87,36 → 74,55% | 57 → 64 |
| Średnia trzech | 23,442 | **15,946** | 53,04 | 0,970 | +7,39 | 9,33 | 87,21 → 79,72% | 41 → 23 |
| Las B, główny | 22,573 | 17,698 | 74,75 | 0,941 | +7,59 | 9,98 | 91,48 → 81,57% | 4 → 2 |

**Warunki sukcesu lasu B.** Pierwszy spełniłem. Redukcja MAE względem zera wyniosła 57,03% przy minimum 10% (walidacja 51,25%). Drugiego nie spełniłem. Do 5000 mieszkańców MAE wzrósł z 6,39 do 8,80. W walidacji nie pogorszył się w żadnym z czterech lat. W teście łączny wynik kryteriów zmienił się z pozytywnego na negatywny.

| Ludność 2023 / kontrola | n | MAE zera | Ostatnia | Średnia trzech | Las B |
|---|---:|---:|---:|---:|---:|
| Do 5000 | 692 | 6,39 | 7,75 | 6,77 | 8,80 |
| 5001–20 000 | 1398 | 21,32 | 15,35 | 14,31 | 13,22 |
| 20 001–100 000 | 309 | 84,05 | 34,23 | 29,95 | 30,18 |
| Ponad 100 000 | 37 | 1084,92 | 243,97 | 132,36 | 248,97 |
| Pełna historia | 2401 | 41,43 | 19,01 | 15,85 | 17,73 |
| Po pominięciu skoków powierzchni | 2431 | 40,54 | 18,31 | 15,20 | 16,94 |

Przy niepełnym oknie średniej stosuję zamrożoną ostatnią zmianę, a w razie jej braku zero. W wydanej populacji było 35 niepełnych historii P001, w tym 15 bez ostatniej zmiany. Sprawdziłem wrażliwość na co najmniej 1% zmiany powierzchni między 2024 i 2025 co do modułu. Dotyczy to obu gmin Chełm, Kamienicy, Supraśla i miejskiego Kołobrzegu. Po pominięciu tych pięciu przypadków kolejność MAE pozostaje taka sama. Sygnał zmiany powierzchni nie wystarcza do ustalenia przyczyny.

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

**Hipoteza eksploracyjna z walidacji.** W gminach do 20 tys. mieszkańców względna redukcja MAE lasu B miała być dodatnia i większa niż w pozostałych. Obie nierówności zaszły w 2025. Poprawa w czterech wcześniejszych latach wynosiła odpowiednio 20,31%, 6,38%, 17,45% i 20,98%. Wynik nie ogranicza populacji głównej. W mniejszych gminach prognoza sumy odchyla się nawet bardziej od pomiaru niż przy prostej regule.

| Grupa | n | Metoda | MAE | Poprawa | Błąd sumy | Nadmiar / niedobór | Koszt (zł) | Oszczędność (zł) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Do 20 tys. | 2090 | Reguła | 9,192 | — | +8,74% | 688 / 283 | 182 000 | — |
| Do 20 tys. | 2090 | Las B | 8,322 | +9,46% | +11,03% | 747 / 181 | 147 100 | +34 900 |
| Ponad 20 tys. | 346 | Reguła | 40,269 | — | +2,94% | 488 / 204 | 130 400 | — |
| Ponad 20 tys. | 346 | Las B | 49,491 | −22,90% | +0,36% | 449 / 404 | 206 500 | −76 100 |

**Diagnostyka dużych miast.** Przed otwarciem wyodrębniłem dziesięć największych gmin według ludności 2023. Ich udział w sumie bezwzględnych błędów lasu B to 21,53%, a w sumie kwadratów aż 90,61%. W tej dziesiątce MAE wynosi 743,09 wobec 489,10 reguły, choć błąd sumy lasu to tylko +0,07%. Warszawa (−2636), Łódź (+1352) i Poznań (+1065) pokazują, jak błędy mogą się znosić. W pozostałych 2426 gminach las ma MAE 11,16 wobec 11,65 reguły (+4,13% poprawy). Nawet tam poprawa nie osiąga 10%.

**Rekomendacja.** Przy planowaniu obsady pozostawiłbym regułę jako punkt wyjścia, z osobną kontrolą dużych miast. Dla mniejszych gmin las B daje użyteczny drugi szacunek. Nie przełożyłbym symulacji na obietnicę przychodu. Brakuje danych o klientach i rzeczywistych kosztach.

## P003 · automatyczny alarm

Spadek oznacza N(2025) < N(2024). Równość zaliczam do klasy 0. Z 2436 ocen mam 381 spadków i 2055 pozostałych przypadków. **Przy progu 0,80 las B bez wag wydał 0 alarmów na 2477 prognoz.** Nie przekroczyłem budżetu. Macierz podaję w kolejności TN, FP, FN, TP. Przy braku alarmów zapisuję precision i F1 umownie jako zero.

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

**Porównanie z losowaniem bez zwracania.** Najpierw liczę 243 × 381 / 2436, następnie sumę iloczynów liczby ocenionych miejsc i udziału spadków w każdej klasie wielkości. Wynik to odpowiednio **1,76 i 1,55 razy** tyle trafień, ile oczekiwałbym przy losowaniu. Wielkość gmin tłumaczy część przewagi. To porównanie warunkowe wobec pokrycia. Nie testuję istotności. Hipotetyczny koszt listy jako alarmów wynosi 0,4589 na ocenioną gminę, tylko o 2,19% mniej od ciszy. Listę wykorzystałbym do ustalenia kolejności ręcznej analizy, z kontrolą granic i lokalnego kontekstu. Nie zmieniam progu 0,80.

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

Turawa pokazuje różnicę między trafną prognozą stanu a zbyt dużą prognozą napływu. W Karpaczu dokładniejsza była ostatnia zmiana (+2). Jastarnia trafiła do TOP 10%, lecz przy równości stanów klasa to 0. W mieście Bolesławiec pomiar wymagałby 14 miejsc w biurze, las sugerował 15, a reguła 16. Dla kodu 1018012 zabrakło ciągłości w obu późniejszych latach. Nie przenoszę prognozy na inny kod.

## Ograniczenia i materiał na zaliczenie

- Cztery okna walidacji i jeden test odpowiadają na pytanie o przyszłość znanych gmin. 2436 gmin nie zastępuje kolejnych niezależnych lat. Wyniki nie opisują nowych jednostek ani nierozliczonych prognoz.
- Opieram się na jednej potencjalnie zrewidowanej migawce, z założonym opóźnieniem publikacji. TERYT i powierzchnia nie dają pełnej porównywalności obszarów. Także częstość spadków wyraźnie zmieniła się między okresami.
- Właściciel bez konsultacji z prowadzącym zaakceptował powtarzanie TERYT między latami oraz ograniczenie testu do 5 z 27 wariantów ML po walidacji. Przy literalnej interpretacji rozłączności gmin i testowania wszystkich wariantów pozostaje ryzyko zaliczeniowe. Tolerancja 2% nie dowodzi równoważności statystycznej.
- Wynik 2025 opisuję bez ponownego wyboru procedur. Nie zmieniam zastosowania głównego, progów ani reguł sukcesu. Koszty są scenariuszami.

Na prezentację proponuję pięć plansz. Najpierw oś czasu od zamrożenia do oceny i 41 braków. Potem dwa wykresy MAE z lekcji P001 i P002, bilans kosztów z Warszawą i Bolesławcem oraz zestawienie zerowej czułości z 67 trafieniami listy. Zakończyłbym pytaniem, którą decyzję użytkownik może bezpiecznie podjąć na podstawie takiego wyniku.
