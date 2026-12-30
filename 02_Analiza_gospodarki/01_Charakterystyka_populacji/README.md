# 01. Charakterystyka populacji

[Mapa analiz](../README.md) · [Wyniki dla JDG](01_JDG/README.md) · [Notebook z obliczeniami](01_JDG/notebooks/01_Charakterystyka_populacji_JDG.ipynb)

W mieście Bolesławiec na koniec 2024 r. figurowało w rejestrze 3492 przedsiębiorców. W sąsiedniej gminie wiejskiej o tej samej nazwie było ich 1639. Która z tych gmin ma więcej przedsiębiorców w przeliczeniu na mieszkańców?

| Bolesławiec w woj. dolnośląskim | Przedsiębiorcy | Mieszkańcy | JDG na 1000 mieszkańców |
|---|---:|---:|---:|
| Gmina miejska | 3492 | 36 795 | 94,90 |
| Gmina wiejska | 1639 | 15 359 | 106,71 |

Kolejność się odwraca. Jeśli interesuje nas liczba potencjalnych klientów biura rachunkowego, przydatna będzie liczba zarejestrowanych przedsiębiorców. Jeśli chcemy porównać gminy różnych rozmiarów, warto uwzględnić liczbę mieszkańców. Żadna z tych miar nie powie nam jeszcze, ilu przedsiębiorców szuka nowego księgowego.

## Kogo obejmuje badanie

W pierwszej wersji Atlasu opisujemy osoby fizyczne prowadzące działalność gospodarczą według statystyk REGON. W tabeli obserwujemy **gminy**, dla których znamy liczbę takich osób na koniec roku. Dzięki temu możemy porównywać lokalne rynki. Nie znamy wieku, przychodów ani historii poszczególnych przedsiębiorców.

Zaczynamy od sprawdzenia liczby gmin w trzynastu rocznikach 2012–2024. Następnie przyglądamy się wszystkim **2477 gminom z 2024 r.** Każda wchodzi do tego porównania tylko raz.

## Dwie hipotezy i wyniki

| Hipoteza | Wynik w 2024 r. |
|---|---|
| Średnia liczba przedsiębiorców w gminie jest wyższa od mediany. | Średnia wyniosła **1517,02**, a mediana **558**. Duże ośrodki wyraźnie podnoszą średnią. |
| Mediana liczby JDG na 1000 mieszkańców w gminach miejskich jest wyższa niż w wiejskich. | W gminach miejskich wyniosła **93,42**, w miejsko-wiejskich **79,06**, a w wiejskich **72,29**. |

Obie hipotezy opisowe są zgodne z wynikami za ten rok. Przykład Bolesławca pokazuje, dlaczego wynik dla grupy nie przesądza o kolejności dwóch konkretnych gmin.

## Jak czytać wykresy

- **Histogram** pokazuje, ile gmin mieści się w kolejnych przedziałach. Przy liczbie przedsiębiorców używamy osi logarytmicznej, żeby na jednym wykresie zmieścić małe gminy i największe miasta.
- **Wykres pudełkowy** pozwala porównać mediany oraz przedziały obejmujące środkową połowę wyników. Gdy pudełka na siebie zachodzą, widać, że różne rodzaje gmin mogą mieć podobne wyniki.
- **Punkty poza wąsami wykresu** wskazują gminy, którym warto przyjrzeć się bliżej. W badaniu zachowujemy je w zbiorze.

## Kolejny krok

Nawet dwie gminy z identyczną liczbą przedsiębiorców mogą mieć zupełnie inne lokalne rynki. W [analizie struktury branżowej](../02_Struktura_branzowa/01_JDG/README.md) porównujemy m.in. sześć gmin, w których na koniec roku figurowało w rejestrze po 401 osób.

W przyszłości podobną charakterystykę można przygotować dla spółek i innych podmiotów. Wymaga to osobnej definicji badanej populacji i ustalenia, jak przypisać działalność do gminy, gdy siedziba i miejsca prowadzenia działalności leżą w różnych miejscowościach.
