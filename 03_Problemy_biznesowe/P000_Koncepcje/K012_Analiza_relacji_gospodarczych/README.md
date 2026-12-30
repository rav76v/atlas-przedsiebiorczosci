# K012 · Analiza relacji gospodarczych

[Bank koncepcji](../README.md) · **Potrzebne dodatkowe źródła**

**Decyzja.** Regionalna instytucja rozwoju chce rozpoznać powtarzalne relacje zamawiający–wykonawca. Które pary współpracowały w kilku latach? Czy zakupy zamawiającego skupiają się u niewielu wykonawców?

**Dane.** Potrzebne byłyby wyniki zamówień BZP i TED z identyfikatorami stron, datami i wartościami. Identyfikację podmiotów można sprawdzić w KRS lub CEIDG. Panel GUS nie zawiera par podmiotów.

**Jak sprawdzić pomysł.** Policzę, jaki odsetek par zamawiający–wykonawca zawiera kolejną umowę w następnym roku. Jako **rozszerzenie** proponuję graf, w którym węzłami są podmioty, a krawędziami potwierdzone umowy. Przy dłuższej historii rozważę regresję logistyczną. Konsorcja utrudniają przypisanie kwot poszczególnym firmom, a dane o zamówieniach publicznych nie obejmują prywatnych transakcji.

**Powiązania** · [K009](../K009_Analiza_konkurencji_w_przetargach/README.md) · [K010](../K010_Dopasowanie_firm_do_zamowien/README.md) · [K013](../K013_Ocena_ryzyka_upadlosci/README.md)

**Źródła** · [KRS](../../../01_Dane/03_KRS/README.md) · [BZP](../../../01_Dane/04_BZP/README.md) · [TED](../../../01_Dane/05_TED/README.md) · [CEIDG](../../../01_Dane/02_CEIDG/README.md)
