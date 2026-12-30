# P002 · zasady zapisane przed dopasowaniem modeli

## Co prognozuję

Biuro rachunkowe planuje roczną liczbę miejsc na przyjęcie nowych klientów w gminie. 31 grudnia roku Y−1 prognozuję liczbę **nowych rejestracji** osób fizycznych sektora prywatnego w REGON w roku Y (P2823, 153362). Samo wznowienie nie jest nowym wpisem. Zmiana liczby wpisanych uwzględnia też m.in. ubytki i zmiany adresów. REGON nie mówi o pozyskaniu klienta, sprzedaży ani o liczbie firm niezawieszonych. Zachowuję bdl-v1 i przyjęty [wariant A rozeznania](../../01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md). To inna decyzja niż wybór zestawu cech.

## Jak porównuję

- Jedna obserwacja to cała gmina i rok wyniku Y. Używam tylko wejść do s = Y−2 i etykiet treningowych do Y−2 włącznie. Na przykład na koniec 2019 r. dla prognozy 2020 ostatnie X są z 2018, a ostatni trening łączy X z 2016 z wynikiem z 2018. Brak wersji historycznych oznacza symulację retrospektywną.
- Oddzielam zbiór kwalifikujący się do oceny od wejść. Sprawdzam obecność kodu w s, Y−1 i Y. To warunek porównywalności po fakcie. Nie przekazuję do modelu żadnej informacji z dwóch późniejszych roczników. Ocena dotyczy kontynuowanych kodów. Nie znam z góry przyszłych zmian granic.
- A zawiera osiem wejść z [kontroli wykonalności](../ANALIZA_WYKONALNOSCI.md). B dodaje historię rejestracji, wskaźniki i strukturę. C dodaje do B trzy odległości od środków K-Means na 19 udziałach PKD w punktach procentowych. Uczę je od nowa na wszystkich wierszach treningowych danego podziału, bez tabeli segmentów 2024. Ten sam rok, klucze i wartości rzeczywiste dla wszystkich procedur.
- Punkt odniesienia to R(s). Porównuję regresję liniową, las losowy i gradient boosting. Ujemne prognozy obcinam do zera we wszystkich ocenach. Nie zaokrąglam przed oceną. Błąd to **prognoza minus obserwacja**.
- Na latach wyników 2017 i 2018 wybiorę dla każdej pary algorytm drzewiasty × wariant jeden z dwóch rozmiarów minimalnego liścia według średniej z dwóch MAE. Przy remisie większy liść. Trening kończę odpowiednio na 2015 i 2016. Stałe ustawienia przez całą ocenę ograniczą koszt. Regresja liniowa bez strojenia.
- Walidacja obejmuje pełne roczniki 2020, 2021, 2022 i 2023 z rosnącą historią od 2014. W każdej próbie dopasowuję od początku cały Pipeline. Nie włączam 2024 ani 2025 do danych badania. Niepewność opiszę zakresem wyników rocznych i wrażliwością na pominięcie jednego roku. Powtarzające się gminy i wspólne wstrząsy ograniczają niezależność obserwacji.

## Reguła wyboru i decyzja

1. Dla każdej procedury liczę M jako średnią z czterech rocznych MAE z równą wagą lat. Poprawa to 100 × (1 − M / M_baseline) przy dodatnim M_baseline.
2. **Sukces wymaga łącznie** co najmniej 10% poprawy oraz wartości bezwzględnej błędu sumy najwyżej 5% sumy zaobserwowanej w **każdym** roku. Przy zerowej sumie raportuję błąd w sztukach i nie potwierdzam spełnienia warunku procentowego.
3. Spośród spełniających oba warunki wybieram najmniejsze M. Jeśli żaden nie spełnia obu, wskazuję najniższe M wśród modeli ML tylko jako kandydata badawczego. W razie dokładnego remisu preferuję A przed B przed C, a następnie regresję, las i boosting. Jeśli ML nie pobije punktu odniesienia, do planowania zostaje prosta reguła. Brak sukcesu wyklucza rekomendację automatycznego wdrożenia.
4. RMSE, R², błąd ze znakiem, różnica sum, rozkłady błędów, segmenty, nakład obliczeń i przykłady biznesowe wyjaśniają wynik. Nie zmienią progów po poznaniu walidacji. Po wyborze ponownie dopasuję wybraną procedurę do etykiet do 2023 r. Test 2025 pozostaje zamknięty.

[Parametry i ziarno](config.yaml) · [Opis P002](README.md)
