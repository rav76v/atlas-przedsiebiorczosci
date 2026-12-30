# K001 · Prognozowanie wyrejestrowań JDG

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Lokalny punkt wsparcia przedsiębiorców chciałby oszacować liczbę wyrejestrowań osób fizycznych w następnym roku. W których gminach zaplanować więcej konsultacji? Czy tam, gdzie jest najwięcej wyrejestrowań, wysoki jest też ich odsetek?

**Dane.** W panelu GUS BDL są kolumny `wyrejestrowania`, `przedsiebiorcy`, `rejestracje` i `ludnosc`. Oprócz liczby zdarzeń można porównać liczbę wyrejestrowań na 100 przedsiębiorców z końca poprzedniego roku.

**Jak sprawdzić pomysł.** Najpierw przyjmę dwie proste prognozy. W pierwszej powtórzę ostatnią dostępną liczbę wyrejestrowań, a w drugiej obliczę średnią z trzech lat. Sprawdzę, czy regresja liniowa lub las losowy dają dokładniejsze wyniki. Błąd podam w liczbie wpisów, osobno dla małych gmin. Zawieszenie działalności nie jest wyrejestrowaniem, a wyrejestrowanie nie przesądza o upadłości.

**Powiązania** · [P002](../../P002_Prognozowanie_nowych_rejestracji_JDG/README.md) · [P001](../../P001_Prognozowanie_zmiany_liczby_JDG/README.md) · [K013](../K013_Ocena_ryzyka_upadlosci/README.md)

**Źródła** · [GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
