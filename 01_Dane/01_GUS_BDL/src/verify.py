"""Sprawdzam lokalne wydanie panelu i opcjonalnie porównuję je ze starszą edycją."""

import argparse
import csv
import hashlib
import io
import json
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from build import YEARS


def locality_rows(meta, name):
    rows = {}
    first = json.loads((meta / f"{name}.json").read_bytes())
    for i in range((first["totalRecords"] + 99) // 100):
        data = first if not i else json.loads((meta / f"{name}-{i}.json").read_bytes())
        for item in data["results"]:
            if item["id"] in rows:
                raise ValueError(f"Powtórzona miejscowość w {name}")
            rows[item["id"]] = item
    if len(rows) != first["totalRecords"]:
        raise ValueError(f"Niepełna lista miejscowości w {name}")
    return rows


def pilot(panel, meta):
    members = defaultdict(set)
    for code, unit in locality_rows(meta, "localities").items():
        parent = unit["parentId"]
        if not parent.startswith("011212001"):
            raise ValueError(parent)
        gmina = "1201" + parent[-3:]
        # Kody zakończone na 4 i 5 opisują dwie części gminy miejsko-wiejskiej.
        # Przypisuję obie do kodu całej gminy, który kończy się cyfrą 3.
        if gmina[-1] in "45":
            gmina = gmina[:-1] + "3"
        members[gmina].add(code)
    if set(members) != {code for code, year in panel if year == 2024 and code.startswith("1201")}:
        raise ValueError("Gminy w próbie różnią się od gmin w panelu")
    checks = []
    for variable, col in [
        (390996, "przedsiebiorcy"),
        (1611711, "rejestracje"),
        (1611896, "wyrejestrowania"),
        (1611717, "rej_F"),
        (1611902, "wyr_F"),
    ]:
        dataset = locality_rows(meta, f"local-{variable}")
        if set(dataset) - set.union(*members.values()):
            raise ValueError("Miejscowość bez przypisanej gminy")
        for gmina, ids in sorted(members.items()):
            vals = []
            for loc in ids:
                years = dataset.get(loc, {}).get("values", [])
                for obs in years:
                    if obs["year"] != "2024":
                        raise ValueError("Próba kontrolna wymaga danych za 2024 r.")
                    if obs.get("val") is not None and obs["attrId"] in (0, 1, 3, 9, 11):
                        vals.append(obs["val"])
            official = int(panel[gmina, 2024][col])
            complete = len(ids) == len(vals)
            checks.append(
                dict(
                    teryt=gmina,
                    rok=2024,
                    id_bdl=variable,
                    kolumna=col,
                    miejscowosci=len(ids),
                    dostepne=len(vals),
                    suma=sum(vals) if complete else None,
                    gmina=official,
                    zgodne=(sum(vals) == official) if complete else None,
                )
            )
    return checks


def previous(panel, directory):
    count = 0
    for file in sorted(directory.glob("*.zip")):
        group = file.name.split("_")[1]
        with zipfile.ZipFile(file) as z, z.open(z.namelist()[0]) as binary:
            for row in csv.DictReader(
                io.TextIOWrapper(binary, encoding="utf-8-sig"), delimiter=";"
            ):
                c, y = row["Kod"], int(row["Rok"])
                if c[-1] not in "123":
                    continue
                if group == "3007":
                    s = row["Sekcje wg PKD 2007"]
                    col = (
                        "przedsiebiorcy"
                        if s == "ogółem"
                        else "stan_" + ("STU" if s == "Sekcje S, T, U" else s[-1])
                    )
                elif group == "1342":
                    col = {"ogółem": "ludnosc", "w wieku produkcyjnym": "wiek_prod"}.get(
                        row["Wiek"]
                    )
                elif group == "1944":
                    col = "bezrobotni"
                else:
                    raise ValueError(file.name)
                if col and row.get("Płeć", "ogółem") == "ogółem":
                    if panel[c, y][col] != row["Wartosc"]:
                        raise ValueError(f"Różnica względem wcześniejszej edycji {c}/{y}/{col}")
                    count += 1
    if count != 12385 * 23:
        raise ValueError(f"Oczekuję 284 855 wartości ze starszej edycji. Odczytano {count}")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("dataset", "meta"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--pilot-csv", type=Path)
    args = parser.parse_args()
    d = args.dataset
    report = json.loads((d / "manifest.json").read_bytes())
    panel = {}
    with (d / "panel.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            c, y = row["teryt"], int(row["rok"])
            if (c, y) in panel or not re.fullmatch(r"[0-9]{6}[123]", c) or not row["powiat"]:
                raise ValueError((c, y))
            panel[c, y] = row
    expected = {y: (2479 if y <= 2014 or y == 2025 else 2478 if y <= 2018 else 2477) for y in YEARS}
    if Counter(y for _, y in panel) != expected or len(panel) != report["rows"]:
        raise ValueError("Liczba gmin w rocznikach różni się od oczekiwanej")
    for (c, y), row in panel.items():
        prior = panel.get((c, y - 1))
        observed = int(row["rejestracje"]) - int(row["wyrejestrowania"])
        if int(row["saldo_rejestracji"]) != observed:
            raise ValueError((c, y, "saldo rejestracji"))
        if prior:
            delta = int(row["przedsiebiorcy"]) - int(prior["przedsiebiorcy"])
            if (int(row["zmiana_stanu"]), int(row["roznica_stan_saldo"])) != (
                delta,
                delta - observed,
            ):
                raise ValueError((c, y, "zmiana stanu"))
        elif row["zmiana_stanu"] or row["roznica_stan_saldo"]:
            raise ValueError((c, y, "zmiana bez wcześniejszego pomiaru"))
    if hashlib.sha256((d / "panel.csv").read_bytes()).hexdigest() != report["panel_sha256"]:
        raise ValueError("Suma SHA-256 panelu różni się od zapisanej w manifeście")
    checks = pilot(panel, args.meta)
    if len(checks) != 45 or any(c["zgodne"] is not True for c in checks):
        raise ValueError("W próbie miejscowości za 2024 r. są braki lub różnice względem sum gminnych")
    if args.pilot_csv:
        with args.pilot_csv.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, checks[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(checks)
    print(
        "Liczba par gmina–rok:",
        len(panel),
        "Gminy w próbie:",
        len({c["teryt"] for c in checks}),
        "Kompletne porównania:",
        sum(c["zgodne"] is not None for c in checks),
        "Zgodne sumy:",
        sum(c["zgodne"] is True for c in checks),
        "z",
        len(checks),
    )
    if args.previous:
        print("Zgodne wartości ze starszej edycji:", previous(panel, args.previous))


if __name__ == "__main__":
    main()
