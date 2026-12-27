# JDG · Trzy rodzaje podobieństwa gmin

[Zasady badania](../../README.md) · [Dane GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [Tabela segmentów 2024](results/segmenty_2024.csv) · [Referencje historyczne](referencje/SEGMENTACJA.md)

**Czy podobne gminy to zawsze te same gminy?** Dla Karpacza pierwszym sąsiadem w strukturze branżowej jest Zakopane, w dynamice Radłów, a w otoczeniu Wisła. W tym ćwiczeniu najpierw ustalam, co chcę porównać, a dopiero później mierzę odległości. Przez JDG rozumiem populację osób fizycznych prowadzących działalność gospodarczą według REGON zdefiniowaną w [opisie obszaru 02](../../README.md).

## Kolejność nauki

Do lektury wystarczą zapisane wyniki. Każdy z czterech notebooków przy ponownym wykonaniu dopasowuje modele. W [JupyterLab](../../../README.md#pierwsze-uruchomienie) można przeglądać ich komórki bez uruchamiania obliczeń. Do prezentacji polecam teorię i stabilność z części A, a potem błędy i praktyczne porównania z części 4.

| Notebook | Co w nim sprawdzam | Czas¹ |
|---|---|---:|
| [01. Branże](notebooks/01_Segmentacja_branzowa.ipynb) | Wprowadzenie, k = 2–10, łokieć, sylwetka, Ward, ARI, PCA i odporność na zmianę próby. | 13,94 s |
| [02. Rozwój](notebooks/02_Segmentacja_rozwojowa.ipynb) | Pięć kolejnych zmian, wybór k = 2–6, zestawienie tempa z rotacją i wahaniami. | 7,64 s |
| [03. Otoczenie](notebooks/03_Segmentacja_spoleczno_gospodarcza.ipynb) | Skalowanie, k = 2–6 i porównanie wskaźników przedsiębiorczości dopiero po grupowaniu. | 7,85 s |
| [04. Błędy i podobne gminy](notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb) | Tabela wyników, regresja poza treningiem, porównanie sąsiadów i powrót do 2023 r. | 7,22 s |

¹ Pojedynczy przebieg w kontenerze Jupytera z uruchomieniem czystego jądra i wykonaniem komórek. Czasy zależą od sprzętu i obciążenia. Same przygotowania i dopasowania w części 04 zajęły około 0,14 s, 0,40 s i 0,09 s. Poszukiwanie k mierzę oddzielnie w tabelach. Używam tych samych lokalnych danych i nie zapisuję kopii macierzy ani modeli.

## Co wybrałem i dlaczego

| Wariant | Macierz wejściowa i skala | Wybór i wielkość grup | Sylwetka | Wariancja PC1 + PC2 |
|---|---|---|---:|---:|
| A · 2477 gmin, 2024 | [19 udziałów PKD](../../02_Struktura_branzowa/01_JDG/README.md) × 100 względem oficjalnego N. Wspólna skala punktów procentowych. | A1 budownictwo 1081, A2 handel i usługi profesjonalne 1355, A3 zakwaterowanie i gastronomia 41. | 0,282 | 61,33% |
| B · 2404 gminy, 2020–2024 | [Średnie tempo roczne, log(1 + odchylenie temp), średnia rotacja](../../03_Dynamika_gospodarcza/01_JDG/README.md). Następnie standaryzacja. | B1 i B2 wolniejszy wzrost po 680 gmin. B3 i B4 szybszy wzrost odpowiednio 458 i 586. B2 i B3 silniej się wahają. | 0,258 | 82,52% |
| C · 2477 gmin, 2024 | [Otoczenie](../../06_Zaleznosci_spoleczno_gospodarcze/01_JDG/CECHY.md). Log₂ gęstości, udział wieku produkcyjnego, log(1 + bezrobotni na 100 osób w wieku produkcyjnym), arcsinh salda migracji na 1000 i udział dochodów własnych. Potem standaryzacja. | C1 mniejsza gęstość i niższy udział dochodów własnych 1356, C2 dodatnie saldo migracji i niższe bezrobocie 747, C3 duża gęstość i wyższy udział własnych 374. | 0,2965 | 67,14% |

- **A.** W 12 gminach w sekcjach brakuje jednej osoby do ogółem. Dzielenie przez sumę sekcji zamiast N dało ARI = 1. Standaryzacja każdej branży osobno dała ARI = 0,274. Duża zmiana wynika z innego znaczenia różnic w rzadkich branżach. Po wyłączeniu najmniejszej ćwiartki według N otrzymałem 0,878 na pozostałych gminach.
- **B.** Wymagam lat 2019–2024 pod jednym kodem. Dla każdej zmiany dzielę przez dodatni poprzedni stan. Brak wyniku dla 73 gmin zostawiam w tabeli. Dwie grupy miały lepszą sylwetkę (0,311). Wybrałem cztery, bo przy medianach tempa 4,53% i 4,64% rozróżniam wahania 2,92 i 1,38 p.p. Zmiana powierzchni nie rozstrzyga o zmianie granic. Dla 791 gmin ze stałym areałem ponowne dopasowanie dało ARI = 0,770.
- **C.** Nie podałem modelowi N, PKD ani dynamiki JDG. Mediany przedsiębiorców na 1000 mieszkańców wynoszą kolejno 67,45, 90,48 i 93,21. W C2 tempo za 2024 r. było typowo wyższe niż w C3 (3,32% wobec 1,26%). To porównanie opisowe. Nie ustalam przyczyn ani cech pojedynczej firmy.

### Jak oceniam wiarygodność

W każdym wariancie zachowuję pełną przestrzeń wejściową i odległość euklidesową. PCA służy wyłącznie do prezentacji. W [module](src/segmentacja.py) sortuję gminy według tekstowego TERYT. Do macierzy nie trafiają nazwy, identyfikatory ani rodzaj administracyjny. Używam K-Means z inicjalizacją k-means++, 20 startami, algorytmem Lloyda, limitem 300 iteracji, tolerancją 0,0001 i ziarnem 42. Do kontroli stosuję też 7, 21 i 99. Standaryzacja w B i C wykorzystuje średnie i odchylenia z próby dopasowania. Numery dla czytelności porządkuję według mediany F malejąco, tempa rosnąco lub gęstości rosnąco. Nie oznaczają rankingu jakości.

**Rozszerzenie.** W A po dziesięciu losowaniach bez zwracania po 80% gmin (ziarna 0–9) ponownie dopasowałem K-Means i porównałem przypisania wszystkich gmin z rozwiązaniem pełnym. ARI mieści się w przedziale 0,919–0,993. To sprawdzenie stabilności. Zgodność z inną metodą jest mniejsza. Ward dla tej samej próby i k = 3 daje sylwetkę 0,260, ARI = 0,482 i 2078 zgodnych etykiet po nazwaniu profili. Granice A1 i A2 są płynne. Historyczne centroidy dały na bieżących udziałach cztery inne przypisania. [Archiwum](referencje/SEGMENTACJA.md) pozostawiłem bez zmian.

## Jak odtworzyć wynik i znaleźć sąsiadów

Polecenie `make test-segmenty` sprawdza zapisane przypisania i przykład Karpacza bez ponownego dopasowania. Dane do podobieństwa w A to udziały procentowe. W B i C potrzebna jest dodatkowo skala wyznaczona w danym przekroju. Sam kod segmentu nie wystarczy do odtworzenia odległości.

Poniższe polecenie dokumentuje pełne obliczenia z badania. Uruchamia ponownie K-Means i nie jest potrzebne do sprawdzenia wydania.

```bash
docker compose exec -T jupyter python 02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/src/badanie.py
```

[Skrypt](src/badanie.py) odtwarza rozwiązanie bez notebooków. W Atlasie katalog wynikowy jest dostępny w kontenerze tylko do odczytu. Skrypt porównuje istniejący CSV bajt po bajcie. Przy rozbieżności przerywam zapis. W wydaniu z tej analizy SHA-256 wynosi `c4c8a7d8a7b9d0d934be01f977677c017ceb97da300345ed9f75f41ca2f38395`. Korzystam z [wersji środowiska projektu](../../../requirements.txt).

W pliku jest 2477 wierszy i 13 pól. Czytam `teryt` jako tekst, zachowuję `gmina`, `rok`, `rodzaj`. Dla każdego wariantu zapisuję identyfikator (np. `B`), opis (`profil_B`) i dostępność (`dostepny_B`). Pusty profil oznacza brak pełnych danych.

W poniższym przykładzie wywołanie `przekroj_2024()` dopasowuje trzy modele. Późniejsze wyszukania przez `podobne` korzystają już z gotowych współrzędnych. Aby sprawdzić sąsiadów na podstawie samych udziałów PKD bez dopasowania, zobacz [test Karpacza](tests/test_wydanie_segmentow.py).

```python
import sys
sys.path.insert(0, "02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/src")
from badanie import przekroj_2024, podobne

modele, tabela, wskazniki = przekroj_2024()
katalog = tabela.join(wskazniki)
wynik = podobne("0201011", "C", modele, katalog)
print(wynik[["gmina", "A", "B", "C", "odleglosc", "jdg_na_1000", "hhi"]])
```

Pierwszy wiersz to miasto Bolesławiec, dalsze pięć to inne gminy. Katalog zawiera też pełne nazwy profili. Funkcja korzysta z dokładnie tych współrzędnych, na których uczyłem model. Przeszukuje wszystkie gminy dostępne w danym wariancie, również po drugiej stronie granicy klastra. Przy remisie decyduje TERYT.

## Co z prognozami?

W [porównaniu błędów](src/opis_segmentow.py) A3 zawiera 41 niedoszacowań regresji z 06. Przy odłożeniu całych powiatów MAE wynosi 78,06 na 1000, po wyłączeniu czterech wskazanych gmin 62,16. O obsłudze osób spoza gminy mogę jedynie postawić hipotezę. Grupy są opisem zbioru z 2024 r.

W P002 najpierw porównałbym błędy w profilach i względem historycznej liczby rejestracji. W P001 sprawdziłbym, czy B rozróżnia skalę błędów przy podobnym tempie. W P003 porównałbym odsetek przeoczonych spadków wraz z liczebnością każdej grupy. Małe grupy wymagają ostrożności.

**Nie dołączam CSV z 2024 r. do wcześniejszych lat.** W części 04 pokazuję `dopasuj_rok(panel, 2023, "C", trening=kody)` i przypisanie pozostałych gmin przez `przypisz`. Numer profilu w innym dopasowaniu nie gwarantuje tego samego znaczenia. W każdym podziale czasowym ustalę najpierw daty publikacji i wersje źródeł. Na samym treningu wybiorę cechy, dopasuję skale i centroidy. Następnie porównam te same dane bez i z segmentami lub odległościami. Rok 2025 pozostaje poza zakresem segmentacji. Na tym etapie nie budowałem prognoz ani segmentacji D.
