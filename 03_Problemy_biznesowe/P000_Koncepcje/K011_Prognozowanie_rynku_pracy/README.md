# K011 · Prognozowanie rynku pracy

[Bank koncepcji](../README.md) · **Częściowo z GUS**

**Decyzja.** Urząd pracy rozważa liczbę miejsc na szkoleniach. Jak może zmienić się liczba zarejestrowanych bezrobotnych? Dla jakich zawodów pracodawcy poszukują pracowników?

**Dane.** Z GUS BDL mogę wykorzystać `bezrobotni`, `wiek_prod` i `pracujacy_grudzien`. Ostatni szereg zaczyna się w 2022 r. Do badania konkretnych zawodów potrzebne byłyby np. historyczne oferty ePracy i informacje o liczbie miejsc.

**Podejście i ryzyko.** Porównam ostatni dostępny stan z regresją liniową dla kolejnego roku. Osobno ocenię liczebności i błąd względem populacji. Rejestr bezrobotnych nie obejmuje całej podaży pracy. Ponawiane oferty mogą zawyżać obraz popytu.

Powiązane pomysły i problemy — [K002](../K002_Prognozowanie_rozwoju_branz/README.md) · [K014](../K014_Identyfikacja_potencjalu_inwestycyjnego_gmin/README.md)

**Przykład sprawdzenia pomysłu.** Sprawdziłbym, czy po uwzględnieniu sezonowości liczba nowych ofert wnosi informację ponad historię bezrobocia. Wymaga to porównywalnych okresów pomiaru.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [ePraca](../../../01_Dane/06_ePraca/README.md)
