"""Przygotowanie trzech segmentacji gmin bez uruchamiania notebooków.

Funkcje wczytują panel, wybierają rok i łączą wyniki według TERYT.
Przy bezpośrednim uruchomieniu skrypt dopasowuje trzy modele opisowe,
sprawdza tabelę wynikową i pokazuje sąsiadów branżowych Karpacza.
Samo zaimportowanie modułu nie uruchamia tych obliczeń.
"""

import sys
from pathlib import Path

import pandas as pd

# Ścieżki wyprowadzamy z położenia tego pliku, niezależnie od katalogu roboczego.
OBSZAR = Path(__file__).resolve().parents[1]
PROJEKT = OBSZAR.parents[2]
PANEL = PROJEKT / "01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv"
WYNIK = OBSZAR / "results/segmenty_2024.csv"

# Korzystam z tych samych wzorów, które wcześniej sprawdziłem w analizach 01–06.
for nr in ["01", "02", "03", "05", "06"]:
    sciezka = next((PROJEKT / "02_Analiza_gospodarki").glob(nr + "_*/01_JDG/src"))
    if str(sciezka) not in sys.path:
        sys.path.insert(0, str(sciezka))

from opis_segmentow import charakterystyka
from segmentacja import K, cechy, dopasuj, podobne, tabela_2024


def wczytaj(rok=2024):
    if not 2012 <= rok <= 2024:
        raise ValueError("Wybierz rok historyczny do 2024 włącznie.")
    # Kod gminy lub powiatu może zaczynać się od zera. Zachowujemy go jako tekst.
    dane = pd.read_csv(PANEL, dtype={"teryt": "string", "powiat_kod": "string"})
    return dane.loc[dane.rok.between(2012, rok)].sort_values(["teryt", "rok"]).reset_index(drop=True)


def dopasuj_rok(panel, rok, wariant, trening=None, k=None):
    """Przekazuję listę kodów treningowych lub cały dostępny przekrój opisowy."""
    x = cechy(panel, rok, wariant)
    # Dla podanej próby zarówno skalę cech, jak i środki grup wyznaczamy tylko z tych gmin.
    if trening is not None:
        x = x.loc[x.index.isin(trening)]
    return dopasuj(x, wariant, k=k)


def przekroj_2024():
    """Odtwarzam trzy rozwiązania na zamrożonym wydaniu. Nie uczę się z pliku wyników."""
    panel = wczytaj()
    gminy = panel.loc[panel.rok == 2024].set_index("teryt")
    podzialy = {v: dopasuj_rok(panel, 2024, v) for v in K}
    # Zaczynamy od wszystkich gmin. Niepełna historia B pozostawi pustą etykietę w tym wariancie.
    tabela = tabela_2024(gminy, podzialy)
    return podzialy, tabela, charakterystyka(panel, 2024)


def zapisz_lub_sprawdz(tabela):
    """Pierwsze wykonanie tworzy CSV. Przy kolejnym wykrywam każdą różnicę."""
    # Ustalamy kodowanie i koniec wiersza, żeby móc porównać także postać zapisu CSV.
    zawartosc = tabela.to_csv(index_label="teryt", lineterminator="\n").encode("utf-8")
    WYNIK.parent.mkdir(exist_ok=True)
    if WYNIK.exists():
        if WYNIK.read_bytes() != zawartosc:
            raise ValueError("Wynik różny od zapisanej wersji. Sprawdź dane i wersje bibliotek.")
    else:
        # Tryb xb pozwala wyłącznie na utworzenie nowego pliku.
        with WYNIK.open("xb") as plik:
            plik.write(zawartosc)


if __name__ == "__main__":
    podzialy, tabela, wskazniki = przekroj_2024()
    zapisz_lub_sprawdz(tabela)
    print(tabela[["dostepny_A", "dostepny_B", "dostepny_C"]].sum())
    print(podobne("0206011", "A", podzialy, tabela.join(wskazniki))[
        ["gmina", "A", "B", "C", "odleglosc", "jdg_na_1000"]
    ].round(2))
