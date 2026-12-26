"""Tworzę lokalny plik .env z osobnym hasłem do bazy i tokenem do JupyterLab."""
import json
import os
import secrets
import subprocess
from pathlib import Path

# __file__ wskazuje ścieżkę do bieżącego skryptu, niezależnie od bieżącego katalogu roboczego
root = Path(__file__).resolve().parents[2]
example = (root / ".env.example").read_text(encoding="utf-8")
values = {
    "DS_UID": str(getattr(os, "getuid", lambda: 1000)()),
    "DS_GID": str(getattr(os, "getgid", lambda: 1000)()),
    "POSTGRES_PASSWORD": secrets.token_hex(32),
    "JUPYTER_TOKEN": secrets.token_hex(32),
}
if values["DS_UID"] == "0":
    raise SystemExit("Uruchom jako użytkownik, który będzie edytował notebooki.")
security_options = subprocess.check_output(
    ["docker", "info", "--format", "{{json .SecurityOptions}}"], text=True
)
if "name=rootless" in json.loads(security_options):
    # W trybie rootless UID 0 w kontenerze odpowiada właścicielowi plików na hoście.
    # Dzięki temu mogę edytować ten sam notebook w przeglądarce i lokalnie.
    values.update(DS_UID="0", DS_GID="0")
lines = []
for line in example.splitlines():
    key = line.partition("=")[0]
    lines.append(f"{key}={values[key]}" if key in values else line)
try:
    # O_EXCL chroni istniejące ustawienia. Tryb 0600 daje dostęp tylko właścicielowi.
    fd = os.open(root / ".env", os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
except FileExistsError:
    raise SystemExit("Plik .env już istnieje. Zachowano obecną konfigurację.")
with os.fdopen(fd, "w", encoding="utf-8") as stream:
    stream.write("\n".join(lines) + "\n")
