"""Budowa sprawdzonej paczki na komputerze autora. Żadnych połączeń z serwerem."""

import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

TU = Path(__file__).resolve().parent
APP = TU.parent
ROOT = APP.parent
sys.path.insert(0, str(APP))
from przygotuj import przygotuj

KOD = ("atlas.py", "dane.py", "gospodarka.py", "laboratorium.py", "przewodnik.py",
       "ui.py", "styl.css", ".streamlit/config.toml")
MATERIALY = ("Atlas_podglad.html", "Atlas_prezentacja.html",
             "Atlas_prezentacja.pdf", "Atlas_streszczenie.pdf")


def publiczny_html(nazwa, tekst):
    """Tylko kopia serwerowa odsyła do bieżącego serwera HTTPS."""
    if nazwa == "Atlas_podglad.html":
        lokalny = "http://127.0.0.1:8502/"
        if tekst.count(lokalny) != 3:
            raise ValueError("Sprawdź odnośniki do lokalnego demo w przewodniku.")
        tekst = tekst.replace(lokalny, "/")
        wiersze = tekst.splitlines(keepends=True)
        for i, wiersz in enumerate(wiersze):
            if "domyślnym porcie 8502" in wiersz:
                wiersze[i] = "<p>Aplikacja działa na tym serwerze. Wybierz przykład i kliknij „Prognozuj”.</p>\n"
        tekst = "".join(wiersze)
    elif nazwa == "Atlas_prezentacja.html":
        znacznik = 'const ATLAS_URL = "";'
        if tekst.count(znacznik) != 1:
            raise ValueError("Sprawdź adres aplikacji w prezentacji.")
        tekst = tekst.replace(znacznik, "const ATLAS_URL = window.location.origin;")
    if any(w in tekst for w in ("127.0.0.1", "localhost", "8502.</p>")):
        raise ValueError(f"Pozostały odwołania lokalne w {nazwa}")
    return tekst


def zbuduj(cel):
    cel = cel.expanduser().resolve()
    if cel.is_relative_to(ROOT):
        raise ValueError("Wybierz prywatny katalog poza repozytorium.")
    if cel.exists():
        raise FileExistsError(cel)
    cel.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with TemporaryDirectory(dir=cel.parent) as tmp:
        tmp = Path(tmp)
        robocze, wynik = tmp / "robocze", tmp / "wydanie"
        wynik.mkdir(mode=0o700)
        przygotuj(robocze)
        for nazwa in ("api", "widok"):
            (robocze / nazwa).rename(wynik / nazwa)

        # Przygotowanie demo zbiera moduły analityczne przez glob. Wyklucz lokalne szkice.
        for modul in (wynik / "widok/analizy").glob("*.py"):
            zrodlo, = (ROOT / "02_Analiza_gospodarki").glob(f"0[123567]_*/01_JDG/src/{modul.name}")
            wersja = subprocess.check_output(["git", "show", "HEAD:" + zrodlo.relative_to(ROOT).as_posix()], cwd=ROOT)
            if modul.read_bytes() != wersja:
                raise ValueError(f"Niezatwierdzony moduł {modul.name}")

        for nazwa in ("api.py", *KOD):
            kopia = wynik / ("kod-api" if nazwa == "api.py" else "kod-widok") / nazwa
            kopia.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(APP / "src" / nazwa, kopia)
        (wynik / "materialy").mkdir()
        for nazwa in MATERIALY:
            plik = ROOT / "04_Prezentacja_projektu" / nazwa
            kopia = wynik / "materialy" / nazwa
            if nazwa.endswith(".html"):
                kopia.write_text(publiczny_html(nazwa, plik.read_text(encoding="utf-8")), encoding="utf-8")
            else:
                shutil.copyfile(plik, kopia)
        shutil.copyfile(TU / "compose.yaml", wynik / "compose.yaml")

        # Katalog nadrzędny pozostaje prywatny. W kontenerach pliki czyta niezależny UID.
        sumy = []
        for p in sorted(wynik.rglob("*")):
            if p.is_symlink():
                raise ValueError("Niedozwolone dowiązanie")
            if p.is_dir():
                p.chmod(0o755)
            else:
                p.chmod(0o644)
                suma = hashlib.sha256(p.read_bytes()).hexdigest()
                sumy.append(f"{suma}  {p.relative_to(wynik)}\n")
        (wynik / "SHA256SUMS").write_text("".join(sumy), encoding="utf-8")
        wynik.rename(cel)
    print(f"{cel} · {len(sumy)} plików objętych kontrolą")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("katalog", type=Path, help="nowy katalog poza Git")
    zbuduj(parser.parse_args().katalog)
