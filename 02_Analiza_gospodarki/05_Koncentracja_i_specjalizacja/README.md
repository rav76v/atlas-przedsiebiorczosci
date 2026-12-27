# 05. Koncentracja i specjalizacja

[Mapa analizy gospodarki](../README.md) · [Wyniki JDG](01_JDG/README.md) · Zakres **podstawowy**

Koncentracja opisuje, jak duża część działalności skupia się w niewielu branżach. Dywersyfikacja oznacza rozłożenie jej na wiele grup. Specjalizacja mówi, czy wybrana branża ma lokalnie większy udział niż w obszarze odniesienia. Nawet mała lokalnie branża może wyróżniać gminę, jeśli w kraju jest jeszcze rzadsza.

## Jak odróżniam te zjawiska

W [notebooku](01_JDG/notebooks/01_Koncentracja_i_specjalizacja_JDG.ipynb) zaczynam od czterech fikcyjnych branż, następnie przechodzę do 19 grup PKD w gminach. Trzy miary traktuję jako rozszerzenie metod z kursu.

| Pytanie | Miara i interpretacja |
|---|---|
| Ile osób obejmują trzy największe branże? | CR3 to suma ich udziałów w procentach. Nie pokazuje podziału między nimi. |
| Czy udziały są wyrównane? | HHI uwzględnia wszystkie grupy, a przez podnoszenie do kwadratu mocniej reaguje na duże udziały. |
| Czy konkretna branża wyróżnia gminę? | LQ porównuje jej udział z udziałem w Polsce. Wysoki wynik warto odczytywać razem z liczbą osób. |

## Ocena hipotez

- **W najmniejszych populacjach udział największej branży jest bardziej zróżnicowany.** Dane z 2024 r. wspierają tę hipotezę. Rozstęp kwartylowy udziału lidera wynosi 7,27 p.p. w najmniejszej grupie i 5,19 p.p. w największej.
- **Lider liczebności i najwyższe LQ mogą wskazywać różne branże.** Wśród 2451 gmin bez remisów zdarzyło się to w 2189.
- **Większa dywersyfikacja poprzedza stabilniejsze tempo zmian.** Widzę taką zależność w całej próbie. Wśród gmin podobnego rodzaju i wielkości wyniki są słabsze i mają różne znaki. Na podstawie trzech rocznych temp nie przypisuję rozkładowi branż działania ochronnego.

Badam strukturę wpisów w REGON. Nie mam tu miar siły rynkowej firm. Dalsze porównanie koncentracji według zatrudnienia lub sprzedaży wymagałoby nowych danych.
