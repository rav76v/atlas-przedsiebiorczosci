# Samo "make" wyświetla pomoc. Każdy cel używa projektu Atlasu.
.DEFAULT_GOAL := help
.NOTPARALLEL:
.PHONY: help setup up status test-infra sprawdz-bdl stop
DC = docker compose -p atlas-jdg -f compose.yaml
PY = $(DC) exec -T jupyter python

help:
	@echo 'make setup       Utwórz lokalny .env, jeżeli jeszcze nie istnieje'
	@echo 'make up          Zbuduj obraz i uruchom PostgreSQL oraz JupyterLab'
	@echo 'make status      Sprawdź stan usług i porty'
	@echo 'make test-infra  Uruchom środowisko, sprawdź zależności i połączenie SQL'
	@echo 'make sprawdz-bdl  Odtwórz pliki GUS offline i porównaj je z wydaniem bdl-v1'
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

stop:
	$(DC) stop
