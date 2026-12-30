# Metodologia Atlasu

W Atlasie wykorzystuję uczenie maszynowe do trzech celów. Najpierw sprawdzam, jak cechy społeczno-gospodarcze gmin współwystępują z przedsiębiorczością. Następnie szukam gmin o podobnej strukturze i dynamice. Na końcu oceniam, czy na podstawie przeszłości można przewidzieć przyszłe zmiany.

| Cel | Jednostka obserwacji i metody | Jak oceniam wynik |
|---|---|---|
| [Opis zależności](../02_Analiza_gospodarki/06_Zaleznosci_spoleczno_gospodarcze/01_JDG/README.md) | Gmina w 2024 r. Regresja liniowa i drzewo regresyjne szacują liczbę JDG na 1000 mieszkańców. | W pięciu podziałach odkładam całe powiaty. Sprawdzam MAE, R² i błędy w poszczególnych gminach. |
| [Segmentacja](../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md) | Gmina opisana udziałami branż, historią rozwoju lub otoczeniem. Stosuję K-Means, a dla struktury branżowej porównuję też metodę Warda. | Nie mam gotowych etykiet. Sprawdzam miarę sylwetki, zgodność przypisań i stabilność podziału. PCA pomaga pokazać podobieństwa na wykresie. |
| [Prognozowanie](../03_Problemy_biznesowe/README.md) | Gmina i rok wyniku. Dwa zadania regresji i jedna klasyfikacja binarna. | Porównuję modele z prostymi regułami na późniejszych rocznikach. Oceniam też koszty pomyłek i różnice między grupami gmin. |

W pierwszej analizie model szacuje poziom przedsiębiorczości w tym samym roku. Dobra jakość takiego oszacowania nie przesądza o trafności prognozy ani o przyczynach zależności.

## Organizacja materiałów

[Infrastruktura](../00_Infrastruktura/README.md) pozwala uruchomić notebooki. W części [Źródła danych](../01_Dane/README.md) opisuję pozyskanie i kontrolę panelu. Jeden wiersz odpowiada jednej gminie w jednym roku. Kod TERYT przechowuję jako tekst, aby zachować zera początkowe. Razem z rokiem pozwala on odtworzyć historię gminy. Sam numer kodu nie jest cechą modelu.

[Analiza gospodarki](../02_Analiza_gospodarki/README.md) obejmuje dane do 2024 r. Pozwoliła postawić hipotezy i wskazać potencjalne cechy. W eksperymentach prognostycznych zastosowałem wcześniejszą granicę dostępności danych. Walidacje przeprowadziłem w kolejności P002, P001, P003. Protokół każdego zadania określa cel, punkt odniesienia i warunki sukcesu.

| Zadanie i protokół | Zmienna docelowa `y` | Punkt odniesienia i kryteria |
|---|---|---|
| [P001 · Zmiana stanu](../03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/PROTOKOL.md) | Stan na koniec roku minus stan rok wcześniej | Minimum 10% poprawy MAE względem braku zmiany, bez pogorszenia w gminach do 5 tys. mieszkańców. Dodatkowo porównuję ostatnią zmianę i średnią trzech zmian. |
| [P002 · Nowe rejestracje](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/PROTOKOL.md) | Liczba nowych rejestracji w ciągu roku | Minimum 10% poprawy MAE względem ostatniej dostępnej liczby rejestracji i bezwzględny błąd sumy do 5% w każdym roku. |
| [P003 · Ryzyko spadku](../03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/PROTOKOL.md) | 1 dla ujemnej zmiany z P001, 0 dla wzrostu lub braku zmiany | Minimum 10% redukcji kosztu względem najlepszej prostej reguły, średnia czułość co najmniej 70% i alarmy dla najwyżej 20% gmin w każdym roku. |

## Ponowne wykorzystanie wskaźników

W zbiorze cech `X` wykorzystuję [funkcje z analizy gmin](../02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/README.md). Rozróżniam trzy sytuacje.

- **Wskaźnik z jednego roku.** Dla liczby JDG na 1000 mieszkańców licznik i mianownik muszą być dostępne za ten sam rok. Przy [udziale branży](../02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/README.md) dodatkowo sprawdzam, czy mianownik obejmuje wszystkie wpisy, czy tylko te przypisane do grup PKD.
- **Cecha z historii.** Przy prognozie na 2025 r. trzyletnia średnia rejestracji obejmuje lata 2021–2023. Najpierw sprawdzam ciągłość lat dla gminy. Brak wcześniejszej obserwacji i rzeczywiste zero rejestracji mają różne znaczenie.
- **Przekształcenie uczone na danych.** W każdym podziale `Pipeline` dopasowuje mediany i potrzebne przekształcenia wyłącznie na treningu. W [P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) wariant C dodaje do B trzy odległości od centrów skupień wyznaczonych na udziałach branż. K-Means uczę od początku w każdym oknie. Przeniesienie przypisań z opisowej segmentacji 2024 do prognozy na 2020 r. wprowadziłoby informację z przyszłości.

We wszystkich zadaniach wariant A zawiera osiem pomiarów GUS. Wariant B rozszerza lub przekształca ten zestaw odpowiednio do celu. W P003 podczas strojenia dla dwóch dodatkowych cech opartych na trzech zmianach brakowało dostatecznie długiej historii. W treningach, w których kolumny były całkowicie puste, stałe wypełnienie zachowywało układ danych, ale nie pozwalało odróżniać gmin.

## A2. Dlaczego w prognozowaniu zachowuję kolejność lat

**Chcę przewidzieć przyszłość gminy, której historię już znam.** Dlatego 21 grudnia 2026 r. zdecydowałem się zachować walidację z rozszerzającym się oknem treningowym. Poniższe porównanie pokazuje, na jakie inne pytania odpowiadałyby alternatywne podziały.

| Metoda | Co pozwala sprawdzić | Ograniczenie w tym projekcie |
|---|---|---|
| Jeden podział chronologiczny | Jak model radzi sobie po ustalonej dacie? | Wybór może silnie zależeć od warunków panujących w jednym roku. |
| K-Fold | Jak zmienia się wynik, gdy każda z części kolejno służy do oceny? | Nawet bez tasowania w treningu mogą znaleźć się późniejsze lata. |
| GroupKFold po TERYT | Jak model działa w gminach niewidzianych w treningu? | Samo oddzielenie gmin nie zapewnia chronologii. |
| **Rozszerzające się okno** | Jak zmienia się jakość prognozy, gdy z roku na rok przybywa historii? | Te same gminy mogą powtarzać się w różnych latach. Treningi częściowo się pokrywają. |
| Czas i grupy jednocześnie | Jak prognozować późniejsze wyniki gmin wyłączonych z treningu? | W każdym oknie trzeba odłożyć całą historię wybranych kodów. Zmniejsza się próba i zmienia cel oceny. |

Przy losowym wymieszaniu wierszy model mógłby uczyć się na późniejszych stanach tej samej gminy. Również sąsiednie średnie kroczące wykorzystują częściowo te same pomiary. Taka ocena mogłaby być zbyt optymistyczna.

**Ograniczenie dotyczące grup.** Rozdzieliłem pary gmina–rok, ale nie wykluczyłem wcześniejszej historii ocenianych gmin. Jeśli za grupę uznajemy TERYT, ten schemat nie spełnia literalnego warunku rozłączności ze stron 14 i 20 zasad kursu. Decyzję podjąłem bez konsultacji z prowadzącym. Nie oceniałem prognoz dla całkiem nowych gmin.

## Okna walidacji

Dla prognozy na rok `Y` symuluję decyzję z 31 grudnia roku `Y−1`. Pełne dane za kończący się rok mogą się jeszcze nie ukazać. Przyjmuję więc, że zarówno historia dostępna do prognozy, jak i etykiety treningowe kończą się w `Y−2`. Przykładowo, prognozując rok 2023, korzystam z pomiarów do 2021 r. Najpóźniejszy przykład treningowy łączy cechy do 2019 r. z wynikiem z 2021 r.

Liczebności dotyczą pojedynczej metody w [porównaniu rocznym](../03_Problemy_biznesowe/wspolne/results/porownanie.csv). Każde kolejne okno zawiera również wcześniejsze obserwacje treningowe.

| Rok prognozy | Dane i etykiety treningowe do | Pary w treningu | Wydane prognozy | Ocenione | Bez oceny |
|---|---|---:|---:|---:|---:|
| 2020 | 2018 | 12 345 | 2478 | 2463 | 15 |
| 2021 | 2019 | 14 805 | 2477 | 2463 | 14 |
| 2022 | 2020 | 17 268 | 2477 | 2457 | 20 |
| 2023 | 2021 | 19 731 | 2477 | 2452 | 25 |

We [wspólnej walidacji](../03_Problemy_biznesowe/wspolne/README.md) prognozę otrzymują gminy znane w dniu decyzji. Ciągłość ich kodów w kolejnych latach sprawdzam dopiero przy ocenie. Spośród 9909 prognoz na metodę mogę ocenić 9835. [Rejestr wyłączeń](../03_Problemy_biznesowe/wspolne/results/braki.csv) dokumentuje pozostałe 74 przypadki w każdym zadaniu.

## Wybór modeli i test końcowy

1. **Strojenie.** Na wcześniejszych prognozach za 2017 i 2018 r. dobrałem ustawienia modeli oraz progi alarmowe P003. Zachowałem je w czterech oknach walidacyjnych.
2. **Porównanie.** W regresji porównuję średnią z czterech rocznych MAE. W P003 żaden model nie spełnił warunków alarmowania, więc do dalszej oceny wybrałem wariant z najwyższą średnią wartością miary Average Precision (AP). Każdy rok ma tę samą wagę.
3. **Ponowny trening.** Po walidacji, przed testem, przyjąłem [regułę 2%](../03_Problemy_biznesowe/wspolne/finalisci.py) i limit trzech modeli na zadanie. Zakwalifikowało się 5 z 27 wariantów. Wybrane modele wytrenowałem na 24 640 przykładach z wynikami za lata 2014–2023. W porównaniu z ostatnim oknem walidacji doszło 4909 przykładów.
4. **Test.** Po zapisaniu [protokołu](PROTOKOL_TESTU_KONCOWEGO_2025.md) i prognoz porównałem je z pomiarami za 2025 r. na tej samej liście 2436 porównywalnych gmin. Nie zmieniałem już wyboru modeli, cech ani progów. [Podsumowanie testu](../README.md#co-pokazał-test) i [szczegółowe wyniki](WYNIKI_TESTU_KONCOWEGO_2025.md) pokazują, kiedy prosta reguła wystarczała do podjęcia decyzji.

To symulacja na jednej wersji danych GUS. Wcześniejsza kontrola techniczna całego panelu obejmowała również rok 2025. Historię publikacji i korekt znam tylko częściowo. Rok 2024 był wcześniej analizowany opisowo i mógł inspirować dobór cech. W prognozie na 2025 r. posłużył do późniejszego obliczenia rzeczywistej zmiany w P001 i P003. [Pochodzenie wydania](POCHODZENIE_WYDANIA.md) opisuje zakres kontroli danych oraz ograniczenie zaślepienia. Jeden rok testowy nie rozstrzyga, czy przewaga obserwowana w danej grupie gmin utrzyma się w kolejnych latach.
