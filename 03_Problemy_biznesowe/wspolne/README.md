# Od dnia decyzji do rozliczenia prognozy

## Co wiadomo w dniu decyzji

Dla prognozy na rok Y symulujemy decyzję 31 grudnia poprzedniego roku. Dane na wejściu i etykiety do treningu kończą się w Y−2. [Podział czasowy](czas.py) rozszerza okno treningowe i odkłada kolejne roczniki 2020–2023. Wcześniejsza historia znanej gminy jest dopuszczona. Nie sprawdzamy w ten sposób, jak model poradzi sobie w całkiem nowej gminie. To decyzja właściciela projektu bez konsultacji z prowadzącym. Literalna rozłączność grup TERYT między oknami nie jest spełniona.

W każdym z trzech problemów zapisano **9909 prognoz głównego kandydata** na cztery roczniki. Porównywalny wynik uzyskano dla **9835**. Pozostałe 74 zachowują prognozę i powód braku oceny. Nie zastępujemy brakującego celu zerem ani nie przesuwamy granicy TOP 10%.

[Kwalifikacja](finalisci.py) korzysta z pełnej precyzji rocznych wyników. Po walidacji, przed testem, właściciel przyjął tolerancję 2% i limit trzech modeli na problem. W regresji dopuszczono MAE do 102% najlepszego, w klasyfikacji AP od 98% najlepszego. Przy remisie decyduje nazwa rosnąco. To reguła projektowa, która nie dowodzi równoważności statystycznej. W P002 poza lasem B przeszły las C i Gradient Boosting B. W P001 i P003 zakwalifikował się jedynie las B, w P003 bez wag klas.

## Przebieg oryginalnej walidacji

W katalogu głównym uruchom `make test-walidacja`. Po kontroli jakości danych polecenie porównuje pierwotne tabele z [wynikami po korekcie TERYT](results/porownanie.csv). Sprawdza 36 wierszy P001, 40 P002 i 64 P003. Każdy odpowiada jednej metodzie w jednym roku. [Test zgodności](tests/test_zgodnosc_walidacji.py) sprawdza też, czy spadki w P003 odpowiadają ujemnej zmianie w P001. Identyfikatory wcześniejszych rewizji pochodzą z [archiwum źródłowego](../../docs/POCHODZENIE_WYDANIA.md).

### Finaliści po walidacji

| Zadanie | Model | Miara | Średnia roczna | Strata względem najlepszego ML |
|---|---|---|---:|---:|
| P001 | **Random Forest B** | MAE | 22,5727 | 0% |
| P002 | **Random Forest B** | MAE | 19,1916 | 0% |
| P002 | Random Forest C | MAE | 19,3855 | 1,0108% |
| P002 | Gradient Boosting B | MAE | 19,4605 | 1,4015% |
| P003 | **Random Forest B bez wag klas** | Average Precision | 0,1324 | 0% |

Pogrubienie oznacza głównego kandydata. Liczby zaokrąglono w tabeli. Polecenie `python3 03_Problemy_biznesowe/wspolne/finalisci.py` odczytuje wyniki 27 wariantów ML i pokazuje podstawę decyzji. Reguły historyczne pozostają w porównaniach. W P001 najniższy MAE miała ostatnia zmiana. W P003 żaden wariant nie spełnił warunków alarmowania, więc do dalszej oceny wybrano kandydata badawczego według Average Precision.

### Dwa sposoby liczenia miejsc w P003

Pierwotne [TOP 10%](../P003_Ryzyko_spadku_liczby_JDG/results/top10.csv) liczyło 982 miejsca po sprawdzeniu ciągłości kodów. [Po korekcie](results/top10.csv) budżet ustalono przed dołączeniem etykiet. To 247 miejsc rocznie, łącznie 988. Pięć wskazań pozostało bez porównywalnego pomiaru. Nie uzupełniamy ich kolejnymi gminami. W obu wersjach wykryto 153 spadki. Zmieniła się liczba ocenianych miejsc i skład listy.

### Jak powstały pliki

1. W [wydaniu](wydanie.py) odczytuję przez `wczytaj(Y-2)` wyłącznie lata 2012…Y−2. Na znanej historii dopasowuję modele przez oryginalne funkcje. Tylko tutaj potrzebuję etykiet treningowych. Funkcje `przygotuj` i `proba` służą do historycznego treningu i sprawdzenia ocen.
2. W [predykcji](predykcja.py) wybieram wszystkie kody z Y−2. Wywołuję te same `historia`, `wskazniki` i `okna` co w doświadczeniach. Zachowuję krótkie szeregi i oznaczam je. Przy brakach bazowych zatrzymuję obliczenia. Klient dostaje błąd także dla nieznanego kodu. Każdy Pipeline otrzymuje dokładnie swoje kolumny. Do wyznaczenia miejsc i K biorę całą listę P003.
3. W `robocze/rozwoj/ROK/PROBLEM/` zapisuję X, prognozy, lokalny Pipeline i metadane. Rejestr zamykam po ostatnim roczniku. SHA-256 metadanych identyfikuje wersję wraz z modelem, kodem, konfiguracją, datą, schematem, bibliotekami i historią. [Rejestr przebiegu](results/rejestr.csv) dokumentuje historyczne 12 pakietów A1–A4. Nowy lokalny rejestr ma 12 wierszy i 20 identyfikatorów w polu `finalisci`. Dla P002 obok głównego lasu B zapisuję podkatalogi `C_las` (z KMeans) i `B_boosting`. Stare skróty kodu nie pasują do nowych pakietów. Ścieżki i czasy nie wchodzą do identyfikatora. Inna wersja bibliotek może zmienić bajty.
4. Dopiero [porównanie](porownanie.py) kontroluje komplet zapisów, odczytuje wyniki do 2023, [dołącza etykiety](rozliczenie.py) i zestawia decyzje ze starymi. Flaga powierzchni nie rozstrzyga o zmianie granic. Do `nieporownywalne` można przekazać udokumentowane powody według kodu w danym roku. W bdl-v1 nie zgaduję takich powiązań. Brak etykiety wyłącza z miar, pozostawiając pozycję w budżecie.

## Sprawdzam Turawę

W [tabeli prognoz](results/prognozy.csv) wybierz `rok_y = 2023` i tekstowy TERYT `1609132`. Kolumna `P002_B_las` zawiera 71,08 po zaokrągleniu, a `P002_baseline` 90. Są to dwa przewidywania, bez etykiety y. Ten przykład można odczytać bez modelu.

Poniższy przykład programistyczny wymaga lokalnych pakietów walidacyjnych i pliku roboczego z polem `finalisci`. Dołączony [rejestr historyczny](results/rejestr.csv) ma starszy format z kolumną `pakiet` i nie zastąpi takiego katalogu. Ładuj wyłącznie zaufane pakiety.

Po wydaniu, w Pythonie uruchomionym z katalogu `03_Problemy_biznesowe`, odtwarzam decyzję z 31.12.2022. Korzystam wyłącznie z własnego, zaufanego katalogu. Zgodność skrótów nie potwierdza autorstwa pliku pickle.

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

Dostaję 71,08 rejestracji dla Turawy wobec 90 według ostatniego pomiaru. Bez argumentu kodów otrzymuję całą populację. Dla P003 pozycję jednej gminy odczytuję z krajowego zestawienia. Przy wdrożeniu przechowam zweryfikowaną historię razem z właściwym modelem.

[Prognozy kandydatów i odniesienia bez y](results/prognozy.csv) · [Braki według problemu](results/braki.csv) · [Porównanie roczne](results/porownanie.csv) · [Budżet TOP 10%](results/top10.csv). W tabeli wspólnej prefiksy P001 i P002 oznaczają regresje. Pozostałe oceny dotyczą P003, w tym `P001_las` oznaczający znak prognozy regresji. W porównaniu `maks_roznica` oznacza największą bezwzględną różnicę prognoz względem historycznego CSV.
