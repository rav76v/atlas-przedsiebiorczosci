# K006 · Identyfikacja luk branżowych

[Bank koncepcji](../README.md) · **Częściowo z GUS**

**Decyzja.** Przedsiębiorca rozważający otwarcie punktu usługowego chce wybrać miejsca do badania popytu. Gdzie branża jest słabiej reprezentowana niż w podobnych gminach? Czy różnica utrzymuje się przez kilka lat?

**Dane.** Z GUS BDL wykorzystam `stan_*`, `ludnosc` i `rodzaj`. Do potwierdzenia luki rynkowej potrzebowałbym lokalizacji placówek, informacji o dojazdach i zakupach, np. z badań ankietowych i danych sprzedażowych.

**Podejście i ryzyko.** Obliczę różnicę liczby wpisów branży na 1000 mieszkańców względem mediany najbliższych sąsiadów. Niski wynik może wynikać z obsługi klientów w sąsiednim mieście. Adres rejestracji nie określa zasięgu usług.

Powiązane pomysły i problemy — [K004](../K004_Benchmarking_gospodarczy_gmin/README.md) · [K002](../K002_Prognozowanie_rozwoju_branz/README.md) · [K007](../K007_Rekomendowanie_rynkow_ekspansji/README.md)

**Przykład sprawdzenia pomysłu.** Niski iloraz lokalizacji LQ w porównywalnych gminach uzasadnia rozmowę z mieszkańcami. Popyt trzeba potwierdzić np. obserwacją zakupów poza gminą.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [CEIDG](../../../01_Dane/02_CEIDG/README.md)
