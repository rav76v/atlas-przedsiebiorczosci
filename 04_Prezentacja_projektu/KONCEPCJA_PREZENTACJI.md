# Atlas Przedsiębiorczości w Polsce · propozycja wystąpienia

**Projekt do omówienia.** Planuję 12 slajdów, 10 minut razem z pokazem i osobne 5 minut na pytania. Nie przygotowałem jeszcze HTML, PDF ani jednostronicowego streszczenia. Wartości na slajdach można sprawdzić w [raporcie z testu 2025](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md).

## Pytanie przewodnie

Wyobraźmy sobie, że prowadzę biuro rachunkowe w Turawie. Ile miejsc na nowych klientów przygotowałbym na 2025 rok, mając dane do 2023? Zaczynam od decyzji, wracam do niej w działającej aplikacji i kończę rekomendacją. Dwa pozostałe problemy pozwalają pokazać ograniczenia oraz inne zastosowanie modelu.

| Slajd | Sekundy | Co pokażę i co powiem |
|---|---:|---|
| 1. Ile miejsc w Turawie? | 25 | Pytanie do sali. Pokażę wybór gminy i zasłonię odpowiedź. |
| 2. Trzy decyzje | 35 | Zmiana stanu, napływ rejestracji, ryzyko spadku. W P002 wymagam poprawy MAE o 10% i modułu błędu sumy do 5%. Dla biura przyjmuję 5% rynku oraz 100/400 zł za pomyłkę. |
| 3. Kogo liczę? | 40 | GUS BDL, REGON, 34 690 par za 2012–2025. W analizie opisowej tylko 2012–2024. Wyjaśnię zawieszenia oraz różnicę między stanem i przepływem. |
| 4. Typowa gmina i kraj | 40 | W 2024 r. mediana gmin to 77,34 JDG na tysiąc mieszkańców, a krajowy iloraz sum 100,23. Pokażę schemat województw i różnicę mianowników. |
| 5. Karpacz ma trzech sąsiadów | 40 | A, B i C. W profilu A3 wcześniejsza regresja opisowa zaniżała wynik we wszystkich 41 gminach. Hipoteza o ruchu turystycznym ma ograniczenia. |
| 6. Co było wiadomo w dniu decyzji? | 55 | Oś czasu, dostępność do 2023, cztery okna walidacji, TERYT, 41 braków, znane gminy, jeden odłożony rok. Wyjaśnię powtarzanie się gmin i ograniczenie liczby finalistów. |
| 7. Od 27 wariantów do pięciu | 45 | Historia, PKD, koncentracja, imputacja, K-Means w treningu C. Regresja, lasy, boosting, klasyfikacja. Pokażę kryterium 2% i zachowanie modeli po teście. |
| 8. Demo na żywo | 110 | Turawa w P002, wywołanie API, wybór widowni i odsłonięcie wyniku. Następnie miejsce Jastarni w rankingu. |
| 9. Gdzie uciekła korzyść? | 60 | P002, MAE 14,17 wobec 13,61. Oszczędność 34 900 zł w mniejszych gminach i strata 76 100 zł w większych. W dziesięciu największych błąd sumy +0,07% ukrywa lokalne błędy. |
| 10. Dwa paradoksy | 60 | P001, średnia trzech zmian lepsza od lasu w teście. P003, 84,36% trafności i zero alarmów. Koszt 3 FN + FP. TOP 10% daje 67 trafień wobec oczekiwanych 38,01 i 43,31. |
| 11. Jak to uruchomiłem? | 45 | Streamlit → FastAPI → Pipeline. Osobna ścieżka pomiarów. Jakość danych i demo jako dwa elementy end-to-end. Porównam czas uczenia, rozmiar i jakość bez wnioskowania o poborze energii. |
| 12. Co doradziłbym biuru? | 45 | Zachowuję prostą regułę i weryfikację lokalną. Żaden model nie spełnił kompletu kryteriów. Jeden rok, rewizje, granice i jawne ograniczenie zaślepienia. Otwieram pytania. |

Łącznie 600 sekund. Jeśli brakuje czasu, skracam przykład Jastarni. Nie pomijam kryteriów ani niekorzystnych wyników.

## Scenariusz pokazu w 110 sekund

1. **0–20 s.** Otwieram [Turawę](http://127.0.0.1:8502/prognoza?teryt=1609132&problem=P002). Wskazuję datę decyzji i rok danych. Pytam, czy trzy modele będą bliżej pomiaru niż ostatnia znana liczba rejestracji.
2. **20–50 s.** Zostawiam porównanie trzech modeli, klikam „Prognozuj”. Wyjaśniam przejście przez Pydantic i predykcję w API. Las B daje 75,31, reguła 66. Obie liczby oznaczają cztery miejsca po zaokrągleniu.
3. **50–75 s.** Klikam „Pokaż rzeczywisty wynik”. Przy 56 rejestracjach potrzebowałbym trzech miejsc. Różne błędy prognozy dają ten sam koszt 100 zł. Ten przykład nie rozstrzyga wyniku całego kraju.
4. **75–100 s.** W drugiej karcie otwieram [Jastarnię](http://127.0.0.1:8502/prognoza?teryt=2211023&problem=P003). Po kliknięciu widzę 25,44%, brak alarmu i miejsce 73. Po odsłonięciu stan jest bez zmian. Mogę przejść do [listy](http://127.0.0.1:8502/ranking?teryt=2211023).
5. **100–110 s.** Wracam do wystąpienia. W razie awarii pokazuję zapisane ekrany i [notebooki testu](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md), jasno mówiąc, że to zapis.

Na pytanie o nieporównywalność otwieram [kod 1018012](http://127.0.0.1:8502/prognoza?teryt=1018012&problem=P002). Do segmentacji mam [Karpacz](http://127.0.0.1:8502/segmenty?teryt=0206011). Przy problemie skali pokazuję [Warszawę](http://127.0.0.1:8502/prognoza?teryt=1465011&problem=P002).

## Jak połączę slajdy z aplikacją

Inspirują mnie licznik i pasek postępu, strzałki klawiatury, gesty oraz krótkie pytania z odsłanianą odpowiedzią. Własne slajdy zaprojektuję z tym samym kolorem i oznaczeniami co Atlas JDG. Każdy otrzyma trwały identyfikator w adresie. „Sprawdź samodzielnie” otworzy nową kartę z parametrami TERYT i problemu. Powrót do slajdu nie wymaga odtwarzania sesji aplikacji. Łącze nie wykonuje predykcji ani nie ujawnia pomiaru.

Przed pokazem sprawdzę obie karty. Adres lokalny działa na komputerze z demo. W zdalnie udostępnianej prezentacji wymienię jeden wspólny adres bazowy dopiero po uzgodnieniu hostingu. Jeśli serwer nie będzie dostępny, pozostaną zrzuty i nagranie. W PDF przewiduję tę samą numerację i statyczny wariant przykładów, bez elementów wymagających kliknięcia.

## Pozostałe materiały do uzgodnienia

- Jedna strona dla osoby nietechnicznej. Pytanie biura, scenariusz kosztów, porównanie małych i dużych gmin, granice rekomendacji, źródło danych.
- Karta obrony. Dlaczego znane gminy powtarzają się między latami? Dlaczego pięć modeli? Czy sezonowość oznacza zawieszenie? Dlaczego nie zmieniłem progu po teście? Jak wykazać wcześniejsze istnienie prognoz?
- Wariant rezerwowy. Krótkie nagranie przejścia przez Turawę, porównanie z Jastarnią i sprawdzenie sygnatur wydania. Nie generuję go na tym etapie.
