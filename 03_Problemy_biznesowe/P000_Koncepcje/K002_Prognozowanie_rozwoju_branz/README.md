# K002 · Prognozowanie rozwoju branż

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Organizator szkoleń chciałby dobrać tematykę zajęć do oczekiwanych zmian liczby osób w poszczególnych branżach. Gdzie może przybyć wpisów w budownictwie? Czy jednocześnie wzrośnie jego udział wśród przedsiębiorców?

**Dane.** W panelu GUS mam 19 grup `stan_*` i stan ogółem od 2012 r. Przepływy `rej_*` i `wyr_*` zaczynają się w 2019 r. Jedną obserwacją byłaby gmina, grupa PKD i rok.

**Jak sprawdzić pomysł.** Sprawdzę, czy znajomość udziału branży i tempa jej rozwoju pozwala przewidzieć liczbę wpisów lepiej niż powtórzenie ostatniego stanu. Porównam regresję liniową i las losowy, osobno oceniając błędy dla rzadkich branż. Zmiana przeważającej działalności lub klasyfikacji PKD może przesunąć wpis między branżami. Wzrost liczby wpisów nie przesądza o wzroście obrotów.

**Powiązania** · [P001](../../P001_Prognozowanie_zmiany_liczby_JDG/README.md) · [K006](../K006_Identyfikacja_luk_branzowych/README.md) · [Struktura branżowa](../../../02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/README.md)

**Źródła** · [GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
