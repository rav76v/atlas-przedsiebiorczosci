# 08. Anomalie i stabilność

[Analiza gospodarki](../README.md) · [Plan analizy JDG](01_JDG/README.md)

**Plan rozwoju Atlasu.** W wersji 1.0 mierzymy już wahania tempa wzrostu i sprawdzamy stabilność segmentacji. Tutaj proponuję osobne badanie nietypowych zmian w poszczególnych gminach. Ten rozdział przedstawia koncepcję i przykłady, bez wyników nowego eksperymentu.

Załóżmy, że w dwóch gminach ubyło po 10 przedsiębiorców. W pierwszej było ich wcześniej 50, a w drugiej 2000. Oznacza to spadek o 20% w pierwszej i zaledwie 0,5% w drugiej. Żeby ocenić, czy któryś z tych wyników jest wyjątkowy, warto sprawdzić historię gminy i porównać ją z podobnymi gminami w tym samym roku.

## Trzy sytuacje, które warto rozróżnić

| Co widzimy w danych | Co warto sprawdzić |
|---|---|
| Gmina od lat ma bardzo dużo JDG na 1000 mieszkańców | Czy taki poziom powtarza się w gminach o podobnej strukturze branżowej? |
| Po kilku spokojnych latach gwałtownie zmieniła się liczba wpisów | Czy rejestracje i wyrejestrowania wyjaśniają zmianę? Czy zmieniły się granice lub sposób pomiaru? |
| Tempo wzrostu silnie waha się z roku na rok | Czy towarzyszy temu duża rotacja, czy wystarczyło kilka wpisów w małej gminie? |

**Anomalia zależy od punktu odniesienia.** Wysoka liczba działalności w miejscowości turystycznej może wyróżniać ją w kraju, a jednocześnie być dla niej typowa od lat. Nietypowa obserwacja jest powodem do sprawdzenia danych. Sama nie świadczy o błędzie ani kryzysie gospodarczym.

## Dwie hipotezy do sprawdzenia

1. Wśród gmin z dużą rozbieżnością między zmianą stanu a saldem rejestracji częściej pojawia się zmiana powierzchni. Do ustalenia przyczyny potrzebna będzie również [historia zmian terytorialnych](../../01_Dane/08_TERYT/README.md).
2. W gminach o mniejszej początkowej liczbie JDG roczne tempo zmian silniej się waha. Porównanie warto powtórzyć wśród gmin tego samego rodzaju.

## Jak wykorzystać wynik

Pierwszym wynikiem mogłaby być lista gmin do sprawdzenia wraz z rokiem, skalą zmiany i uzasadnieniem wskazania. Taka lista przydałaby się w [koncepcji K005](../../03_Problemy_biznesowe/P000_Koncepcje/K005_Wykrywanie_nietypowych_zmian/README.md). Po rozszerzeniu Atlasu o spółki i inne podmioty warto wyznaczyć typowe zakresy zmian osobno dla każdej populacji.

W [segmentacji](../07_Segmentacja_gospodarcza/README.md) stabilność oznacza też powtarzalność przypisania gmin do grup po zmianie próby. To oddzielna kwestia. Gmina może doświadczać dużych wahań gospodarczych i przy każdym dopasowaniu trafiać do tej samej grupy o dużej zmienności.
