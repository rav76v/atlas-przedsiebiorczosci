# 01. Charakterystyka populacji

[Mapa analizy gospodarki](../README.md) · [Analiza JDG](01_JDG/README.md) · [Notebook z wynikami](01_JDG/notebooks/01_Charakterystyka_populacji_JDG.ipynb) · Zakres **podstawowy**

Dla kogo liczba „typowa” ma być typowa? W charakterystyce populacji ustalam, jakie jednostki obejmuję badaniem, ile ich jest i jak rozkłada się badana cecha. Chcę odróżnić skalę lokalnego rynku od częstości występowania działalności wśród mieszkańców. Duży ośrodek może mieć wiele podmiotów i przeciętny wynik w przeliczeniu na ludność.

## Pytania i hipotezy do sprawdzenia

| Pytanie | Przykładowa hipoteza |
|---|---|
| Czy kilka dużych ośrodków zmienia obraz przeciętnej gminy? | Średnia liczba podmiotów w gminie przewyższa medianę. |
| Czy różnice między rodzajami gmin pozostają po uwzględnieniu liczby mieszkańców? | Mediana wskaźnika na 1000 mieszkańców jest wyższa w gminach miejskich niż w wiejskich. |

## Co pokazał przekrój z 2024 r.

Wśród 2477 gmin średnia liczba przedsiębiorców wyniosła 1517,02, a mediana 558. Mediany JDG na 1000 mieszkańców to 93,42 w gminach miejskich i 72,29 w wiejskich. Oba przypuszczenia zgadzają się z opisem tego rocznika. Rozkłady częściowo się pokrywają. Rodzaj gminy nie przesądza o wyniku konkretnej jednostki.

## Jak opisuję zróżnicowanie

Zaczynam od liczebności grup, średniej i mediany. Mediana dzieli uporządkowane wyniki na połowy. Rozstęp międzykwartylowy (IQR) pokazuje rozpiętość środkowej połowy wyników. Histogram pokazuje kształt rozkładu, a wykres pudełkowy ułatwia porównanie grup. Zaznaczony punkt skrajny jest powodem do sprawdzenia danych.

Jeśli sam podział administracyjny okaże się zbyt ogólny, mogę użyć k-średnich do poszukania grup o podobnej liczbie ludności i gęstości zaludnienia. Taki opis pomoże samorządowi wybrać porównywalne gminy. Liczba podmiotów nie mierzy ich obrotów. W przyszłości osobne charakterystyki dla różnych form prawnych i klas zatrudnienia pozwolą ocenić także wielkość podmiotów.
