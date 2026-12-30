# JDG w gminach Polski w 2024 roku

[Notebook z obliczeniami i wykresami](notebooks/01_Charakterystyka_populacji_JDG.ipynb) · [Założenia i hipotezy](../README.md) · [Mapa analiz](../../README.md)

W 2477 gminach na koniec 2024 r. figurowały w REGON **3 757 652 osoby fizyczne prowadzące działalność gospodarczą**. Gminy te liczyły łącznie **37 489 087 mieszkańców**. Na podstawie tych samych danych możemy podać trzy różne wartości wskaźnika przedsiębiorczości.

| JDG na 1000 mieszkańców | Sposób liczenia | Kiedy użyć |
|---|---|---|
| **77,34** | Mediana. Ustawiamy gminy w kolejności od najniższego do najwyższego wskaźnika i wybieramy środkową. | Gdy interesuje nas typowa gmina. |
| **81,16** | Średnia arytmetyczna. Każda gmina ma taką samą wagę. | Gdy chcemy znać średnią ze wskaźników wszystkich gmin. |
| **100,23** | Wskaźnik krajowy. Dzielimy sumę przedsiębiorców przez sumę mieszkańców i mnożymy przez 1000. | Gdy opisujemy Polskę jako całość. |

Ostatni wynik można też uzyskać, licząc średnią ze wskaźników gmin i nadając im wagi proporcjonalne do liczby mieszkańców. W części 10 notebooka sprawdzamy oba sposoby za pomocą NumPy.

**Uwaga na zaokrąglenia.** Odejmując widoczne w tabeli 77,34 od 100,23, otrzymamy 22,89. Jeśli najpierw obliczymy różnicę z pełnych wartości, wynik wyniesie **22,90 na 1000 mieszkańców**. Dlatego pełną precyzję zachowujemy do końca obliczeń.

## Jak przejść przez notebook

W [JupyterLab](../../../INSTALL.md) otwórz plik w podkatalogu `notebooks/` i wybierz **Kernel → Restart Kernel and Run All Cells**. Wystarczy lokalny [panel bdl-v1](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv). Import do PostgreSQL i ponowne pobieranie danych są opcjonalne.

| Część | Na co zwrócić uwagę |
|---|---|
| 1–4 | Wybieramy osiem kolumn i 32 211 par gmina–rok z lat 2012–2024. Sprawdzamy kody, powtórzenia i kompletność. |
| 5–6 | Odszukujemy trzy gminy o nazwie Bolesławiec. Dla jednej liczymy wskaźniki ręcznie, a potem sprawdzamy funkcję dla wszystkich gmin. |
| 7–9 | Porównujemy średnią, medianę i kwartyle. Sprawdzamy, dlaczego na szczycie jednego zestawienia jest Warszawa, a drugiego Rewal. |
| 10–12 | Porównujemy trzy sposoby liczenia, a następnie wyniki gmin miejskich, miejsko-wiejskich i wiejskich. |

## Trzy wskaźniki dla każdej gminy

[Funkcja `dodaj_wskazniki()`](src/wskazniki_jdg.py) korzysta z trzech kolumn liczbowych i zwraca kopię tabeli z dodatkowymi miarami. Powierzchnię w hektarach dzielimy przez 100, żeby otrzymać km².

| Kolumna | Wzór | Co opisuje |
|---|---|---|
| `jdg_na_1000` | 1000 × przedsiębiorcy / ludność | Liczbę zarejestrowanych przedsiębiorców względem liczby mieszkańców |
| `gestosc_zaludnienia` | ludność / powierzchnia w km² | Średnią liczbę mieszkańców na km² |
| `jdg_na_km2` | przedsiębiorcy / powierzchnia w km² | Średnią liczbę zarejestrowanych przedsiębiorców na km² |

**Czy potrzebujemy wszystkich trzech miar w modelu?** Ostatnią można odtworzyć z dwóch pierwszych. Wystarczy pomnożyć liczbę JDG na 1000 mieszkańców przez gęstość zaludnienia i podzielić przez 1000. W części 6 sprawdzamy tę zależność dla wszystkich gmin. Przy wyborze cech do modelu warto porównać wyniki różnych zestawów.

Każdy wskaźnik wymaga własnego kompletu danych. Brak powierzchni nie przeszkadza w obliczeniu JDG na 1000 mieszkańców. Zero przedsiębiorców przy dodatniej liczbie mieszkańców daje wskaźnik równy zero.

## Obserwacje odstające

Reguła rozstępu międzykwartylowego (IQR) wyróżniła **255 gmin** ze względu na liczbę przedsiębiorców i **73 gminy** ze względu na wskaźnik na 1000 mieszkańców. Te grupy mogą się pokrywać. Wszystkie gminy pozostały w analizie.

W części 9 granice liczymy wspólnie dla całej Polski, a na wykresie pudełkowym w części 11 osobno dla każdego rodzaju gminy. Dlatego liczenie kropek na wykresie może dać inny wynik niż 73.

## Ponowne wykorzystanie obliczeń

Przykład można uruchomić w Pythonie z głównego katalogu projektu. Wczytujemy wyłącznie potrzebne kolumny. Kod TERYT zachowujemy jako tekst, aby nie zgubić zera na początku.

```python
from pathlib import Path
import sys

import pandas as pd

modul = Path("02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/src")
sys.path.insert(0, str(modul.resolve()))
from wskazniki_jdg import dodaj_wskazniki

pola = ["teryt", "rok", "przedsiebiorcy", "ludnosc", "powierzchnia_ha"]
dane = pd.read_csv(
    "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
    usecols=pola,
    dtype={"teryt": "string"},
).query("rok == 2024")

wynik = dodaj_wskazniki(dane)
print(wynik[["teryt", "rok", "jdg_na_1000"]].head())
```

[Trzy testy funkcji](tests/test_wskazniki_jdg.py) sprawdzają przeliczenia, traktowanie braków i zer, zachowanie danych wejściowych oraz wpływ dopisania kolejnego roku. Po uruchomieniu JupyterLab możesz wykonać je z terminala w katalogu głównym projektu.

```sh
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/tests
```

Funkcja korzysta tylko z bieżącego wiersza. Przed wykorzystaniem wskaźnika w prognozie trzeba jeszcze sprawdzić, czy oba składniki były dostępne w dniu decyzji. [Zasady wykorzystania wskaźników](../../README.md#ponowne-wykorzystanie-wskaźników) · [Słownik danych](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Dalsza analiza branż](../../02_Struktura_branzowa/01_JDG/README.md)
