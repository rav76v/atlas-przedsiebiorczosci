# JDG · Anomalie i stabilność

[Wprowadzenie](../README.md) · [Populacja i wspólne reguły](../../README.md) · [Słownik BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**Plan analizy.** Dla porównywalnych par lat od 2013 do 2024 chciałbym rozpoznać nietypowe różnice między zmianą stanu a saldem rejestracji. Czy towarzyszy im zmiana powierzchni? Jak często po skoku wskaźnik wraca do wcześniejszego zakresu?

**Kolumny.** `przedsiebiorcy`, `zmiana_stanu`, `saldo_rejestracji`, `roznica_stan_saldo`, `powierzchnia_ha`, `ludnosc` i `rodzaj`.

## Od sygnału do sprawdzenia

1. Dobiorę pary zgodnie z [regułą kolejnych lat](../../03_Dynamika_gospodarcza/01_JDG/README.md). Przy dodatnim stanie sprzed roku zaproponuję `odchylenie = 100 × roznica_stan_saldo / N_poprz`. Zachowam również różnicę w osobach, bo mały mianownik wzmacnia skoki.
2. W każdym roczniku porównam gminy podobnego rodzaju i wielkości. Dla odchylenia obliczę `IQR = Q3 − Q1`. Poza przedziałem od `Q1 − 1,5 × IQR` do `Q3 + 1,5 × IQR` oznaczę wpis do sprawdzenia. W bardzo małej grupie lub przy zerowym IQR obejrzę wartości indywidualnie.
3. Sprawdzę `zmiana_ha = powierzchnia_ha(t) − powierzchnia_ha(t−1)` i historię kodu. Różnica może wynikać z rewizji pomiaru. Jeśli oceniam powrót w kolejnym roku, ostatnim badanym skokiem może być ten z 2023 r.
4. Dla stabilności zaproponuję IQR rocznych temp zmiany w stałym oknie 2020–2024 przy pełnych parach ze stanem od 2019 r. Odnotuję przypadki wyłączone przez przerwy w szeregu.

**Później** można porównać wskazania reguły kwartylowej i Isolation Forest. Nie usunę automatycznie żadnego wpisu. Do ustalenia przyczyn potrzeba historii zmian granic lub informacji o korektach rejestru. Stabilność zmian gospodarczych jest osobnym pytaniem od powtarzalności podziału na segmenty.
