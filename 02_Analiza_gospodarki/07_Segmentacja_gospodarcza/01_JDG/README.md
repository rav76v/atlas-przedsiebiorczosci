# JDG. Trzy sposoby porównywania gmin

[Wprowadzenie](../README.md) · [Definicja badanej populacji](../../README.md) · [Dane GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [Wyniki dla gmin](results/segmenty_2024.csv)

W tabeli za 2024 r. każda gmina zajmuje jeden wiersz. Litery A, B i C opisują różne cechy tej samej gminy. Przykładowo Rewal, Krynica Morska, Łeba i Jastarnia należą do A3 i B1, a pod względem otoczenia społeczno-gospodarczego reprezentują aż trzy różne profile.

## Od czego zacząć

Do przejrzenia analizy wystarczą zapisane wyniki. Każdy notebook działa samodzielnie. Ponowne wykonanie wszystkich komórek w [JupyterLab](../../../INSTALL.md) dopasuje modele opisowe od początku.

| Notebook | Co w nim znajdziemy | Czas wykonania |
|---|---|---:|
| [01. Branże](notebooks/01_Segmentacja_branzowa.ipynb) | Wyjaśnienie K-Means, wybór liczby grup, metoda Warda, PCA i sprawdzanie stabilności | 13,94 s |
| [02. Rozwój](notebooks/02_Segmentacja_rozwojowa.ipynb) | Porównanie tempa wzrostu, zmienności i rotacji. Uzasadnienie wyboru czterech grup | 7,64 s |
| [03. Otoczenie](notebooks/03_Segmentacja_spoleczno_gospodarcza.ipynb) | Przygotowanie pięciu cech społeczno-gospodarczych i późniejsze porównanie poziomu JDG | 7,85 s |
| [04. Błędy i podobne gminy](notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb) | Wspólna tabela, błędy regresji, przykład Karpacza i kontrola na danych do 2023 r. | 7,22 s |

Czasy pochodzą z pojedynczego wykonania w kontenerze Jupytera wraz ze startem nowego jądra. Zależą od komputera i jego obciążenia. W notebooku 04 samo przygotowanie i dopasowanie A, B oraz C zajęło odpowiednio około 0,14 s, 0,40 s i 0,09 s.

## A. Struktura branżowa

Dla każdej gminy liczymy [udziały 19 grup PKD](../../02_Struktura_branzowa/01_JDG/README.md) w ogólnej liczbie zarejestrowanych przedsiębiorców. Różnicę jednego punktu procentowego traktujemy jednakowo w każdej branży.

| Profil | Co go wyróżnia | Gminy |
|---|---|---:|
| A1 | Większy udział budownictwa | 1081 |
| A2 | Handel i usługi profesjonalne | 1355 |
| A3 | Zakwaterowanie i gastronomia | 41 |

Dla dwóch grup gminy z A3 trafiały do obu części. Przy trzech tworzą osobny profil. Sprawdziłem też, czy przewaga jednej branży oznacza większą zgodność K-Means i metody Warda. Odsetek zgodnych przypisań w kolejnych ćwiartkach udziału największej branży wyniósł 96,3%, 76,1%, 68,4% i 94,7%. **Zgodność nie rosła systematycznie.**

## B. Dynamika rozwoju

Do [obliczenia pięciu zmian](../../03_Dynamika_gospodarcza/01_JDG/README.md) potrzeba sześciu kolejnych stanów z lat 2019–2024 pod tym samym kodem TERYT. Dla 73 gmin zabrakło pełnej historii. Zachowałem je w tabeli z pustym profilem B.

| Profil | Gminy | Średnie tempo roczne | Zmienność tempa | Rotacja na 100 JDG |
|---|---:|---:|---:|---:|
| B1 | 680 | 2,05% | 1,00 p.p. | 12,32 |
| B2 | 680 | 2,55% | 2,24 p.p. | 14,29 |
| B3 | 458 | 4,53% | 2,92 p.p. | 17,21 |
| B4 | 586 | 4,64% | 1,38 p.p. | 14,14 |

W tabeli podaję mediany wskaźników obliczonych najpierw dla każdej gminy. Rotacja obejmuje rejestracje i wyrejestrowania łącznie, w przeliczeniu na 100 przedsiębiorców z końca poprzedniego roku.

Dla dwóch grup średnia sylwetka była wyższa (0,311 wobec 0,258). Wybrałem cztery grupy, bo pozwalają odróżnić dwa podobne tempa wzrostu przy zupełnie różnych wahaniach. Dobrze widać to w B3 i B4.

## C. Otoczenie społeczno-gospodarcze

Korzystamy z [pięciu wskaźników otoczenia](../../06_Zaleznosci_spoleczno_gospodarcze/01_JDG/CECHY.md). Dopiero po ustaleniu grup dołączamy liczbę JDG na 1000 mieszkańców i tempo zmiany liczby JDG w 2024 r.

| Profil | Charakterystyka | Gminy | Mediana JDG na 1000 mieszkańców | Mediana tempa |
|---|---|---:|---:|---:|
| C1 | Mniejsza gęstość zaludnienia i niższy udział dochodów własnych | 1356 | 67,45 | 1,94% |
| C2 | Dodatnie saldo migracji i niższy wskaźnik bezrobocia | 747 | 90,48 | 3,32% |
| C3 | Duża gęstość zaludnienia i wyższy udział dochodów własnych | 374 | 93,21 | 1,26% |

Tempo można było policzyć dla 1330 gmin w C1, 740 w C2 i 373 w C3. Różnice między profilami nie rozstrzygają, czy migracje lub dochody własne gminy wpływają na decyzje o zakładaniu firm.

## Jak odczytać wyniki bez ponownego trenowania

W [pliku CSV](results/segmenty_2024.csv) są 2477 wierszy i 13 pól. Pierwsze cztery identyfikują gminę, rok i rodzaj gminy. Dla każdego wariantu zapisano kod, nazwę i dostępność profilu, np. `B`, `profil_B` i `dostepny_B`.

Poniższy przykład można wykonać z katalogu głównego projektu. Po zmianie kodu TERYT można obejrzeć inną gminę.

```python
import pandas as pd

plik = "02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/results/segmenty_2024.csv"
segmenty = pd.read_csv(plik, dtype={"teryt": "string"}).set_index("teryt")
print(segmenty.loc["0206011", ["gmina", "profil_A", "profil_B", "profil_C"]])
```

Sama etykieta nie wystarczy do znalezienia najbliższego sąsiada. Funkcja `podobne` w [module segmentacji](src/segmentacja.py) mierzy odległości do wszystkich dostępnych gmin, również z innych grup. Pierwszy wiersz zawiera wybraną gminę, a kolejne pięć jej najbliższych sąsiadów. Przy remisie decyduje TERYT. Warianty B i C wymagają zachowania skali cech z danego dopasowania.

## Jak sprawdzam jakość podziału

| Wariant | Sprawdzone wartości k | Wybrane k | Średnia sylwetka | Wariancja wyjaśniona przez dwie składowe PCA |
|---|---|---:|---:|---:|
| A | 2–10 | 3 | 0,282 | 61,33% |
| B | 2–6 | 4 | 0,258 | 82,52% |
| C | 2–6 | 3 | 0,2965 | 67,14% |

**Sylwetka** porównuje bliskość gminy do własnej grupy i do innych grup. Wyniki bliższe 1 oznaczają wyraźniejsze oddzielenie. **PCA** służy wyłącznie do pokazania wielowymiarowych danych na płaszczyźnie. Model korzysta ze wszystkich wybranych cech.

**Skorygowany indeks Randa (ARI)** mierzy zgodność dwóch podziałów niezależnie od numeracji grup. Wartość 1 oznacza identyczne podziały, a 0 zgodność na poziomie oczekiwanym przypadkowo.

- **Zmiana próby.** W A po dziesięciu losowaniach 80% gmin bez zwracania (ziarna 0–9) ARI względem pełnego podziału wynosił 0,919–0,993. Po pominięciu najmniejszej ćwiartki według liczby JDG wyniósł 0,878 na pozostałych gminach.
- **Zmiana mianownika i skali.** W 12 gminach suma grup PKD była o jedną osobę niższa od stanu ogółem. Zastąpienie mianownika tą sumą dało ARI = 1. Standaryzacja wszystkich udziałów osobno dała ARI = 0,274, bo zwiększyła znaczenie różnic w rzadkich branżach.
- **Zmiana metody.** Dla trzech grup metoda Warda dała sylwetkę 0,260. Po dopasowaniu nazw profili obie metody wskazały ten sam profil w 2078 gminach. ARI wyniósł 0,482. Najwięcej rozbieżności dotyczyło granicy A1 i A2. Przy użyciu [historycznych centroidów](referencje/SEGMENTACJA.md) cztery przypisania różniły się od obecnego K-Means.
- **Długość historii i pomiar powierzchni.** W B porównanie na 791 gminach o stałej powierzchni dało ARI = 0,770. Samo odnotowanie zmiany powierzchni nie wystarcza do ustalenia, czy zmieniły się granice.

## Szczegóły obliczeń i kontrola wydania

Gminy porządkujemy według tekstowego TERYT. Kod, nazwa i rodzaj administracyjny nie wchodzą do macierzy cech. W B przed standaryzacją stosujemy `log1p` do zmienności. W C stosujemy `log2` do gęstości, `log1p` do wskaźnika bezrobocia i `arcsinh` do salda migracji na 1000 mieszkańców. Średnie i odchylenia do standaryzacji B i C pochodzą z próby treningowej.

K-Means korzysta z odległości euklidesowej, inicjalizacji k-means++, 20 startów, algorytmu Lloyda, limitu 300 iteracji, tolerancji 0,0001 i ziarna 42. Do kontroli użyłem też ziaren 7, 21 i 99. Profile numeruję według mediany udziału budownictwa malejąco w A, mediany tempa rosnąco w B i mediany gęstości rosnąco w C.

- `make test-segmenty` sprawdza [zapisane przypisania i przykład Karpacza](tests/test_wydanie_segmentow.py) bez dopasowania modeli.
- [Testy pełnej analizy](tests/test_segmentacja.py) obejmują również ponowne dopasowanie, kontrolę okien czasowych i błędy regresji.
- [Skrypt badanie.py](src/badanie.py) odtwarza wszystkie trzy podziały bez notebooków. Poniższe polecenie uruchamia K-Means ponownie w [środowisku projektu](../../../requirements.txt). Do obejrzenia wyników nie trzeba go wykonywać.

```bash
docker compose exec -T jupyter python 02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/src/badanie.py
```

Katalog wyników w JupyterLab jest dostępny tylko do odczytu. Skrypt porównuje istniejącą tabelę bajt po bajcie i zgłasza rozbieżność. Suma SHA-256 wydania wynosi `c4c8a7d8a7b9d0d934be01f977677c017ceb97da300345ed9f75f41ca2f38395`.

## Od opisu do prognozy

[Analiza błędów regresji](src/opis_segmentow.py) pokazuje niedoszacowanie we wszystkich 41 gminach A3. Średni błąd bezwzględny wynosi 78,06 JDG na 1000 mieszkańców, a po pominięciu czterech gmin nadmorskich 62,16. To wynik opisowy dla 2024 r.

W [prognozie nowych rejestracji P002](../../../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) sprawdzamy osobno, czy odległości od centroidów branżowych pomagają w przewidywaniu przyszłości. Gotowej tabeli z 2024 r. nie przenosimy do wcześniejszych lat. Przy każdym podziale czasowym korzystamy tylko z danych dostępnych dla danego treningu. Notebook 04 pokazuje na danych z 2023 r., jak przypisać nowe gminy do wcześniej wyznaczonych grup.
