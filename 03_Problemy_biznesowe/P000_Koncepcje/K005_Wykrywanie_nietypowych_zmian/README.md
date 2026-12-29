# K005 · Wykrywanie nietypowych zmian

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Analityk urzędu chce ułożyć kolejność ręcznej kontroli zmian w rejestrze. Gdzie stan zmienił się wyjątkowo silnie mimo niewielkiego salda wpisów? Czy w tym samym czasie zmieniła się powierzchnia gminy?

**Dane.** GUS BDL zawiera `zmiana_stanu`, `saldo_rejestracji`, `roznica_stan_saldo` i `powierzchnia_ha`. Pozwala wskazać nietypowe pary lat.

**Podejście i ryzyko.** Porównam regułę kwartylową w grupach podobnych gmin z metodą Isolation Forest (**rozszerzenie**). Ta metoda szuka obserwacji, które łatwo oddzielić od reszty za pomocą kilku losowych podziałów. Odbiorcy pokażę historię wskaźnika i powód wskazania. Bez potwierdzonych przypadków nie znam trafności alarmów. Ustalenie przyczyny zmiany granic wymagałoby dodatkowo historii TERYT i PRG.

Powiązane pomysły i problemy — [K004](../K004_Benchmarking_gospodarczy_gmin/README.md) · [P003](../../P003_Ryzyko_spadku_liczby_JDG/README.md)

**Przykład sprawdzenia pomysłu.** Zmianę względem mediany poprzednich lat zestawiłbym z liczbą wpisów i historią granic. O użyteczności listy powie odsetek wskazań potwierdzonych podczas przeglądu.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [TERYT](../../../01_Dane/08_TERYT/README.md)
