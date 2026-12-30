# K003 · Klasyfikacja dynamiki gospodarczej

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Samorząd regionalny mógłby kierować różne formy wsparcia do gmin z wyraźnym wzrostem, stabilizacją lub spadkiem liczby przedsiębiorców. Które gminy mogą zmienić kategorię? Jak duża zmiana uzasadnia osobną interwencję?

**Dane.** W GUS BDL są `przedsiebiorcy`, `zmiana_stanu`, `ludnosc` i `rodzaj`. Zmianę między kolejnymi latami mogę wyrazić w osobach i procentach.

**Jak sprawdzić pomysł.** W P003 liczy się każdy spadek. Tutaj przed oceną uzgodnię z samorządem, jak duże wahania w obu kierunkach uznajemy za stabilizację. W małej gminie już kilka wpisów może oznaczać dużą zmianę procentową. Porównam drzewo klasyfikacyjne z wieloklasową regresją logistyczną. W macierzy pomyłek sprawdzę m.in., ile wyraźnych spadków model uznał za stabilizację.

**Powiązania** · [P003](../../P003_Ryzyko_spadku_liczby_JDG/README.md) · [P001](../../P001_Prognozowanie_zmiany_liczby_JDG/README.md)

**Źródła** · [GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
