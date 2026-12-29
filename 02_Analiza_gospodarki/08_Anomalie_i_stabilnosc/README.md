# 08. Anomalie i stabilność

[Mapa analizy gospodarki](../README.md) · [Plan dla JDG](01_JDG/README.md) · **Koncepcja poza analizami wersji 1.0**

Anomalia to obserwacja nietypowa względem wybranego odniesienia. Stabilność opisuje, jak bardzo zmienia się zjawisko w kolejnych okresach. Jednorazowy skok i stale wysoki poziom wymagają różnych wyjaśnień. Chcę oddzielić sygnały warte zbadania od skutków zmian sposobu pomiaru.

## Pytania i hipotezy do sprawdzenia

| Pytanie | Przykładowa hipoteza |
|---|---|
| Czy nietypowa zmiana zbiega się ze zmianą obszaru gminy? | Wśród dużych odchyleń częściej występują zmiany powierzchni niż w pozostałych obserwacjach. |
| Czy dynamika małych populacji jest stabilna? | W mniejszych gminach rozrzut procentowych zmian między latami jest większy. |

## Jak szukać wyjątków

Najpierw porównam obserwację z medianą i kwartylami podobnych gmin w tym samym roku. Potem na wykresie liniowym sprawdzę jej własną historię. Wykres pudełkowy pomoże wytypować nietypowe przypadki. Duży rozstęp międzykwartylowy zmian oznacza większe wahania środkowej części ich rozkładu.

Jeśli pojedyncze wskaźniki nie wystarczą, można rozważyć Isolation Forest z obszaru wykrywania anomalii. Metoda pomaga znaleźć rzadkie kombinacje cech, które łatwo odseparować od reszty próby. Każdy sygnał będzie wymagał sprawdzenia w źródle.

Wynik mógłby pomóc w ustaleniu kolejności kontroli danych. Nietypowość nie dowodzi błędu ani kryzysu. Więcej roczników i udokumentowane zmiany administracyjne pozwoliłyby później odróżniać trwałe przesunięcia od przejściowych wahań.

## Inne populacje

Przed porównaniem spółek i JDG ustaliłbym typowy zakres zmian dla każdej populacji z osobna. W małej grupie jedna rejestracja silnie wpływa na dynamikę. Warto też sprawdzić [zmiany jednostek terytorialnych](../../01_Dane/08_TERYT/README.md) przed przekazaniem sygnału do [weryfikacji](../../03_Problemy_biznesowe/P000_Koncepcje/K005_Wykrywanie_nietypowych_zmian/README.md).
