# 03. Problemy biznesowe

Zacznij od [nowych rejestracji JDG](P002_Prognozowanie_nowych_rejestracji_JDG/README.md) i sprawdź, dlaczego mniejszy błąd prognozy nie wystarczył do planowania obsady. [Wspólne reguły](wspolne/README.md) wyjaśniają wybór finalistów, podział w czasie i 74 pary bez porównywalnego pomiaru w każdym zadaniu. [Metodologia](../docs/METODOLOGIA.md) uzasadnia wybór walidacji czasowej i opisuje ograniczenia tej decyzji.

[Analiza wykonalności P001–P003](ANALIZA_WYKONALNOSCI.md) pokazuje rzeczywiste liczebności dla różnych zestawów cech, opóźnienie publikacji, podziały czasowe oraz wyniki prostych reguł.

## Co zmienił test 2025?

Porównaj [reguły ustalone przed testem](../docs/PROTOKOL_TESTU_KONCOWEGO_2025.md), [prognozy dla 2477 gmin](wspolne/zamrozenie/README.md) i [trzy lekcje z wynikami](wspolne/ocena_2025/README.md). W teście 41 kodów utraciło ciągłość, więc wszystkie metody porównujemy dla tych samych 2436 gmin. Brak pomiaru nie oznacza zerowej zmiany.

Czy warto planować pracę całego biura na podstawie trafnej prognozy krajowej? W P002 błąd sumy lasu B zmieścił się w limicie 5%, ale symulowany koszt obsady wzrósł o 41 200 zł względem prostej reguły. Dodatkowa analiza gmin do 20 tys. mieszkańców wykazała oszczędność 34 900 zł w tej grupie. To wyniki scenariusza kosztowego dla jednego roku.

## Który wynik przyda się odbiorcy?

| Kryterium | [P001 · Zmiana liczby JDG](P001_Prognozowanie_zmiany_liczby_JDG/README.md) | [P002 · Nowe rejestracje](P002_Prognozowanie_nowych_rejestracji_JDG/README.md) | [P003 · Ryzyko spadku](P003_Ryzyko_spadku_liczby_JDG/README.md) |
|---|---|---|---|
| Wartość biznesowa | Samorząd oceni skalę przyrostu lub ubytku. | Biuro rachunkowe zaplanuje obsadę dla nowych klientów. | Samorząd wybierze gminy do wcześniejszej diagnozy. |
| Dostępność w GUS | Dwa porównywalne stany rok po roku. | Jeden opublikowany przepływ za rok docelowy. | Te same pary stanów co w P001. Potrzebna kontrola częstości spadków. |
| Trudność | Średnia. Mała zmiana może być różnicą dwóch dużych liczb. | Umiarkowana. Wynik nieujemny i silnie zależny od skali gminy. | Wyższa. Trzeba ustalić próg decyzji, ocenić prawdopodobieństwa i koszt alarmów. |
| Zgodność z kursem | Regresja, analiza reszt i porównanie z brakiem zmiany. | Regresja, interpretacja błędu w zdarzeniach i walidacja czasowa. | Klasyfikacja, macierz pomyłek, koszty FN i FP oraz kalibracja. |
| Nakład pracy, szacunek | Średni. Kontrola ciągłości gmin i dwóch skal celu. | Relatywnie najmniejszy. Prosta etykieta, pozostaje ocena małych liczebności. | Średni do dużego. Współdzieli przygotowanie z P001, wymaga osobnej oceny alarmów. |
| Prezentacja | Łatwo pokazać różnicę w osobach i znak błędu. | Łatwo zestawić liczbę przewidywaną z rzeczywistą. | Czytelna lista ostrzeżeń. Trzeba wyjaśnić próg oraz skutki obu pomyłek. |
| Wspólne cechy | Stany, ruch w rejestrze i demografia. | Ten sam zestaw historyczny, dodatkowo dynamika napływu. | Pełna zgodność kluczy z P001 umożliwia porównanie kierunku. |

Oceny trudności są wstępne. Gmina może odnotować wiele rejestracji i jednoczesny spadek liczby przedsiębiorców. W małej gminie różnica kilku wpisów silniej zmienia wskaźnik procentowy, a w dużej nawet mały błąd względny może oznaczać wiele osób. Każdy moduł odpowiada na inne pytanie i wymaga własnej oceny.

## Wspólne dane i granice badania

[Udziały PKD](../02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/README.md) mogę policzyć dla dostępnego w danym momencie rocznika bez uruchamiania notebooków. W P002 wariant B z dodatkowymi cechami poprawił średnie MAE, a odległości od centrów w C nie dały dalszej poprawy. Nie izolowałem samego efektu udziałów branż.

Korzystam z [panelu GUS BDL](../01_Dane/01_GUS_BDL/README.md). [Definicja JDG](../02_Analiza_gospodarki/README.md) obejmuje osoby fizyczne prowadzące działalność gospodarczą według statystyk REGON. Skrót nie oznacza pełnej populacji CEIDG. Jeden wiersz badania opisuje całą gminę w roku bazowym `t`. Oceniany wynik dotyczy następnego roku `t+1`. Oznaczam stan na koniec roku przez `N`, nowe rejestracje w ciągu roku przez `R`.

**Co było wiadomo w chwili prognozy?** Dla każdej próby ustalę datę odcięcia, rok pomiaru i datę udostępnienia każdej zmiennej. Wzory na cechy odnoszą się do ostatniego potwierdzonego rocznika `s ≤ t` danej serii. Dla ilorazu dobiorę wspólny dostępny rok. Jeśli w dniu decyzji GUS jeszcze nie podał stanu za `t`, nie użyję go jako wejścia. Może posłużyć później do rozliczenia zmiany. Prognozę wydaną już w trakcie roku docelowego opiszę z rzeczywistym wyprzedzeniem.

[Raport jakości](../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md) opisuje migawkę pobraną w 2026 r. Wersje historyczne i daty pierwszych publikacji nie są w pełni znane. Przy niepewności cofnę wejście do uzasadnionego rocznika albo je pominę. Pozostałe ryzyko rewizji opiszę przy wyniku. Z panelu można przeprowadzić symulację historyczną. Nie ma gwarancji odtworzenia każdej informacji w wersji dostępnej w dniu decyzji.

## Jak zaplanowano porównanie modeli

Punkty 1–5 zachowują perspektywę z planowania badania. Rezultaty walidacji można odczytać z [tabeli porównań](wspolne/results/porownanie.csv).

1. **Próba.** Połączę kod `teryt` i dokładny rok docelowy. Kod zachowam jako tekst. Sprawdzę ciągłość jednostek, [zmiany kodów](../01_Dane/01_GUS_BDL/processed/bdl-v1/zmiany_kodow.csv) oraz `powierzchnia_ha`. Zmiana granic jest możliwa nawet przy tym samym kodzie. Brak etykiety pozostawię poza oceną i podam liczbę wyłączeń. Nie wykorzystam przyszłej zmiany granic jako wejścia.
2. **Lata.** Dla P002, P001 i P003 rozwój kończę na wynikach z 2023 r. W dniu decyzji na 2025 r. nie zakładam znajomości wyniku za 2024 r. Przykładowo przy walidacji na wyniku za 2023 r. kandydat dostaje historię znaną w dacie odcięcia. Do treningu dopuszczam tylko wcześniejsze etykiety już wtedy opublikowane. W kolejnej próbie przesuwam datę o rok. Dzielę całe roczniki, wszystkie gminy danego roku docelowego trafiają do jednej części. Historia tych samych gmin odpowiada pytaniu o ich przyszłość. Badanie nowych gmin wymagałoby osobnego podziału grupowego.
3. **Przygotowanie.** Sprawdzę minimum 5000 obserwacji i 8 rzeczywistych cech po filtrach. Dane wejściowe dobiorę ze [słownika](../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv). Zera zachowam. Braków etykiety nie uzupełniam. Imputację wejść, kodowanie, skalowanie i selekcję dopasuję w `Pipeline` na treningu danego podziału. Uwzględnię m.in. przerwę metodologiczną ludności 2019/2020, luki migracji 2015 i zmianę PKD w 2025 r.
4. **Ocena.** Porównam punkt odniesienia i co najmniej trzy algorytmy na tych samych obserwacjach. Strojenie ograniczę do wcześniejszych podziałów czasowych. Pokażę wszystkie próby, rozrzut wyników między rocznikami oraz błędy według wielkości i rodzaju gmin. [Segmentacja z obszaru 02](../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md) może pomóc zrozumieć błędy. Grupowanie dopasuję tylko na historii dostępnej w danej próbie. Nie przeniosę archiwalnych etykiet z 2024 r. do wcześniejszych lat.
5. **Green IT.** W P002, P001 i P003 zestawiłem czas dopasowania, rozmiar, liczbę prób i jakość. Wersję danych, konfigurację i ziarno przechowuję obok wyników. Czas obsługi zapytania pozostaje do sprawdzenia przy wdrożeniu.
6. **Test końcowy.** Po zamrożeniu pięciu modeli, reguł i prognoz przeprowadzono [wspólną ocenę 2025](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md). Wynik tego roku nie zmienia zwycięzców walidacji.

## Jakie kolejne decyzje może wspierać Atlas?

[Bank 14 koncepcji](P000_Koncepcje/README.md) oddziela pomysły możliwe do sprawdzenia na panelu GUS od tych, które wymagają danych uzupełniających albo całkiem nowych źródeł. Na przykład spadek udziału branży w gminie można już zmierzyć. Aby doradzić otwarcie punktu usługowego, trzeba jeszcze sprawdzić, czy mieszkańcy faktycznie szukają danej usługi.
