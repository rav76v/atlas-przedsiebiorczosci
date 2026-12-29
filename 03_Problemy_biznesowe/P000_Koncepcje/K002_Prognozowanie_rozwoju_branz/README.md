# K002 · Prognozowanie rozwoju branż

[Bank koncepcji](../README.md) · **Wystarczy panel GUS**

**Decyzja.** Organizator szkoleń chciałby dobrać tematykę zajęć do oczekiwanych zmian liczby osób w poszczególnych branżach. Gdzie może przybyć wpisów w budownictwie? Czy jednocześnie wzrośnie jego udział wśród przedsiębiorców?

**Dane.** W panelu GUS mam 19 grup `stan_*` i stan ogółem od 2012 r. Przepływy `rej_*` i `wyr_*` zaczynają się w 2019 r. Jedną obserwacją byłaby gmina, grupa PKD i rok.

**Podejście i ryzyko.** Zacznę od utrzymania stanu branży i porównam regresję liniową z lasem losowym. Sprawdzę błędy dla rzadkich branż. Przekodowanie PKD i zmiana działalności przeważającej mogą zmienić liczebność. Wzrost wpisów nie przesądza o wzroście obrotów.

Powiązane pomysły i problemy — [P001](../../P001_Prognozowanie_zmiany_liczby_JDG/README.md) · [K006](../K006_Identyfikacja_luk_branzowych/README.md)

**Przykład sprawdzenia pomysłu.** Sprawdziłbym, czy udział branży i tempo zmian jej liczebności pomagają przewidzieć kolejny stan lepiej niż utrzymanie ostatniej wartości.

[GUS BDL](../../../01_Dane/01_GUS_BDL/README.md)
