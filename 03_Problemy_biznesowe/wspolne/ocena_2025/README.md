# Jednorazowe rozliczenie 2025-v1

**Test wykonany 21.12.2026.** [Wyniki i interpretacja](../../../docs/WYNIKI_TESTU_KONCOWEGO_2025.md) · [wersje danych i kodu](../../../docs/POCHODZENIE_WYDANIA.md) · [zamrożone prognozy](../zamrozenie/2025-v1)

## Trzy pytania do danych

Notebooki można czytać bez uruchamiania usług. W JupyterLab uruchom wybraną lekcję od góry, z katalogiem roboczym `notebooks`. Wyniki pochodzą z sąsiedniego katalogu `wyniki`. Środowisko do walidacji modeli nie ma do nich dostępu.

1. [P001 · zmiana](notebooks/01_P001_zmiana.ipynb) pokazuje różnicę między wielkością błędu i rozpoznaniem spadku.
2. [P002 · rejestracje](notebooks/02_P002_rejestracje.ipynb) łączy błąd sumy, wielkość gmin i koszt obsady.
3. [P003 · ryzyko](notebooks/03_P003_ryzyko.ipynb) porównuje skuteczność alarmów i przeglądu listy.

## Kontrola bez ponownego otwierania

`make sprawdz-wyniki` sprawdza sumy kontrolne, w tym skrót [manifestu oceny](wyniki/manifest.json), i uruchamia [kontrolę](kontrola.py) na zapisanych plikach. Pozwala sprawdzić m.in. błędy prognoz, koszty, alarmy i ranking. Kontrola nie uruchamia procedury otwarcia ani nie tworzy nowego pomiaru.

## Jak czytać tabele

- [Otwarcie](wyniki/otwarcie.json) wskazuje commit, biblioteki i skróty. [Pomiary](wyniki/pomiary.csv) obejmują klucz, N i hektary za 2024–2025 oraz R wyłącznie w 2025. Pusta kolumna R w 2024 jest zamierzona.
- [Wspólna lista](wyniki/rozliczone.csv) zawiera po jednym rekordzie na wydany kod. Kolumny P001, P002, P003 to cele. Poziomy wejść i grupy są z 2023. [Braki](wyniki/braki.csv), [różnice zbiorów kodów](wyniki/zmiany_kodow.csv) i [sygnały zmiany obszaru](wyniki/skoki.csv) pozwalają sprawdzić pokrycie.
- [Miary](wyniki/miary.csv) pokazują osobno grupy i metody. Pola nieadekwatne do danego zadania lub nieokreślone są puste. [Porównanie](wyniki/porownanie.csv) oznacza walidację przez `_wal`, a test przez `_test`. [Kryteria](wyniki/kryteria.csv) mają kolejność z protokołu, [hipoteza](wyniki/hipoteza.csv) jest dodatkowa.
- [Lista](wyniki/top10.csv), [warstwy](wyniki/warstwy.csv), [kalibracja](wyniki/kalibracja.csv) i [największe błędy](wyniki/najwieksze.csv) uzupełniają ocenę. Miejsc w TOP 10% bez pomiaru nie obsadzono ponownie.

[Skrypt jednorazowy](otwarcie.py) jest dokumentacją wykonanego przebiegu. Wymaga jawnego argumentu, identyfikatora wersji, kontrolowanych ścieżek i nieistniejącego katalogu wyników. Zachowany katalog blokuje kolejne otwarcie. [Próby syntetyczne](proba.py) są odrębne. Ani lekcje, ani Make nie służą do wywołania procedury. Źródło danych stanowi [GUS BDL bdl-v1](../../../01_Dane/01_GUS_BDL/README.md), obliczenia własne.
