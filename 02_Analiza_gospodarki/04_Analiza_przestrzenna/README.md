# 04. Analiza przestrzenna

[Mapa analizy gospodarki](../README.md) · [Plan dla JDG](01_JDG/README.md) · **Koncepcja poza analizami wersji 1.0**

Analiza przestrzenna bada, gdzie występuje zjawisko i jak jego natężenie zależy od położenia. Chcę odróżnić różnice między regionami od zróżnicowania wewnątrz jednego regionu. Wynik dla całego powiatu może przesłonić sytuację małych gmin.

## Pytania i hipotezy do sprawdzenia

| Pytanie | Przykładowa hipoteza |
|---|---|
| Czy podobna średnia regionalna oznacza podobne warunki lokalne? | Województwa o zbliżonych średnich różnią się rozstępem międzykwartylowym wskaźników gminnych. |
| Czy ranking obszarów zależy od miary? | Kolejność powiatów według liczby podmiotów na km² różni się od kolejności według liczby na 1000 mieszkańców. |

## Jak pokażę znaczenie miejsca

Wskaźnik na km² opisuje zagęszczenie na powierzchni, a wskaźnik na mieszkańca odnosi skalę działalności do liczby ludzi. Porównam kwartyle i rangi. Najpierw wystarczą wykresy pudełkowe dla regionów. Po uzyskaniu geometrii granic można na mapie pokolorować gminy według natężenia zjawiska, oddzielnie oznaczając braki.

K-średnich może wskazać podobne profile regionalne. Do stwierdzenia, czy podobne gminy sąsiadują, potrzebuję jeszcze informacji o granicach. Sam kod administracyjny nie mierzy odległości.

Wyniki mogłyby pomóc w wyborze terenów do dalszego badania dostępności usług. Rozszerzenie o czas dojazdu pozwoliłoby sprawdzić, czy granice administracyjne odpowiadają rzeczywistym obszarom obsługi.

## Inne populacje

Dla spółek z [KRS](../../01_Dane/03_KRS/README.md) siedziba może być odległa od miejsc świadczenia usług. Porównałbym rozkład siedzib z rozkładem JDG osobno dla każdej populacji. Do badania sąsiedztwa potrzebna będzie zgodna rocznikowo warstwa [PRG](../../01_Dane/09_PRG/README.md).
