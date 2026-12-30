# Dynamika JDG w Polsce w latach 2012–2024

[Wprowadzenie i hipotezy](../README.md) · [Zakres populacji](../../README.md) · [Słownik zmiennych](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Jakość danych](../../../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md)

W Poznaniu w 2017 r. odnotowano 5670 rejestracji i 5382 wyrejestrowania. Bilans był dodatni, a mimo to na koniec roku w rejestrze figurowało mniej przedsiębiorców niż rok wcześniej.

| Co porównujemy | Obliczenie | Wynik |
|---|---|---:|
| Zdarzenia w ciągu roku | 5670 − 5382 | +288 |
| Stan na koniec dwóch kolejnych lat | 66 451 − 66 539 | −88 |
| Zmiana stanu pomniejszona o saldo | −88 − 288 | −376 |

Ostatnia liczba pokazuje, jakiej części zmiany nie wyjaśniają rejestracje i wyrejestrowania. Nie wiemy, ile osób przeniosło działalność, a ile wpisów objęły korekty rejestru. Dlatego w Atlasie zmiana stanu i liczba rejestracji są przedmiotem osobnych prognoz.

## Trzy notebooki

Po [uruchomieniu JupyterLab](../../../INSTALL.md) otwórz wybrany notebook i wybierz **Kernel → Restart Kernel and Run All Cells**. Każdy notebook samodzielnie wczytuje [panel GUS BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) z plików projektu. Do wykonania obliczeń nie potrzeba połączenia z PostgreSQL ani internetem.

| Notebook | Najważniejszy wynik |
|---|---|
| [01. Polska](notebooks/01_Dynamika_przedsiebiorczosci_w_Polsce.ipynb) | Od końca 2012 do końca 2024 r. liczba wpisów wzrosła o 840 380, czyli o 28,81%. Najszybszy wzrost procentowy przypadł na 2018 r., największy przyrost liczbowy na 2021 r. |
| [02. Gminy](notebooks/02_Dynamika_przedsiebiorczosci_w_gminach.ipynb) | W 1406 porównaniach dodatniemu saldu towarzyszył spadek liczby wpisów. W 420 przypadkach saldo było ujemne, a liczba wpisów wzrosła. |
| [03. Branże](notebooks/03_Dynamika_branzowa.ipynb) | W każdym roku w Polsce najwięcej osób figurowało w handlu i naprawach. Od 2022 r. budownictwo częściej niż handel zajmowało samodzielne pierwsze miejsce w gminach. |

## Dlaczego w kolejnych tabelach zmienia się liczba obserwacji

| Co chcemy ustalić | Jakich danych potrzebujemy | Liczba obserwacji |
|---|---|---:|
| Stan na koniec roku | Jeden wiersz dla gminy i roku | 32 211 wierszy |
| Zmiana roczna | Dwa kolejne lata pod tym samym kodem TERYT | 29 622 pary lat |
| Co nastąpiło po wzroście lub spadku | Trzy kolejne lata, czyli dwie następujące po sobie zmiany | 27 068 przejść |
| Najdłuższe serie wzrostów i spadków | Wszystkie 13 roczników dla danego kodu | 2367 kodów |
| Zmiana największej branży między 2012 a 2024 r. | Pełna historia i brak remisu w obu latach krańcowych | 2326 kodów |

Wynik dla Polski obejmuje wszystkie gminy z danego roku. W porównaniach lokalnych [zmiana kodu TERYT](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/zmiany_kodow.csv) rozpoczyna nową historię. Stały kod również nie daje pewności, że granice gminy pozostały takie same.

Stany według 19 grup PKD są dostępne od 2012 r. Rejestracje i wyrejestrowania według branż znamy od 2019 r. W trzecim notebooku korzystamy z [funkcji użytych wcześniej do analizy branż](../../02_Struktura_branzowa/01_JDG/src/udzialy_pkd.py).

## Dziesięć cech opisujących historię gminy

[Funkcja `cechy_historyczne`](src/dynamika_jdg.py) porządkuje obserwacje według kodu i roku, wykonuje obliczenia, a na końcu przywraca oryginalną kolejność i indeks. Dzięki temu możemy dołączyć wyniki do właściwych wierszy panelu.

Przez **B** oznaczam stan na koniec poprzedniego roku, przez **N** stan na koniec badanego roku, a przez **R** i **W** liczbę rejestracji i wyrejestrowań w badanym roku.

| Cecha | Sposób obliczenia |
|---|---|
| `tempo_pct` | 100 × (N − B) / B. Zmiana liczby przedsiębiorców w procentach. |
| `rejestracje_na_100`, `wyrejestrowania_na_100` | 100 × R / B oraz 100 × W / B. Każdy rodzaj zdarzeń liczymy oddzielnie. |
| `zdarzenia_na_100`, `saldo_na_100` | 100 × (R + W) / B oraz 100 × (R − W) / B. Suma mierzy rotację, różnica pokazuje przewagę rejestracji lub wyrejestrowań. |
| `srednia_rejestracji_3l` | Średnia liczba rejestracji z badanego roku i dwóch poprzednich lat. |
| `srednia_tempa_3l`, `zmiennosc_tempa_3l` | Średnia i odchylenie standardowe trzech kolejnych rocznych temp zmian. Zmienność podajemy w punktach procentowych. Dla całego okna stosujemy dzielnik 3. |
| `seria_wzrostow`, `seria_spadkow` | Długość bieżącej serii wzrostów lub spadków. Brak zmiany zeruje oba liczniki. |

**Trzy lata rejestracji wystarczą do obliczenia ich średniej. Do obliczenia trzech rocznych temp potrzeba czterech stanów.** Przykładowo dla lat 2022–2024 musimy znać też stan z końca 2021 r. Bez niego nie obliczymy tempa za rok 2022.

Gdy brakuje poprzedniego roku lub zmienia się kod, historia zaczyna się od nowa. Przy zerowym stanie początkowym można określić kierunek zmiany, ale nie jej tempo procentowe. Średnie i zmienność wymagają pełnego zestawu wartości.

### Przykład dla miasta Bolesławiec

Poniższy kod można wykonać z katalogu głównego projektu w środowisku z biblioteką Pandas.

```python
import sys
from pathlib import Path

import pandas as pd

modul = Path("02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/src")
sys.path.insert(0, str(modul.resolve()))
from dynamika_jdg import cechy_historyczne

klucz = ["teryt", "rok"]
pola = klucz + ["przedsiebiorcy", "rejestracje", "wyrejestrowania"]
dane = pd.read_csv(
    "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
    usecols=pola,
    dtype={"teryt": "string"},
).query("2012 <= rok <= 2024")

# Najpierw liczymy cechy na całej dostępnej historii gminy.
miasto = dane.loc[dane["teryt"] == "0201011"].sort_values("rok")
historia = pd.concat([miasto[klucz], cechy_historyczne(miasto)], axis=1)

# Dopiero teraz ograniczamy podgląd do trzech ostatnich lat.
widok = ["rok", "tempo_pct", "srednia_tempa_3l", "seria_wzrostow"]
print(historia[widok].tail(3).round(2).to_string(index=False))
```

## Wykorzystanie w prognozach

W [problemach biznesowych](../../../03_Problemy_biznesowe/README.md) rozróżniamy trzy cele. P001 dotyczy zmiany stanu, P002 liczby nowych rejestracji, a P003 ryzyka spadku stanu. Wyższa liczba rejestracji nie przesądza o kierunku zmiany.

Funkcja korzysta z danych do roku pomiaru włącznie. Nie sprawdza, kiedy GUS opublikował dany rocznik ani czy później go poprawił. Dlatego przed obliczeniem cech trzeba ustalić zakres informacji dostępnych w dniu prognozy. Wybór gmin z pełną historią do 2024 r. służy wyłącznie porównaniu historycznemu. Przy prognozowaniu wcześniejszych lat nie znamy przyszłych zmian kodów.

## Testy

[Testy modułu](tests/test_dynamika_jdg.py) sprawdzają m.in. przerwy w historii, zerową bazę, długości serii i wpływ dołączenia kolejnego roku na wcześniejsze wyniki. Przy uruchomionej usłudze `jupyter` wykonaj z katalogu głównego projektu poniższe polecenie.

```bash
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/tests
```
