# Od gmin do relacji gospodarczych

Załóżmy, że w gminie rośnie liczba zarejestrowanych działalności budowlanych. Samorząd chce wiedzieć, czy w podobnych gminach dzieje się to samo. Biuro rachunkowe zastanawia się, ilu nowych klientów może się pojawić w przyszłym roku. Wykonawca szuka informacji o planowanych zamówieniach. Każde z tych pytań wymaga innych danych, choć wszystkie dotyczą tej samej branży.

## Wersja 1.0 · Co widać w rejestrze

W pilotażu wybrałem **gminę w danym roku** jako jednostkę obserwacji. Początkowo rozważałem odtworzenie historii poszczególnych wpisów CEIDG. W czasie przewidzianym na projekt trudno było zebrać i sprawdzić komplet takich danych. [Bank Danych Lokalnych GUS](../01_Dane/01_GUS_BDL/README.md) pozwolił połączyć gminne statystyki REGON z informacjami o ludności, powierzchni, rynku pracy i finansach samorządów.

Przez JDG rozumiem w Atlasie osoby fizyczne prowadzące działalność gospodarczą ujęte w tych statystykach. Zakresy REGON i CEIDG różnią się. Stan na koniec roku obejmuje również działalności zawieszone. Liczba wpisów nie wystarcza do ustalenia, ile firm w danym miesiącu obsługiwało klientów.

### Jak analiza gmin prowadzi do prognoz

W [analizie gospodarki](../02_Analiza_gospodarki/README.md) porównuję gminy pod względem struktury branżowej, tempa rozwoju i otoczenia społeczno-gospodarczego. W [trzech problemach biznesowych](../03_Problemy_biznesowe/README.md) sprawdzam, czy wiedza o tych różnicach pomaga prognozować zmianę liczby JDG, nowe rejestracje i ryzyko spadku.

Dobrym przykładem jest [P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md). Porównałem ten sam algorytm, las losowy, na trzech zestawach cech. W tabeli podaję średni roczny błąd bezwzględny prognozy liczby rejestracji na gminę w walidacji za lata 2020–2023. Im mniejszy błąd, tym lepiej.

| Wariant | Co model wie o gminie | MAE |
|---|---|---:|
| A | Osiem podstawowych wskaźników GUS | 20,62 |
| B | Dodatkowo m.in. historia rejestracji, gęstość zaludnienia i koncentracja branżowa | **19,19** |
| C | Dodatkowo trzy odległości od centrów skupień wyznaczonych na udziałach branż | 19,39 |

Wariant B poprawił prognozy względem A. Odległości dodane w C nie przyniosły dalszej poprawy w walidacji. [Segmentacja](../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/README.md) pozostaje przydatna do wyszukiwania podobnych gmin. Jej wartość w prognozowaniu trzeba oceniać osobno dla każdego zadania.

## Wersja 2.0 · Planowane źródła i uczestnicy rynku

Chciałbym rozszerzyć badanie o spółki, inne organizacje i relacje z administracją. Wymaga to zmiany jednostki obserwacji. Dla statystyki przedsiębiorczości wystarcza gmina i rok. Dla przetargu potrzebna może być pojedyncza część zamówienia, a dla sezonowości gmina i miesiąc.

| Pytanie do dalszego badania | Co byłoby potrzebne |
|---|---|
| Jak zmienia się liczba niezawieszonych działalności w sezonie i poza nim? | Miesięczne dane REGON. [Porównanie ośmiu gmin](../01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md) jest punktem wyjścia do szerszego badania. |
| Czy branża rośnie zarówno wśród osób fizycznych, jak i spółek? | Dane CEIDG i KRS z uzgodnionymi definicjami, datami i zasadami identyfikacji podmiotów. |
| Jak silna jest [konkurencja w przetargach](../03_Problemy_biznesowe/P000_Koncepcje/K009_Analiza_konkurencji_w_przetargach/README.md)? | Ogłoszenia i wyniki BZP oraz TED. Trzeba powiązać części zamówień, sprostowania i wyniki, aby uniknąć wielokrotnego liczenia tej samej sprawy. |

[Karty źródeł](../01_Dane/00_Przeglad_zrodel/README.md) obejmują również ePracę, KRZ, TERYT i PRG. [Historia wersji w PostgreSQL](ARCHITEKTURA.md) pozwoliłaby sprawdzić, które informacje były znane przed decyzją.

## Wersja 3.0 · Możliwe tło makroekonomiczne

W części lat model zawyżał łączną liczbę rejestracji, a w innych ją zaniżał. Warto zbadać, czy informacje o krajowej koniunkturze, PKB, cenach, stopach procentowych i rynku pracy pomagają przewidzieć takie zmiany.

Istotnym ograniczeniem jest długość historii. Jeśli każdej gminie przypiszemy ten sam roczny wzrost PKB, nadal mamy tylko jeden krajowy pomiar za ten rok. Przed rozbudową modeli trzeba ustalić daty publikacji i dostępność wcześniejszych wersji wskaźników. Przydatność nowych danych można sprawdzić, porównując prognozy z tymi danymi i bez nich na tych samych przyszłych rocznikach.

Wersje 2.0 i 3.0 to kierunki rozwoju. [Bank pomysłów](../03_Problemy_biznesowe/P000_Koncepcje/README.md) pokazuje, które pytania można już zbadać na obecnym panelu.
