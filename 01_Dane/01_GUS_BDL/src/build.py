"""Buduję tabelę gmina–rok z lokalnych archiwów BDL. Każdy wskaźnik ma osobną kolumnę."""

import argparse
import csv
import hashlib
import io
import json
import re
import tempfile
import zipfile
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from metadata import SOURCES

YEARS = range(2012, 2026)
SECTORS = [*"ABCDEFGHIJKLMNOPQR", "STU"]
KINDS = {"1": "miejska", "2": "wiejska", "3": "miejsko-wiejska"}
KEYS = ["teryt", "rok", "gmina", "woj_kod", "wojewodztwo", "powiat_kod", "powiat", "rodzaj"]
DERIVED = ["zmiana_stanu", "saldo_rejestracji", "roznica_stan_saldo"]
EXTRA = {
    34038: "ludnosc",
    149: "wiek_przed",
    152: "wiek_prod",
    155: "wiek_po",
    10514: "bezrobotni",
    153362: "rejestracje",
    153390: "wyrejestrowania",
    1: "powierzchnia_ha",
    1365224: "zameldowania",
    1365229: "wymeldowania",
    1365234: "saldo_migracji",
    68: "przyrost_naturalny",
    64428: "placa_powiat_zl",
    76037: "dochody_zl",
    76070: "dochody_wlasne_zl",
}
META = ["Kod", "Nazwa", "Rok", "Wartosc", "Jednostka miary", "Atrybut", ""]
NO_DATA = {"x", "X", "n", "-", "#"}


def read_json(path):
    return json.loads(path.read_bytes())


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_csv(path, columns, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def metric(group, variable, labels):
    if variable in EXTRA:
        return EXTRA[variable]
    if group == "4280" and labels == ("grudzień", "pracujący", "ogółem"):
        return "pracujacy_grudzien"
    if group == "2633" and labels == tuple(SOURCES[group]["filters"]):
        return "wydatki_inwest_zl"
    if group not in ("3007", "3940", "3942") or labels[0] != SOURCES[group]["filters"][0]:
        return None
    prefix = {"3007": "stan", "3940": "rej", "3942": "wyr"}[group]
    section = labels[1]
    if section == "ogółem":
        return {"3007": "przedsiebiorcy", "3940": "rej_kontrola", "3942": "wyr_kontrola"}[group]
    suffix = {"Sekcje S, T, U": "STU", "Sekcje S i T": "ST", "Sekcja U": "U"}.get(section)
    if suffix is None:
        if not re.fullmatch(r"Sekcja [A-R]", section):
            raise ValueError(f"Nieznana sekcja PKD {section}")
        suffix = section[-1]
    return prefix + "_" + suffix


def contract(directory):
    labels, info = {}, {}
    for group in SOURCES:
        subject = read_json(directory / f"{group}-subject.json")
        entries = {}
        for file in sorted(directory.glob(f"{group}-vars*.json")):
            for variable in read_json(file)["results"]:
                dims = tuple(variable[f"n{i}"] for i in range(1, len(subject["dimensions"]) + 1))
                col = metric(group, variable["id"], dims)
                if col:
                    entries[dims] = col
                    info[col] = dict(
                        group=group,
                        title=subject["name"],
                        source_years=set(),
                        id=str(variable["id"]),
                        definition=" / ".join(dims),
                        unit=variable["measureUnitName"],
                        updated=subject["lastUpdate"][:10],
                    )
        if not entries:
            raise ValueError(f"Brak zmiennych dla P{group}")
        labels[group] = subject["dimensions"], entries
    return labels, info


def number(raw, attr, unit):
    # Wartość zero jest pomiarem. Brak danych oznaczam przez None, aby przy
    # obliczaniu różnic odróżnić brak obserwacji od rzeczywistego spadku do zera.
    if raw in ("", "-") or attr in NO_DATA:
        return None
    val = Decimal(raw.replace(",", "."))
    if not val.is_finite() or (unit != "zł" and val != val.to_integral_value()):
        raise ValueError(f"Nieoczekiwana wartość liczbowa: {raw} [{unit}]")
    return val if unit == "zł" else int(val)


def read_sources(raw, labels, info, lata=YEARS):
    values, names, flags = defaultdict(dict), {}, []
    manifest = []
    for group, (dimensions, mapping) in labels.items():
        files = list(raw.glob(f"*_{group}_CREL_*.zip"))
        if len(files) != 1:
            raise ValueError(f"Oczekuję jednego archiwum P{group}. Znalezione pliki: {files}")
        (file,) = files
        with zipfile.ZipFile(file) as archive:
            (member,) = archive.infolist()
            if member.filename != file.stem + ".csv":
                raise ValueError(file.name)
            with (
                archive.open(member) as binary,
                io.TextIOWrapper(binary, encoding="utf-8-sig", newline="") as stream,
            ):
                reader = csv.DictReader(stream, delimiter=";", strict=True)
                if set(reader.fieldnames) != set(META + dimensions):
                    raise ValueError((group, reader.fieldnames, dimensions))
                for row in reader:
                    year = int(row["Rok"])
                    code, name = row["Kod"], row["Nazwa"]
                    if not re.fullmatch(r"[0-9]{7}", code):
                        raise ValueError(f"Błędny kod jednostki administracyjnej {code!r}")
                    county = code.endswith("000") and code[2:4] != "00"
                    if group == "3007":
                        names[code] = name.removesuffix(f" ({code[-1]})")
                    if group == "2497" and not county:
                        continue
                    if group != "2497" and code[-1] not in KINDS:
                        continue
                    col = mapping.get(tuple(row[d] for d in dimensions))
                    if col is None:
                        continue
                    if row["Jednostka miary"] != info[col]["unit"]:
                        raise ValueError(f"Niezgodna jednostka miary {group}/{col}: {row}")
                    attr = row["Atrybut"].strip()
                    val = number(row["Wartosc"].strip(), attr, info[col]["unit"])
                    if val is not None:
                        info[col]["source_years"].add(year)
                    if year not in lata:
                        continue
                    record = values[code, year]
                    if col in record:
                        raise ValueError(f"Powtórzony pomiar {code}/{year}/{col}")
                    record[col] = val
                    if attr:
                        flags.append((code, year, col, attr))
        manifest.append(
            dict(
                subject="P" + group,
                file=file.name,
                sha256=sha(file),
                csv_bytes=member.file_size,
                url="https://bdl.stat.gov.pl/bdl/dane/podgrup/wymiary/" + SOURCES[group]["route"],
            )
        )
    return values, names, flags, manifest


def difference(a, b):
    return a - b if a is not None and b is not None else None


def build(raw, meta, output, lata=YEARS):
    labels, info = contract(meta)
    values, names, flags, manifest = read_sources(raw, labels, info, lata)
    by_sector = [prefix + "_" + s for prefix in ("stan", "rej", "wyr") for s in SECTORS]
    cols = [
        "przedsiebiorcy",
        "rejestracje",
        "wyrejestrowania",
        *by_sector,
        *[s for s in EXTRA.values() if s not in ("rejestracje", "wyrejestrowania")],
        "wydatki_inwest_zl",
        "pracujacy_grudzien",
    ]
    for prefix in ("rej", "wyr"):
        st, u = [info[prefix + "_" + s] for s in ("ST", "U")]
        info[prefix + "_STU"] = {
            **st,
            "id": st["id"] + "+" + u["id"],
            "source_years": st["source_years"] & u["source_years"],
            "definition": "Sekcje S i T + Sekcja U; suma obu dostępnych wartości",
        }
    if set(cols) - info.keys():
        raise ValueError(f"Brak metadanych: {set(cols) - info.keys()}")
    # Listę par gmina–rok tworzę z trzech źródeł. Jeśli brakuje pomiaru REGON,
    # gmina może nadal mieć dane o ludności lub powierzchni. Zachowuję wtedy jej wiersz.
    spine = {
        (c, y)
        for (c, y), v in values.items()
        if c[-1] in KINDS
        and any(v.get(k) is not None for k in ("przedsiebiorcy", "ludnosc", "powierzchnia_ha"))
    }
    years = defaultdict(set)
    panel, coverage, transitions = [], [], []
    annual = defaultdict(Counter)
    for code, year in sorted(spine, key=lambda k: (k[1], k[0])):
        years[year].add(code)
        v = values[code, year]
        previous = values.get((code, year - 1), {}) if (code, year - 1) in spine else {}
        for prefix, total in [("rej", "rejestracje"), ("wyr", "wyrejestrowania")]:
            # W przepływach GUS rozdziela ST i U, a w stanach podaje STU.
            # Sumuję obie części tylko wtedy, gdy mam komplet danych.
            st, u = v.get(prefix + "_ST"), v.get(prefix + "_U")
            v[prefix + "_STU"] = st + u if st is not None and u is not None else None
            alt = v.get(prefix + "_kontrola")
            if alt is not None and v.get(total) is not None:
                annual[year][prefix + "_sprawdzone_ogolem"] += 1
                annual[year][prefix + "_rozne_ogolem"] += int(alt != v[total])
        # Płacę znam dla powiatu. Gminy o tym samym prefiksie kodu dostają
        # tę samą wartość, więc jest to wspólna informacja o ich otoczeniu.
        v["placa_powiat_zl"] = values.get((code[:4] + "000", year), {}).get("placa_powiat_zl")
        v["zmiana_stanu"] = difference(v.get("przedsiebiorcy"), previous.get("przedsiebiorcy"))
        v["saldo_rejestracji"] = difference(v.get("rejestracje"), v.get("wyrejestrowania"))
        v["roznica_stan_saldo"] = difference(v["zmiana_stanu"], v["saldo_rejestracji"])
        row = dict(
            zip(
                KEYS,
                [
                    code,
                    year,
                    names[code],
                    code[:2],
                    names[code[:2] + "00000"],
                    code[:4],
                    names[code[:4] + "000"],
                    KINDS[code[-1]],
                ],
                strict=True,
            )
        )
        row.update({k: v.get(k) for k in cols + DERIVED})
        panel.append(row)
        summary = annual[year]
        summary["gminy"] += 1
        summary["pary_kolejnych_lat"] += int(bool(previous))
        summary["zmiany_powierzchni_ha"] += int(
            previous.get("powierzchnia_ha") is not None
            and v.get("powierzchnia_ha") is not None
            and v["powierzchnia_ha"] != previous["powierzchnia_ha"]
        )
        for prefix, total in [
            ("stan", "przedsiebiorcy"),
            ("rej", "rejestracje"),
            ("wyr", "wyrejestrowania"),
        ]:
            cells = [v.get(prefix + "_" + s) for s in SECTORS]
            if None not in cells and v.get(total) is not None:
                gap = v[total] - sum(cells)
                summary[prefix + "_pelne"] += 1
                summary[prefix + "_rozbieznosci"] += int(gap != 0)
                summary[prefix + "_max_abs_roznica"] = max(
                    summary[prefix + "_max_abs_roznica"], abs(gap)
                )
        for k in cols:
            if (
                v.get(k) is not None
                and v[k] < 0
                and k not in ("saldo_migracji", "przyrost_naturalny")
            ):
                raise ValueError(f"Niedozwolona wartość ujemna {code}/{year}/{k}")
        for total, components in [("ludnosc", ["wiek_przed", "wiek_prod", "wiek_po"])]:
            if (
                all(v.get(k) is not None for k in [total, *components])
                and sum(v[k] for k in components) != v[total]
            ):
                raise ValueError(f"Suma grup wieku różni się od liczby mieszkańców {code}/{year}")
        if (
            all(v.get(k) is not None for k in ("saldo_migracji", "zameldowania", "wymeldowania"))
            and v["saldo_migracji"] != v["zameldowania"] - v["wymeldowania"]
        ):
            raise ValueError(f"Niezgodne saldo migracji {code}/{year}")
    for year in lata:
        if year > lata.start:
            prior = years[year - 1]
            for status, codes in [
                ("wchodzi", years[year] - prior),
                ("wychodzi", prior - years[year]),
            ]:
                transitions.extend(
                    dict(rok=year, teryt=c, gmina=names[c], zmiana=status) for c in sorted(codes)
                )
                annual[year][status] = len(codes)
        rows = [r for r in panel if r["rok"] == year]
        for col in cols + DERIVED:
            present = sum(r[col] is not None for r in rows)
            coverage.append(
                dict(rok=year, kolumna=col, dostepne=present, braki=len(rows) - present)
            )
    write_csv(output / "panel.csv", KEYS + cols + DERIVED, panel)
    write_csv(output / "pokrycie.csv", ["rok", "kolumna", "dostepne", "braki"], coverage)
    write_csv(output / "zmiany_kodow.csv", ["rok", "teryt", "gmina", "zmiana"], transitions)
    counties_by_year = {y: {c[:4] for c in units} for y, units in years.items()}
    write_csv(
        output / "atrybuty.csv",
        ["kod_jednostki", "rok", "zmienna", "atrybut"],
        (
            dict(zip(["kod_jednostki", "rok", "zmienna", "atrybut"], r, strict=True))
            for r in sorted(flags)
            if (r[0], r[1]) in spine
            or (r[2] == "placa_powiat_zl" and r[0][:4] in counties_by_year[r[1]])
        ),
    )
    dictionary = []
    for col in cols:
        m = info[col]
        available = [r["rok"] for r in coverage if r["kolumna"] == col and r["dostepne"]]
        dictionary.append(
            dict(
                kolumna=col,
                podgrupa="P" + m["group"],
                id_bdl=m["id"],
                seria=m["title"],
                definicja=m["definition"],
                jednostka_bdl=m["unit"],
                jednostka=("osoby" if m["unit"] == "-" else m["unit"]),
                poziom="powiat" if col == "placa_powiat_zl" else "gmina",
                lata_z_wartoscia_w_eksporcie=",".join(map(str, sorted(m["source_years"]))),
                lata_w_panelu=",".join(map(str, available)),
                aktualizacja_api=m["updated"],
                zrodlo="https://bdl.stat.gov.pl/bdl/metadane/cechy/" + m["group"],
                licencja="CC BY 4.0",
            )
        )
    write_csv(output / "slownik.csv", dictionary[0].keys(), dictionary)
    result = dict(
        years={y: dict(sorted(v.items())) for y, v in sorted(annual.items())},
        rows=len(panel),
        distinct_teryt=len(set.union(*years.values())),
        continuous_teryt=len(set.intersection(*years.values())),
        indicators=len(cols),
        derived=DERIVED,
        keys=KEYS,
        columns=len(KEYS + cols + DERIVED),
        files=manifest,
        panel_sha256=sha(output / "panel.csv"),
    )
    (output / "manifest.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(f"Panel zawiera {result['rows']} wierszy i {result['indicators']} wskaźników źródłowych.")
    print(f"SHA-256 pliku panel.csv: {result['panel_sha256']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("raw", "meta", "output"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit("Wybierz nowy katalog dla kolejnej wersji danych.")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=args.output.parent) as temp:
        dest = Path(temp) / "dataset"
        dest.mkdir()
        build(args.raw, args.meta, dest)
        dest.rename(args.output)


if __name__ == "__main__":
    main()
