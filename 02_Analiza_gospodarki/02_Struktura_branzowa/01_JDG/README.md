# Struktura branżowa JDG w 2024 r.

[Wprowadzenie i hipotezy](../README.md) · [Zakres badanej populacji](../../README.md) · [Słownik zmiennych](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**W Polsce najwięcej wpisów przypadało na handel i naprawy. W większości gmin pierwsze miejsce zajmowało budownictwo.** Skąd ta różnica?

W pierwszym zestawieniu sumujemy osoby. Duże miasto może wnieść do wyniku tyle samo wpisów co kilkadziesiąt mniejszych gmin. W drugim ustalamy największą branżę osobno w każdej gminie. Warszawa i Turawa mają wtedy po jednym głosie.

| Miara | F · Budownictwo | G · Handel i naprawy |
|---|---:|---:|
| Liczba osób w Polsce | 633 186 | 746 111 |
| Udział wśród wszystkich przedsiębiorców w Polsce | 16,85% | 19,86% |
| Mediana udziału w 2477 gminach | 23,72% | 21,43% |
| Gminy, w których branża samodzielnie zajęła pierwsze miejsce | 1347 | 986 |
| Gminy, w których branża dzieliła pierwsze miejsce z inną | 25 | 26 |

W 25 gminach budownictwo i handel zajęły pierwsze miejsce wspólnie. W jednej handel zremisował z przetwórstwem przemysłowym. Razem daje to 26 gmin z remisem.

## Dwa notebooki

1. [Struktura branżowa Polski](notebooks/01_Struktura_branzowa_Polski.ipynb) — od oznaczeń PKD i przykładu Bolesławca do porównania branż w kraju. Na koniec sprawdzamy, dlaczego wyższy udział w wyrejestrowaniach może iść w parze z większą liczbą rejestracji.
2. [Struktura branżowa gmin](notebooks/02_Struktura_branzowa_gmin.ipynb) — porównanie gmin miejskich, miejsko-wiejskich i wiejskich, sześć gmin z 401 przedsiębiorcami oraz zestawienie województw. Po wykonaniu komórek wpisz w nowej komórce `liderzy.loc["0201011"]`, aby sprawdzić wynik dla miasta Bolesławiec.

Po [uruchomieniu JupyterLab](../../../INSTALL.md) w wybranym notebooku użyj **Kernel → Restart Kernel and Run All Cells**. Każdy z nich samodzielnie czyta lokalny [panel bdl-v1](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv). Do obliczeń wystarczą pliki projektu i zainstalowane biblioteki.

## Jak czytać kolumny panelu

Litera oznacza sekcję PKD 2007. Początek nazwy mówi, co liczymy. Dla budownictwa wygląda to tak.

| Pole | Co mierzy | Przez co dzielimy, żeby obliczyć udział |
|---|---|---|
| `stan_F` | Osoby z przeważającą działalnością budowlaną na koniec roku | `przedsiebiorcy` |
| `rej_F` | Nowe rejestracje w budownictwie w ciągu roku | `rejestracje` |
| `wyr_F` | Wyrejestrowania w budownictwie w ciągu roku | `wyrejestrowania` |

W panelu stany według branż są dostępne od 2012 r., a rejestracje i wyrejestrowania według branż od 2019 r. Analiza dotyczy roku 2024. Dane pochodzą z Banku Danych Lokalnych GUS (CC BY 4.0).

**Zero i brak udziału mają różne znaczenie.** Jeżeli w gminie wyrejestrowano 10 działalności i żadna nie należała do sekcji F, jej udział wynosi 0%. W Regnowie nie było żadnych wyrejestrowań. Nie da się tam obliczyć udziału żadnej branży w wyrejestrowaniach.

**W 12 gminach** suma liczebności 19 grup jest o jedną osobę niższa od stanu ogółem. Do obliczeń przyjąłem wartość ogółem podaną przez GUS. Pozostawiłem różnicę widoczną w danych. Szczegóły opisuje [raport jakości](../../../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md).

## Ponowne wykorzystanie udziałów

[Moduł Python](src/udzialy_pkd.py) pozwala odtworzyć profil gminy również poza notebookami. Funkcja `liczebnosci_pkd` wybiera 19 kolumn i skraca ich nazwy do kodów branż. Funkcja `udzialy_pkd` dzieli te liczby przez odpowiednią wartość ogółem. Zwraca ułamki, więc `0.2` oznacza 20%.

Przykład można uruchomić z katalogu głównego projektu w środowisku z biblioteką Pandas.

```python
import sys
from pathlib import Path

import pandas as pd

modul = Path("02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/src")
sys.path.insert(0, str(modul.resolve()))
from udzialy_pkd import PKD, udzialy_pkd

klucz = ["teryt", "rok"]
pola = klucz + ["przedsiebiorcy"] + [f"stan_{kod}" for kod in PKD]
dane = pd.read_csv(
    "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
    usecols=pola,
    dtype={"teryt": "string"},
).query("rok == 2024")

# Obok 19 udziałów zachowujemy kod gminy i rok obserwacji.
profil = pd.concat([dane[klucz], udzialy_pkd(dane)], axis=1)
print(profil.loc[profil["teryt"] == "0201011", klucz + ["udzial_stan_F", "udzial_stan_G"]])
```

Domyślnie funkcje korzystają ze stanu na koniec roku. Po wczytaniu odpowiednich kolumn można podać drugi argument `"rej"` lub `"wyr"`. Brak jednej liczebności pozostawia pusty tylko odpowiadający jej udział. Gdy brakuje mianownika albo wynosi on zero, wszystkie 19 udziałów pozostaje nieokreślonych.

Tak przygotowane profile wykorzystujemy w [segmentacji gmin](../../07_Segmentacja_gospodarcza/01_JDG/README.md). Przy prognozowaniu trzeba obliczyć je ponownie dla roczników dostępnych w dniu prognozy.

## Testy

[Testy funkcji](tests/test_udzialy_pkd.py) obejmują proste przykłady oraz kontrolę wszystkich gmin z 2024 r. Przy uruchomionej usłudze `jupyter` wykonaj z katalogu głównego projektu poniższe polecenie.

```bash
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/tests
```
