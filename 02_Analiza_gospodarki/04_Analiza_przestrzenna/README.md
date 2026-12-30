# 04. Analiza przestrzenna

[Analiza gospodarki](../README.md) · [Plan analizy JDG](01_JDG/README.md)

**Plan rozwoju Atlasu.** W wersji 1.0 porównujemy gminy i województwa. Badanie sąsiedztwa gmin i dostępności usług pozostawiłem na kolejny etap.

Wyobraźmy sobie, że biuro rachunkowe chce uruchomić dyżury dla przedsiębiorców w sąsiednich miejscowościach. W których gminach warto najpierw sprawdzić zainteresowanie? Duża liczba działalności w przeliczeniu na mieszkańca może iść w parze z niewielką liczbą wpisów na kilometr kwadratowy.

## Dwa spojrzenia na tę samą gminę

W poniższym **przykładzie z fikcyjnymi danymi** obie gminy mają po 1000 zarejestrowanych przedsiębiorców.

| Gmina | Mieszkańcy | Powierzchnia | Wpisy na 1000 mieszkańców | Wpisy na km² |
|---|---:|---:|---:|---:|
| A | 10 000 | 200 km² | 100 | 5 |
| B | 20 000 | 50 km² | 50 | 20 |

W gminie A na 1000 mieszkańców przypada dwa razy więcej wpisów. W gminie B na kilometr kwadratowy przypada ich cztery razy więcej. Gdy planujemy dojazdy, warto sprawdzić także rozmieszczenie miejscowości. Nawet w rozległej gminie większość przedsiębiorców może skupiać się w jednej z nich.

## Pytania do sprawdzenia

1. **Czy podobny wynik województwa oznacza podobną sytuację w jego gminach?** Spodziewam się, że wśród województw o zbliżonej liczbie wpisów na 1000 mieszkańców znajdą się zarówno regiony z dość wyrównanymi wynikami gmin, jak i takie, w których różnice są duże.
2. **Jak zmieni się kolejność powiatów po zmianie wskaźnika?** Porównam miejsca w rankingach według liczby wpisów na 1000 mieszkańców i na kilometr kwadratowy.
3. **Czy podobne gospodarczo gminy leżą obok siebie?** W [segmentacji gospodarczej](../07_Segmentacja_gospodarcza/01_JDG/README.md) podobieństwo wynika z cech gmin. Aby zbadać sąsiedztwo, trzeba jeszcze sprawdzić przebieg granic.

Pierwsze dwa porównania można wykonać na obecnym panelu GUS. Do trzeciego planuję wykorzystać [Państwowy Rejestr Granic](../../01_Dane/09_PRG/README.md). Do oceny dojazdu potrzebne byłyby dodatkowo informacje o sieci drogowej i czasie podróży.

Po włączeniu danych o spółkach z [KRS](../../01_Dane/03_KRS/README.md) warto osobno porównać rozmieszczenie ich siedzib i wpisów JDG. Adres rejestrowy nie zawsze wskazuje miejsce, w którym przedsiębiorca przyjmuje klientów.

**Kolejna wykonana analiza** obejmuje [koncentrację i specjalizację branżową](../05_Koncentracja_i_specjalizacja/README.md).
