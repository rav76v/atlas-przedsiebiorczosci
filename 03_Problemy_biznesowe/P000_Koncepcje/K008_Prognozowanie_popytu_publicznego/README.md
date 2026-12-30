# K008 · Prognozowanie popytu publicznego

[Bank koncepcji](../README.md) · **Potrzebne dodatkowe źródła**

**Decyzja.** Wykonawca chce zaplanować czas zespołu ofertowego. Ile nowych postępowań w wybranej kategorii może się pojawić w kolejnym kwartale? Kiedy warto zwiększyć obsadę?

**Dane.** Potrzebuję dat publikacji, zamawiających, identyfikatorów postępowań i kodów przedmiotu zamówienia z BZP oraz TED. Panel GUS zawiera roczne wydatki inwestycyjne, lecz nie zawiera ogłoszeń.

**Jak sprawdzić pomysł.** Policzę nowe postępowania według kwartału i kategorii przedmiotu zamówienia (CPV). Sprostowania przypiszę do pierwotnego postępowania. Prognozę z regresji porównam z liczbą postępowań w tej samej kategorii i tym samym kwartale poprzedniego roku. Data publikacji wyznacza początek obserwacji ogłoszenia, a realizacja umowy może przypadać na inny okres.

**Powiązania** · [K009](../K009_Analiza_konkurencji_w_przetargach/README.md) · [K010](../K010_Dopasowanie_firm_do_zamowien/README.md)

**Źródła** · [BZP](../../../01_Dane/04_BZP/README.md) · [TED](../../../01_Dane/05_TED/README.md)
