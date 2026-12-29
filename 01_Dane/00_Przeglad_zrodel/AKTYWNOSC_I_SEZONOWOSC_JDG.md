# Aktywność i sezonowość JDG w ośmiu gminach

W lipcu 2024 r. w Krynicy Morskiej w rejestrze REGON figurowało 409 osób fizycznych prowadzących działalność gospodarczą. W grudniu było ich 401. Po samych liczbach trudno byłoby się domyślić, że między tymi pomiarami skończył się sezon letni.

Różnicę widać dopiero po uwzględnieniu zawieszeń.

| Krynica Morska, 2024 r. | Koniec lipca | Koniec grudnia |
|---|---:|---:|
| JDG w rejestrze ogółem | 409 | 401 |
| W tym zawieszone | 64 | 218 |
| **Niezawieszone** | **345** | **183** |

W grudniu w rejestrze było **o 8 wpisów mniej**, a liczba niezawieszonych działalności była w grudniu **o 162 niższa**. To różnica między dwoma pomiarami. W tym czasie jedni przedsiębiorcy mogli zawiesić działalność, inni ją wznowić, a jeszcze inni zarejestrować lub wykreślić firmę.

## Nad morzem i w górach

Podejrzewałem, że grudniowy pomiar zaniża typową dla roku liczbę niezawieszonych działalności w nadmorskich kurortach. W miejscowościach narciarskich spodziewałem się odwrotnej sytuacji.

Wybrałem cztery nadmorskie gminy, w których model z [analizy zależności społeczno-gospodarczych](../../02_Analiza_gospodarki/06_Zaleznosci_spoleczno_gospodarcze/README.md) wyraźnie niedoszacował liczby wpisów na 1000 mieszkańców. Dla porównania dodałem dwie miejscowości górskie i dwie gminy wiejskie z powiatu bolesławieckiego. To celowo dobrane przykłady, więc wyników nie można uogólnić na wszystkie gminy w Polsce.

### Liczba niezawieszonych JDG w 2024 roku

Średnią obliczyłem z dwunastu pomiarów na koniec miesiąca. Ostatnia kolumna pokazuje, o ile procent wynik grudniowy odbiegał od tej średniej.

| Gmina | Lipiec | Grudzień | Średnia miesięczna | Grudzień względem średniej |
|---|---:|---:|---:|---:|
| Krynica Morska | 345 | 183 | 226,92 | -19,35% |
| Rewal | 1087 | 535 | 659,58 | -18,89% |
| Łeba | 874 | 541 | 609,75 | -11,28% |
| Jastarnia | 838 | 277 | 432,00 | -35,88% |
| Zakopane | 3955 | 3864 | 3842,50 | 0,56% |
| Karpacz | 649 | 627 | 641,50 | -2,26% |
| Gromadka | 211 | 206 | 212,25 | -2,94% |
| Warta Bolesławiecka | 448 | 456 | 448,17 | 1,75% |

**Nad morzem** największą różnicę widać w Jastarni. W lipcu było tam ponad trzy razy więcej niezawieszonych działalności niż w grudniu. We wszystkich czterech gminach nadmorskich lipcowy wynik przewyższał grudniowy w każdym z pięciu badanych lat.

**W górach** druga część hipotezy się nie potwierdziła. W Zakopanem grudzień był blisko średniej rocznej, a najwięcej niezawieszonych działalności odnotowano w sierpniu. W Karpaczu najwyższy wynik przypadł na styczeń, a grudniowy był nieco poniżej średniej.

<details>
<summary>Wszystkie miesiące 2024 roku</summary>

| Gmina | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Krynica Morska | 182 | 183 | 185 | 195 | 243 | 280 | 345 | 328 | 232 | 187 | 180 | 183 |
| Rewal | 524 | 526 | 542 | 572 | 659 | 811 | 1087 | 926 | 636 | 552 | 545 | 535 |
| Łeba | 533 | 528 | 527 | 545 | 595 | 665 | 874 | 824 | 595 | 547 | 543 | 541 |
| Jastarnia | 276 | 274 | 282 | 316 | 447 | 631 | 838 | 815 | 444 | 300 | 284 | 277 |
| Zakopane | 3924 | 3883 | 3746 | 3745 | 3797 | 3829 | 3955 | 3970 | 3893 | 3758 | 3746 | 3864 |
| Karpacz | 661 | 654 | 636 | 636 | 647 | 654 | 649 | 648 | 635 | 630 | 621 | 627 |
| Gromadka | 220 | 217 | 214 | 211 | 210 | 213 | 211 | 214 | 212 | 209 | 210 | 206 |
| Warta Bolesławiecka | 441 | 443 | 446 | 441 | 444 | 444 | 448 | 447 | 451 | 458 | 459 | 456 |

</details>

<details>
<summary>Porównanie lipca i grudnia w latach 2020–2024</summary>

Od liczby niezawieszonych działalności w lipcu odejmujemy liczbę z grudnia tego samego roku. Wartość dodatnia oznacza, że w lipcu było ich więcej.

| Gmina | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|---:|
| Krynica Morska | 162 | 167 | 171 | 171 | 162 |
| Rewal | 550 | 542 | 586 | 566 | 552 |
| Łeba | 300 | 384 | 378 | 364 | 333 |
| Jastarnia | 585 | 564 | 559 | 579 | 561 |
| Zakopane | 193 | 84 | 106 | 114 | 91 |
| Karpacz | 15 | 18 | 23 | 9 | 22 |
| Gromadka | -3 | -1 | -1 | -8 | 5 |
| Warta Bolesławiecka | -23 | -2 | -10 | 10 | -8 |

</details>

## Znaczenie dla Atlasu

W panelu rocznym mierzymy **przedsiębiorczość rejestrową**. Kolumna [`przedsiebiorcy`](https://bdl.stat.gov.pl/api/v1/variables/271512) obejmuje również osoby z zawieszoną działalnością. Z kolei sam status niezawieszonej działalności nie mówi nam, czy firma miała klientów lub osiągała przychody.

Ma to znaczenie przy interpretacji błędów modelu. W [segmencie A3](../../02_Analiza_gospodarki/07_Segmentacja_gospodarcza/README.md), wyróżniającym się udziałem zakwaterowania i gastronomii, regresja zaniżyła liczbę wpisów na 1000 mieszkańców we wszystkich 41 gminach. Sezonowość podpowiada kierunek dalszych badań. Samo odjęcie zawieszonych działalności zmieniłoby jednak to, co mierzymy, więc nie dowodziłoby poprawy modelu.

Do dalszych badań wybrałbym dane miesięczne. Nawet przy pomiarze co kwartał łatwo przeoczyć wakacyjny szczyt. W Krynicy Morskiej najwyższy stan na koniec kwartału wyniósł **280**, a na koniec lipca **345**.

## Źródła i sposób obliczeń

W [miesięcznych publikacjach GUS](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2024,4,92.html) zestawiłem dwie tablice REGON. Z [T10](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t10_dane_teryt_sfp.xml) wziąłem liczbę zarejestrowanych, a z [T12](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t12_dane_teryt_sfp_zawieszone.xml) liczbę zawieszonych. W obu wybrałem tę samą kategorię osób fizycznych prowadzących działalność gospodarczą, tę samą gminę i ten sam miesiąc.

**Liczba niezawieszonych JDG = zarejestrowane JDG − zawieszone JDG.**

Porównanie obejmuje wszystkie miesiące 2024 r. oraz lipiec i grudzień każdego roku od 2020 do 2023. Łącznie to 20 par tablic. Dane miesięczne służą wyłącznie temu opracowaniu.

<details>
<summary>Łączenie tablic, kontrola danych i porównanie z panelem rocznym</summary>

- Kod TERYT złożyłem z pól województwa, powiatu i gminy (2 + 2 + 3 znaki). Zapis tekstowy pozwala zachować początkowe zera.
- Dla gmin miejsko-wiejskich użyłem wiersza całej gminy. W tych konkretnych tablicach dla Warszawy, Krakowa, Łodzi, Poznania i Wrocławia zsumowałem wiersz miasta z dzielnicami lub delegaturami, tak samo w T10 i T12.
- W [pliku T12 za wrzesień](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/89/1/202409_t12_dane_teryt_sfp_zawieszone.xml) pominąłem 3897 wierszy bez kodów terytorialnych. Dla 3936 wierszy z kodem porównałem liczby zawieszonych z [arkuszem GUS](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/89/1/tablice_internet_wrzesien_2024.xls) i uzyskałem zgodność.
- W każdym miesiącu 2024 r. udało się połączyć 2477 gmin. W żadnej liczba zawieszonych nie przekroczyła liczby wpisanych.
- Grudniowy stan z T10 zgadzał się z rocznym BDL w 2466 z 2477 gmin, w tym we wszystkich ośmiu opisanych powyżej. Przyczyny różnic w pozostałych 11 gminach nie ustaliłem. Dlatego do obliczeń wykorzystałem pary T10 i T12 z tej samej publikacji miesięcznej.

### Grudzień 2024 w rejestrze REGON

| Gmina | TERYT | Zarejestrowane | Zawieszone | Udział zawieszonych |
|---|---|---:|---:|---:|
| Krynica Morska | `2210011` | 401 | 218 | 54,36% |
| Rewal | `3205072` | 1297 | 762 | 58,75% |
| Łeba | `2208021` | 1042 | 501 | 48,08% |
| Jastarnia | `2211023` | 1012 | 735 | 72,63% |
| Zakopane | `1217011` | 4868 | 1004 | 20,62% |
| Karpacz | `0206011` | 809 | 182 | 22,50% |
| Gromadka | `0201032` | 278 | 72 | 25,90% |
| Warta Bolesławiecka | `0201062` | 620 | 164 | 26,45% |

</details>

## Granice dostępnych danych

- **[CEIDG](https://dane.biznes.gov.pl/)** — Do ustalenia, ilu przedsiębiorców regularnie wraca na sezon, potrzebna byłaby historia zawieszeń i wznowień tych samych działalności. W dostępnych materiałach nie potwierdziłem kompletności takiej historii.
- **[ZUS](https://psz.zus.pl/kategorie/ubezpieczeni/ubezpieczenie-zdrowotne)** — Nie znalazłem zestawienia, które dla poszczególnych gmin łączyłoby tytuł ubezpieczenia, rodzaj ulgi i datę pomiaru. Z wpisu w REGON nie można wywnioskować, jakie składki opłaca przedsiębiorca.
- **[Turystyka w BDL](https://bdl.stat.gov.pl/api/v1/subjects/P3186)** — Liczba miejsc noclegowych może pomóc porównać gminy pod względem zaplecza turystycznego. Do oceny faktycznego ruchu turystycznego potrzebowalibyśmy także informacji o wykorzystaniu tych miejsc.

Obliczenia na podstawie miesięcznych tablic REGON i Banku Danych Lokalnych GUS. Data dostępu 18.12.2026 r. [Warunki wykorzystania danych GUS](../01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md).

[Wróć do przeglądu źródeł](README.md) · [Przejdź do danych Atlasu](../README.md)
