# Samo "make" wyświetla pomoc. Każdy cel używa projektu Atlasu.
.DEFAULT_GOAL := help
.NOTPARALLEL:
.PHONY: help setup up status test-infra sprawdz-bdl stop data wycinek validate test-jakosc sql test-dane test-analizy test-segmenty test-p002 test-walidacja notebooki-rozwojowe
.PHONY: quick sprawdz-zamrozenie sprawdz-wyniki notebooki-wynikowe
DC = docker compose -p atlas -f compose.yaml -f compose.rozwoj.yaml
DR = $(DC) --profile rozwoj
ROZWOJ = $(DR) run --rm --no-deps -T rozwoj python
GUS = 01_Dane/01_GUS_BDL
SEG = 02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/tests
P001 = 03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/tests/test_p001.py
P003 = 03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/tests/test_p003.py
P002 = 03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/tests/test_p002.py
WSPOLNE = 03_Problemy_biznesowe/wspolne
WSP = $(WSPOLNE)/tests
PODGLAD = $(DC) run --rm --no-deps --pull never -T jupyter python
PY = $(DC) exec -T jupyter python

help:
	@echo 'make demo / demo-status / demo-test / demo-restart / demo-stop   Lokalny Atlas JDG'
	@echo 'make quick       Sprawdź dane, próbny import SQL, walidację, prognozy i wyniki bez treningu'
	@echo 'make sprawdz-zamrozenie  Sprawdź manifest, kod i prognozy 2025-v1'
	@echo 'make sprawdz-wyniki  Porównaj sumy i sprawdź zapisane wyniki testu bez Dockera'
	@echo 'make notebooki-wynikowe  Wykonaj cztery lekcje z zapisanych wyników'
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
	@echo 'make test-segmenty Sprawdź zapisane segmenty i podobieństwo gmin bez treningu'
	@echo 'make test-p002   Sprawdź dane, zapis walidacji i reguły prognoz bez treningu'
	@echo 'make test-walidacja  Sprawdź zapisane wyniki P001–P003 i wybór finalistów'
	@echo 'make notebooki-rozwojowe  Wykonaj 11 lekcji bez dopasowania modeli'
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

# Wybieramy jawnie kontrole, które nie dopasowują modeli.
test-segmenty: setup
	$(DC) build jupyter
	$(DC) run --rm --no-deps --pull never -T jupyter python -m pytest -q -p no:cacheprovider \
		$(SEG)/test_wydanie_segmentow.py \
		$(SEG)/test_segmentacja.py::test_udzialy_zachowuja_luke_i_kod \
		$(SEG)/test_segmentacja.py::test_piec_zmian_wymaga_szesciu_stanow \
		$(SEG)/test_segmentacja.py::test_c_bez_kolumn_przedsiebiorczosci \
		$(SEG)/test_segmentacja.py::test_odrzucam_bledny_klucz_i_zamkniety_rok

test-p002: validate
	$(ROZWOJ) -m pytest -q -p no:cacheprovider \
		$(GUS)/tests/test_izolacja.py \
		$(P002)::test_luka_lub_nowy_kod \
		$(P002)::test_proba_i_etykiety \
		$(P002)::test_historia_konczy_sie_na_s \
		$(P002)::test_odstep_miedzy_etykietami \
		$(P002)::test_znak_i_prog_sukcesu \
		$(P002)::test_wszystkie_zapisane_prognozy \
		$(WSP)/test_finalisci.py $(WSP)/test_zgodnosc_p002.py \
		$(WSP)/test_predykcja.py::test_cechy_przed_i_po_odcieciu \
		$(WSP)/test_predykcja.py::test_nowy_kod_i_zmiany \
		$(WSP)/test_predykcja.py::test_budzet_bez_dobierania \
		$(WSP)/test_predykcja.py::test_blokada_roku \
		$(WSP)/test_predykcja.py::test_wydane_listy_i_rejestr

# Wspólne kontrole i P002 wykonuje już cel test-p002.
test-walidacja: test-p002
	$(ROZWOJ) -m pytest -q -p no:cacheprovider \
		$(P001)::test_tylko_kolejne_lata_i_ten_sam_kod \
		$(P001)::test_przyszlosc_nie_zmienia_historii \
		$(P001)::test_przerwanie_okna_i_granice \
		$(P001)::test_cechy_i_proba \
		$(P001)::test_czas \
		$(P001)::test_znak_i_remis \
		$(P001)::test_komplet_walidacji_i_wybor \
		$(P003)::test_etykiety_i_zera \
		$(P003)::test_luka_i_przyszlosc \
		$(P003)::test_czas \
		$(P003)::test_miary_i_brak_alarmow \
		$(P003)::test_prog_i_limit \
		$(P003)::test_remisy_i_budzet \
		$(P003)::test_wyniki_p003 \
		$(P003)::test_pierwszenstwo_sukcesu_i_ograniczenie_roczne \
		$(WSP)/test_zgodnosc_walidacji.py

notebooki-rozwojowe: validate
	$(ROZWOJ) $(GUS)/tests/notebooki_rozwojowe.py

# Sprawdzamy istniejące artefakty. Żaden cel nie uruchamia treningu ani otwarcia.
sprawdz-zamrozenie:
	python3 $(WSPOLNE)/zamrozenie/integralnosc.py --kod

sprawdz-wyniki: sprawdz-zamrozenie
	sha256sum --check --strict --quiet docs/ARCHIWUM.sha256
	python3 $(WSPOLNE)/ocena_2025/kontrola.py

quick: sprawdz-wyniki sql test-walidacja
	$(PODGLAD) -m pytest -q -p no:cacheprovider $(WSP)/test_zamrozenie.py

notebooki-wynikowe: sprawdz-wyniki setup
	$(DC) build jupyter
	$(PODGLAD) -m jupyter nbconvert --execute --to notebook --stdout \
		$(WSPOLNE)/notebooks/01_Od_walidacji_do_zamrozenia.ipynb \
		$(WSPOLNE)/ocena_2025/notebooks/01_P001_zmiana.ipynb \
		$(WSPOLNE)/ocena_2025/notebooks/02_P002_rejestracje.ipynb \
		$(WSPOLNE)/ocena_2025/notebooks/03_P003_ryzyko.ipynb >/dev/null

stop:
	$(DR) stop

# Osobne usługi, niezależne od analitycznego .env, bazy i JupyterLab.
DEMO = docker compose --env-file /dev/null -p atlas-demo -f compose.demo.yaml
.PHONY: demo demo-dane demo-status demo-test demo-stop demo-restart

demo-dane:
	python3 03_Problemy_biznesowe/wspolne/zamrozenie/integralnosc.py --lokalne --kod
	python3 05_Aplikacja/przygotuj.py

demo: demo-dane
	$(DEMO) build api
	$(DEMO) up --no-build --pull never --wait -d
	@echo "Atlas JDG · http://$$($(DEMO) port widok 8501)"

demo-status:
	$(DEMO) ps

demo-stop:
	$(DEMO) stop

demo-restart: demo-dane
	$(DEMO) restart
	$(DEMO) up --no-build --pull never --wait -d

demo-test: sprawdz-zamrozenie
	$(DEMO) exec -T widok python -c 'import httpx; httpx.get("http://api:8000/health", timeout=10, trust_env=False).raise_for_status()'
	$(DEMO) run --rm --no-deps --pull never -T -v "$(CURDIR)/05_Aplikacja/robocze/wzorzec:/wzorzec:ro,z" api python -m pytest -q -p no:cacheprovider test_api.py
	$(DEMO) run --rm --no-deps --pull never -T widok python -m pytest -q -p no:cacheprovider test_dane.py test_widoku.py
