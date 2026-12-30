"""Kwalifikacja po walidacji. Średnie liczę z pełnych zapisów czterech lat."""

import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

TUTAJ = Path(__file__).resolve().parent
WYNIKI = TUTAJ / "results/porownanie.csv"
TOLERANCJA = Decimal("0.02")


def kwalifikuj(wyniki, problem):
    """Przy równym wyniku decyduje nazwa procedury rosnąco."""
    klasyfikacja = problem == "P003"
    znak = -1 if klasyfikacja else 1
    kolejnosc = sorted(wyniki, key=lambda n: (znak * wyniki[n], n))
    najlepszy = wyniki[kolejnosc[0]]
    if najlepszy <= 0:
        raise ValueError("Oczekuję dodatniej metryki referencyjnej.")
    for i, nazwa in enumerate(kolejnosc):
        wynik = wyniki[nazwa]
        strata = abs(wynik - najlepszy)
        powod = "główny" if i == 0 else "w granicy 2%"
        if strata > najlepszy * TOLERANCJA:
            powod = "poza 2%"
        elif i >= 3:
            powod = "poza pierwszą trójką"
        yield dict(problem=problem, model=nazwa, cechy=nazwa[0],
                   metryka="AP" if klasyfikacja else "MAE", wynik=wynik,
                   strata_pct=100 * strata / najlepszy,
                   finalista=i < 3 and strata <= najlepszy * TOLERANCJA,
                   powod=powod)


def tabela(plik=WYNIKI):
    roczne = defaultdict(dict)
    with plik.open(encoding="utf-8") as f:
        for w in csv.DictReader(f):
            p, model, rok = w["problem"], w["procedura"], int(w["rok_y"])
            if not model.startswith(("A_", "B_", "C_")):
                continue
            if rok in roczne[p, model]:
                raise ValueError("Podwójna metryka roczna.")
            roczne[p, model][rok] = Decimal(w["ap" if p == "P003" else "mae"])
    if any(set(g) != set(range(2020, 2024)) for g in roczne.values()):
        raise ValueError("Potrzebuję wyników walidacyjnych z czterech lat.")
    for problem, liczba in [("P001", 6), ("P002", 9), ("P003", 12)]:
        wyniki = {n: sum(g.values()) / 4 for (p, n), g in roczne.items() if p == problem}
        if len(wyniki) != liczba:
            raise ValueError(f"Niekompletne warianty {problem}.")
        yield from kwalifikuj(wyniki, problem)


def finalisci(problem):
    return [w["model"] for w in tabela() if w["problem"] == problem and w["finalista"]]


if __name__ == "__main__":
    for w in tabela():
        print(w["problem"], w["model"], w["wynik"], f'{w["strata_pct"]:.6f}%', w["powod"])
