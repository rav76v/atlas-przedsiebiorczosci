# JDG. Plan badania nietypowych zmian w gminach

[Wprowadzenie](../README.md) · [Zakres analizy](../../README.md) · [Słownik danych GUS](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**Status planowany.** W pierwszym kroku chcę wykorzystać dane już dostępne w panelu. Porównam zmianę liczby JDG z saldem rejestracji w latach 2013–2024. Stan z 2012 r. posłuży do wyliczenia pierwszej zmiany.

## Przykład na fikcyjnych danych

Na koniec poprzedniego roku gmina miała 500 zarejestrowanych przedsiębiorców. W ciągu roku przybyło 45 rejestracji, a 35 działalności wykreślono. Na koniec roku w rejestrze zostało 480 przedsiębiorców.

| Wielkość | Obliczenie | Wynik |
|---|---|---:|
| Zmiana stanu | 480 − 500 | −20 |
| Saldo rejestracji | 45 − 35 | +10 |
| Różnica między zmianą stanu a saldem | −20 − 10 | −30 |
| Różnica względem stanu początkowego | 100 × (−30) / 500 | −6% |

Gdyby o zmianie decydowały tylko rejestracje i wykreślenia, spodziewalibyśmy się 510 wpisów. Zaobserwowaliśmy o 30 mniej. To nie oznacza 30 dodatkowych zamknięć. W pierwszej kolejności warto sprawdzić porównywalność obszaru gminy i ewentualne korekty rejestru.

## Jak wytypować obserwacje do sprawdzenia

1. **Dobór par lat.** Zastosuję [zasady z analizy dynamiki](../../03_Dynamika_gospodarcza/01_JDG/README.md). Dla danego TERYT potrzebuję dwóch kolejnych lat i dodatniego stanu początkowego. Zachowam `zmiana_stanu`, `saldo_rejestracji`, `roznica_stan_saldo` i różnicę w procentach stanu początkowego.
2. **Punkt odniesienia.** W obrębie jednego roku porównam gminy tego samego rodzaju i o zbliżonej liczbie JDG na początku okresu. Pomocniczo sprawdzę podział według liczby mieszkańców. To pozwoli ocenić, ile zależy od wyboru miary wielkości.
3. **Reguła kwartylowa.** Wyznaczę dolny i górny kwartyl różnic procentowych (Q1 i Q3). Rozstęp międzykwartylowy `IQR = Q3 − Q1` opisuje rozrzut środkowej połowy wyników. Do sprawdzenia wytypuję wartości poniżej `Q1 − 1,5 × IQR` lub powyżej `Q3 + 1,5 × IQR`. W bardzo małej grupie lub przy IQR równym zero obejrzę przypadki indywidualnie.
4. **Sprawdzenie przyczyny.** Zestawię wskazania ze zmianą `powierzchnia_ha`, historią kodu TERYT i wykresem liczby JDG. Zmiana powierzchni może wynikać z korekty pomiaru. Jeśli sprawdzam też powrót do wcześniejszego poziomu w następnym roku, ostatni oceniany skok może przypadać na 2023 r.

## Stabilność w dłuższym okresie

Dla każdej gminy z pełną historią od 2019 r. policzę IQR pięciu rocznych temp zmian w latach 2020–2024. Tym razem porównuję kolejne lata jednej gminy. Obok rozstępu pokażę medianę tempa, ponieważ niewielkie wahania mogą towarzyszyć także trwałemu spadkowi.

W [segmentacji rozwojowej B](../../07_Segmentacja_gospodarcza/01_JDG/notebooks/02_Segmentacja_rozwojowa.ipynb) zmienność tych samych pięciu temp mierzymy odchyleniem standardowym. Zestawienie obu miar pomoże wskazać gminy, w których na wynik szczególnie mocno wpłynął jeden rok.

## Możliwe rozszerzenie o ML

Jeśli prosta reguła okaże się niewystarczająca, można porównać jej wskazania z algorytmem **Isolation Forest**. Metoda szuka obserwacji, które łatwo oddzielić od pozostałych za pomocą losowych podziałów danych. Pozwala wyszukać nietypowe kombinacje cech, nawet gdy żadna pojedyncza wartość szczególnie się nie wyróżnia.

Wynikiem byłaby tabela z kodem gminy, rokiem, wielkością odchylenia, powodem wskazania oraz wynikiem weryfikacji. Żadna z metod nie usuwałaby automatycznie obserwacji z panelu. **W wersji 1.0 nie zastosowano tu Isolation Forest.**
