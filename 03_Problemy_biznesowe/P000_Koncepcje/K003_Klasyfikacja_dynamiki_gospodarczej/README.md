# K003 · Klasyfikacja dynamiki gospodarczej

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Samorząd regionalny mógłby kierować różne formy wsparcia do gmin z wyraźnym wzrostem, stabilizacją lub spadkiem liczby przedsiębiorców. Które gminy mogą zmienić kategorię? Jak duża zmiana uzasadnia osobną interwencję?

**Dane.** W GUS BDL są `przedsiebiorcy`, `zmiana_stanu`, `ludnosc` i `rodzaj`. Zmianę między kolejnymi latami mogę wyrazić w osobach i procentach.

**Podejście i ryzyko.** Pasmo stabilizacji uzgodnię przed oceną, uwzględniając małe liczebności. Porównam drzewo klasyfikacyjne z wieloklasową regresją logistyczną i obejrzę macierz pomyłek. Zbyt wąskie pasmo może zamienić drobne wahania w liczne alarmy. W P003 każdy spadek jest zdarzeniem do przewidzenia. Tutaj liczy się również jego skala.

Powiązane pomysły i problemy — [P003](../../P003_Ryzyko_spadku_liczby_JDG/README.md) · [P001](../../P001_Prognozowanie_zmiany_liczby_JDG/README.md)

**Przykład sprawdzenia pomysłu.** W odróżnieniu od P003 próg istotnej zmiany trzeba uzgodnić z odbiorcą dla obu kierunków. W macierzy pomyłek sprawdzę, ile spadków pomylono ze stabilizacją.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
