# K012 · Analiza relacji gospodarczych

[Bank koncepcji](../README.md) · **Potrzebne dodatkowe źródła**

**Decyzja.** Regionalna instytucja rozwoju chce rozpoznać powtarzalne relacje zamawiający–wykonawca. Które pary współpracowały w kilku latach? Czy zakupy zamawiającego skupiają się u niewielu wykonawców?

**Dane.** Potrzebne byłyby wyniki zamówień BZP i TED z identyfikatorami stron, datami i wartościami. Identyfikację podmiotów można sprawdzić w KRS lub CEIDG. Panel GUS nie zawiera par podmiotów.

**Podejście i ryzyko.** Zacznę od grupowania umów według stron. **Rozszerzenie** to graf, w którym węzłami są podmioty, a krawędziami potwierdzone umowy. Pomoże dostrzec powtarzalne połączenia. Jeśli zgromadzę porównywalną historię, mogę też sprawdzić regresją logistyczną, jak często udaje się przewidzieć kolejną umowę danej pary. Konsorcja utrudniają przypisanie kwot. Dane zamówieniowe obejmują tylko część relacji gospodarczych.

Powiązane pomysły i problemy — [K009](../K009_Analiza_konkurencji_w_przetargach/README.md) · [K010](../K010_Dopasowanie_firm_do_zamowien/README.md) · [K013](../K013_Ocena_ryzyka_upadlosci/README.md)

**Przykład sprawdzenia pomysłu.** W grafie zamawiających i wykonawców można policzyć udział powtarzających się par w kolejnym roku. Brak obserwacji w zamówieniach publicznych nie wyklucza relacji prywatnej.

[KRS](../../../01_Dane/03_KRS/README.md) · [BZP](../../../01_Dane/04_BZP/README.md) · [TED](../../../01_Dane/05_TED/README.md)
