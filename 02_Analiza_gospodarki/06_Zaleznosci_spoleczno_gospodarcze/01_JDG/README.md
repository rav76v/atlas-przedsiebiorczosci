# JDG i otoczenie społeczno-gospodarcze gmin

[Wprowadzenie](../README.md) · [Zakres analizy gospodarki](../../README.md) · [Słownik GUS](../../../01_Dane/01_GUS_BDL/processed/bdl-v1/slownik.csv) · [Katalog cech](CECHY.md)

W 2024 r. w Bolesławcu, w gminie miejskiej o kodzie `0201011`, mieszkało 36 795 osób. W rejestrze REGON było 3492 przedsiębiorców z badanej grupy. Po przeliczeniu otrzymujemy **94,90 JDG na 1000 mieszkańców**. W notebookach ten wskaźnik oznaczam literą **J**.

Liczę osoby fizyczne prowadzące działalność gospodarczą w ujęciu GUS, łącznie z działalnościami zawieszonymi. Wskaźnik opisuje przedsiębiorczość rejestrową. Nie określa odsetka mieszkańców, którzy faktycznie prowadzili firmę w dniu pomiaru.

## Kolejność pracy

| Notebook | Co w nim robimy |
|---|---|
| [01. Uwarunkowania przedsiębiorczości](notebooks/01_Uwarunkowania_przedsiebiorczosci.ipynb) | Liczymy wskaźniki dla Bolesławca i wszystkich 2477 gmin. Porównujemy korelacje Pearsona i Spearmana. Dla płac przechodzimy na poziom 380 powiatów i miast na prawach powiatu. |
| [02. Uwarunkowania dynamiki i struktury](notebooks/02_Uwarunkowania_dynamiki_i_struktury.ipynb) | Zestawiamy sytuację gminy w 2023 r. ze zmianą w 2024 r. Wracamy też do koncentracji branżowej, specjalizacji i stabilności wzrostu. |
| [03. Modele opisowe](notebooks/03_Modele_opisowe.ipynb) | Budujemy trzy regresje liniowe i płytkie drzewo regresyjne. Porównujemy je z prostą regułą przypisującą każdej gminie średnią z próby treningowej. |

Każdy notebook samodzielnie wczytuje dane. Po [uruchomieniu JupyterLab](../../../INSTALL.md) w notebookach 01 i 02 można wybrać **Kernel → Restart Kernel and Run All Cells**. W 03 wystarczy przejrzeć zapisane wyniki. Ponowne wykonanie komórek dopasuje modele opisowe od początku.

## Trzy wyniki warte uwagi

**Poziom i tempo wzrostu.** Gmina z dużą liczbą przedsiębiorców na 1000 mieszkańców może rozwijać się powoli. Korelacja rang między poziomem J w 2023 r. a tempem wzrostu liczby JDG w 2024 r. wyniosła zaledwie +0,056. Porównanie objęło 2443 gminy z danymi za oba lata.

**Migracje i rejestracje.** Saldo migracji na 1000 mieszkańców w 2023 r. silniej wiązało się z późniejszym tempem zmiany liczby JDG (ρ = +0,355) niż z liczbą nowych rejestracji na 100 dotychczasowych przedsiębiorców (ρ = +0,051). Na zmianę stanu wpływają także wyrejestrowania i zmiany w ewidencji.

**Błąd oszacowania.** W pięciokrotnej walidacji każda gmina trafiła raz do oceny razem z całym swoim powiatem. Średni błąd bezwzględny (MAE) wyniósł 18,51 dla reguły średniej, 13,92 dla drzewa i **12,99 dla pełnej regresji liniowej**. Wszystkie wartości podaję w JDG na 1000 mieszkańców. Ocena dotyczy innych gmin w 2024 r. Prognozowanie kolejnych lat omawiam w [problemach biznesowych](../../../03_Problemy_biznesowe/README.md).

## Obliczenia poza notebookiem

Poniższy przykład można wykonać w Pythonie z Pandas z katalogu głównego projektu. Funkcja `wskazniki_spoleczne` zwraca jedynie nowe kolumny. Metoda `join` dołącza je po indeksie do właściwych wierszy. Do `agreguj_powiaty` przekazujemy komplet gmin z danego roku, żeby nie policzyć wyniku powiatu tylko z części jego mieszkańców.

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

[Moduł obliczeniowy](src/wskazniki_spoleczne.py) zawiera też funkcję `porownaj_grupy`. Liczy ona korelacje dla jednego roku, na wspólnym zbiorze obserwacji. [Testy](tests/test_wskazniki_spoleczne.py) pokazują m.in., jak odróżnić zerowe saldo migracji od braku pomiaru i jak wykryć sprzeczne wartości płacy w tym samym powiecie.
