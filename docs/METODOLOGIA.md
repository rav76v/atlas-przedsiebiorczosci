# Metodologia Atlasu

1. **Koncepcja.** Określamy populację, zastosowania i ograniczenia zakresu zaliczenia.
2. **Pozyskanie.** Dokumentujemy definicje GUS, daty publikacji i wersję plików.
3. **Integracja i jakość.** Sprawdzamy klucze, lata, jednostki, braki, przepływy, zmiany kodów oraz sumy kontrolne.
4. **Ogólna analiza populacji.** Badamy strukturę demograficzną, gospodarczą, branżową i zmiany w czasie w gminach.
5. **Hipotezy.** Zapisujemy zauważone zależności oraz alternatywne wyjaśnienia. Na tym etapie możliwe są wizualizacja, statystyka, inżynieria cech, redukcja wymiarowości i klasteryzacja eksploracyjna.
6. **Koncepcje biznesowe.** Dla każdego pomysłu określam odbiorcę, decyzję, wartość wyniku i potrzebne dane.
7. **Kolejność realizacji.** W pilotażu zakończyłem walidacje P002 → P001 → P003. Każdy problem ma ustalony wcześniej protokół oceny.
8. **Eksperyment.** Każdy problem ma własny opis danych, analizę eksploracyjną, zestawy cech, modele i zasady walidacji.
9. **Interpretacja.** Opisujemy wyniki, błędy, wpływ cech, ograniczenia i możliwe zastosowanie.
10. **Wdrożenie i prezentacja.** Demo ilustruje działanie wybranych modeli. Jego dostępność nie przesądza o przydatności do automatycznego podejmowania decyzji.

Rok 2025 zarezerwowano do [jednorazowego testu końcowego](../README.md#co-pokazał-test), zakończonego w projekcie źródłowym. Część poznawcza obejmuje lata do 2024. W [P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/PROTOKOL.md), [P003](../03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/PROTOKOL.md) i [P001](../03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/PROTOKOL.md) stosuję ostrzejsze odcięcie. Przy decyzji 31 grudnia Y−1 korzystam z wejść i etykiet treningowych najwyżej do Y−2. Ostatni wynik walidacyjny pochodzi z 2023 r. Wcześniejsza kontrola techniczna całego wydania obejmuje także rocznik odłożony. Przed eksperymentem trzeba ustalić datę prognozy i historyczną dostępność każdej cechy. W kroczącej walidacji czasowej imputację, przekształcenia, strojenie i ewentualne grupowanie dopasowuje się wewnątrz zbiorów treningowych.

## Organizacja materiałów

Notebook jest częścią obszaru, którego dotyczy. [Infrastruktura](../00_Infrastruktura/README.md) zawiera kontrolę środowiska, a [źródła danych](../01_Dane/README.md) obejmują pozyskanie i jakość. W [analizie gospodarki](../02_Analiza_gospodarki/README.md) każde zagadnienie grupuje swój opis, notebooki, kod i wyniki. [Problemy biznesowe](../03_Problemy_biznesowe/README.md) mają osobne katalogi, a ich specyfikacje mogą odsyłać do wspólnych danych.

[Trzy problemy biznesowe](../03_Problemy_biznesowe/README.md) mają osobne protokoły. Oryginalne wyniki każdego problemu pozostają obok kodu. [Wspólna walidacja](../03_Problemy_biznesowe/wspolne/README.md) dokumentuje korektę sposobu wyboru gmin do prognozy. Późniejszą ciągłość TERYT sprawdzamy dopiero przy ocenie.

## Ponowne wykorzystanie wskaźników

Do badania w obszarze 03 mogę wczytać [dane z 01](../01_Dane/README.md) i zastosować [funkcję z 02](../02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/README.md) bez uruchamiania innych notebooków. Nie zapisuję drugiego panelu. Obliczam cechy dla wybranych obserwacji i zachowuję klucz gmina–rok.

- **Wzór dla wiersza.** Dla JDG na 1000 mieszkańców sprawdzam, czy w dniu prognozy znam już obie wartości za ten sam rok. Dla [udziału branży](../02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/README.md) są to liczebność w grupie PKD i odpowiednia wartość ogółem. Rok pomiaru nie wyznacza daty publikacji. Uwzględnię opóźnienia i możliwe rewizje danych.
- **Reguła uczona z danych.** W każdym oknie uczę przekształcenia wyłącznie na treningu. Próg alarmowy P003 ustalono na rocznikach 2017–2018 i zachowano w całej walidacji. Opisowe przypisania gmin z 2024 r. nie trafiły do wcześniejszych prognoz.
- **Rozszerzenie do rozważenia.** Jeżeli predykcja innego modelu stanie się cechą, dla każdego rocznika treningowego trzeba ją uzyskać z modelu uczonego na wcześniejszej, już dostępnej historii. W przeciwnym razie można pośrednio podać modelowi poprawną odpowiedź.

W P001 i P003 porównano warianty A (dane GUS) i B (z dodatkowymi wskaźnikami). W P002 wariant C dodaje do B odległości od trzech centrów struktury branżowej. W [P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) porównałem A, B i C na tych samych gminach. Podziały klastrów powstawały od nowa na treningu każdego rocznika.

## A2. Jaki podział odpowiada na moje pytanie

**Decyzja właściciela z 21.12.2026, z udokumentowanym ograniczeniem.** Prognozuję przyszły wynik znanej gminy z jej dostępną historią. Zostawiam walidację czasową z rozszerzającym się oknem. Nie wykonuję dodatkowej walidacji na rozłącznych TERYT. Decyzję podjąłem bez konsultacji z prowadzącym. Nie mam jego zgody na odstępstwo.

| Metoda | Co mogę sprawdzić | Co muszę dopilnować w panelu |
|---|---|---|
| Jeden podział train / validation / test | Na treningu uczę, na walidacji wybieram, na odłożonym teście raz mierzę wynik. Jak decyzja sprawdziła się na jednej osobnej próbie? | Mogę wyznaczyć granice po dacie. Jeden rok walidacji silnie zależy od koniunktury. Proporcja 80/20 nie wynika z horyzontu prognozy. |
| K-Fold | Jak zmienia się wynik, gdy każda z K części kolejno służy do sprawdzania modelu uczonego na pozostałych? | W zwykłym K-Fold trening może zawierać późniejsze lata nawet bez tasowania. Losowanie wierszy zakłada wymienność, której tu nie mam. |
| GroupKFold po TERYT | Jak wypadam dla kodów, których model nie widział w treningu? Wszystkie obserwacje kodu pozostają razem. | Przydaje się przy przenoszeniu modelu na nowe jednostki. Sam podział na grupy nie pilnuje dat. Nowy kod nie zawsze oznacza nowy obszar. |
| Rozszerzające się okno | Jak często poradzę sobie w kolejnym roku, gdy z czasem przybywa historii? | Zachowuję porządek lat i opóźnienie publikacji. Kolejne treningi nakładają się. |
| Czas i grupy jednocześnie | Jak prognozuję przyszłość jednostek spoza treningu? | W każdym oknie usuwam całą historię wybranych kodów z dopasowania, a oceniam tylko ich późniejsze cele. Mam mniej danych, a wynik odpowiada innemu zastosowaniu. |

Przykładowo 31 grudnia 2022 r. znam Turawę do 2021 r. Jej wcześniejsze etykiety do 2021 r. pomagają uczyć model na dostępnych przykładach. Dla celu 2023 używam X z 2021. Po losowym wymieszaniu par mógłbym przy ocenie wcześniejszego roku mieć w treningu późniejszy stan tej samej gminy, zawierający już skutki przewidywanej zmiany. Sąsiednie wiersze współdzielą też pomiary w średnich kroczących. Taki wynik mógłby być zbyt optymistyczny. TERYT służy do budowy historii, a jego numer nie jest cechą.

W każdym oknie rozdzielam pary gmina–rok, zachowuję odstęp wynikający z dostępności i dopasowuję mediany oraz ewentualne centroidy na treningu. Pokazuję [liczebności okien walidacyjnych](#okna-walidacji). Cztery lata współdzielą szoki gospodarcze i nie dają czterech niezależnych prób. BDL mógł zrewidować dane. Zmiany granic i brak porównywalnego pomiaru ograniczają ocenę.

Na s. 14 i 20 materiałów kursowych obok chronologii występuje wymóg zachowania rozłączności grup. Przy rozumieniu grupy jako gminy **nie spełniam tej części literalnie**. Rozłączność par nie zastępuje rozłączności TERYT. To ryzyko oceny zaliczenia. Prognozowanie dla niewidzianych gmin może być trudniejsze, zwłaszcza gdy brakuje im historii. Taki przypadek mógłby uzasadniać łączony podział w przyszłym rozszerzeniu badania. Zastosowanie decyduje o wyborze metody.

## Okna walidacji

Każde zadanie ma te same daty odcięcia. Liczebności pochodzą z [porównania rocznego](../03_Problemy_biznesowe/wspolne/results/porownanie.csv). Wiersz tabeli opisuje jeden rok i jedną procedurę. Obserwacje z wcześniejszych lat wracają w kolejnych oknach treningowych, więc nie sumujemy rozmiarów treningu.

| Rok prognozy | Dane i etykiety treningowe do | Pary w treningu | Wydane prognozy | Ocenione | Bez oceny |
|---|---|---:|---:|---:|---:|
| 2020 | 2018 | 12 345 | 2478 | 2463 | 15 |
| 2021 | 2019 | 14 805 | 2477 | 2463 | 14 |
| 2022 | 2020 | 17 268 | 2477 | 2457 | 20 |
| 2023 | 2021 | 19 731 | 2477 | 2452 | 25 |

Przykładowo w prognozie na 2023 r. korzystamy z historii do 2021 r. Najpóźniejszy wynik treningowy dotyczy 2021 r., a cechy dla tego przykładu treningowego kończą się w 2019 r. W ocenie walidacyjnej wszystkie metody porównujemy na tych samych 2452 parach. [Rejestr wyłączeń](../03_Problemy_biznesowe/wspolne/results/braki.csv) zawiera oddzielny wpis dla każdego zadania.

Do porównania finalistów przyjęto średnią z czterech rocznych MAE w P001 i P002 oraz średnią rocznych Average Precision w P003. Każdy rok ma równą wagę. [Reguła 2%](../03_Problemy_biznesowe/wspolne/finalisci.py) powstała po walidacji i przed testem. Określa, które modele dodatkowo pokazać. Nie zmienia wcześniejszych kryteriów sukcesu.
