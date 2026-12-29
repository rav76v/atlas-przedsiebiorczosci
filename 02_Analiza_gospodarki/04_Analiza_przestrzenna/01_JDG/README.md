# JDG · Analiza przestrzenna

[Wprowadzenie](../README.md) · [Populacja i wspólne reguły](../../README.md) · [Słownik BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**Plan analizy.** Mając panel, mógłbym dla 2024 r. porównać gminy wewnątrz województw i zagregować je do powiatów. Czy różnice między powiatami pozostają widoczne po rozdzieleniu rodzajów gmin?

**Kolumny.** `woj_kod`, `wojewodztwo`, `powiat_kod`, `powiat`, `rodzaj`, `przedsiebiorcy`, `ludnosc`, `powierzchnia_ha`.

## Co da się zrobić bez mapy

- Zachowam tekstowe kody i sprawdzę zgodność prefiksów. Połączę w grupy wyłącznie całe gminy z jednego rocznika. W tabeli pokażę liczbę gmin i kompletność składowych.
- Zaproponuję `N_na_km2 = 100 × N / powierzchnia_ha`. Przelicznik wynika z tego, że 1 km² ma 100 ha. Dla powiatu policzę `100 × suma(N) / suma(powierzchnia_ha)`. Dla tych samych gmin porównam `1000 × suma(N) / suma(L)`.
- Zestawię rangi obu miar i rozkłady gminne w regionach. W razie potrzeby k-średnich pozwoliłoby grupować powiaty według wystandaryzowanych wskaźników. Nie użyję numerów TERC jako liczb opisujących położenie.

**Ograniczenia.** Powierzchnia obejmuje również miejsca niezamieszkane. Miasto na prawach powiatu może tworzyć jedną obserwację, więc nie da się opisać w nim zróżnicowania między gminami.

**Dopiero po pozyskaniu dodatkowych danych** można sporządzić mapę granic zgodną z rocznikiem i sprawdzić sąsiedztwo. Potrzebne byłyby geometrie, np. z PRG, oraz kontrola dopasowania kodów i dat. Panel ich nie zawiera.
