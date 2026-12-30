# Analiza przestrzenna JDG · plan badania

[Cel i przykład](../README.md) · [Zakres populacji](../../README.md) · [Słownik zmiennych](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

Na początek wybrałem **2024 r.**, żeby porównania przestrzenne można było zestawić z [charakterystyką populacji](../../01_Charakterystyka_populacji/01_JDG/README.md) i wynikami segmentacji. Poniżej opisuję plan. W tym katalogu nie ma jeszcze notebooka ani wyników badania.

## 1. Porównanie gmin na podstawie panelu GUS

W [panelu bdl-v1](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) są już potrzebne dane.

| Zastosowanie | Kolumny |
|---|---|
| Identyfikacja gminy i roku | `teryt`, `gmina`, `rok` |
| Grupowanie i opisy na wykresach | `woj_kod`, `wojewodztwo`, `powiat_kod`, `powiat`, `rodzaj` |
| Obliczanie wskaźników | `przedsiebiorcy`, `ludnosc`, `powierzchnia_ha` |

Najpierw sprawdzę, czy każda gmina występuje w danym roku tylko raz i czy początkowe cyfry kodu TERYT odpowiadają kodom województwa i powiatu. Kody zachowam jako tekst. W obliczeniach uwzględnię całe gminy, bez ponownego doliczania części miejskiej i wiejskiej.

| Wskaźnik | Wzór dla jednej gminy |
|---|---|
| Wpisy na 1000 mieszkańców | `1000 × przedsiebiorcy / ludnosc` |
| Wpisy na km² | `100 × przedsiebiorcy / powierzchnia_ha` |

W drugim wzorze mnożymy przez 100, ponieważ 1 km² to 100 ha. Jeśli zabraknie liczby mieszkańców lub powierzchni albo mianownik wyniesie zero, odpowiedni wskaźnik pozostanie pusty.

## 2. Porównanie powiatów i województw

Dla powiatu najpierw zsumuję osobno wpisy, mieszkańców i powierzchnię jego gmin. Dopiero potem zastosuję te same wzory. Przy zwykłej średniej wskaźników gminnych każda gmina miałaby równą wagę, niezależnie od liczby mieszkańców czy powierzchni.

W obu rankingach uwzględnię te same powiaty z kompletnymi danymi. Obok wyniku pokażę liczbę gmin wykorzystanych do obliczeń. Osobno zaznaczę miasta na prawach powiatu, gdzie nie ma możliwości porównania kilku gmin w obrębie powiatu.

Dla województw zestawię wynik całego regionu z rozkładem wyników jego gmin. Na wykresach pudełkowych porównam mediany i rozstępy międzykwartylowe, czyli szerokość przedziału obejmującego środkową połowę wyników. Sprawdzę też, czy różnice utrzymują się osobno w gminach miejskich, miejsko-wiejskich i wiejskich.

## 3. Mapa i sąsiedztwo

Panel zawiera powierzchnię, ale nie zawiera kształtu granic. Po pozyskaniu danych z [PRG](../../../01_Dane/09_PRG/README.md) planuję połączyć granice z tabelą według kodu i daty obowiązywania podziału administracyjnego. Sprawdzę kody bez dopasowania po obu stronach. Na mapie brak danych powinien mieć osobne oznaczenie, żeby można go było odróżnić od zera.

W pierwszym porównaniu za sąsiadujące uznałbym gminy, które dzielą odcinek granicy. Samo zetknięcie w jednym punkcie nie wystarczyłoby. Potem sprawdziłbym, jak często takie gminy należą do tego samego segmentu branżowego.

**Ograniczenie interpretacji.** Do powierzchni gminy wliczają się również lasy, jeziora i inne tereny niezamieszkane. Średnia liczba wpisów na km² nie pozwala obliczyć odległości między przedsiębiorcami ani czasu dojazdu do klienta.
