# Samo "make" wyświetla pomoc. Każdy cel używa projektu Atlasu.
.DEFAULT_GOAL := help
.NOTPARALLEL:
.PHONY: help setup up status test-infra sprawdz-bdl stop data wycinek validate test-jakosc sql test-dane test-analizy
DC = docker compose -p atlas -f compose.yaml -f compose.rozwoj.yaml
DR = $(DC) --profile rozwoj
ROZWOJ = $(DR) run --rm --no-deps -T rozwoj python
GUS = 01_Dane/01_GUS_BDL
PY = $(DC) exec -T jupyter python

help:
	@echo 'make setup       Utwórz lokalny .env, jeżeli jeszcze nie istnieje'
	@echo 'make up          Zbuduj obraz i uruchom PostgreSQL oraz JupyterLab'
	@echo 'make status      Sprawdź stan usług i porty'
	@echo 'make test-infra  Uruchom środowisko, sprawdź zależności i połączenie SQL'
	@echo 'make sprawdz-bdl  Odtwórz pliki GUS offline i porównaj je z wydaniem bdl-v1'
	@echo 'make data        Odtwórz wycinek 2012–2023 z archiwów GUS'
	@echo 'make validate    Sprawdź jakość wycinka i porównaj raport ze wzorcem'
	@echo 'make test-jakosc Uruchom testy jakości i notebook 08 w izolacji'
	@echo 'make sql         Zweryfikuj próbny import wycinka do osobnej bazy'
	@echo 'make test-dane   Sprawdź pełny panel i importer w tabelach tymczasowych'
	@echo 'make test-analizy Sprawdź wskaźniki gospodarcze bez dopasowania modeli'
	@echo 'make stop        Zatrzymaj usługi z zachowaniem wolumenu'

setup:
	@test -f .env || python3 00_Infrastruktura/config/init_env.py

up: setup
	$(DC) up -d --wait --build

status:
	$(DC) ps

test-infra: up
	$(PY) -m pip check
	$(PY) -m pytest -q -p no:cacheprovider 00_Infrastruktura/tests

sprawdz-bdl:
	python3 01_Dane/01_GUS_BDL/src/reproduce.py

data: setup
	python3 $(GUS)/src/rozwoj.py --archiwa

wycinek: setup
	python3 $(GUS)/src/rozwoj.py
	$(DC) build jupyter

validate: wycinek
	$(ROZWOJ) $(GUS)/src/jakosc.py
	cmp $(GUS)/docs/jakosc_rozwoj.csv $(GUS)/work/raporty/jakosc.csv

test-jakosc: validate
	$(ROZWOJ) -m pytest -q -p no:cacheprovider $(GUS)/tests/test_jakosc.py $(GUS)/tests/test_izolacja.py
	$(ROZWOJ) -m jupyter nbconvert --execute --to notebook --stdout $(GUS)/notebooks/08_Walidacja_jakosci_danych.ipynb >/dev/null

sql: validate
	@set -e; trap '$(DR) stop postgres-proba' EXIT; \
	$(DR) up -d --wait postgres-proba; \
	$(ROZWOJ) 01_Dane/database/proba_rozwojowa.py

test-dane: up
	$(PY) -m pytest -q -p no:cacheprovider $(GUS)/tests/test_panel.py 01_Dane/database/test_import_gus.py

test-analizy: setup
	$(DC) build jupyter
	$(DC) run --rm --no-deps --pull never -T jupyter python -m pytest -q -p no:cacheprovider \
		02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/tests \
		02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/tests \
		02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/tests \
		02_Analiza_gospodarki/05_Koncentracja_i_specjalizacja/01_JDG/tests \
		02_Analiza_gospodarki/06_Zaleznosci_spoleczno_gospodarcze/01_JDG/tests

stop:
	$(DR) stop
