# Przegląd źródeł

**Jak rozumiem liczbę JDG?** W [rozeznaniu aktywności i sezonowości](AKTYWNOSC_I_SEZONOWOSC_JDG.md) sprawdziłem definicje REGON, dostępność danych CEIDG i ZUS oraz turystykę. Pokazuję krok po kroku, skąd bierze się różnica między liczbą wpisów a liczbą działalności niezawieszonych w ośmiu gminach.

## Które dane trafiły do modeli?

[Bank Danych Lokalnych GUS](../01_GUS_BDL/README.md) jest jedynym źródłem panelu. Łączymy tablice dotyczące m.in. stanu rejestru, przepływów, ludności i otoczenia gospodarczego. Wskaźniki odnoszą się do całych gmin. W przypadku wynagrodzeń korzystamy z poziomu powiatu.

Dodatkowe publikacje REGON i informacje o CEIDG i ZUS pomagają określić granice interpretacji. Przykładowo w Krynicy Morskiej w lipcu 2024 r. było 409 wpisów, a w grudniu 401. Po odjęciu działalności zawieszonych pozostawało odpowiednio 345 i 183. Stan rejestru zmienił się więc o osiem wpisów, a różnica liczby działalności niezawieszonych wyniosła 162. To porównanie dwóch stanów. Nie pozwala ustalić, ilu przedsiębiorców miało przychód ani ilu klientów potrzebowało obsługi księgowej.

[Wróć do przewodnika po danych](../README.md)

## Karty źródeł rozważanych po wersji 1.0

[CEIDG](../02_CEIDG/README.md) · [KRS](../03_KRS/README.md) · [BZP](../04_BZP/README.md) · [TED](../05_TED/README.md) · [ePraca](../06_ePraca/README.md) · [KRZ](../07_KRZ/README.md) · [TERYT](../08_TERYT/README.md) · [PRG](../09_PRG/README.md)

Opisy wskazują możliwe zastosowania i ograniczenia. Publiczna wyszukiwarka nie gwarantuje dostępu do pełnego archiwum, możliwości pobrania zbiorczego ani prawa do dalszego publikowania wszystkich pól. Przed włączeniem źródła sprawdzę te trzy kwestie osobno.

## Czy podobny ruch w wielu gminach może wynikać z koniunktury?

W przyszłości można zestawić zmiany lokalne z krajowym PKB, inflacją, stopami procentowymi, sytuacją na rynku pracy i wskaźnikami koniunktury. Punktem wyjścia do rozpoznania zakresu są [wskaźniki makroekonomiczne GUS](https://stat.gov.pl/wskazniki-makroekonomiczne/) oraz [Bank Danych Makroekonomicznych](https://bdm.stat.gov.pl/).

Przy prognozie ważne są data publikacji i wersja sprzed późniejszych korekt. Wartość krajowa powtórzona przy każdej gminie nadal opisuje jeden okres dla Polski. Przy krótkim szeregu rocznym trudno oddzielić jej wpływ od innych zmian zachodzących w tym samym czasie.
