"""Kontrola wejścia bdl-v1. ERROR zatrzymuje, WARNING i INFO objaśniają."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from pandas.api.types import is_integer_dtype, is_numeric_dtype, is_bool_dtype

from build import DERIVED, EXTRA, KEYS, KINDS, SECTORS
from rozwoj import GUS, LATA, wycinek

PANEL = GUS / "processed/bdl-v1/panel.csv"
KODY = ["teryt", "woj_kod", "powiat_kod"]
SEKCJE = [f"{p}_{s}" for p in ("stan", "rej", "wyr") for s in SECTORS]
LICZBY = ["przedsiebiorcy", *EXTRA.values(), *SEKCJE, "wydatki_inwest_zl",
          "pracujacy_grudzien", *DERIVED]
UJEMNE = {"przyrost_naturalny", "saldo_migracji", *DERIVED}


def wczytaj():
    """W Compose odczytuję wyłącznie przygotowany panel rozwojowy."""
    from io import BytesIO

    manifest = json.loads(PANEL.with_name("manifest.json").read_text())
    if manifest.get("lata") == list(LATA):
        dane = PANEL.read_bytes()
    else:
        dane = wycinek(PANEL)
    return pd.read_csv(BytesIO(dane), dtype=dict.fromkeys(KODY, "string"))


def raport(panel, do_roku=2023, pelny=True):
    """Liczę wiersze z problemem, a nie liczbę pustych komórek."""
    if do_roku not in LATA:
        raise ValueError("Poza zakresem rozwoju.")
    d = panel.reset_index(drop=True)
    wynik = []

    def dodaj(nazwa, warunek, maska, opis, poziom="ERROR"):
        if isinstance(maska, pd.Series):
            pary = d.loc[maska.fillna(True), ["teryt", "rok"]]
            przyklady = [f"{k}/{r}" for k, r in pary.head(3).itertuples(index=False)]
            n = len(pary)
        else:
            n, przyklady = len(maska), list(maska)[:3]
        stan = poziom if n or poziom == "INFO" else "OK"
        wynik.append(dict(kontrola=nazwa, warunek=warunek, wynik=stan, liczba=n,
                          przyklady=", ".join(map(str, przyklady)), interpretacja=opis,
                          decyzja="STOP" if stan == "ERROR" else "dalej"))

    wymagane = set(KEYS + LICZBY)
    bledy = sorted(wymagane ^ set(d.columns)) + list(d.columns[d.columns.duplicated()])
    dodaj("Schemat", "8 pól klucza i opisu, 75 pomiarów, 3 miary", bledy,
          "Brakujące, nadmiarowe lub powtórzone kolumny zmieniają kontrakt.")
    if bledy:
        return pd.DataFrame(wynik)

    typy = [k for k in LICZBY if not is_numeric_dtype(d[k]) or is_bool_dtype(d[k])]
    if not is_integer_dtype(d.rok):
        typy.append("rok")
    typy += [k for k in KEYS if k != "rok" and
             not pd.api.types.is_string_dtype(d[k].dropna())]
    dodaj("Typy", "Rok całkowity, identyfikatory i opisy tekstowe, miary liczbowe",
          typy, "Kod numeryczny może utracić zero początkowe.")
    if typy:
        return pd.DataFrame(wynik)

    kod = d.teryt.astype("string")
    zly = (~kod.str.fullmatch(r"[0-9]{6}[123]") | kod.str[:2].ne(d.woj_kod)
           | kod.str[:4].ne(d.powiat_kod) | kod.str[-1].map(KINDS).ne(d.rodzaj)
           | ~kod.str[:2].isin([f"{i:02}" for i in range(2, 33, 2)]))
    dodaj("TERYT", "7 cyfr, poprawne prefiksy i rodzaj całej gminy", zly,
          "Nie dopisuję zer ani nie zgaduję tożsamości gminy.")
    dodaj("Klucz", "Jedna obserwacja na gminę i rok", d.duplicated(["teryt", "rok"], False),
          "Powtórne włączenie wiersza zmienia wagę obserwacji.")
    dodaj("Czas", f"Wyłącznie 2012–{do_roku}", ~d.rok.between(2012, do_roku),
          "Późniejsze roczniki nie są dopuszczone na tym etapie.")
    if pelny:
        n = d.groupby("rok").size()
        zle = [r for r in range(2012, do_roku + 1)
               if n.get(r, 0) != (2479 if r <= 2014 else 2478 if r <= 2018 else 2477)]
        dodaj("Pokrycie", "Liczba gmin zgodna z bdl-v1 w każdym roku", zle,
              "Zatrzymuję niepełne wydanie. Liczę niespójne roczniki.")
    dodaj("Identyfikacja", "Kompletne opisy i klucz", d[KEYS].isna().any(axis=1),
          "Potrzebuję dat i kodów do bezpiecznego łączenia.")
    dodatnie = ["ludnosc", "wiek_prod", "powierzchnia_ha", "przedsiebiorcy"]
    dodaj("Mianowniki", "Ludność, wiek produkcyjny, powierzchnia i N > 0",
          d[dodatnie].le(0).any(axis=1), "Potrzebuję zdefiniowanych ilorazów w bdl-v1.")
    calkowite = [k for k in LICZBY if not k.endswith("_zl")]
    zakres = (d[sorted(set(LICZBY)-UJEMNE)].lt(0).any(axis=1)
              | np.isinf(d[LICZBY].astype(float)).any(axis=1)
              | (d[calkowite] % 1).gt(0).any(axis=1))
    dodaj("Zakres", "Skończone liczby, całkowite liczebności i prawidłowy znak", zakres,
          "Salda, przyrost naturalny i różnice mogą być ujemne.")
    dodaj("Wiek", "Grupy wieku sumują się do ludności",
          d[["wiek_przed", "wiek_prod", "wiek_po"]].sum(axis=1).ne(d.ludnosc),
          "Niespójna struktura demograficzna zniekształca wskaźniki.")

    braki = d[LICZBY].isna()
    wyjatki = pd.DataFrame(False, index=d.index, columns=LICZBY)
    przeplywy = [k for k in SEKCJE if k.startswith(("rej_", "wyr_"))]
    wyjatki.loc[d.rok < 2019, przeplywy] = True
    wyjatki.loc[d.rok < 2022, "pracujacy_grudzien"] = True
    migracje = ["zameldowania", "wymeldowania", "saldo_migracji"]
    wyjatki.loc[d.rok == 2015, migracje] = True
    wyjatki.loc[(kod == "0221011") & (d.rok == 2019),
                 ["dochody_zl", "dochody_wlasne_zl", "wydatki_inwest_zl"]] = True
    wyjatki.loc[(kod == "2467011") & (d.rok >= 2022), "placa_powiat_zl"] = True
    dodaj("Luki źródła", "Wyjątki według okresu i jednostki", (braki & wyjatki).any(axis=1),
          "Przepływy PKD przed 2019, pracujący przed 2022, migracje 2015, finanse i płace.",
          "WARNING")
    dodaj("Kompletność", "Wymagane wartości źródłowe poza udokumentowanymi lukami",
          (braki & ~wyjatki).drop(columns=DERIVED).any(axis=1),
          "Nie uzupełniam celu ani wymaganych pomiarów zerami.")
    dodaj("Migracje", "Saldo równe różnicy dostępnych strumieni",
          d[migracje].notna().all(axis=1) & d.saldo_migracji.ne(d.zameldowania - d.wymeldowania),
          "Samodzielnie opublikowane saldo bez strumieni jest dopuszczalne.")
    stany = d[[f"stan_{s}" for s in SECTORS]].sum(axis=1)
    dodaj("Struktura", "Suma sekcji dodatnia", stany <= 0, "Potrzebuję mianownika HHI i CR3.")
    dodaj("Sekcje", "Porównanie sumy stanów z ogółem", stany != d.przedsiebiorcy,
          "Zachowuję oficjalny stan i osobno sumę sekcji.", "WARNING")
    if any(w["wynik"] == "ERROR" for w in wynik):
        return pd.DataFrame(wynik)

    # Poprzedni pomiar musi pochodzić dokładnie z roku t−1 pod tym samym kodem.
    d = d.sort_values(["teryt", "rok"]).reset_index(drop=True)
    g = d.groupby("teryt")
    zmiana = g.przedsiebiorcy.diff().where(g.rok.diff() == 1)
    saldo = d.rejestracje - d.wyrejestrowania
    for pole, wzor in zip(DERIVED, [zmiana, saldo, zmiana - saldo], strict=True):
        zgodna = d[pole].eq(wzor).fillna(False) | (d[pole].isna() & wzor.isna())
        dodaj(pole, "Zgodność ze wzorem i maską braków", ~zgodna,
              "Wyliczam ponownie z pomiarów w tej samej gminie.")
    dodaj("Stan a przepływy", "Zmiana różna od salda", zmiana.notna() & zmiana.ne(saldo),
          "Rozbieżność jest możliwa. Nie narzucam zerowej różnicy.", "INFO")
    krotka = (d.rok - g.rok.shift(3)).ne(3)
    dodaj("Historia", "Cztery kolejne stany dla trzech zmian", krotka,
          "P001 i P003 stosują reguły krótkiej historii. Nowy kod rozpoczyna serię.", "WARNING")
    dodaj("Historia R", "Trzy kolejne lata rejestracji", (d.rok - g.rok.shift(2)).ne(2),
          "W P002 bez pełnej średniej używam ostatniego R.", "INFO")
    dodaj("Lata", f"Pomiary od 2012 do {do_roku}", d.rok.notna(),
          "Liczba dostępnych par. Zakładam opóźnienie publikacji, możliwe są rewizje.", "INFO")
    return pd.DataFrame(wynik)


def wymagaj(tabela):
    bledy = tabela.loc[tabela.wynik == "ERROR", "kontrola"]
    if len(bledy):
        raise ValueError("ERROR — przerywam przed modelowaniem. " + ", ".join(bledy))


def sprawdz_czas(tr, x, rok):
    if (rok not in range(2020, 2024) or tr.empty or x.empty or "y" in x
            or not tr.rok_y.between(2014, rok - 2).all()
            or not (tr.rok_y - tr.rok).eq(2).all()
            or not x.rok.eq(rok - 2).all() or not x.rok_y.eq(rok).all()):
        raise ValueError("ERROR — data decyzji lub zakres etykiet i X.")


if __name__ == "__main__":
    tabela = raport(wczytaj())
    tabela.to_csv(Path("/workspace/raporty/jakosc.csv"), index=False)
    print(tabela[["kontrola", "wynik", "liczba", "decyzja"]].to_string(index=False))
    wymagaj(tabela)
