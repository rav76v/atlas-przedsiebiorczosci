# Przegląd źródeł danych

W Atlasie porównujemy gminy pod względem liczby przedsiębiorców, struktury branżowej i zmian zachodzących z roku na rok. Z czasem chciałbym też sprawdzić, gdzie lokalne firmy zdobywają zamówienia i w jakich branżach pracodawcy szukają ludzi. Do każdego z tych zadań potrzebujemy trochę innych danych.

## Wybór danych do pierwszej wersji Atlasu

Początkowo planowałem zbudować historię jednoosobowych działalności gospodarczych (JDG) na podstawie wpisów w CEIDG. Dostępne raporty obejmowały tylko część potrzebnych informacji. W czasie przewidzianym na projekt trudno byłoby zebrać i zweryfikować pełną historię wpisów dla całej Polski.

Do porównań na poziomie gmin wybrałem **Bank Danych Lokalnych GUS**. Mogłem w nim zestawić liczbę zarejestrowanych przedsiębiorców z liczbą mieszkańców, powierzchnią gminy, bezrobociem, migracjami i dochodami samorządu. Dzięki temu możemy choćby porównać dwie gminy o podobnej liczbie mieszkańców i sprawdzić, jak różnią się pod względem przedsiębiorczości.

Wszystkie dane źródłowe w [panelu gmina–rok](../01_GUS_BDL/processed/bdl-v1/panel.csv) pochodzą z BDL. Panel obejmuje lata **2012–2025**. Dostępność poszczególnych wskaźników opisuje [słownik kolumn](../01_GUS_BDL/processed/bdl-v1/slownik.csv).

## Źródła i ich zastosowanie

| Źródło | Zastosowanie w Atlasie | Stan prac |
|---|---|---|
| [01 · Bank Danych Lokalnych GUS](../01_GUS_BDL/README.md) | Porównanie gmin, analiza branż i przygotowanie danych do prognoz | Wykorzystane w panelu |
| 02 · Centralna Ewidencja i Informacja o Działalności Gospodarczej (CEIDG) | Śledzenie zmian statusu poszczególnych JDG, o ile uda się odtworzyć historię wpisów | Wstępne rozeznanie |
| 03 · Krajowy Rejestr Sądowy (KRS) | Rozszerzenie analizy o spółki i porównanie ich struktury branżowej z JDG | W planach |
| 04 · Biuletyn Zamówień Publicznych (BZP) | Sprawdzenie, jak często zamówienia gminy trafiają do lokalnych wykonawców | W planach |
| 05 · Tenders Electronic Daily (TED) | Sprawdzenie, gdzie firmy z danej gminy zdobywają zamówienia ogłaszane na poziomie europejskim | W planach |
| 06 · ePraca | Porównanie ofert pracy w wybranej branży z liczbą nowych działalności w tej branży | Wstępne rozeznanie |
| 07 · Krajowy Rejestr Zadłużonych (KRZ) | Analiza ogłoszeń o postępowaniach upadłościowych i restrukturyzacyjnych przedsiębiorców | W planach |
| 08 · Krajowy rejestr urzędowy podziału terytorialnego kraju (TERYT) | Ustalenie, jak zmieniały się kody gmin i ich przynależność do powiatów | W planach |
| 09 · Państwowy Rejestr Granic (PRG) | Wyznaczenie sąsiedztwa gmin i pokazanie wyników na mapie | W planach |

Kody TERYT już wykorzystujemy do łączenia tablic GUS. Osobnym zadaniem będzie sprawdzenie historii tych kodów i granic gmin. Ma to znaczenie choćby wtedy, gdy po podziale gminy liczba zarejestrowanych w niej przedsiębiorców gwałtownie maleje.

## Uzupełnienie danych rocznych

Wpis w REGON pozostaje w rejestrze również w czasie zawieszenia działalności. W [analizie aktywności i sezonowości JDG](AKTYWNOSC_I_SEZONOWOSC_JDG.md) sprawdziłem na przykładzie ośmiu gmin, jak wiele zmienia wybór miesiąca pomiaru. Wykorzystałem do tego miesięczne tablice REGON publikowane przez GUS. Wyniki tej analizy pomagają interpretować dane roczne. Nie weszły do modeli.

[Wróć do przewodnika po danych](../README.md) · [Przejdź do budowy panelu GUS](../01_GUS_BDL/README.md)

## Karty źródeł rozważanych po wersji 1.0

[CEIDG](../02_CEIDG/README.md) · [KRS](../03_KRS/README.md) · [BZP](../04_BZP/README.md) · [TED](../05_TED/README.md) · [ePraca](../06_ePraca/README.md) · [KRZ](../07_KRZ/README.md) · [TERYT](../08_TERYT/README.md) · [PRG](../09_PRG/README.md)

Opisy wskazują możliwe zastosowania i ograniczenia. Publiczna wyszukiwarka nie gwarantuje dostępu do pełnego archiwum, możliwości pobrania zbiorczego ani prawa do dalszego publikowania wszystkich pól. Przed włączeniem źródła sprawdzę te trzy kwestie osobno.

## Czy podobny ruch w wielu gminach może wynikać z koniunktury?

W przyszłości można zestawić zmiany lokalne z krajowym PKB, inflacją, stopami procentowymi, sytuacją na rynku pracy i wskaźnikami koniunktury. Punktem wyjścia do rozpoznania zakresu są [wskaźniki makroekonomiczne GUS](https://stat.gov.pl/wskazniki-makroekonomiczne/) oraz [Bank Danych Makroekonomicznych](https://bdm.stat.gov.pl/).

Przy prognozie ważne są data publikacji i wersja sprzed późniejszych korekt. Wartość krajowa powtórzona przy każdej gminie nadal opisuje jeden okres dla Polski. Przy krótkim szeregu rocznym trudno oddzielić jej wpływ od innych zmian zachodzących w tym samym czasie.
