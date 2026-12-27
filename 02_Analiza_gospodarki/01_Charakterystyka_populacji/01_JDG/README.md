# JDG · Charakterystyka populacji

[Otwórz notebook z wynikami](notebooks/01_Charakterystyka_populacji_JDG.ipynb) · [Wprowadzenie](../README.md) · [Mapa analiz](../../README.md)

**Czy typowa gmina przypomina całą badaną populację?** W 2024 r. mediana gmin to **77,34 JDG na 1000 mieszkańców**, a iloraz sum dla Polski to **100,23**. W pierwszym przypadku szukam środkowej gminy w uporządkowanym zestawieniu. W drugim uwzględniam liczbę mieszkańców każdej gminy. Średnia przy równych wagach gmin wynosi **81,16**.

## Jak powtórzyć analizę

1. Uruchom [środowisko projektu](../../../README.md#pierwsze-uruchomienie). W JupyterLab otwórz powyższy plik z podkatalogu `notebooks/`.
2. Wybierz **Kernel → Restart Kernel and Run All Cells**. Wystarczy lokalny [panel bdl-v1](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv). Nie musisz uruchamiać notebooków GUS, importować danych do bazy ani łączyć się z internetem.
3. Porównaj liczebności w części 4, obliczenie dla Bolesławca w części 6 i trzy sposoby liczenia w części 10. Spróbuj przewidzieć, jak zadziała zmiana mianownika, zanim uruchomisz kolejną komórkę.

W latach 2012–2024 mam **32 211 par gmina–rok**. Do opisu przekroju 2024 wchodzi **2477 gmin**. Mediana stanu to 558 osób, średnia około 1517. Zachowałem także gminy poza granicami reguły IQR. Na danych zagregowanych nie opisuję losów pojedynczej firmy. Definicję populacji REGON i zakres pól można sprawdzić w [opisie obszaru](../../README.md) oraz [słowniku BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv).

## Jak wykorzystam te same obliczenia bez notebooka

[Funkcja `dodaj_wskazniki`](src/wskazniki_jdg.py) przyjmuje tabelę Pandas z liczbowymi kolumnami `przedsiebiorcy`, `ludnosc` i `powierzchnia_ha`. Zachowuje indeks, klucze i pozostałe pola. Zwraca nową tabelę. Przy braku składnika lub niedodatnim mianowniku pozostawiam brak w odpowiednim wskaźniku. Zero w liczniku pozostaje zerem.

| Nowa kolumna | Obliczenie w jednym wierszu |
|---|---|
| `jdg_na_1000` | 1000 × przedsiębiorcy / ludność |
| `gestosc_zaludnienia` | ludność / powierzchnia w km² |
| `jdg_na_km2` | przedsiębiorcy / powierzchnia w km² |

Poniższy przykład działa w Pythonie uruchomionym z katalogu głównego projektu. Pokazuje zastosowanie funkcji do opisu jednego rocznika. W przyszłym badaniu podam jej obserwacje dostępne w momencie decyzji.

```python
from pathlib import Path
import sys
import pandas as pd

modul = Path("02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/src")
sys.path.insert(0, str(modul.resolve()))
from wskazniki_jdg import dodaj_wskazniki

pola = ["teryt", "rok", "przedsiebiorcy", "ludnosc", "powierzchnia_ha"]
dane = pd.read_csv(
    "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
    usecols=pola, dtype={"teryt": "string"},
).query("rok == 2024")
wynik = dodaj_wskazniki(dane)
print(wynik[["teryt", "rok", "jdg_na_1000"]].head())
```

Każdy wskaźnik zależy tylko od bieżącego wiersza. Wartość za rok pomiaru może być opublikowana później. Przed prognozą sprawdzę datę publikacji obu składników i dobiorę wspólny dostępny rocznik. Jeżeli nie potwierdzę dostępności, cofnę okres albo pominę cechę. [Zasady ponownego użycia](../../README.md#ponowne-wykorzystanie-wskaźników) obejmują również progi i segmentację.

[Trzy testy](tests/test_wskazniki_jdg.py) sprawdzają jednostki, braki i zera, zachowanie danych wejściowych i wpływ dopisania późniejszej obserwacji. Z katalogu projektu uruchamiam je poleceniem

```bash
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/tests
```

## Ocena wzorca do wspólnego omówienia

**Co zachowałbym w kolejnych analizach?** Najwięcej wyjaśnia przejście od jednego wiersza do wszystkich gmin. W części 6 liczę wskaźnik ręcznie, porównuję z funkcją i dopiero wtedy interpretuję tabelę. Tak samo przy wykresie warto zostawić pytanie przed kodem, obserwację po wykresie oraz granicę wniosku. Zestawienie nazw Bolesławca i zachowanie gmin oznaczonych przez IQR pomagają uzasadnić dwie decyzje o jakości danych.

**Co skróciłbym przy prezentacji?** Notebook ma 41 komórek. Na zajęciach przejdę przez całość w dwóch częściach. Po części 6 powinienem umieć wyjaśnić klucz i mianowniki. W częściach 7–12 porównam rozkłady i wagi. Do krótkiego demo wybiorę tylko przykład z części 6, trzy słupki z części 10 i pudełka z części 11. Techniczny import funkcji i ustawienia osi mogę wtedy pominąć w opowieści.

### Trzy pytania kontrolne przed przejściem dalej

| Pytanie do samodzielnego wyjaśnienia | Po czym poznam, że rozumiem wynik? |
|---|---|
| Dlaczego dwa dolnośląskie Bolesławce zmieniają kolejność? | Potrafię wskazać licznik i mianownik. Miasto ma więcej wpisów, ale gmina wiejska ma ich więcej w przeliczeniu na 1000 mieszkańców. |
| Dlaczego najpierw liczę iloraz sum, a dopiero później zaokrąglam? | Wskaźnik całej populacji jest średnią ważoną ludnością. Różnica względem mediany to 22,90 na 1000. Odejmowanie już zaokrąglonych etykiet daje 22,89. |
| Czy 73 wysokie wyniki z części 9 muszą odpowiadać kropkom z części 11? | W części 9 granice dla JDG na 1000 wyznaczam dla wszystkich gmin, a w części 11 osobno dla każdego rodzaju. Żadna z tych reguł sama nie uzasadnia usuwania danych. |

Przyjąłem ten notebook jako wzorzec dla kolejnych analiz. W [badaniu struktury branżowej](../../02_Struktura_branzowa/01_JDG/README.md) porównuję w ten sam sposób całą Polskę i typową gminę. W przypadku prognoz trzeba jeszcze wskazać moment decyzji i rok dostępności każdej cechy. Sam opis przekroju 2024 nie rozstrzyga, czy wskaźnik poprawia prognozę.
