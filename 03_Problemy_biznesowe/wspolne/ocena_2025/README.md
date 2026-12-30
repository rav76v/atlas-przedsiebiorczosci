# Test końcowy prognoz na 2025 r.

[Wyniki i interpretacja](../../../docs/WYNIKI_TESTU_KONCOWEGO_2025.md) · [Wersje danych i kodu](../../../docs/POCHODZENIE_WYDANIA.md) · [Zamrożone prognozy](../zamrozenie/2025-v1)

**Żaden z pięciu finalistów nie spełnił wszystkich kryteriów biznesowych.** W każdym z trzech zadań inna miara pomaga zrozumieć, dlaczego wynik ogólny może wprowadzić w błąd.

## Trzy pytania do danych

| Notebook | Co widać w pierwszym wyniku? | Co pokazuje dokładniejsze porównanie? |
|---|---|---|
| [P001 · Zmiana liczby JDG](notebooks/01_P001_zmiana.ipynb) | W całej próbie las B zmniejszył MAE o 57,03% względem prognozy zerowej. | Do 5 tys. mieszkańców prosta prognoza braku zmiany dała MAE 6,39, a las 8,80. |
| [P002 · Nowe rejestracje](notebooks/02_P002_rejestracje.ipynb) | W dziesięciu największych gminach błąd sumy lasu B wyniósł tylko +0,07%. | W tej samej dziesiątce przeciętny błąd bezwzględny wyniósł 743 rejestracje na gminę. |
| [P003 · Ryzyko spadku](notebooks/03_P003_ryzyko.ipynb) | Przy progu 0,80 klasyfikator miał 84,36% poprawnych odpowiedzi. | Przeoczył wszystkie 381 spadków. Przy ręcznym przeglądzie TOP 10% można byłoby znaleźć 67 z nich. |

## Jak powstała próba testowa

1. Na podstawie danych do 2023 r. powstało 2477 prognoz na model. W dniu decyzji nie wiadomo jeszcze, które kody TERYT zachowają ciągłość.
2. Przy ocenie 21 grudnia 2026 r. dołączyłem pomiary potrzebne do ustalenia rzeczywistych wyników za 2025 r. W P001 i P003 są to stany na koniec 2024 i 2025 r. W P002 liczą się nowe rejestracje w 2025 r.
3. Dla 41 kodów zabrakło ciągłości. Każdą metodę oceniłem na tych samych **2436 gminach**. Braki pozostały w rejestrze, a miejsca w rankingu pozostały bez zmian.

Pełny raport opisuje także ograniczenie zaślepienia. Przed oceną w wynikach wyszukiwania pojawił się przykład Supraśla z wcześniejszego raportu jakości. W tym momencie prognozy i zasady oceny były już zapisane. Przypadek pozostał w badaniu.

## Kontrola bez ponownego otwierania

Wszystkie trzy notebooki można przeczytać bez uruchamiania usług. W JupyterLab wykonuj komórki od góry, z katalogiem roboczym `notebooks`. Czytają one zapisane tabele z katalogu `wyniki`. Ponowne wyświetlenie wykresu lub sprawdzenie obliczeń nie daje nowej próby testowej.

`make sprawdz-wyniki` sprawdza sumy kontrolne, w tym skrót [manifestu oceny](wyniki/manifest.json), i uruchamia [kontrolę](kontrola.py) na zapisanych plikach. Pozwala sprawdzić m.in. błędy prognoz, koszty, alarmy i ranking. Kontrola nie uruchamia procedury otwarcia ani nie tworzy nowego pomiaru.

## Jak czytać tabele

- [Otwarcie](wyniki/otwarcie.json) wskazuje commit, biblioteki i skróty. [Pomiary](wyniki/pomiary.csv) obejmują klucz, N i hektary za 2024–2025 oraz R wyłącznie w 2025. Pusta kolumna R w 2024 jest zamierzona.
- [Wspólna lista](wyniki/rozliczone.csv) zawiera po jednym rekordzie na wydany kod. Kolumny P001, P002, P003 to cele. Poziomy wejść i grupy są z 2023. [Braki](wyniki/braki.csv), [różnice zbiorów kodów](wyniki/zmiany_kodow.csv) i [sygnały zmiany obszaru](wyniki/skoki.csv) pozwalają sprawdzić pokrycie.
- [Miary](wyniki/miary.csv) pokazują osobno grupy i metody. Puste pola oznaczają miary, których nie dało się obliczyć lub które nie dotyczą danego zadania. [Porównanie](wyniki/porownanie.csv) oznacza walidację przez `_wal`, a test przez `_test`. [Kryteria](wyniki/kryteria.csv) mają kolejność z protokołu, [hipoteza](wyniki/hipoteza.csv) jest dodatkowa.
- [Lista](wyniki/top10.csv), [warstwy](wyniki/warstwy.csv), [kalibracja](wyniki/kalibracja.csv) i [największe błędy](wyniki/najwieksze.csv) uzupełniają ocenę. Miejsc w TOP 10% bez pomiaru nie obsadzono ponownie.

[Skrypt jednorazowy](otwarcie.py) jest dokumentacją wykonanego przebiegu. Wymaga jawnego argumentu, identyfikatora wersji, kontrolowanych ścieżek i nieistniejącego katalogu wyników. Zachowany katalog blokuje kolejne otwarcie. [Próby syntetyczne](proba.py) są odrębne. Ani notebooki, ani Make nie służą do wywołania procedury. Źródło danych stanowi [GUS BDL bdl-v1](../../../01_Dane/01_GUS_BDL/README.md), obliczenia własne.
