# 03. Dynamika gospodarcza

[Analiza gospodarki](../README.md) · [Dane, notebooki i wyniki dla JDG](01_JDG/README.md)

**W 2024 r. w Olszance i Sławatyczach zarejestrowano dokładnie tyle działalności, ile wyrejestrowano.** Czy to znaczy, że w obu gminach liczba przedsiębiorców pozostała bez zmian?

| Gmina i kod TERYT | Stan na koniec 2023 r. | Rejestracje w 2024 r. | Wyrejestrowania w 2024 r. | Stan na koniec 2024 r. |
|---|---:|---:|---:|---:|
| Olszanka (`1410032`) | 201 | 7 | 7 | 192 |
| Sławatycze (`0601142`) | 109 | 13 | 13 | 109 |

W Sławatyczach liczba wpisów się nie zmieniła. W Olszance ubyło dziewięć.

To częsta sytuacja. W latach 2013–2024 odnotowałem **587 porównań z zerowym saldem**. Tylko w 68 z nich liczba wpisów pozostała taka sama. W 337 przypadkach spadła, a w 182 wzrosła.

Z perspektywy lokalnego biura rachunkowego ważna jest jeszcze inna różnica. W Sławatyczach było mniej przedsiębiorców, ale nowych rejestracji odnotowano tam prawie dwa razy więcej niż w Olszance (13 wobec 7). Przy planowaniu obsługi nowych klientów przyda się więc liczba rejestracji. Ilu przedsiębiorców zechce skorzystać z usług biura, z tych danych już się nie dowiemy.

## Trzy miary zmian

- **Zmiana stanu** to różnica między liczbą zarejestrowanych osób na koniec dwóch kolejnych lat. Gdy dzielimy ją przez stan sprzed roku i mnożymy przez 100, otrzymujemy tempo zmiany w procentach.
- **Saldo rejestracji** obliczamy, odejmując wyrejestrowania od rejestracji z tego samego roku.
- **Rotacja** pokazuje, ile zdarzeń obu rodzajów przypada na 100 osób zarejestrowanych na koniec poprzedniego roku. W Olszance było to 6,97, a w Sławatyczach 23,85. Liczymy zdarzenia, więc jedna osoba może wystąpić w rachunku więcej niż raz.

## Dwie hipotezy o gminach

W [analizie gmin](01_JDG/notebooks/02_Dynamika_przedsiebiorczosci_w_gminach.ipynb) sprawdziłem dwie hipotezy na danych z lat 2012–2024.

| Hipoteza | Wynik |
|---|---|
| Po roku wzrostu liczba przedsiębiorców częściej rośnie ponownie, niż spada. | Tak. Kolejny wzrost wystąpił w 84,60% przypadków, a spadek w 13,57%. W pozostałych przypadkach stan się nie zmienił. |
| Przy zerowym saldzie mediana rotacji jest wyższa w gminach miejskich niż w wiejskich. | Wyniki wskazują odwrotną kolejność. W gminach miejskich mediana wyniosła 16,40 zdarzenia na 100 osób, a w wiejskich 17,35. |

Pierwszy wynik warto zestawić z częstością wzrostów w całej porównywanej próbie. Bez względu na to, co wydarzyło się rok wcześniej, wzrosty stanowiły **79,74%** przypadków. Po roku wzrostu ten odsetek był wyższy o 4,86 punktu procentowego. To ważne przy ocenie, ile naprawdę wnosi znajomość poprzedniego wyniku.

## Od gminy do kraju i branż

W [części krajowej](01_JDG/notebooks/01_Dynamika_przedsiebiorczosci_w_Polsce.ipynb) porównujemy tempo wzrostu z przyrostem liczby wpisów. W [części branżowej](01_JDG/notebooks/03_Dynamika_branzowa.ipynb) wracamy do [struktury branżowej](../02_Struktura_branzowa/README.md) i sprawdzamy, kiedy budownictwo wyprzedziło handel pod względem liczby gmin, w których zajmuje pierwsze miejsce.

W tej wersji Atlasu badam przedsiębiorczość rejestrową osób fizycznych. Dane GUS obejmują również działalności zawieszone. Liczby zbiorcze pozwalają opisać rozwój gminy, ale do ustalenia, ile konkretnych firm przetrwało pięć lat, potrzebowalibyśmy historii poszczególnych działalności.
