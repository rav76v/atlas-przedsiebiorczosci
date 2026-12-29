# 02. Analiza gospodarki

**Ilu przedsiębiorców przypada na 1000 mieszkańców?** W 2024 r. w Polsce było ich **100,23**. W połowie gmin wskaźnik nie przekraczał **77,34**. Skąd ta różnica? W pierwszym obliczeniu liczy się każdy mieszkaniec, w drugim każda gmina ma jeden głos. [Pierwszy notebook](01_Charakterystyka_populacji/01_JDG/notebooks/01_Charakterystyka_populacji_JDG.ipynb) pokazuje oba rachunki oraz średnią przy równych wagach gmin (81,16).

## Sześć pytań o gospodarkę gmin

Wybierz temat, aby poznać hipotezy. W ostatniej kolumnie znajdziesz obliczenia, wyniki i odnośniki do notebooków. Numery odpowiadają obszarom z oryginalnego planu badań.

| Temat | Pytanie do sprawdzenia | Wyniki i ćwiczenia |
|---|---|---|
| [01. Populacja](01_Charakterystyka_populacji/README.md) | Jak wielkość gminy wpływa na obraz kraju? | [Trzy sposoby liczenia](01_Charakterystyka_populacji/01_JDG/README.md) |
| [02. Branże](02_Struktura_branzowa/README.md) | Dlaczego w Polsce prowadzi handel, a w większości gmin budownictwo? | [Udziały 19 grup PKD](02_Struktura_branzowa/01_JDG/README.md) |
| [03. Dynamika](03_Dynamika_gospodarcza/README.md) | Jak to możliwe, że saldo rejestracji jest dodatnie, a liczba przedsiębiorców maleje? | [Polska, gminy i branże](03_Dynamika_gospodarcza/01_JDG/README.md) |
| [05. Koncentracja i specjalizacja](05_Koncentracja_i_specjalizacja/README.md) | Kiedy branża z jedną osobą może najbardziej wyróżniać gminę na tle kraju? | [HHI, CR3 i LQ](05_Koncentracja_i_specjalizacja/01_JDG/README.md) |
| [06. Otoczenie gminy](06_Zaleznosci_spoleczno_gospodarcze/README.md) | Czy ten sam związek widać dla wszystkich gmin i dla samej wsi? | [Korelacje i modele opisowe](06_Zaleznosci_spoleczno_gospodarcze/01_JDG/README.md) |
| [07. Segmentacja](07_Segmentacja_gospodarcza/README.md) | Czy podobieństwo branżowe oznacza podobną dynamikę? | [Trzy segmentacje i wyszukiwanie gmin](07_Segmentacja_gospodarcza/01_JDG/README.md) |

**Wskazówka do interpretacji.** W 493 gminach najwyższy iloraz lokalizacji (LQ) w 2024 r. dotyczył jednej osoby. Taki wynik jest możliwy przy bardzo małym udziale branży w kraju. Zanim nazwiesz branżę filarem lokalnej gospodarki, sprawdź jej liczebność, udział i podstawę odniesienia.

## Jak korzystać z notebooków

Zapisane tabele i wykresy można obejrzeć bez uruchamiania kodu. W [JupyterLab](../README.md#pierwsze-uruchomienie) otwórz katalog wybranego tematu, a następnie `01_JDG/notebooks`. Dziewięć ćwiczeń opisowych działa na lokalnym panelu bdl-v1. [Modele opisowe](06_Zaleznosci_spoleczno_gospodarcze/01_JDG/notebooks/03_Modele_opisowe.ipynb) oglądaj z zapisanymi wynikami. Wykonanie tego notebooka ponownie dopasowuje regresje i drzewo.

Polecenie `make test-analizy` w katalogu głównym sprawdza funkcje obliczające wskaźniki. Uruchamia pytest w jednorazowym kontenerze bez bazy i bez uczenia modeli. W JupyterLab panel i moduły obliczeń są dostępne do odczytu. W katalogach notebooków 01–06 można zapisywać zmiany. Cztery notebooki segmentacji są udostępnione do odczytu. Każdy przy wykonaniu dopasowuje modele. Do sprawdzenia gotowej tabeli i przykładu Karpacza służy `make test-segmenty`.

## Kogo i co liczę w pilotażu

**JDG** to roboczy skrót dla osób fizycznych prowadzących działalność gospodarczą ujętych w statystykach REGON publikowanych przez GUS w Banku Danych Lokalnych. W stanie P3007 GUS wyłącza osoby prowadzące wyłącznie indywidualne gospodarstwa rolne. Liczę osoby według przeważającej działalności na koniec roku. Z wpisu do rejestru nie wywnioskuję, czy ktoś rzeczywiście pracował danego dnia. Nie utożsamiam tej liczby z aktywnymi wpisami CEIDG, wszystkimi przedsiębiorstwami ani miejscami pracy.

Rejestracje i wyrejestrowania ogółem pochodzą z P2823 i P2824. Obejmują osoby fizyczne sektora prywatnego rejestrowane lub wyrejestrowywane w ciągu roku. Zawieszenie działalności nie oznacza wyrejestrowania. W P3940 i P3942 wybieram przepływy tej formy prawnej według branż. Dane zagregowane nie pozwalają śledzić losów konkretnej osoby.

**Jeden wiersz to cała gmina w danym roku.** Kluczem jest para `teryt` i `rok`. Siedmiocyfrowy kod TERC zachowuję jako tekst. Rodzaje 1, 2 i 3 oznaczają gminy miejskie, wiejskie i miejsko-wiejskie. Części miejskiej i wiejskiej tej ostatniej nie doliczam drugi raz. `gmina` służy do opisu, bo nazwy mogą się powtarzać.

## Dane i zasady obliczeń

- Wydanie [bdl-v1](../01_Dane/01_GUS_BDL/README.md) zawiera 34 690 wierszy i 86 kolumn za lata 2012–2025. Do badań, hipotez, skalowania i grupowania wybieram wyłącznie lata **2012–2024** lub krótsze okresy wskazane w planach. Rok 2025 wyłączam z opisu gospodarki.
- Nazwy w polu „Kolumny” pochodzą z [panel.csv](../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv). We wszystkich planach używam klucza `teryt` i `rok`. W pierwszej analizie obliczyłem trzy wskaźniki. [Funkcję do ponownego użycia](01_Charakterystyka_populacji/01_JDG/src/wskazniki_jdg.py) można wywołać niezależnie od notebooka. [Udziały 19 grup PKD](02_Struktura_branzowa/01_JDG/src/udzialy_pkd.py) liczę w ten sam sposób z przekazanej tabeli. [Cechy historyczne](03_Dynamika_gospodarcza/01_JDG/src/dynamika_jdg.py) wymagają uporządkowania lat w ramach tego samego kodu. Do [HHI, CR3 i LQ](05_Koncentracja_i_specjalizacja/01_JDG/src/koncentracja_jdg.py) używam sumy przypisanych liczebności, zachowując obok oficjalny stan. Zachowuję oryginalne wydanie bez zmian.
- We wzorach `N` oznacza `przedsiebiorcy`, `N_poprz` to stan tej samej gminy rok wcześniej, `L` oznacza `ludnosc`, a `s` jest jedną z 19 grup PKD 2007 (A–R i STU). W rodzinach kolumn gwiazdka oznacza dowolną z tych grup. Ułamek 0,12 po pomnożeniu przez 100 daje 12%.
- Liczę ilorazy tylko dla dodatnich mianowników i kompletnych składników. Zero w liczniku jest pomiarem. Brak pozostawiam jako brak i podaję liczbę wyłączonych obserwacji. Porównując lata, sprawdzam ciągłość kodu i możliwe zmiany obszaru.
- Weryfikuję definicje w [słowniku](../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv), [pokrycie roczników](../01_Dane/01_GUS_BDL/processed/bdl-v1/pokrycie.csv) i [raport jakości](../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md). Odtworzenie danych opisują [lekcje GUS](../01_Dane/01_GUS_BDL/notebooks/README.md).

## Ponowne wykorzystanie wskaźników

- **Opis a prognoza.** Powyższe analizy kończą się najpóźniej w 2024 r. W [trzech zadaniach prognostycznych](../README.md#trzy-pytania-o-gminę) symulacja decyzji z 31 grudnia 2024 r. korzysta wyłącznie z danych do 2023 r. Przed obliczeniem wskaźnika trzeba sprawdzić dostępność obu składników w dniu decyzji. Późniejsze rewizje danych ograniczają wierność symulacji.
- **Reguły zależne od danych.** Progi wyznaczane z rozkładu cech i segmentację wykorzystywaną do prognozowania należy dopasowywać w obrębie treningu danego okna. Przypisania z opisu 2024 r. nie są wejściem prognozy. Podział na powiaty w modelach opisowych bada przenoszenie zależności między obszarami. Prognozowanie kolejnych lat dla znanych gmin wymaga sprawdzenia kolejności czasu.
- **Granice wniosków.** Wynagrodzenia opisują powiat. Korelacje między jednostkami terytorialnymi nie dowodzą związku przyczynowego ani zależności na poziomie pojedynczej firmy. [Tabela cech](06_Zaleznosci_spoleczno_gospodarcze/01_JDG/CECHY.md) podaje wzory i dostępne roczniki.

Notebooki zachowują perspektywę z czasu badania. Wzmianki o odłożeniu roku 2025 opisują ówczesny plan. [Jednorazowy test](../README.md#co-pokazał-test) został już przeprowadzony i pozostaje poza tymi ćwiczeniami.

## Dwa pytania na kolejny etap

- [04. Analiza przestrzenna](04_Analiza_przestrzenna/README.md) — czy różnice między powiatami pozostają widoczne po uwzględnieniu powierzchni i rodzaju gmin?
- [08. Anomalie i stabilność](08_Anomalie_i_stabilnosc/README.md) — kiedy nietypowa zmiana uzasadnia sprawdzenie danych i rozmowę z samorządem?

To plany badań. Dla każdej kolejnej populacji, np. spółek, trzeba na nowo ustalić definicję podmiotu, datę i lokalizację obserwacji.
