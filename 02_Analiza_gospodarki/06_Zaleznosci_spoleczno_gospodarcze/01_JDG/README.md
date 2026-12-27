# JDG · Zależności społeczno-gospodarcze

[Wprowadzenie](../README.md) · [Populacja i wspólne reguły](../../README.md) · [Słownik BDL](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Tabela cech](CECHY.md)

**Zakres podstawowy, wykonany.** Badam osoby fizyczne prowadzące działalność gospodarczą według REGON. J to liczba przedsiębiorców na 1000 mieszkańców. Każda gmina ma w przekroju taką samą wagę. W części o wynagrodzeniach porównuję powiaty.

## Jak odtworzyć analizę

Po [uruchomieniu JupyterLab](../../../README.md#pierwsze-uruchomienie) otwieram pliki z katalogu `notebooks/`. W częściach 01 i 02 mogę wybrać **Kernel → Restart Kernel and Run All Cells**. Obie czytają panel bdl-v1 i ładują funkcje. W części 03 oglądam zapisane wyniki. Ponowne uruchomienie dopasowałoby modele opisowe. Mogę zacząć od dowolnej, ale do nauki polecam kolejność z tabeli.

| Notebook | Pytanie i zakres |
|---|---|
| [01. Uwarunkowania przedsiębiorczości](notebooks/01_Uwarunkowania_przedsiebiorczosci.ipynb) | Jak zmienia się wynik po przeliczeniu liczebności? Wskaźniki społeczne i budżetowe, Pearson i Spearman, 2477 gmin, 380 powiatów w 2024 r. i osobne przekroje historyczne. |
| [02. Dynamika i struktura](notebooks/02_Uwarunkowania_dynamiki_i_struktury.ipynb) | Czy wysokie J oznacza szybszy wzrost? 2443 zmiany roczne, HHI, CR3, LQ i powrót do 2418 ciągłych historii z obszaru 05. |
| [03. Modele opisowe](notebooks/03_Modele_opisowe.ipynb) | Czy współczynnik wieku może zmienić znak? Regresje, reszty, średnia jako punkt odniesienia i płytkie drzewo. W pięciu podziałach odkładam całe powiaty. |

## Trzy wnioski do dyskusji

1. **Poziom.** Korelacja rang J z udziałem ludności w wieku produkcyjnym wyniosła −0,017 dla ogółu i +0,226 na wsi. Dla dochodów własnych na osobę związek jest dodatni we wszystkich trzech rodzajach gmin.
2. **Zmiana.** Saldo migracji na 1000 w 2023 r. wiąże się silniej z tempem zmiany N w 2024 r. (ρ = 0,355) niż z rejestracjami na 100 przedsiębiorców (0,051). Po uwzględnieniu rodzaju, wielkości i otoczenia nie widzę wyraźnego wspólnego kierunku związku koncentracji ze zmiennością.
3. **Opis.** W walidacji dla pominiętych powiatów średni MAE pełnej regresji wynosi 12,99 wobec 18,51 dla średniej treningowej i 13,92 dla drzewa. Jednostką jest przedsiębiorca na 1000 mieszkańców. To przekrój jednego roku. Wynik nie określa zdolności prognozowania.

## Jak używam funkcji poza notebookiem

W katalogu głównym projektu mogę wykonać poniższy kod w Pythonie z Pandas. Własne [funkcje](src/wskazniki_spoleczne.py) zachowują braki i sygnalizują niespójne kopie płacy. Do agregacji przekazuję wszystkie gminy danego roku przed jakimkolwiek filtrowaniem grup.

```python
import sys
import pandas as pd

sys.path.insert(0, "02_Analiza_gospodarki/06_Zaleznosci_spoleczno_gospodarcze/01_JDG/src")
from wskazniki_spoleczne import agreguj_powiaty, wskazniki_spoleczne

dane = pd.read_csv(
    "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv",
    dtype={"teryt": "string", "powiat_kod": "string"},
).query("rok == 2024")
gminy = dane.join(wskazniki_spoleczne(dane))
powiaty = agreguj_powiaty(dane)
assert len(gminy) == 2477 and len(powiaty) == 380
print(gminy[["gmina", "wiek_prod_pct", "wlasne_pct"]].head())
```

[Przykłady testowe](tests/test_wskazniki_spoleczne.py) obejmują m.in. małe gminy, brak mianownika, migracje w 2015 r. i pracujących od 2022 r. Nie zapisuję kopii panelu ani modeli. Przed prognozą potrzebuję dat publikacji i walidacji w czasie. Rok 2025 pozostaje poza zakresem tej analizy.
