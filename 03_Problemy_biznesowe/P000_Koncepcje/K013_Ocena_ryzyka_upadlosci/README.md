# K013 · Ocena ryzyka upadłości

[Bank koncepcji](../README.md) · **Potrzebne dodatkowe źródła**

**Decyzja.** Zespół analiz kontrahentów chce ustalić kolejność przeglądu dokumentów. Czy w ustalonym okresie po dacie oceny pojawi się potwierdzone zdarzenie upadłościowe? Jak często alarm okaże się fałszywy?

**Dane.** Potrzebuję historii zdarzeń z KRZ, identyfikatorów podmiotów, dat udostępnienia sprawozdań i danych finansowych, np. z dokumentów spółek w KRS. Trzeba ustalić również grupę obserwowanych firm bez zdarzenia. Gminne wyrejestrowania REGON nie są etykietą upadłości.

**Jak sprawdzić pomysł.** Wyniki regresji logistycznej i lasu losowego porównam z częstością zdarzenia w danej branży. Przy podziale danych uwzględnię czas i tożsamość podmiotów. Wykorzystam tylko dokumenty opublikowane do dnia oceny. Sprawdzę liczbę przeoczonych zdarzeń oraz fałszywych alarmów. Firmy z niepełnym okresem obserwacji wymagają osobnego oznaczenia. Wynik służyłby do ustalenia kolejności ręcznej weryfikacji.

**Powiązania** · [K001](../K001_Prognozowanie_wyrejestrowan_JDG/README.md) · [K012](../K012_Analiza_relacji_gospodarczych/README.md)

**Źródła** · [KRS](../../../01_Dane/03_KRS/README.md) · [KRZ](../../../01_Dane/07_KRZ/README.md)
