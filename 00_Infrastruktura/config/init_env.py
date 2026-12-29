"""
Przygotowanie lokalnej konfiguracji środowiska projektu.

Polecenie `make setup` uruchamia ten skrypt, jeśli w katalogu
głównym projektu nie istnieje jeszcze plik .env.

Na podstawie szablonu .env.example skrypt tworzy plik .env,
w którym:
- ustawia identyfikatory użytkownika (UID) i grupy (GID),
- generuje losowe hasło do bazy danych PostgreSQL,
- generuje losowy token dostępu do JupyterLab,
- zachowuje pozostałe ustawienia z pliku .env.example.

Utworzonemu plikowi nadaje uprawnienia do odczytu i zapisu
wyłącznie dla jego właściciela (600).

Istniejący plik .env jest chroniony przed nadpisaniem.
"""

import json
import os  # Komunikacja z systemem operacyjnym, obsługa plików i uprawnień
import secrets  # Generowanie bezpiecznych losowych haseł i tokenów
import subprocess  # Uruchamianie poleceń systemowych z poziomu Pythona
from pathlib import Path

# __file__ wskazuje plik skryptu. Dzięki temu znajdziemy szablon .env.example
# niezależnie od tego, z którego katalogu uruchomimy skrypt.
# Po resolve() mamy pełną ścieżkę. parents[0] to config, parents[1] to
# 00_Infrastruktura, a parents[2] to katalog główny projektu.
root = Path(__file__).resolve().parents[2]
example = (root / ".env.example").read_text(encoding="utf-8")

# Pobieramy identyfikatory użytkownika (UID) i grupy (GID) z komputera.
# JupyterLab użyje ich przy zapisywaniu notebooków w katalogu projektu.
# getattr wybiera funkcję systemową, a jeśli jej brakuje, wybiera lambda: 1000.
# Końcowe () wywołują wybraną funkcję. str zamienia wynik na tekst do pliku .env.
values = {
    "DS_UID": str(getattr(os, "getuid", lambda: 1000)()),
    "DS_GID": str(getattr(os, "getgid", lambda: 1000)()),
    # Każde wywołanie losuje osobne 32 bajty i zapisuje je jako 64 znaki szesnastkowe.
    "POSTGRES_PASSWORD": secrets.token_hex(32),
    "JUPYTER_TOKEN": secrets.token_hex(32),
}

# Na komputerze uruchamiamy skrypt ze swojego konta. UID 0 oznacza tu konto root.
if values["DS_UID"] == "0":
    raise SystemExit("Uruchom jako użytkownik, który będzie edytował notebooki.")

# Pytamy Docker o ustawienia bezpieczeństwa. text=True zwraca wynik jako tekst,
# a json.loads zamienia ten tekst na listę, w której szukamy opcji name=rootless.
security_options = subprocess.check_output(
    ["docker", "info", "--format", "{{json .SecurityOptions}}"], text=True
)
if "name=rootless" in json.loads(security_options):
    # W trybie rootless UID 0 wewnątrz kontenera odpowiada zwykłemu użytkownikowi,
    # który uruchomił Dockera. Dzięki temu może on edytować notebooki także na komputerze.
    values.update(DS_UID="0", DS_GID="0")

# Czytamy szablon wiersz po wierszu. Podmieniamy tylko cztery ustawienia z values.
# Pozostałe wiersze, w tym porty, komentarze i puste linie, zachowujemy.
lines = []
for line in example.splitlines():
    # Z wiersza „DS_UID=1000” wybieramy część przed pierwszym znakiem „=”, czyli „DS_UID”.
    key = line.partition("=")[0]
    lines.append(f"{key}={values[key]}" if key in values else line)

# O_CREAT i O_EXCL razem chronią istniejący .env przed nadpisaniem.
# O_WRONLY otwiera plik do zapisu. 0o600 pozwala tylko właścicielowi czytać i zapisywać plik.
try:
    fd = os.open(root / ".env", os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
except FileExistsError:
    raise SystemExit("Plik .env już istnieje. Zachowano obecną konfigurację.")

# fd to numer otwartego pliku. fdopen pozwala zapisywać w nim tekst,
# a po wyjściu z bloku with Python zamyka plik.
with os.fdopen(fd, "w", encoding="utf-8") as stream:
    stream.write("\n".join(lines) + "\n")
