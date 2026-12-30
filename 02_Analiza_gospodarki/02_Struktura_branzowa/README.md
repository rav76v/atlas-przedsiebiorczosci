# 02. Struktura branżowa

[Analiza gospodarki](../README.md) · [Dane i wyniki dla JDG](01_JDG/README.md)

**Krynica Morska i Nowe Miasteczko miały pod koniec 2024 r. po 401 przedsiębiorców.** Wyobraźmy sobie, że chcemy zorganizować szkolenie z wyceny robót budowlanych. Czy w obu gminach mamy podobną liczbę potencjalnych uczestników?

| Gmina | Ogółem | Budownictwo | Zakwaterowanie i gastronomia |
|---|---:|---:|---:|
| Krynica Morska | 401 | 17 | 231 |
| Nowe Miasteczko | 401 | 187 | 4 |

W Nowym Miasteczku liczba wpisów w budownictwie była **11 razy większa** niż w Krynicy Morskiej. Taka informacja pomaga wybrać miejsce, w którym warto zacząć rozmowy o szkoleniu. Nadal musielibyśmy sprawdzić, ilu przedsiębiorców prowadzi obecnie działalność i ilu chciałoby wziąć w nim udział.

Te dwie gminy wybrałem celowo, żeby pokazać szczególnie dużą różnicę. W [analizie lokalnej](01_JDG/notebooks/02_Struktura_branzowa_gmin.ipynb) można zobaczyć, jak znalazłem tę parę i jak na jej tle wypadają pozostałe cztery gminy z taką samą liczbą przedsiębiorców.

## Od liczby przedsiębiorców do profilu gminy

W [charakterystyce populacji](../01_Charakterystyka_populacji/README.md) sprawdzaliśmy m.in., ilu przedsiębiorców przypada na 1000 mieszkańców. Teraz przyglądamy się temu, **czym ci przedsiębiorcy się zajmują**. Dla każdej gminy obliczamy udział każdej z 19 grup branżowych w ogólnej liczbie zarejestrowanych przedsiębiorców.

Liczebność przydaje się przy szacowaniu grupy odbiorców. Udział ułatwia porównanie gmin różnej wielkości. Przykładowo 50 osób w budownictwie to jedna czwarta spośród 200 przedsiębiorców, ale tylko 5% spośród 1000.

## Dwie hipotezy sprawdzone na danych z 2024 r.

| Hipoteza | Wynik |
|---|---|
| W Polsce udział budownictwa w nowych rejestracjach jest wyższy niż wśród przedsiębiorców zarejestrowanych na koniec roku. | 19,83% wobec 16,85%. Różnica wynosi 2,98 punktu procentowego. |
| Mediana udziału budownictwa jest wyższa w gminach wiejskich niż w miejskich. | 25,59% wobec 15,33%. Różnica wynosi 10,26 punktu procentowego. |

Obie hipotezy znajdują potwierdzenie w tym roczniku. Pierwsze porównanie dotyczy całej Polski, drugie daje każdej gminie taką samą wagę. W [analizie krajowej](01_JDG/notebooks/01_Struktura_branzowa_Polski.ipynb) widać, dlaczego te dwa sposoby liczenia wskazują różne branże jako największe.

## Zakres analizy

W tej wersji Atlasu badam osoby fizyczne prowadzące działalność gospodarczą według rejestru REGON. Wpisy obejmują również działalności zawieszone. Każda osoba ma tę samą wagę, niezależnie od przychodów i liczby pracowników. Wyników nie można więc przenosić na całą lokalną gospodarkę.

W kolejnym rozdziale, [Dynamika gospodarcza](../03_Dynamika_gospodarcza/README.md), przechodzimy od porównania gmin w jednym roku do zmian zachodzących w czasie.
