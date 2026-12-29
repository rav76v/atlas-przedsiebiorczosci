# Od gmin do relacji gospodarczych

**Co można wywnioskować z tego, że w gminie rośnie liczba wpisów w branży budowlanej?** Samorząd może porównać tempo zmian z sąsiadami. Biuro rachunkowe chciałoby oszacować napływ nowych klientów. Dla wykonawcy ważniejsze może być to, kto zamawia usługi i kiedy. Każde z tych pytań wymaga innej jednostki obserwacji.

## Wersja 1.0 · Co widać w rejestrze

Punktem wyjścia jest gmina w danym roku. Wybrałem statystyki BDL GUS zamiast pozyskiwania historii pojedynczych wpisów CEIDG ze względu na czas potrzebny do zebrania i sprawdzenia kompletnego archiwum. Statystyki REGON i wpisy CEIDG różnią się zakresem. Liczba zarejestrowanych osób obejmuje też zawieszone działalności.

- [Poznawanie gospodarki](../02_Analiza_gospodarki/README.md) prowadzi od populacji i struktury branżowej przez zmiany w czasie, specjalizacje i otoczenie do grup podobnych gmin.
- [Problemy biznesowe](../03_Problemy_biznesowe/README.md) przekładają wyniki na pytania o zmianę stanu, napływ rejestracji i ryzyko spadku. Prosta reguła historyczna pozwala ocenić, czy warto ponosić koszt bardziej złożonego modelu.

Dodanie cech historycznych i strukturalnych może pomóc, ale wynik trzeba zmierzyć. W walidacji [P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md) dla lasu losowego MAE wynosił kolejno 20,62 dla A, 19,19 dla B i 19,39 dla C. Segmenty wzbogacają opis gminy, choć w tym porównaniu ich dodanie nie obniżyło błędu względem B.

## Wersja 2.0 · Planowane źródła i uczestnicy rynku

Kolejnym krokiem mogłoby być porównanie działalności osób fizycznych i spółek oraz badanie relacji przedsiębiorców z administracją. [Karty źródeł](../01_Dane/00_Przeglad_zrodel/README.md) wskazują, czego trzeba się dowiedzieć przed użyciem CEIDG, KRS, BZP, TED, ePracy i KRZ. TERYT i PRG pomogłyby dobrać właściwe jednostki i granice.

Przykładowo [analiza konkurencji](../03_Problemy_biznesowe/P000_Koncepcje/K009_Analiza_konkurencji_w_przetargach/README.md) wymagałaby rozpoznania części zamówienia i wyniku postępowania. Wielokrotne ogłoszenie o tej samej sprawie nie oznacza kilku zakupów. [Historia wersji w PostgreSQL](ARCHITEKTURA.md) pozwoliłaby także odtworzyć informacje dostępne przed złożeniem oferty.

## Wersja 3.0 · Możliwe tło makroekonomiczne

Czy słabszy przyrost rejestracji dotyczy jednej gminy, czy wielu branż w całym kraju? Warto rozważyć dane o PKB, cenach, stopach procentowych, rynku pracy i koniunkturze. Pierwszym sprawdzianem byłaby dostępność odpowiednio długiej historii i dat publikacji. Porównanie scenariuszy wymagałoby odrębnej walidacji. Współwystępowanie zmian nie przesądza o przyczynach.

Obie przyszłe wersje to propozycje. [Bank pomysłów](../03_Problemy_biznesowe/P000_Koncepcje/README.md) rozdziela możliwości obecnego panelu i zastosowania wymagające nowych danych.
