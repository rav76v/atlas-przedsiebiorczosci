# Od walidacji do oceny prognoz

[Trzy problemy biznesowe](../README.md) · [Notebook o wyborze modeli](notebooks/01_Od_walidacji_do_zamrozenia.ipynb) · [Zamrożone prognozy](zamrozenie/README.md) · [Ocena na danych za 2025 r.](ocena_2025/README.md)

W Turawie model przewidywał 75,31 nowych rejestracji w 2025 r. Skąd wiadomo, że wynik powstał bez podglądania danych za ten rok? Można prześledzić trzy kroki wspólne dla wszystkich zadań. Najpierw porównuję modele na wcześniejszych latach. Następnie uczę wybrane warianty na całej dostępnej historii i zapisuję prognozy. Dopiero wtedy dołączam pomiary do oceny.

## Co wiadomo w dniu decyzji

Dla roku prognozy `Y` przyjmuję dzień decyzji 31 grudnia roku `Y−1`. Ze względu na opóźnienie publikacji korzystam z danych do `Y−2` włącznie. To [symulacja historyczna](../../docs/METODOLOGIA.md). Nie mam wszystkich dawnych wersji danych GUS ani dat publikacji każdej wartości.

[Podział czasowy](czas.py) odpowiada na pytanie o przyszłość znanych gmin. Cały rocznik trafia do walidacji, a trening obejmuje wcześniejsze lata. Ten sam kod TERYT może wystąpić po obu stronach podziału, więc grupy gmin nie są rozłączne. Sprawdzenie prognoz dla zupełnie nowych gmin wymagałoby osobnego eksperymentu.

## Przebieg oryginalnej walidacji

| Prognoza na rok | Najnowszy rocznik cech do prognozy | Ostatni rok wyniku w treningu | Przykłady treningowe |
|---|---:|---:|---:|
| 2020 | 2018 | 2018 | 12 345 |
| 2021 | 2019 | 2019 | 14 805 |
| 2022 | 2020 | 2020 | 17 268 |
| 2023 | 2021 | 2021 | 19 731 |

W każdym oknie od początku dopasowuję przetwarzanie cech i model. Dzięki temu np. mediana użyta do uzupełnienia braków pochodzi wyłącznie z dostępnego wtedy treningu. W każdym zadaniu powstało 9909 prognoz walidacyjnych głównego kandydata. Dla 9835 można obliczyć błąd. W pozostałych 74 przypadkach zachowuję prognozę i powód braku oceny. Wpisanie zera sugerowałoby, że znam rzeczywisty wynik.

### Finaliści po walidacji

W [porównaniu 27 wariantów](finalisci.py) mniejszy MAE jest lepszy w regresji, a większe Average Precision (AP) jest lepsze przy ocenie rankingu w klasyfikacji. W każdym zadaniu wybrałem głównego kandydata ML. Po walidacji, jeszcze przed testem, dopuściłem maksymalnie dwa dodatkowe warianty ze stratą względną do 2%. W regresji oznacza to MAE do 102% najlepszego wyniku ML, w klasyfikacji AP od 98% najlepszego wyniku. Przy remisie decyduje kolejność alfabetyczna nazw.

| Zadanie | Model | Miara | Średnia roczna | Strata względem najlepszego ML |
|---|---|---|---:|---:|
| P001 | **Random Forest B** | MAE | 22,5727 | 0% |
| P002 | **Random Forest B** | MAE | 19,1916 | 0% |
| P002 | Random Forest C | MAE | 19,3855 | 1,0108% |
| P002 | Gradient Boosting B | MAE | 19,4605 | 1,4015% |
| P003 | **Random Forest B bez wag klas** | Average Precision | 0,1324 | 0% |

Pogrubieniem zaznaczyłem głównych kandydatów. W P002 granica MAE wynosiła około **19,58**, więc w limicie zmieściły się także las C i Gradient Boosting B. Obliczenia wykonano z pełną precyzją. Reguła 2% pozwala porównać bliskie wyniki, ale nie dowodzi statystycznej równoważności modeli.

Do oceny włączyłem także proste reguły. W P001 to właśnie powtórzenie ostatniej zmiany miało najniższy MAE w walidacji. W P003 żaden wariant nie spełnił kryteriów alarmowania. Las bez wag trafił do testu jako kandydat badawczy z najwyższym średnim AP.

### Po co jeszcze jeden trening

W ostatnim oknie walidacji model znał wyniki do 2021 r. Przy prognozie na 2025 r. mógł już korzystać z wyników za 2022 i 2023 r. To **4909 dodatkowych przykładów**. Każdy z pięciu finalistów uczył się więc na 24 640 obserwacjach. Wcześniejsze zbiory treningowe nakładały się na siebie, dlatego nie sumuję liczebności z tabeli.

Zachowałem wybrane cechy i ustawienia algorytmów. Na dłuższej historii ponownie wyznaczyłem m.in. mediany, podziały w drzewach oraz środki skupień K-Means w wariancie C. W [wydaniu 2025-v1](zamrozenie/README.md) zapisałem prognozy dla 2477 gmin przed dołączeniem rzeczywistych wyników. Ocenę przeprowadziłem na 2436 porównywalnych gminach.

### Dwa sposoby liczenia miejsc w P003

Pierwotne [TOP 10%](../P003_Ryzyko_spadku_liczby_JDG/results/top10.csv) liczyło 982 miejsca po sprawdzeniu ciągłości kodów. [Po korekcie](results/top10.csv) budżet ustalono przed dołączeniem etykiet. To 247 miejsc rocznie, łącznie 988. Pięć wskazań pozostało bez porównywalnego pomiaru. Nie uzupełniamy ich kolejnymi gminami. W obu wersjach wykryto 153 spadki. Zmieniła się liczba ocenianych miejsc i skład listy.

## Jak sprawdzić wyniki walidacji

Z katalogu głównego można wykonać dwa polecenia.

- `python3 03_Problemy_biznesowe/wspolne/finalisci.py` odczytuje wyniki 27 wariantów ML i pokazuje podstawę wyboru.
- `make test-walidacja` porównuje pierwotne tabele z [wynikami po korekcie TERYT](results/porownanie.csv). Sprawdza 36 wierszy P001, 40 P002 i 64 P003. Każdy odpowiada jednej metodzie w jednym roku. [Test zgodności](tests/test_zgodnosc_walidacji.py) sprawdza też, czy spadki w P003 odpowiadają ujemnej zmianie w P001. Identyfikatory wcześniejszych rewizji pochodzą z [archiwum źródłowego](../../docs/POCHODZENIE_WYDANIA.md).

### Jak powstały pliki

1. [Trening](wydanie.py) korzysta z danych od 2012 r. do `Y−2`. Funkcje `przygotuj` i `proba` budują przykłady z historycznie znanymi wynikami.
2. [Predykcja](predykcja.py) obejmuje wszystkie kody z `Y−2`. Funkcje `historia`, `wskazniki` i `okna` obliczają cechy tak samo jak podczas treningu. Krótkie historie są oznaczone. Brak danych podstawowych lub nieznany kod powoduje błąd. Do ustalenia pozycji w P003 potrzebna jest lista wszystkich gmin.
3. W `robocze/rozwoj/ROK/PROBLEM/` powstają dane wejściowe, prognozy, dopasowany `Pipeline` i metadane. [Rejestr historyczny](results/rejestr.csv) dokumentuje 12 pakietów. Obecny lokalny rejestr zawiera 12 wierszy i 20 identyfikatorów w polu `finalisci`, bo P002 ma trzy warianty w każdym z czterech lat. Skróty zależą m.in. od kodu i wersji bibliotek.
4. [Porównanie](porownanie.py) sprawdza kompletność prognoz i [dołącza etykiety](rozliczenie.py). Zmiana powierzchni to sygnał do sprawdzenia granic. Sama nie rozstrzyga o porównywalności. Brak pomiaru wyłącza gminę z obliczeń błędu, ale nie zwalnia miejsca w rankingu.

## Sprawdzam Turawę

Dla kodu `1609132` znajdziesz dwie różne prognozy nowych rejestracji. Zwróć uwagę na **rok wyniku**.

| Etap | Historia do roku | Rok prognozy | Las B | Powtórzenie ostatniej liczby rejestracji |
|---|---:|---:|---:|---:|
| [Walidacja](results/prognozy.csv) | 2021 | 2023 | 71,08 | 90 |
| [Test końcowy](zamrozenie/2025-v1/P002/prognozy.csv) | 2023 | 2025 | 75,31 | 66 |

Wspólny jest sposób uczenia, ale zmieniły się zarówno historia treningowa, jak i cechy Turawy. Poniższy przykład odtwarza **prognozę na 2023 r.** z perspektywy 31 grudnia 2022 r.

Poniższy przykład programistyczny wymaga lokalnych pakietów walidacyjnych i pliku roboczego z polem `finalisci`. Dołączony [rejestr historyczny](results/rejestr.csv) ma starszy format z kolumną `pakiet` i nie zastąpi takiego katalogu. Ładuj wyłącznie zaufane pakiety.

Uruchom przykład w Pythonie z katalogu `03_Problemy_biznesowe` tylko wtedy, gdy masz własne, zaufane pakiety walidacyjne. Zgodność skrótów nie potwierdza autorstwa pliku pickle.

```python
import json
from wspolne.wydanie import LOKALNE
from wspolne.pakiety import prognozuj, wczytaj_model
from dane_p002 import wczytaj
import pandas as pd

historia = wczytaj(2021)
rejestr = pd.read_csv(LOKALNE / "rejestr.csv")
wpis = rejestr.query("rok_y == 2023 and problem == 'P002'").finalisci.item()
ident = json.loads(wpis)["B_las"]
pakiet = wczytaj_model(LOKALNE / "2023/P002", ident, historia)
print(prognozuj(pakiet, historia, "1609132"))
print(prognozuj(pakiet, historia, ["1609132", "0201011"]))
```

Pierwsze wywołanie dotyczy Turawy, drugie dwóch gmin. Bez argumentu kodów funkcja zwraca prognozy dla całej populacji. W P003 pozycję pojedynczej gminy odczytuję z rankingu krajowego.

[Prognozy kandydatów i odniesienia bez y](results/prognozy.csv) · [Braki według problemu](results/braki.csv) · [Porównanie roczne](results/porownanie.csv) · [Budżet TOP 10%](results/top10.csv). W tabeli wspólnej prefiksy P001 i P002 oznaczają regresje. Pozostałe oceny dotyczą P003, w tym `P001_las` oznaczający znak prognozy regresji. W porównaniu `maks_roznica` oznacza największą bezwzględną różnicę prognoz względem historycznego CSV.
