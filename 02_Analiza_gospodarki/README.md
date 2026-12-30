# 02. Analiza gospodarki gmin

W 2024 r. krajowy wskaźnik przedsiębiorczości wyniósł **100,23 JDG na 1000 mieszkańców**. W **2059 z 2477 gmin**, czyli w ponad 83% gmin, wskaźnik był niższy. Skąd tak duża różnica?

Przy obliczaniu wyniku dla Polski większą wagę mają ludniejsze gminy. Widać to na przykładzie 302 gmin miejskich. Stanowiły zaledwie 12,2% wszystkich gmin, a skupiały 47,5% mieszkańców i 54,2% przedsiębiorców. Jeśli chcemy opisać typową gminę, warto spojrzeć na środek uporządkowanego zestawienia. Tam znajdziemy **77,34 JDG na 1000 mieszkańców**.

Od tego porównania zaczynamy [pierwszą analizę](01_Charakterystyka_populacji/01_JDG/notebooks/01_Charakterystyka_populacji_JDG.ipynb). Później sprawdzamy, czym gminy różnią się pod względem branż i tempa rozwoju oraz jak wybrać dla nich sensowną grupę porównawczą.

## Zakres Atlasu 1.0

W pierwszej wersji Atlasu skupiłem się na **przedsiębiorczości rejestrowej osób fizycznych**. W projekcie używam dla tej grupy skrótu **JDG**. Podstawą analizy są zbiorcze statystyki rejestru REGON publikowane przez GUS w Banku Danych Lokalnych.

- **Stan na koniec roku** obejmuje również działalności zawieszone. W podgrupie P3007 GUS pomija osoby prowadzące wyłącznie indywidualne gospodarstwa rolne. Sam wpis nie pozwala ustalić, czy przedsiębiorca w grudniu obsługiwał klientów.
- **Rejestracje i wyrejestrowania** dotyczą zdarzeń w ciągu roku. Liczby ogółem pochodzą z P2823 i P2824, a podział na branże z P3940 i P3942. Zawieszenie działalności nie jest wyrejestrowaniem.
- **Otoczenie gminy** opisujemy m.in. przez liczbę i strukturę wieku mieszkańców, powierzchnię, migracje, bezrobocie i finanse samorządu. Przeciętne wynagrodzenie brutto znamy na poziomie powiatu.

Jeden wiersz [panelu GUS](../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) opisuje całą gminę w jednym roku. Znamy liczbę przedsiębiorców w gminie, ale nie znamy przychodów poszczególnych firm, ich klientów ani liczby utworzonych przez nie miejsc pracy. Spółki i inne formy organizacyjne pozostają poza zakresem tej wersji.

## Sześć pytań o gospodarkę gmin

W pierwszej kolumnie znajdziesz założenia badania. Ostatnia prowadzi do wyników i notebooków. Numery 04 i 08 zostawiłem dla dwóch planowanych analiz.

| Obszar | Pytanie badawcze | Wybrane wyniki |
|---|---|---|
| [01. Charakterystyka populacji](01_Charakterystyka_populacji/README.md) | Jak porównać gminy o różnej liczbie mieszkańców? | [Dwa Bolesławce zmieniają kolejność po przeliczeniu wyniku na 1000 mieszkańców.](01_Charakterystyka_populacji/01_JDG/README.md) |
| [02. Struktura branżowa](02_Struktura_branzowa/README.md) | Czy największa branża w kraju dominuje też w większości gmin? | [W Polsce prowadziły handel i naprawy. W 1347 gminach samodzielnym liderem było budownictwo.](02_Struktura_branzowa/01_JDG/README.md) |
| [03. Dynamika gospodarcza](03_Dynamika_gospodarcza/README.md) | Czy dodatnie saldo rejestracji oznacza wzrost liczby przedsiębiorców? | [W 1406 porównaniach kolejnych lat saldo było dodatnie, chociaż stan się zmniejszył.](03_Dynamika_gospodarcza/01_JDG/README.md) |
| [05. Koncentracja i specjalizacja](05_Koncentracja_i_specjalizacja/README.md) | Kiedy mała branża szczególnie wyróżnia gminę na tle Polski? | [W 493 gminach za najwyższym wskaźnikiem specjalizacji stała jedna osoba.](05_Koncentracja_i_specjalizacja/01_JDG/README.md) |
| [06. Zależności społeczno-gospodarcze](06_Zaleznosci_spoleczno_gospodarcze/README.md) | Jak wielkość gminy wpływa na interpretację związku bezrobocia z przedsiębiorczością? | [Po przeliczeniu obu liczb na odpowiednie grupy ludności korelacja zmieniła znak.](06_Zaleznosci_spoleczno_gospodarcze/01_JDG/README.md) |
| [07. Segmentacja gospodarcza](07_Segmentacja_gospodarcza/README.md) | Które gminy są najbardziej podobne do Karpacza? | [Według struktury branżowej najbliżej jest Zakopane, według dynamiki Radłów, a według otoczenia Wisła.](07_Segmentacja_gospodarcza/01_JDG/README.md) |

## Co łączy te analizy

**Wybór punktu odniesienia.** W gminie wiejskiej Bolesławiec w 2024 r. w budownictwie figurowały 493 osoby, a w górnictwie i wydobywaniu tylko dwie. Budownictwo było największą branżą. Górnictwo miało jednak najwyższy iloraz lokalizacji (LQ), ponieważ jego udział w gminie był około 2,13 razy większy niż udział tej branży w całym kraju. Przy ocenie specjalizacji warto więc pokazać obok wskaźnika także liczbę osób.

**Sprawdzenie, gdzie model się myli.** W części 06 regresja szacuje liczbę przedsiębiorców na 1000 mieszkańców na podstawie cech otoczenia gminy. W części 07 zestawiamy jej błędy z segmentacją branżową. W każdej z **41 gmin** o profilu zakwaterowania i gastronomii model zaniżył wynik. Wśród nich znalazły się Rewal, Łeba i Jastarnia.

To prowadzi do kolejnego pytania. Czy w gminach turystycznych liczba stałych mieszkańców wystarcza do opisania lokalnego rynku? Sezonowe zawieszenia działalności i klienci spoza gminy to możliwe tropy. Sam rozkład błędów nie rozstrzyga o ich wpływie. [Porównanie segmentów i błędów regresji](07_Segmentacja_gospodarcza/01_JDG/notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb)

## Dane i zasady obliczeń

[Wydanie bdl-v1](../01_Dane/01_GUS_BDL/README.md) obejmuje 34 690 wierszy i 86 kolumn za lata 2012–2025. W tej części korzystamy z **32 211 par gmina–rok za lata 2012–2024** lub z krótszych okresów wskazanych w poszczególnych badaniach. Przekrój za 2024 r. obejmuje 2477 gmin.

- **Identyfikacja gminy.** Kluczem jest para `teryt` i `rok`. Siedmiocyfrowy kod TERC przechowujemy jako tekst. Dla gmin miejsko-wiejskich uwzględniamy całą gminę, aby uniknąć ponownego doliczenia miasta i obszaru wiejskiego. Przy porównywaniu lat sprawdzamy ciągłość kodu i możliwe zmiany granic.
- **Oznaczenia.** We wzorach `N` oznacza liczbę przedsiębiorców, `N_poprz` stan w tej samej gminie rok wcześniej, `L` liczbę mieszkańców, a `s` jedną z 19 grup PKD 2007 (A–R oraz STU). W zapisie `stan_*` gwiazdka zastępuje symbol grupy.
- **Braki i zera.** Iloraz obliczamy dla znanych składników i dodatniego mianownika. Zero w liczniku daje wynik zero. Jeśli pomiaru brakuje, pozostawiamy brak i sprawdzamy, ile obserwacji można porównać.
- **Udziały branż.** W części 02 udział branży odnosimy do oficjalnej liczby przedsiębiorców. W części 05 do obliczenia koncentracji (HHI, CR3) i specjalizacji (LQ) używamy sumy osób przypisanych do branż. W 2024 r. w 12 gminach suma ta była o jedną osobę niższa od stanu ogółem.

Definicje wskaźników zawiera [słownik GUS](../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv). Dostępność pomiarów można sprawdzić w [zestawieniu roczników](../01_Dane/01_GUS_BDL/processed/bdl-v1/pokrycie.csv) i [raporcie jakości](../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md).

## Ponowne wykorzystanie wskaźników

W [trzech problemach biznesowych](../03_Problemy_biznesowe/README.md) sprawdzamy, czy wiedza o gminach pomaga przewidzieć zmianę liczby przedsiębiorców, liczbę nowych rejestracji i ryzyko spadku. Przydają się te same [wzory i funkcje](06_Zaleznosci_spoleczno_gospodarcze/01_JDG/CECHY.md). Ważne jest, z którego roku pochodzą dane użyte do obliczeń.

| Cel | Jak sprawdzamy wynik |
|---|---|
| Opis różnic między gminami w 2024 r. | W części 06 odkładamy całe powiaty i sprawdzamy, jak model radzi sobie w pominiętych obszarach. |
| Prognoza na kolejny rok dla znanych gmin | Zachowujemy kolejność lat. Progi i segmenty wyznaczane z danych dopasowujemy wyłącznie na zbiorze treningowym danego podziału. |

Dla prognozy na 2025 r. przyjąłem datę decyzji **31 grudnia 2024 r.** i dane dostępne w symulacji do **2023 r.** Segmenty opisujące gminy w 2024 r. nie trafiły do danych wejściowych prognozy. Możliwe rewizje danych GUS i niepełna historia publikacji ograniczają dokładność odtworzenia warunków z tamtego dnia.

Wzmianki w notebookach o odłożeniu 2025 r. odnoszą się do etapu badań. [Test końcowy](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md) został już przeprowadzony.

## Jak korzystać z notebooków

Zapisane tabele i wykresy można obejrzeć bez uruchamiania kodu. Po [uruchomieniu środowiska](../INSTALL.md) w JupyterLab wybierz temat i otwórz jego podkatalog `01_JDG/notebooks/`.

- Dziewięć notebooków opisowych korzysta z lokalnego panelu. Można je uruchamiać niezależnie od ćwiczeń z pobierania danych.
- [Modele opisowe](06_Zaleznosci_spoleczno_gospodarcze/01_JDG/notebooks/03_Modele_opisowe.ipynb) i cztery notebooki segmentacji przy wykonaniu ponownie dopasowują modele. Do przeglądu wystarczą zapisane wyniki. Notebooki segmentacji są w JupyterLab dostępne tylko do odczytu.
- `make test-analizy` sprawdza funkcje obliczające wskaźniki. `make test-segmenty` sprawdza m.in. [gotową tabelę segmentów](07_Segmentacja_gospodarcza/01_JDG/results/segmenty_2024.csv) i przykład Karpacza. Oba polecenia wykonujemy z głównego katalogu projektu.

## Dwa pytania na kolejny etap

- [04. Analiza przestrzenna](04_Analiza_przestrzenna/README.md) — czy różnice między powiatami pozostają widoczne po uwzględnieniu powierzchni i rodzaju gmin?
- [08. Anomalie i stabilność](08_Anomalie_i_stabilnosc/README.md) — kiedy nietypowa zmiana uzasadnia sprawdzenie danych i rozmowę z samorządem?

Oba tematy pozostają w planie. Przy rozszerzeniu Atlasu o spółki i inne jednostki organizacyjne trzeba będzie ustalić dla każdej grupy, co liczymy, według jakiej lokalizacji i na jaki dzień.
