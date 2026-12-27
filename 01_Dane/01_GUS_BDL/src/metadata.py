"""Zapisuję opisy wskaźników BDL i dane miejscowości potrzebne do sprawdzenia sum gminnych."""

import argparse
import json
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

BASE = "https://bdl.stat.gov.pl/api/v1/"
SOURCES = json.loads(Path(__file__).with_name("sources.json").read_text())


def fetch(directory, name, route):
    dest = directory / (name + ".json")
    if not dest.exists():
        for attempt in range(3):
            try:
                with urlopen(BASE + route, timeout=60) as response:
                    body = response.read()
                json.loads(body)
                with dest.open("xb") as stream:
                    stream.write(body)
                break
            except HTTPError as error:
                if error.code not in (429, 502, 503, 504) or attempt == 2:
                    raise
                retry = error.headers.get("Retry-After", "")
                time.sleep(int(retry) if retry.isdigit() else 910)
        # Rozkładam zapytania w czasie, żeby ograniczyć obciążenie publicznego API BDL.
        time.sleep(10)
    return json.loads(dest.read_bytes())


def pages(directory, name, route):
    first = fetch(directory, name, route)
    rows = list(first["results"])
    for page in range(1, (first["totalRecords"] + 99) // 100):
        rows.extend(fetch(directory, f"{name}-{page}", f"{route}&page={page}")["results"])
    if len({item["id"] for item in rows}) != first["totalRecords"]:
        raise ValueError(f"Brakujące lub powtórzone pozycje w odpowiedzi BDL: {name}")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    args = parser.parse_args()
    directory = args.cache
    directory.mkdir(exist_ok=True, parents=True)
    # W powiecie bocheńskim sprawdzam dziewięć gmin. Lista miejscowości
    # pozwoli wykryć brak składnika nawet wtedy, gdy sama suma wygląda wiarygodnie.
    county = "011212001000"
    pages(directory, "localities", f"units/localities?parent-id={county}&page-size=100&format=json")
    for variable in (390996, 1611711, 1611896, 1611717, 1611902):
        pages(
            directory,
            f"local-{variable}",
            f"data/localities/by-variable/{variable}?unit-parent-id={county}&year=2024&page-size=100&format=json",
        )
    for group in SOURCES:
        fetch(directory, f"{group}-subject", f"subjects/P{group}?format=json")
        pages(
            directory, f"{group}-vars", f"variables?subject-id=P{group}&page-size=100&format=json"
        )


if __name__ == "__main__":
    main()
