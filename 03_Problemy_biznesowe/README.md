# 03. Problemy biznesowe

Wyobraźmy sobie gminę, w której na początku roku było 800 przedsiębiorców. W ciągu roku zarejestrowano 60 nowych działalności, a na koniec roku w rejestrze zostało 790 osób. Jak opisać ten rok? Wszystko zależy od tego, jaką decyzję chcemy podjąć.

| Problem | Czego chce się dowiedzieć odbiorca? | Wynik w przykładzie | Zadanie ML |
|---|---|---|---|
| [P001 · Zmiana liczby JDG](P001_Prognozowanie_zmiany_liczby_JDG/README.md) | Samorząd chce znać skalę zmiany. | 790 − 800 = **−10 osób** | Regresja |
| [P002 · Nowe rejestracje](P002_Prognozowanie_nowych_rejestracji_JDG/README.md) | Biuro rachunkowe ocenia potencjalny napływ klientów. | **60 rejestracji** | Regresja |
| [P003 · Ryzyko spadku](P003_Ryzyko_spadku_liczby_JDG/README.md) | Zespół regionalny typuje gminy do przeglądu. | **1**, wystąpił spadek | Klasyfikacja binarna |

To przykład ilustracyjny. Z tych trzech liczb nie da się ustalić, ile działalności wykreślono. Stan mogą zmienić również przeprowadzki przedsiębiorców i zmiany granic. W całym badaniu [JDG](../02_Analiza_gospodarki/README.md) oznacza osoby fizyczne prowadzące działalność według REGON. Wśród wpisów są także działalności zawieszone.

## Od analizy danych do modelu

Z [panelu GUS BDL](../01_Dane/01_GUS_BDL/README.md) przygotowałem trzy zbiory z tymi samymi parami gmina–rok. W każdym zadaniu najpierw ustaliłem, co ma być wynikiem (`y`), a następnie wybrałem informacje, które mogły być dostępne w dniu prognozy (`X`). [Analiza wykonalności](ANALIZA_WYKONALNOSCI.md) pokazuje, ile obserwacji tracimy, gdy dołączamy kolejne wskaźniki.

1. **Analiza eksploracyjna (EDA).** Sprawdziłem rozkłady, braki, skrajne obserwacje i różnice między grupami gmin. Duże miasta silnie wpływają na błędy liczone w osobach. W P003 osobnym problemem jest mała i zmienna w czasie częstość spadków.
2. **Przygotowanie cech.** Punktem wyjścia było osiem [wskaźników GUS](../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv). Sprawdziłem, ile wnosi historia gminy, a w P002 także [struktura branżowa](../02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/README.md). Pomysł z [segmentacji gmin](../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md) wykorzystałem w osobnym wariancie. K-Means uczył się od nowa na danych treningowych każdego podziału.
3. **Porównanie metod.** Najpierw policzyłem błędy prostych reguł. W regresji porównałem regresję liniową, las losowy i gradient boosting. W klasyfikacji sprawdziłem regresję logistyczną, drzewo decyzyjne i las losowy, z wagami klas i bez nich. Razem dało to **27 wariantów ML**.
4. **Ocena.** W regresji główną miarą był MAE, czyli średnia z bezwzględnych różnic między prognozą a pomiarem. W klasyfikacji osobno sprawdziłem, jak model porządkuje gminy, jak często trafia z alarmem i ile spadków przeoczył. W każdym zadaniu zestawiłem wyniki z kryteriami ustalonymi przed treningiem.

## Jak odtworzyłem moment prognozy

Symuluję decyzję z 31 grudnia poprzedniego roku. Pełne dane za właśnie kończący się rok mogą się jeszcze nie ukazać. Przy prognozie na 2025 r. przyjąłem więc, że znam dane do 2023 r. Stan z końca 2024 r. jest potrzebny później do obliczenia rzeczywistej zmiany w P001 i P003.

| Etap | Rok prognozy | Najnowszy rocznik cech do prognozy i etykiet treningowych | Obserwacje w treningu | Ocenione prognozy na metodę |
|---|---:|---:|---:|---:|
| Walidacja | 2020 | 2018 | 12 345 | 2463 |
| Walidacja | 2021 | 2019 | 14 805 | 2463 |
| Walidacja | 2022 | 2020 | 17 268 | 2457 |
| Walidacja | 2023 | 2021 | 19 731 | 2452 |
| Test końcowy | 2025 | 2023 | 24 640 | 2436 |

**Dlaczego ten sam TERYT może wystąpić w treningu i walidacji?** Chcemy przewidzieć przyszłość znanej gminy. Dlatego oddzieliłem całe roczniki, a okno treningowe rozszerzałem co rok. To pozwala korzystać z przeszłości tej samej gminy. Ocena dla zupełnie nowych gmin wymagałaby dodatkowego podziału grupowego. Ograniczenie opisuję w [metodologii](../docs/METODOLOGIA.md).

Parametry dobierałem na wcześniejszych prognozach za 2017 i 2018 r. W każdym podziale dopasowywałem przetwarzanie danych wyłącznie na treningu. Każdy z czterech lat walidacji miał równą wagę. [Tabela porównań](wspolne/results/porownanie.csv) zawiera wyniki roczne.

W walidacji na każdą metodę przypada 9909 prognoz i 9835 porównywalnych pomiarów. Dopiero przy ocenie sprawdziłem [ciągłość kodów](../01_Dane/01_GUS_BDL/processed/bdl-v1/zmiany_kodow.csv). Pozostałe 74 prognozy zachowałem bez oceny. [Raport jakości](../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md) opisuje również ograniczenia jednej wersji danych GUS. Historyczne rewizje i dokładne daty pierwszych publikacji nie zawsze są znane.

## Co zmienił test 2025?

Po walidacji wybrałem [pięciu finalistów](wspolne/README.md) i dopasowałem ich na pełnym zbiorze rozwojowym. Przed oceną zapisałem [protokół](../docs/PROTOKOL_TESTU_KONCOWEGO_2025.md) i [prognozy dla 2477 gmin](wspolne/zamrozenie/README.md). Dla 41 kodów zabrakło ciągłości. Wszystkie metody oceniłem na pozostałych 2436 gminach.

| Problem | Walidacja 2020–2023 | Test 2025 |
|---|---|---|
| P001 | Najniższy MAE dało powtórzenie ostatniej znanej zmiany (20,92). | Najmniejszy błąd miała średnia trzech zmian (15,95). Las B uzyskał 17,70. |
| P002 | Las B zmniejszył MAE o 8,46% względem ostatniej liczby rejestracji. | MAE lasu B był o 4,14% wyższy od błędu tej samej reguły. W gminach do 20 tys. mieszkańców był o 9,46% niższy. |
| P003 | Przy progu 0,80 las B bez wag nie zgłosił alarmów. Ranking TOP 10% objął 153 z 668 spadków. | Przy tym samym progu znów nie było alarmów. Na liście TOP 10% znalazło się 67 z 381 spadków. |

**Żaden z pięciu modeli nie spełnił w teście wszystkich swoich kryteriów biznesowych.** Warto przyjrzeć się temu, co znika w średniej dla kraju. W P002 las B oszacował sumę rejestracji z błędem +3,92%, a w symulacji planowania obsady koszt pomyłek wzrósł o 41 200 zł względem prostej reguły.

[Trzy notebooki z oceną końcową](wspolne/ocena_2025/README.md) · [Pełne wyniki i ograniczenia testu](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md)

## Od czego zacząć przegląd notebooków

Jeśli chcesz prześledzić jeden eksperyment, zacznij od **P002**. Widać w nim, jak zmienia się błąd po dodaniu cech. Potem zestaw **P001 z P003**. Ta sama zmiana liczby przedsiębiorców służy w jednym zadaniu do oceny skali, a w drugim do rozpoznania spadku.

W każdym katalogu notebooki 01–03 prowadzą od definicji celu przez EDA do prostych prognoz. W 04 porównujemy modele, w 05 analizujemy błędy. P002 ma dodatkowo notebook 06 o wielkości gmin i kosztach. Zapisane wyniki wystarczą do lektury. Ponowne wykonanie notebooków 04 i 05 uruchamia trening.

[Bank 14 koncepcji](P000_Koncepcje/README.md) zawiera pomysły na rozwinięcie Atlasu wraz z informacją, które z nich można sprawdzić na obecnych danych.
