# JDG · Dynamika gospodarcza w Polsce w latach 2012–2024

[Wprowadzenie i hipotezy](../README.md) · [Kogo liczę](../../README.md) · [Słownik BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Jakość danych](../../../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md)

**Czy dodatnie saldo wystarczy, żeby przybyło przedsiębiorców?** W 2017 r. Poznań miał 5670 rejestracji i 5382 wyrejestrowania, czyli saldo +288. W tym samym czasie stan zmalał z 66 539 do 66 451 osób. Taki przykład pokazuje, dlaczego w projekcie osobno badam zdarzenia rejestrowe i stan na koniec roku.

## Jak odtworzyć obliczenia

Uruchamiam [środowisko projektu](../../../README.md#pierwsze-uruchomienie) i w JupyterLab wybieram **Kernel → Restart Kernel and Run All Cells**. Każdy notebook czyta [panel GUS BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) samodzielnie. Mogę zacząć od dowolnego pytania. Nie korzystam z bazy ani internetu.

| Kolejność | Pytanie i zakres |
|---|---|
| [01. Polska](notebooks/01_Dynamika_przedsiebiorczosci_w_Polsce.ipynb) | Jak odróżniam stan i przepływy? Sprawdzam 32 211 par gmina–rok, [zmiany kodów](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/zmiany_kodow.csv), trzy miary panelu oraz różnicę między zmianą krajową a sumą zmian wspólnych kodów. |
| [02. Gminy](notebooks/02_Dynamika_przedsiebiorczosci_w_gminach.ipynb) | Gdzie wzrost się powtarza? Sprawdzam rozkład zmian, obie hipotezy, serie, rozbieżności salda i stanu oraz rotację przy zerowym saldzie. |
| [03. Branże](notebooks/03_Dynamika_branzowa.ipynb) | Jak zmienił się udział 19 grup i kto prowadzi w gminach? Korzystam z [funkcji PKD](../../02_Struktura_branzowa/01_JDG/src/udzialy_pkd.py). Przepływy według grup mam od 2019 r. |

## Jak czytam wyniki

- **Polska.** W stanie przybyło 840 380 osób (+28,81%). Największe tempo wzrostu przypadło na 2018 r., największy przyrost liczbowy na 2021 r. Porównuję wszystkie gminy z danego roku, nawet gdy zmienił się ich kod.
- **Zmiana roczna.** Mam 29 622 pary sąsiednich lat z tym samym TERYT. W 1406 przypadkach saldo było dodatnie przy spadku stanu, w 420 ujemne przy wzroście. Znaki są zgodne w 90,18% par, ale identyczne liczby występują tylko 2210 razy.
- **Trwałość.** Dwie kolejne zmiany wymagają trzech stanów. Mam 27 068 takich przejść. Dla porównania najdłuższych serii wybieram 2367 kodów obecnych przez 13 lat. Spośród nich 370 rosło w każdej z 12 par. Najdłuższe serie spadków trwały 7 lat.
- **Branże.** W Polsce w każdym roku prowadził handel i naprawy. Od 2022 r. budownictwo zajmuje samodzielne pierwsze miejsce w większej liczbie gmin. W 1007 z 2326 pełnych historii z jednoznacznym liderem na obu końcach okresu prowadziła początkowo G, a na końcu F.

Stały kod nie gwarantuje stałych granic. Zmiana powierzchni może być również korektą pomiaru. Przeniesienie wpisu, korekta rejestru albo zmiana przeważającego PKD to możliwe wyjaśnienia rozbieżności. Z samych agregatów nie ustalę, ile osób dotyczą.

## Jak obliczyć cechy historyczne

Z katalogu głównego projektu mogę użyć [modułu Python](src/dynamika_jdg.py) bez notebooków. Funkcja sortuje lata w obrębie kodu, zwraca dziesięć kolumn i przywraca kolejność oraz indeks wejścia. Klucz zachowuję przy wyniku.

```python
from pathlib import Path
import sys
import pandas as pd

sys.path.insert(0, str(Path("02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/src").resolve()))
from dynamika_jdg import cechy_historyczne

klucz = ["teryt", "rok"]
pola = klucz + ["przedsiebiorcy", "rejestracje", "wyrejestrowania"]
d = pd.read_csv("01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
                usecols=pola, dtype={"teryt": "string"}).query("2012 <= rok <= 2024")
historia = pd.concat([d[klucz], cechy_historyczne(d)], axis=1)
print(historia.loc[historia["teryt"] == "0201011"].tail(3))
```

Dla roku pomiaru `t` oznaczam przez B stan dokładnie rok wcześniej pod tym samym kodem, przez N stan bieżący, a przez R i W rejestracje i wyrejestrowania w roku t.

| Cecha | Rachunek i zastosowanie |
|---|---|
| `tempo_pct` | 100 × (N − B) / B. Jak duża jest zmiana względem punktu wyjścia? |
| `rejestracje_na_100`, `wyrejestrowania_na_100` | 100 × R / B i 100 × W / B. Porównuję intensywność obu przepływów między gminami. |
| `zdarzenia_na_100`, `saldo_na_100` | 100 × (R + W) / B i 100 × (R − W) / B. Pierwsza miara opisuje rotację, druga przewagę jednego strumienia. |
| `srednia_rejestracji_3l` | Średnia R z lat t−2, t−1 i t. W P002 mogę ją porównać z ostatnim dostępnym rokiem. |
| `srednia_tempa_3l`, `zmiennosc_tempa_3l` | Średnia trzech rocznych temp oraz ich odchylenie standardowe w p.p. (dzielnik 3). Potrzebuję czterech kolejnych stanów. |
| `seria_wzrostow`, `seria_spadkow` | Ile zmian tego znaku wystąpiło kolejno do t? Zmiana równa zero zeruje oba liczniki. W P001 i P003 rozważę trwałość i zmienność kierunku. |

Przy niedodatniej bazie zostawiam ilorazy puste. Nowy kod i luka przerywają historię. Bez porównania nie znam długości serii. Średnie i zmienność liczę tylko przy komplecie składników.

**Przed prognozą** ustalę dokładny dzień decyzji, potwierdzę daty publikacji i wersje używanych pomiarów. Dopiero wtedy dołączę ostatni dostępny wiersz cech. Funkcja nie sprawdza terminów publikacji. Nie wolno użyć wartości roku prognozowanego ani wybrać gmin na podstawie przyszłej ciągłości. Rok 2025 wyłączam z tej analizy. [Zasady korzystania z historii](../../README.md#ponowne-wykorzystanie-wskaźników) uwzględniają opóźnienia i rewizje.

[Testy modułu](tests/test_dynamika_jdg.py) uruchamiam z katalogu projektu.

```bash
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/tests
```
