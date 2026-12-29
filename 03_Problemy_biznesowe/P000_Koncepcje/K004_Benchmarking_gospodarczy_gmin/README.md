# K004 · Benchmarking gospodarczy gmin

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Urząd gminy chce wybrać porównywalne samorządy do wymiany doświadczeń. Które gminy mają podobną liczbę mieszkańców, strukturę wieku i gęstość zaludnienia? Jak na ich tle wypada liczba przedsiębiorców na 1000 mieszkańców?

**Dane.** GUS BDL dostarcza `rodzaj`, `ludnosc`, `wiek_prod`, `powierzchnia_ha` i `przedsiebiorcy`.

**Podejście i ryzyko.** Po ograniczeniu do tego samego rodzaju gminy dobiorę najbliższych sąsiadów na podstawie przeskalowanych cech otoczenia. Porównam wskaźnik z medianą i kwartylami sąsiadów. Oceniany wskaźnik wyłączę z doboru, bo inaczej z góry ograniczę widoczne różnice. Wynik może zależeć od zestawu cech i liczby sąsiadów.

Powiązane pomysły i problemy — [K006](../K006_Identyfikacja_luk_branzowych/README.md) · [K014](../K014_Identyfikacja_potencjalu_inwestycyjnego_gmin/README.md)

**Przykład sprawdzenia pomysłu.** Dobra grupa porównawcza powinna pozostać podobna także po usunięciu najbardziej nietypowej gminy. Można to sprawdzić na profilach branżowych i ludności.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
