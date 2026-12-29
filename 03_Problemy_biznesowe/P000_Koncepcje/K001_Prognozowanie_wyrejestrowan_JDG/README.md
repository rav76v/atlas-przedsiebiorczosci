# K001 · Prognozowanie wyrejestrowań JDG

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Lokalny punkt wsparcia przedsiębiorców chciałby oszacować liczbę wyrejestrowań osób fizycznych w następnym roku. W których gminach zaplanować więcej konsultacji? Gdzie wzrost liczby zdarzeń wynika głównie z dużej populacji wpisów?

**Dane.** W GUS BDL mam `wyrejestrowania`, `przedsiebiorcy`, `rejestracje` i `ludnosc`. Na poziomie gminy mogę porównać liczbę zdarzeń i liczbę na 100 osób ze stanu poprzedniego roku.

**Podejście i ryzyko.** Porównam ostatnią dostępną liczbę z regresją liniową i lasem losowym. Sprawdzę błąd w małych gminach. Wyrejestrowanie może mieć wiele przyczyn. Nie świadczy automatycznie o upadłości, a zawieszenie działalności nie jest wyrejestrowaniem.

Powiązane pomysły i problemy — [P002](../../P002_Prognozowanie_nowych_rejestracji_JDG/README.md) · [P001](../../P001_Prognozowanie_zmiany_liczby_JDG/README.md) · [K013](../K013_Ocena_ryzyka_upadlosci/README.md)

**Przykład sprawdzenia pomysłu.** Porównałbym średnią wyrejestrowań z trzech lat z modelem uwzględniającym wielkość lokalnego rejestru. Błąd warto podać w liczbie wpisów.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
