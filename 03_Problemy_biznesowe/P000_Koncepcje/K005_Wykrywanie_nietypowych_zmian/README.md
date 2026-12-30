# K005 · Wykrywanie nietypowych zmian

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Analityk urzędu chce ułożyć kolejność ręcznej kontroli zmian w rejestrze. Gdzie stan zmienił się wyjątkowo silnie mimo niewielkiego salda wpisów? Czy w tym samym czasie zmieniła się powierzchnia gminy?

**Dane.** GUS BDL zawiera `zmiana_stanu`, `saldo_rejestracji`, `roznica_stan_saldo` i `powierzchnia_ha`. Pozwala wskazać nietypowe pary lat.

**Jak sprawdzić pomysł.** Wśród podobnych gmin wytypuję duże rozbieżności między zmianą stanu a saldem rejestracji za pomocą reguły kwartylowej. Przy każdej gminie pokażę historię wskaźnika i powód wskazania. Dopiero po ręcznej weryfikacji będzie można ocenić trafność listy i porównać ją z wynikami algorytmu Isolation Forest (**rozszerzenie**). Algorytm ten wyszukuje obserwacje, które można oddzielić od pozostałych za pomocą niewielu losowych podziałów. Do sprawdzenia zmian granic przydadzą się dane TERYT i PRG.

**Powiązania** · [K004](../K004_Benchmarking_gospodarczy_gmin/README.md) · [P003](../../P003_Ryzyko_spadku_liczby_JDG/README.md) · [Plan analizy anomalii](../../../02_Analiza_gospodarki/08_Anomalie_i_stabilnosc/01_JDG/README.md)

**Źródła** · [GUS BDL](../../../01_Dane/01_GUS_BDL/README.md) · [TERYT](../../../01_Dane/08_TERYT/README.md) · [PRG](../../../01_Dane/09_PRG/README.md)
