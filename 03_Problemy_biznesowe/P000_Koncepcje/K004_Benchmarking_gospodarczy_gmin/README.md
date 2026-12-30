# K004 · Benchmarking gospodarczy gmin

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Urząd gminy chce wybrać porównywalne samorządy do wymiany doświadczeń. Które gminy mają podobną liczbę mieszkańców, strukturę wieku i gęstość zaludnienia? Jak na ich tle wypada liczba przedsiębiorców na 1000 mieszkańców?

**Dane.** GUS BDL dostarcza `rodzaj`, `ludnosc`, `wiek_prod`, `powierzchnia_ha` i `przedsiebiorcy`.

**Jak sprawdzić pomysł.** Wykorzystam sposób wyszukiwania podobnych gmin z obszaru 07. Tym razem ograniczę wybór do gmin tego samego rodzaju i dobiorę sąsiadów na podstawie przeskalowanych cech ludnościowych. Liczbę JDG na 1000 mieszkańców porównam dopiero po doborze grupy, żeby nie wymusić podobnego wyniku z góry. Sprawdzę, czy po zmianie liczby sąsiadów gmina nadal wypada powyżej lub poniżej ich mediany.

**Powiązania** · [K006](../K006_Identyfikacja_luk_branzowych/README.md) · [K014](../K014_Identyfikacja_potencjalu_inwestycyjnego_gmin/README.md) · [Wyszukiwarka podobnych gmin](../../../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb)

**Źródła** · [GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
