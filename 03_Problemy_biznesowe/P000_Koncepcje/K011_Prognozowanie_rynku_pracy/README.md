# K011 · Prognozowanie rynku pracy

[Bank koncepcji](../README.md) · **Częściowo z GUS**

**Decyzja.** Urząd pracy rozważa liczbę miejsc na szkoleniach. Jak może zmienić się liczba zarejestrowanych bezrobotnych? Dla jakich zawodów pracodawcy poszukują pracowników?

**Dane.** Z GUS BDL mogę wykorzystać `bezrobotni`, `wiek_prod` i `pracujacy_grudzien`. Ostatni szereg zaczyna się w 2022 r. Do badania konkretnych zawodów potrzebne byłyby np. historyczne oferty ePracy i informacje o liczbie miejsc.

**Jak sprawdzić pomysł.** Dla liczby zarejestrowanych bezrobotnych porównam regresję liniową z powtórzeniem ostatniego dostępnego stanu. Do analizy sezonowości potrzebne byłyby porównywalne dane miesięczne lub kwartalne. W zestawieniu ofert według zawodów trzeba oddzielić ponowne publikacje od nowych miejsc pracy. Rejestr bezrobotnych obejmuje tylko część osób poszukujących pracy.

**Powiązania** · [K002](../K002_Prognozowanie_rozwoju_branz/README.md) · [K014](../K014_Identyfikacja_potencjalu_inwestycyjnego_gmin/README.md)

**Źródła** · [GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [ePraca](../../../01_Dane/06_ePraca/README.md)
