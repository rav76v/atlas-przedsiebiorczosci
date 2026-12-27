# JDG · Koncentracja, specjalizacja i stabilność

[Wprowadzenie i hipotezy](../README.md) · [Definicja populacji](../../README.md) · [Słownik BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv)

**Czy największa branża gminy jest jej największą specjalizacją?** W gminie wiejskiej Bolesławiec najwięcej osób prowadzi działalność budowlaną (493). Najwyższy iloraz lokalizacji ma górnictwo i wydobywanie (2 osoby). W mieście Bolesławiec oba rankingi wygrywa budownictwo. Warto ustalić kod gminy i sprawdzić liczebność, zanim zinterpretuję sam wskaźnik.

## Jak odtworzyć badanie

Po [uruchomieniu środowiska](../../../README.md#pierwsze-uruchomienie) otwieram [01_Koncentracja_i_specjalizacja_JDG.ipynb](notebooks/01_Koncentracja_i_specjalizacja_JDG.ipynb) i wybieram w JupyterLab **Kernel → Restart Kernel and Run All Cells**. Jeden notebook korzysta z lokalnego [panelu GUS BDL bdl-v1](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv) i modułów Pythona. Działa bez wcześniejszych notebooków, internetu i połączenia z bazą.

| Część | Co mogę sprawdzić |
|---|---|
| 1–2 | Fikcyjna gmina, rachunek dla Bolesławca i różnica między oficjalnym stanem a liczbą osób przypisanych do branż. |
| 3 | Rozkłady, skrajne przypadki, porównania rodzajów gmin i grup wielkości w 2024 r. |
| 4 | LQ wszystkich 19 grup, częstość specjalizacji, remisy i wpływ małych liczebności. |
| 5–6 | Związek HHI w 2021 r. ze zmiennością w latach 2022–2024, ocena hipotezy i ograniczenia. |

## Jak liczę wskaźniki

N to oficjalne `przedsiebiorcy`. S jest sumą 19 liczebności `stan_*` od A do R i STU. W 2024 r. N wynosiło 3 757 652, a S wynosiło 3 757 640. W 12 gminach różnica to jedna osoba. W [badaniu struktury branżowej](../../02_Struktura_branzowa/01_JDG/README.md) mianownikiem było N. Tu liczę udziały `q_s = stan_s / S`, które sumują się do jedności.

| Wynik | Obliczenie |
|---|---|
| `lider_pct` | 100 × największy udział. |
| `cr3_pct` | 100 × suma trzech największych udziałów. Zawsze biorę trzy pozycje, również przy remisie. |
| `hhi` | Suma kwadratów udziałów. Przy 19 grupach mieści się między 1/19 i 1. |
| `lq_A` … `lq_STU` | Udział lokalny podzielony przez udział krajowy tej samej grupy w tym samym roku. Dla Polski dzielę sumę liczebności grupy przez sumę S. |

Wymagam kompletu 19 liczebności i S > 0. Niepełny profil wykluczam w całości również z podstawy krajowej. Lokalna liczebność zero przy dodatnim udziale krajowym daje LQ = 0. Brak rocznika odniesienia lub zerowy udział krajowy daje brak LQ.

## Co pokazały dane

- **Koncentracja.** Dla 2477 gmin w 2024 r. mediany udziału lidera, CR3 i HHI wyniosły 26,57%, 58,36% i 0,1486. Najniższe HHI ma Kosakowo (0,0945), najwyższe Jastarnia (0,5222).
- **Specjalizacja.** Budownictwo przekracza udział krajowy w 2015 gminach. Najczęściej najwyższe LQ ma grupa A (635 gmin). W 493 gminach najwyższy iloraz dotyczy jednej osoby. Warunek co najmniej 10 osób w sekcji stosuję wyłącznie jako dodatkowe porównanie.
- **Stabilność.** Dla 2418 kodów obecnych w każdym roku 2021–2024 korzystam z [funkcji dynamiki](../../03_Dynamika_gospodarcza/01_JDG/src/dynamika_jdg.py). Zmienność to odchylenie standardowe trzech rocznych temp zmian N z dzielnikiem 3. Korelacja rang z początkowym HHI to +0,292. Po podziale według rodzaju gminy i kwartylów S z 2021 r. w 9 z 12 grup jej wartość bezwzględna nie przekracza 0,10. Wnioski sprawdziłem też według liczby mieszkańców i przy stałej powierzchni. Ten sam TERYT nie gwarantuje stałych granic. Stabilne tempo może być ujemne.

## Jak użyć funkcji bez notebooka

Przykład uruchamiam z katalogu głównego projektu. Najpierw tworzę pełne odniesienie dla kraju. Potem mogę wybrać dowolne gminy, zachowując właściwy mianownik. [Nowy moduł](src/koncentracja_jdg.py) przyjmuje wynik [funkcji liczebności PKD](../../02_Struktura_branzowa/01_JDG/src/udzialy_pkd.py) pod tym samym indeksem co rok.

```python
from pathlib import Path
import sys
import pandas as pd

for temat in ["02_Struktura_branzowa", "05_Koncentracja_i_specjalizacja"]:
    sys.path.insert(0, str(Path("02_Analiza_gospodarki") / temat / "01_JDG/src"))
from udzialy_pkd import PKD, liczebnosci_pkd
from koncentracja_jdg import koncentracja, udzialy_kraju, ilorazy_lokalizacji

klucz = ["teryt", "rok"]
pola = klucz + ["przedsiebiorcy"] + [f"stan_{s}" for s in PKD]
d = pd.read_csv("01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
                usecols=pola, dtype={"teryt": "string"}).query("rok == 2024")
assert not d.duplicated(klucz).any()
stan = liczebnosci_pkd(d)
kraj = udzialy_kraju(stan, d["rok"])
lq = ilorazy_lokalizacji(stan, d["rok"], kraj)
wynik = d[klucz].join(koncentracja(stan)).join(lq)
wynik["luka"] = d["przedsiebiorcy"] - wynik["S"]
print(wynik.loc[wynik["teryt"] == "0201011", ["S", "luka", "cr3_pct", "hhi", "lq_F"]])
```

W segmentacji wskaźniki mogą pomóc opisać grupy. Ponieważ wynikają z udziałów PKD, przed ich wspólnym użyciem sprawdzę, czy nie nadaję tej samej informacji dodatkowej wagi. Do prognoz potrzebuję potwierdzenia daty publikacji obu stron ilorazu. Nie użyję późniejszej zmienności ani informacji o przyszłej ciągłości kodów do wcześniejszej prognozy. Rok 2025 pozostaje poza zakresem tej analizy.

[Testy modułu](tests/test_koncentracja_jdg.py) uruchamiam z katalogu głównego.

```bash
docker compose exec -T jupyter python -m pytest -q -p no:cacheprovider 02_Analiza_gospodarki/05_Koncentracja_i_specjalizacja/01_JDG/tests
```
