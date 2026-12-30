# P002 · karta danych i kalendarz informacji

**Co mierzę.** Dla całej gminy z kodem TERYT oraz roku Y prognozuję roczną liczbę nowych rejestracji osób fizycznych sektora prywatnego w REGON (P2823, 153362). Przyjmuję stan wiedzy na 31 grudnia Y−1. Korzystam z ostatniego założonego pełnego rocznika s = Y−2. Na przykład w grudniu 2022 r. używam pomiarów za 2021 r. do prognozy 2023 r. Samo wznowienie działalności nie jest nową rejestracją.

Źródłem jest Główny Urząd Statystyczny, Bank Danych Lokalnych, [bdl-v1, dokumentacja, licencja i odtworzenie](../../01_Dane/01_GUS_BDL/README.md). Używam jednej migawki z grudnia 2026 r. Wersję identyfikuje SHA-256 w [metryce eksperymentu](results/kandydat.json). Kod nie zmienia panelu. Obliczenia, połączenia, prognozy i wykresy są opracowaniem własnym.

## Jeden wiersz zbioru uczącego

Dla prognozy na 2023 r. ustawiam się w sytuacji z 31 grudnia 2022 r. Ostatni dostępny rocznik w symulacji to 2021. Pomiar z tego roku pojawia się w dwóch różnych rolach.

| Zastosowanie | Cechy `X` | Wynik `y` |
|---|---|---|
| Najnowszy przykład treningowy | Stan i historia gminy do 2019 r. | Rejestracje w 2021 r. |
| Prognoza walidacyjna | Stan i historia gminy do 2021 r. | Rejestracje w 2023 r., dołączone dopiero do oceny |

Liczba rejestracji z 2021 r. może więc być znanym wynikiem treningowym i jednocześnie cechą następnej prognozy. Zawsze liczy się to, co było dostępne w chwili podejmowania decyzji.

## Czy dane mogły być dostępne w dniu decyzji?

To **symulacja retrospektywna**. Porównałem daty wybranych publikacji GUS z terminem prognozy. Pozwala to oszacować opóźnienie publikacji. Publikacja tematyczna nie potwierdza daty załadowania każdej gminnej wartości w BDL. Nie mam historycznych migawek ani pełnego kalendarza rewizji dla każdej zmiennej. Nie twierdzę, że w dniu decyzji znałem dokładnie obecną wersję liczb.

| Wskaźniki A i źródła pochodnych | Kontrola publikacji | Czego nie rozstrzyga |
|---|---|---|
| Stan P3007/271512 i sekcje PKD, rejestracje P2823/153362, wyrejestrowania P2824/153390 | Miesięczne informacje REGON za [grudzień 2018](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2018%2C4%2C18.html?contrast=default) z 07.01.2019 i [grudzień 2021](https://publikacje.new.stat.gov.pl/portal-publikacje/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2021) z 11.01.2022. Także [kalendarz 11.01.2024](https://stat.gov.pl/kalendarium/11-01-2024.html) dla grudnia 2023. | Grudniowe dane pojawiały się po końcu roku. Nie korzystam z pełnego Y−1. Komunikat miesięczny nie jest dowodem tożsamości z ostatecznym rocznym przepływem BDL. |
| Ludność P1342/34038, wiek produkcyjny P1342/152, przyrost naturalny P1873/68 | [Ludność i ruch naturalny za 2021](https://publikacje.new.stat.gov.pl/portal-publikacje/ludnosc-stan-i-struktura-oraz-ruch-naturalny-w-przekroju-terytorialnym-w-2021-r-stan-w-dniu-31-grudnia), 14.10.2022, przed decyzją 31.12.2022. | Zmiany podstawy bilansów ludności po spisie i późniejsze korekty dotyczą też wskaźników z ludnością w mianowniku. |
| Bezrobotni zarejestrowani P1944/10514 | [GUS za grudzień 2021](https://stat.gov.pl/obszary-tematyczne/rynek-pracy/bezrobocie-rejestrowane/bezrobotni-zarejestrowani-i-stopa-bezrobocia-stan-w-koncu-grudnia-2021-r-%2C2%2C113.html), 26.01.2022. | Publikacja w przekroju powiatowym jest jedynie wskazówką dotyczącą terminu. Szczególnie tu trzeba sprawdzić publikację gminną przed rzeczywistym użyciem. |
| Powierzchnia P1410/1 | [Powierzchnia i ludność w 2021](https://stat.gov.pl/obszary-tematyczne/ludnosc/ludnosc/powierzchnia-i-ludnosc-w-przekroju-terytorialnym-w-2021-roku%2C7%2C18.html?contrast=default), 22.07.2021, powierzchnia według stanu na 1 stycznia. | Data przekroju może różnić się od daty stanu ludności i przedsiębiorców. |

Dla faktycznego zastosowania potrzebowałbym wersji z datą publikacji najpóźniej w dniu decyzji. Przy opóźnieniu cofnąłbym dany pomiar i przeliczył walidację, łącznie z regułą odniesienia, gdyby brak dotyczył rejestracji. Sam odstęp czasowy nie usuwa ryzyka późniejszych rewizji. Wcześniejsze analizy opisowe, w tym z 2024 r., inspirowały wybór rodzin cech. W P002 nie używam z nich wyuczonych parametrów, przypisań ani liczb z 2024 r. Walidacja rozwojowa nie jest niezależnym testem końcowym.

## Od panelu do próby

1. W [module danych](src/dane_p002.py) wybieram wiersze z lat 2012–2023. Z 29 734 wierszy panelu w tych latach 24 776 może mieć etykietę od 2014 r. Początkowe dwa lata są potrzebne jako historia.
2. [Łączę dokładne lata](../wspolne/czas.py) po siedmiocyfrowym kodzie gminy. Warunek obecności w s, Y−1 i Y wyłącza 136 par. Liczę 24 640 obserwacji z y za 2014–2023. Wejścia mają lata 2012–2021. Osiem pól A i cel są kompletne. Każdy wariant ma te same klucze.
3. Ciągłość kodu sprawdzam po fakcie, wyłącznie do oceny. Nie przechodzę przez zmianę kodu po samej nazwie. Ryzyko selekcji dotyczy nowych i przekształconych gmin. Niezmieniony kod nie gwarantuje stałych granic. W notebooku 01 sprawdzam też zmiany powierzchni. Suma błędów dotyczy próby porównywalnych gmin.
4. Najwcześniejszy trening walidacji ma 12 345 wierszy. Dla każdej metody oceniam 9835 z 9909 prognoz. [Brakujące pomiary](../wspolne/results/braki.csv) pozostają bez oceny. Kolejne wyniki tej samej gminy są zależne. Taki podział odpowiada planowaniu w znanych gminach. Przenoszenie rozwiązania na całkiem nowe terytoria wymagałoby osobnej oceny grupowej.

## Jak buduję wejścia

| Zestaw | Uzasadnienie i reguły |
|---|---|
| A · 8 | Trzy miary rejestru oddają rozmiar i przepływy. Ludność, wiek produkcyjny, bezrobotni, powierzchnia i przyrost naturalny opisują skalę oraz otoczenie. R(s) jest też prognozą odniesienia. |
| B · 19 | Do A dodaję R(s) − R(s−1), średnią R z trzech kolejnych lat do s, R na 1000 mieszkańców, ludność na km², procent ludności w wieku produkcyjnym i bezrobotnych na 100 osób w tym wieku. Udziały F, G, I w stanie ogółem opisują branże. HHI i CR3 liczę na sumie wpisów przypisanych do 19 grup. Te dwa wskaźniki mierzą odpowiednio skupienie całej struktury i udział trzech największych branż. |
| C · 22 po przetworzeniu | Do B dodaję trzy odległości euklidesowe od centrów struktury branż. K-Means uczę na 19 udziałach stanu w punktach procentowych z mianownikiem ogółem. Każdy treningowy wiersz ma taką samą wagę, więc gminy z dłuższą historią występują częściej. Nie wyrównuję wariancji branż. |

W 2523 wierszach brakuje różnicy rejestracji. Stosuję medianę wyliczoną wyłącznie na treningu danego podziału. Pełnej trzyletniej średniej brakuje 5032 razy, w tym w 57 wierszach walidacji. Przy krótkiej historii przyjmuję R(s) jako wartość zastępczą. Dzięki temu nawet pierwszy trening strojenia, bez pełnych okien, ma zdefiniowaną cechę. Zachowuję braki pierwotnej średniej do kontroli.

Pomijam identyfikatory i nazwy, aby nie kodować tożsamości gminy. Rozmiar, rodzaj i profil służą do kontroli błędów. Pomijam przepływy branżowe dostępne dopiero od 2019 r., pracujących od 2022 r., migracje z luką w 2015 r. i nominalne finanse wymagające dodatkowej oceny porównywalności. Nie wprowadzam wszystkich udziałów osobno do regresji, bo są silnie powiązane przez wspólną sumę. Nie używam przyszłych stanów, przepływów ani składników celu.

[Instrukcja P002](README.md) · [Operacje krok po kroku](notebooks/03_Historia_i_baseline.ipynb) · [Protokół](PROTOKOL.md)
