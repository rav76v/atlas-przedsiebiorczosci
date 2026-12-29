# K013 · Ocena ryzyka upadłości

[Bank koncepcji](../README.md) · **Potrzebne dodatkowe źródła**

**Decyzja.** Zespół analiz kontrahentów chce ustalić kolejność przeglądu dokumentów. Czy w ustalonym okresie po dacie oceny pojawi się potwierdzone zdarzenie upadłościowe? Jak często alarm okaże się fałszywy?

**Dane.** Potrzebuję historii zdarzeń z KRZ, identyfikatorów podmiotów, dat udostępnienia sprawozdań i danych finansowych, np. z dokumentów spółek w KRS. Trzeba ustalić również grupę obserwowanych firm bez zdarzenia. Gminne wyrejestrowania REGON nie są etykietą upadłości.

**Podejście i ryzyko.** Rozważę regresję logistyczną i las losowy z podziałem po czasie i podmiocie. Rzadkie zdarzenia, opóźnienia publikacji oraz niepełny okres obserwacji mogą zafałszować ocenę. Wynik miałby wspierać ręczną weryfikację.

Powiązane pomysły i problemy — [K001](../K001_Prognozowanie_wyrejestrowan_JDG/README.md) · [K012](../K012_Analiza_relacji_gospodarczych/README.md)

**Przykład sprawdzenia pomysłu.** Punktem odniesienia może być częstość zdefiniowanego zdarzenia w danej branży. Trzeba uwzględnić opóźnienie publikacji i sprawdzić liczbę błędnych ostrzeżeń.

[KRS](../../../01_Dane/03_KRS/README.md) · [KRZ](../../../01_Dane/07_KRZ/README.md)
