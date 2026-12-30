# 05. Koncentracja i specjalizacja branżowa

[Analiza gospodarki](../README.md) · [Dane, wyniki i sposób obliczeń](01_JDG/README.md) · [Notebook](01_JDG/notebooks/01_Koncentracja_i_specjalizacja_JDG.ipynb)

**W gminie wiejskiej Bolesławiec w 2024 r. było 493 przedsiębiorców w budownictwie i zaledwie 2 w górnictwie i wydobywaniu.** Mimo to właśnie górnictwo wyróżniało się najbardziej na tle kraju.

Jak to możliwe? W tej gminie do górnictwa przypisano około 0,122% wpisów, a w Polsce około 0,057%. Lokalny udział był więc ponad dwukrotnie wyższy od krajowego. Gdybym organizował szkolenie dla dużej grupy przedsiębiorców, w pierwszej kolejności zainteresowałbym się jednak budownictwem.

Ten przykład pokazuje, dlaczego podczas analizy gmin warto odróżnić **liczebność branży** od jej **względnej specjalizacji**.

## Trzy miary, trzy zastosowania

Do porównania gmin wykorzystałem trzy wskaźniki jako rozszerzenie metod omawianych na kursie.

| Miara | Co pozwala ustalić | Jak odczytać wynik |
|---|---|---|
| CR3 | Jaka część wpisów przypada na trzy największe branże? | CR3 równe 60% oznacza, że w tych trzech branżach jest łącznie 60 na 100 wpisów przypisanych do branż. |
| HHI · indeks Herfindahla-Hirschmana | Jak równomiernie wpisy rozkładają się między wszystkie 19 grup PKD? | Im wyższy wynik, tym silniej wpisy skupiają się w niewielu grupach. |
| LQ · iloraz lokalizacji | Jak duży jest udział konkretnej branży w gminie w porównaniu z jej udziałem w Polsce? | LQ równe 2 oznacza dwukrotnie większy udział lokalny niż krajowy. |

CR3 i HHI opisują całą strukturę gminy. LQ liczymy osobno dla każdej branży. Wszystkie trzy miary dotyczą osób fizycznych ujętych w REGON. Na ich podstawie nie można określić siły rynkowej przedsiębiorstw ani ich udziału w sprzedaży.

## Wyniki trzech porównań

**1. Wśród małych gmin udział największej branży jest bardziej zróżnicowany.** Wielkość gminy mierzyłem tu liczbą osób przypisanych do branż. Rozstęp międzykwartylowy udziału największej branży wyniósł 7,27 punktu procentowego w grupie najmniejszych gmin i 5,19 p.p. w grupie największych. Wynik wspiera pierwszą hipotezę.

**2. Największa branża i najwyższe LQ rzadko wskazują tę samą działalność.** Wśród 2451 gmin bez remisów obie miary wskazały tę samą branżę w 262 przypadkach (10,69%). W 493 spośród 2477 gmin za najwyższym LQ stał pojedynczy wpis.

**3. Gminy o bardziej zróżnicowanej strukturze wykazywały mniejsze wahania tempa zmian.** Tak wygląda wynik dla całej próby 2418 gmin. Kiedy porównałem osobno gminy podobnego rodzaju i wielkości, związek osłabł, a w części grup zmienił kierunek. Trzy roczne pomiary tempa to za mało, by uznać, że sama różnorodność branż chroni przed wahaniami.

W [kolejnej analizie](../06_Zaleznosci_spoleczno_gospodarcze/README.md) wracamy do tego wyniku i sprawdzamy, co wnosi uwzględnienie bezrobocia oraz gęstości zaludnienia.
