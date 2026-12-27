# JDG · Struktura branżowa w 2024 r.

[Wprowadzenie i hipotezy](../README.md) · [Zakres populacji](../../README.md) · [Słownik GUS](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**Handel i naprawy mają najwięcej wpisów w Polsce, a budownictwo najczęściej prowadzi w pojedynczej gminie.** Pierwszy wynik uzyskuję, licząc osoby w kraju, drugi przez porównanie branż osobno w każdej gminie.

## Jak odtworzyć analizę

W [środowisku projektu](../../../README.md#pierwsze-uruchomienie) otwieram kolejno dwa notebooki. W każdym wybieram **Kernel → Restart Kernel and Run All Cells**. Każdy czyta bezpośrednio [panel bdl-v1](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv). Nie muszę mieć połączenia z bazą, internetem ani wyników poprzedniego notebooka.

1. [Polska, 19 grup PKD, rejestracje i wyrejestrowania](notebooks/01_Struktura_branzowa_Polski.ipynb). Zaczynam od znaczenia sekcji i jednego wpisu dla gminy. Obliczam cechy, zmieniam układ tabeli i porównuję kraj z medianą gmin.
2. [Gminy, liderzy i województwa](notebooks/02_Struktura_branzowa_gmin.ipynb). Zestawiam kwartyle, rozstrzygam sposób liczenia remisów i porównuję sześć gmin z dokładnie 401 przedsiębiorcami. W tabeli `liderzy` mogę sprawdzić wynik dla każdego kodu, np. `liderzy.loc["0201011"]`.

| Pytanie | Wynik w 2024 r. |
|---|---|
| Która branża jest największa? | G – handel i naprawy, 746 111 osób (19,86%). Najwyższą medianę udziału w gminach ma F – budownictwo (23,72%). |
| Czy branża obecna wszędzie musi lokalnie prowadzić? | C, F, G, H i M występują we wszystkich 2477 gminach. H prowadzi tylko w siedmiu. Najrzadziej występuje O (220 gmin). |
| Kto prowadzi w gminach? | F ma 1347 samodzielnych pierwszych miejsc i 25 współdzielonych, G odpowiednio 986 i 26. W 26 gminach wynik był remisowy. |
| Czy udział F jest większy w gminach wiejskich? | Mediana 25,59% w wiejskich wobec 15,33% w miejskich. Różnica +10,26 p.p. |
| Czy F ma większy udział w rejestracjach niż w stanie? | W Polsce tak, 19,83% wobec 16,85%. W 1737 gminach kierunek był zgodny z krajowym, w 740 przeciwny. |

**Granice wniosków.** Badam osoby fizyczne według przeważającej działalności w statystykach REGON. Dane za jeden rok nie wystarczą do oceny trendu. Przepływy według sekcji są dostępne od 2019 r. Zmiana przeważającego PKD może zmienić skład branż bez nowej rejestracji. Nie rozdzielam grupy STU na podstawie domysłów. Szczegóły zawiera [raport jakości](../../../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md).

## Jak wykorzystam cechy w kolejnym badaniu

W Pythonie uruchomionym z katalogu głównego projektu mogę policzyć udziały bez wykonywania notebooków. [Moduł](src/udzialy_pkd.py) korzysta z danych przekazanych w argumentach i zachowuje indeks. Wynik to ułamki, więc np. `0.2` oznacza 20%. Dołączam je do klucza `teryt` i `rok`.

```python
from pathlib import Path
import sys
import pandas as pd

sys.path.insert(0, str(Path("02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/src").resolve()))
from udzialy_pkd import PKD, udzialy_pkd

klucz = ["teryt", "rok"]
pola = klucz + ["przedsiebiorcy"] + [f"stan_{k}" for k in PKD]
dane = pd.read_csv("01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
                   usecols=pola, dtype={"teryt": "string"}).query("rok == 2024")
profil = pd.concat([dane[klucz], udzialy_pkd(dane)], axis=1)
print(profil[klucz + ["udzial_stan_F", "udzial_stan_G"]].head())
```

- `liczebnosci_pkd(dane, miara)` wybiera 19 liczników w kolejności A–R i STU. `udzialy_pkd(dane, miara)` dzieli je przez właściwe ogółem. Domyślna miara `"stan"` wymaga `stan_*` i `przedsiebiorcy`. Dla `"rej"` potrzebuję `rej_*` i `rejestracje`, dla `"wyr"` potrzebuję `wyr_*` i `wyrejestrowania`.
- Brak licznika daje brak jednego udziału. Przy zerowym lub brakującym mianowniku pozostawiam wszystkie udziały nieokreślone. W 2024 r. dotyczy to wyrejestrowań w Regnowie. W 12 gminach suma stanów jest o jedną osobę niższa od ogółem. Zachowuję różnicę, bez normalizacji do 100%.
- Do segmentacji można przekazać 19 udziałów stanu. W przyszłych prognozach najpierw ustalę dzień decyzji i dostępny wówczas rocznik dla licznika oraz mianownika. Reguły wyuczone z danych dopasuję wyłącznie na treningu. Rok 2025 pozostaje poza analizą.

[Testy funkcji](tests/test_udzialy_pkd.py) uruchamiam z katalogu głównego projektu.

```bash
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/tests
```
