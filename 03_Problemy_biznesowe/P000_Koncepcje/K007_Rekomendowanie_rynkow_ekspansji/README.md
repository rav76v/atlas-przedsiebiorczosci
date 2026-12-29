# K007 · Rekomendowanie rynków ekspansji

[Bank koncepcji](../README.md) · **Częściowo z GUS**

**Decyzja.** Dostawca usług dla firm szuka kilku gmin do pilotażu sprzedaży. Gdzie rośnie liczba potencjalnych klientów? Jak zmieniłaby się lista lokalizacji po uwzględnieniu kosztu dojazdu?

**Dane.** W GUS BDL mam `przedsiebiorcy`, `rejestracje`, `stan_*` i `ludnosc`. Brakuje historii skuteczności ofert, marży i kosztu obsługi z systemu sprzedaży oraz danych o czasie dojazdu.

**Podejście i ryzyko.** Najpierw porównam rankingi oparte na wielkości rynku i dynamice wpisów. Po uzyskaniu historii sprzedaży można rozważyć regresję spodziewanego wyniku. Dotychczasowy wybór terenów przez handlowców może zniekształcać ocenę nowych lokalizacji.

Powiązane pomysły i problemy — [K006](../K006_Identyfikacja_luk_branzowych/README.md) · [K014](../K014_Identyfikacja_potencjalu_inwestycyjnego_gmin/README.md) · [P002](../../P002_Prognozowanie_nowych_rejestracji_JDG/README.md)

**Przykład sprawdzenia pomysłu.** Porównałbym ranking zbudowany z dynamiki rejestracji i liczby mieszkańców z rankingiem po dodaniu dostępności sąsiednich rynków. Trafność wymaga danych o wynikach działalności.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [CEIDG](../../../01_Dane/02_CEIDG/README.md) · [PRG](../../../01_Dane/09_PRG/README.md)
