# Budujemy obraz JupyterLab na bazie Pythona 3.13.18 w odchudzonej wersji Debiana Trixie.
# Skrót SHA-256 wskazuje konkretny obraz bazowy.
FROM python:3.13.18-slim-trixie@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7

# Wyłączamy zapis plików .pyc przy imporcie i sprawdzanie aktualizacji pip.
# Jako katalog domowy ustawiamy /tmp, aby Jupyter mógł zapisywać tam swoje pliki.
ENV PYTHONDONTWRITEBYTECODE=1 PIP_DISABLE_PIP_VERSION_CHECK=1 HOME=/tmp

# Domyślny katalog roboczy. Docker Compose udostępnia tu wybrane katalogi projektu.
WORKDIR /workspace

# Instalujemy biblioteki z kontrolą sum plików i sprawdzamy zgodność zależności.
COPY requirements.txt /tmp/requirements.txt
RUN python -m pip install --no-cache-dir --require-hashes --only-binary=:all: -r /tmp/requirements.txt && python -m pip check

# Domyślne identyfikatory użytkownika i grupy (UID:GID).
# Przy uruchomieniu przez Compose pierwszeństwo mają ustawienia z compose.yaml.
USER 1000:1000

# Uruchamiamy JupyterLab na porcie 8888. W przeglądarce plików katalogiem głównym jest /workspace.
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root", "--ServerApp.root_dir=/workspace", "--ServerApp.log_level=WARN"]
