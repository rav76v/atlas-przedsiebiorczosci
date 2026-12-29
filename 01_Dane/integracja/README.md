# Integracja niezależnych źródeł

Tu zaplanuję i udokumentuję sposób łączenia danych pochodzących z różnych rejestrów. Każde źródło zachowa oryginalne pliki, własne identyfikatory, słownik i wersję. Poniżej opisuję przyszłe prace. Obecne wydanie [GUS BDL](../01_GUS_BDL/README.md) można odtworzyć samodzielnie.

## Jak uniknąć podwójnego liczenia zamówień

W [BZP](../04_BZP/README.md) i [TED](../05_TED/README.md) mogą pojawić się publikacje dotyczące tej samej sprawy. Załóżmy, że badam liczbę nowych postępowań. Ogłoszenie, jego sprostowanie i ogłoszenie o wyniku mogą opisywać trzy zdarzenia w jednym postępowaniu.

1. Ustalę jednostkę zliczania. Liczba publikacji, liczba postępowań i liczba części zamówień odpowiadają na różne pytania.
2. Dopiero tutaj ujednolicę strukturę danych z BZP i TED. Zapiszę znaczenie wspólnych pól oraz źródło, identyfikator i wersję każdego dokumentu.
3. Najpierw sprawdzę jawne odwołania do wcześniejszych publikacji. Potem wyszukam możliwe powtórzenia według zamawiającego, numeru sprawy, dat i przedmiotu. Samo podobieństwo tytułu nie wystarczy do połączenia.
4. Odnotuję przyczynę powiązania, odróżnię duplikat od kolejnej wersji i zostawię niepewne przypadki do sprawdzenia. Porównam liczby rekordów przed połączeniem i po nim. Zachowam możliwość powrotu do każdej publikacji źródłowej.

Tak przygotowany wynik mógłby posłużyć np. do [prognozowania popytu publicznego](../../03_Problemy_biznesowe/P000_Koncepcje/K008_Prognozowanie_popytu_publicznego/README.md).

## Jak dobrać granice do danych gminy

[TERYT](../08_TERYT/README.md) opisuje kod i hierarchię jednostki, [PRG](../09_PRG/README.md) jej granice. Dopasuję kod, poziom administracyjny i datę obowiązywania. Sprawdzę jednostki bez geometrii oraz wielokrotne dopasowania. Przy podziałach, połączeniach lub przesunięciu granic udokumentuję, które lata można porównywać. Dzisiejsza mapa może zniekształcać obraz historyczny.

## Co było wiadomo w danym dniu?

Ogłoszenie opublikowane w marcu może zostać poprawione w kwietniu. Gdy odtwarzam marcową decyzję wykonawcy, potrzebuję pierwszej treści. W przyszłości w PostgreSQL chcę zachować kolejne wersje według źródła i identyfikatora oraz rozdzielić okres, którego dotyczą, od daty publikacji i chwili pobrania. Korekta nie zastąpi poprzedniego rekordu. Taką historię można wykorzystać do budowy [zbioru na dzień decyzji](../exports/README.md).

W wersji 1.0 [PostgreSQL](../database/README.md) służy do pracy z panelem BDL i sprawdzania importu. Obsługa regularnych aktualizacji z wielu rejestrów jest planem rozwoju.
