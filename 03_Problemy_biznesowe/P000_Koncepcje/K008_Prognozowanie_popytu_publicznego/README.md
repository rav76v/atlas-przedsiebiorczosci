# K008 · Prognozowanie popytu publicznego

[Bank koncepcji](../README.md) · **Potrzebne dodatkowe źródła**

**Decyzja.** Wykonawca chce zaplanować czas zespołu ofertowego. Ile nowych postępowań w wybranej kategorii może się pojawić w kolejnym kwartale? Kiedy warto zwiększyć obsadę?

**Dane.** Potrzebuję dat publikacji, zamawiających, identyfikatorów postępowań i kodów przedmiotu zamówienia z BZP oraz TED. Panel GUS zawiera roczne wydatki inwestycyjne, lecz nie zawiera ogłoszeń.

**Podejście i ryzyko.** Po integracji publikacji policzę unikalne postępowania według kwartału i kategorii. Porównam wynik sprzed roku z regresją na danych historycznych. Korekta ogłoszenia nie powinna zwiększać popytu. Data publikacji nie jest datą realizacji umowy.

Powiązane pomysły i problemy — [K009](../K009_Analiza_konkurencji_w_przetargach/README.md) · [K010](../K010_Dopasowanie_firm_do_zamowien/README.md)

**Przykład sprawdzenia pomysłu.** Pierwszym odniesieniem może być liczba nowych postępowań w tej samej kategorii CPV rok wcześniej. Sprostowania muszą pozostać przy właściwym postępowaniu.

[BZP](../../../01_Dane/04_BZP/README.md) · [TED](../../../01_Dane/05_TED/README.md)
