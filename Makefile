# Atlas przedsiębiorczości — polecenia do pracy z danymi, notebookami i aplikacją.
# Uruchamiaj je w katalogu głównym repozytorium. Samo make wyświetla pomoc.
# Przykład zależności zapisany jako „up: setup” oznacza, że przed up wykonujemy setup.
# Wiersze z poleceniami pod nazwą zadania zaczynają się tabulatorem.

.DEFAULT_GOAL := help
# Zadania współdzielą dane robocze i usługi, dlatego wykonujemy je kolejno.
.NOTPARALLEL:
# .PHONY oznacza zadania wykonywane także wtedy, gdy istnieje plik o tej samej nazwie.
.PHONY: help setup up status test-infra sprawdz-bdl stop data wycinek validate test-jakosc sql test-dane test-analizy test-segmenty test-p002 test-walidacja notebooki-rozwojowe
.PHONY: all train evaluate clean
.PHONY: quick sprawdz-zamrozenie sprawdz-wyniki notebooki-wynikowe

# DC obsługuje środowisko podstawowe. DR włącza dodatkowo profil rozwoj.
# ROZWOJ uruchamia skrypt w tymczasowym kontenerze z wycinkiem danych.
ATLAS_PROJECT ?= atlas
ATLAS_DEMO_PROJECT ?= atlas-demo
DC = docker compose -p $(ATLAS_PROJECT) -f compose.yaml -f compose.rozwoj.yaml
DR = $(DC) --profile rozwoj
ROZWOJ = $(DR) run --rm --no-deps -T rozwoj python

# Skróty ścieżek do danych i testów.
GUS = 01_Dane/01_GUS_BDL
SEG = 02_Analiza_gospodarki/07_Segmentacja_gospodarcza/01_JDG/tests
P001 = 03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/tests/test_p001.py
P003 = 03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/tests/test_p003.py
P002 = 03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/tests/test_p002.py
WSPOLNE = 03_Problemy_biznesowe/wspolne
WSP = $(WSPOLNE)/tests

# PODGLAD uruchamia jednorazowy kontener. PY korzysta z działającego JupyterLab.
PODGLAD = $(DC) run --rm --no-deps --pull never -T jupyter python
PY = $(DC) exec -T jupyter python

help:
	@echo 'Atlas przedsiębiorczości'
	@echo 'W katalogu głównym projektu wpisz make i nazwę zadania, np. make up.'
	@echo ''
	@echo 'Środowisko do analiz'
	@echo '  make help                  Wyświetl tę listę poleceń. Wystarczy też wpisać make.'
	@echo '  make setup                 Utwórz plik .env, jeśli go brakuje.'
	@echo '  make up                    Zbuduj obraz i uruchom JupyterLab oraz PostgreSQL.'
	@echo '  make status                Pokaż stan usług i porty projektu atlas.'
	@echo '  make test-infra            Uruchom środowisko i sprawdź biblioteki oraz połączenie z bazą.'
	@echo '  make stop                  Zatrzymaj usługi atlas, zachowując dane w wolumenie.'
	@echo ''
	@echo 'Dane GUS i PostgreSQL'
	@echo '  make sprawdz-bdl           Odtwórz pełne wydanie bdl-v1 z archiwów i porównaj pliki.'
	@echo '  make data                  Odtwórz dane z lat 2012–2023 z archiwów GUS i sprawdź zgodność.'
	@echo '  make wycinek               Wybierz lata 2012–2023 z gotowego panelu i zbuduj obraz JupyterLab.'
	@echo '  make validate              Sprawdź jakość wycinka i porównaj raport ze wzorcem.'
	@echo '  make test-jakosc           Uruchom testy jakości, izolacji danych i notebook 08.'
	@echo '  make sql                   Sprawdź próbny import wycinka do tymczasowej bazy PostgreSQL.'
	@echo '  make test-dane             Sprawdź pełny panel i import do tabel tymczasowych.'
	@echo ''
	@echo 'Odtworzenie eksperymentów na danych rozwojowych'
	@echo '  make all                   Od archiwów GUS przez kontrole i trening do walidacji 2020–2023.'
	@echo '  make train                 Dopasuj zapisane warianty na kolejnych oknach. Nowy katalog na każdy przebieg.'
	@echo '  make evaluate              Rozlicz najnowszy przebieg i porównaj z wynikami walidacji.'
	@echo '  make clean                 Usuń wyłącznie niezmienione pliki odtworzonych przebiegów walidacji.'
	@echo ''
	@echo 'Analizy i walidacja modeli'
	@echo '  make test-analizy          Sprawdź wskaźniki gospodarcze z analiz 01, 02, 03, 05 i 06.'
	@echo '  make test-segmenty         Sprawdź zapisane segmenty i podobieństwo gmin.'
	@echo '  make test-p002             Sprawdź dane, reguły i prognozy nowych rejestracji JDG.'
	@echo '  make test-walidacja        Sprawdź walidację P001–P003 i wybór finalistów.'
	@echo '  make notebooki-rozwojowe   Wykonaj 11 notebooków na danych z lat 2012–2023.'
	@echo ''
	@echo 'Prognozy i wyniki bez ponownego trenowania modeli'
	@echo '  make sprawdz-zamrozenie    Sprawdź manifest, kod i zamrożone prognozy 2025-v1.'
	@echo '  make sprawdz-wyniki        Zweryfikuj archiwum i wyniki testu 2025 bez Dockera.'
	@echo '  make notebooki-wynikowe    Wykonaj cztery notebooki na zapisanych wynikach.'
	@echo '  make quick                 Sprawdź wyniki, dane, próbny import SQL i walidację P001–P003.'
	@echo ''
	@echo 'Aplikacja demonstracyjna (osobny projekt atlas-demo)'
	@echo '  make demo-dane             Sprawdź lokalne modele i przygotuj dane dla API i widoku.'
	@echo '  make demo                  Przygotuj dane, uruchom FastAPI i Streamlit, wyświetl adres.'
	@echo '  make demo-status           Pokaż stan usług demonstracyjnych i porty.'
	@echo '  make demo-test             Sprawdź działanie API, dane i widok po uruchomieniu demo.'
	@echo '  make demo-restart          Odśwież dane i uruchom ponownie usługi z gotowego obrazu.'
	@echo '  make demo-stop             Zatrzymaj FastAPI i Streamlit.'

# Plik .env zawiera m.in. porty i dane logowania. Istniejący plik pozostaje bez zmian.
setup:
	@test -f .env || python3 00_Infrastruktura/config/init_env.py

# Najpierw wykonujemy setup. Opcja --wait pozwala poczekać na gotowość usług.
up: setup
	$(DC) up -d --wait --build

# Stan usług sprawdzamy bez uruchamiania zatrzymanych kontenerów.
status:
	$(DC) ps

# Testy wykonujemy w uruchomionym kontenerze JupyterLab, który ma połączenie z PostgreSQL.
test-infra: up
	$(PY) -m pip check
	$(PY) -m pytest -q -p no:cacheprovider 00_Infrastruktura/tests

# Pełne wydanie GUS obejmuje lata 2012–2025. Odtwarzamy je lokalnie bez pobierania danych z sieci.
sprawdz-bdl:
	python3 01_Dane/01_GUS_BDL/src/reproduce.py

# Do walidacji modeli wykorzystujemy lata 2012–2023. Opcja --archiwa pozwala sprawdzić,
# czy z lokalnych archiwów otrzymamy ten sam wycinek co z gotowego panelu.
data: setup
	python3 $(GUS)/src/rozwoj.py --archiwa

# Do codziennych kontroli wystarczy wycinek z gotowego panelu. Obraz JupyterLab
# zawiera też biblioteki potrzebne do uruchamiania skryptów w usłudze rozwoj.
wycinek: setup
	python3 $(GUS)/src/rozwoj.py $(ARCHIWA)
	$(DC) build jupyter

# Skrypt tworzy raport jakości. Polecenie cmp zgłosi błąd, jeśli raport różni się od wzorca.
validate: wycinek
	$(ROZWOJ) $(GUS)/src/jakosc.py
	cmp $(GUS)/docs/jakosc_rozwoj.csv $(GUS)/work/raporty/jakosc.csv

# Sprawdzamy wykrywanie błędów i izolację danych. Wykonanie notebooka 08 nie nadpisuje oryginału.
test-jakosc: validate
	$(ROZWOJ) -m pytest -q -p no:cacheprovider $(GUS)/tests/test_jakosc.py $(GUS)/tests/test_izolacja.py
	$(ROZWOJ) -m jupyter nbconvert --execute --to notebook --stdout $(GUS)/notebooks/08_Walidacja_jakosci_danych.ipynb >/dev/null

# Import próbny korzysta z osobnej bazy postgres-proba w pamięci. Polecenie trap
# zatrzymuje tę usługę po zakończeniu próby, również w razie błędu.
sql: validate
	@set -e; trap '$(DR) stop postgres-proba' EXIT; \
	$(DR) up -d --wait postgres-proba; \
	$(ROZWOJ) 01_Dane/database/proba_rozwojowa.py

# Testy pełnego panelu i importera używają środowiska podstawowego oraz tabel tymczasowych.
test-dane: up
	$(PY) -m pytest -q -p no:cacheprovider $(GUS)/tests/test_panel.py 01_Dane/database/test_import_gus.py

# Sprawdzamy obliczenia wskaźników dla gmin. Segmentacja ma osobny zestaw testów.
test-analizy: setup
	$(DC) build jupyter
	$(DC) run --rm --no-deps --pull never -T jupyter python -m pytest -q -p no:cacheprovider \
		02_Analiza_gospodarki/01_Charakterystyka_populacji/01_JDG/tests \
		02_Analiza_gospodarki/02_Struktura_branzowa/01_JDG/tests \
		02_Analiza_gospodarki/03_Dynamika_gospodarcza/01_JDG/tests \
		02_Analiza_gospodarki/05_Koncentracja_i_specjalizacja/01_JDG/tests \
		02_Analiza_gospodarki/06_Zaleznosci_spoleczno_gospodarcze/01_JDG/tests

# Wybieramy testy, które korzystają z zapisanych segmentów lub sprawdzają przygotowanie cech.
test-segmenty: setup
	$(DC) build jupyter
	$(DC) run --rm --no-deps --pull never -T jupyter python -m pytest -q -p no:cacheprovider \
		$(SEG)/test_wydanie_segmentow.py \
		$(SEG)/test_segmentacja.py::test_udzialy_zachowuja_luke_i_kod \
		$(SEG)/test_segmentacja.py::test_piec_zmian_wymaga_szesciu_stanow \
		$(SEG)/test_segmentacja.py::test_c_bez_kolumn_przedsiebiorczosci \
		$(SEG)/test_segmentacja.py::test_odrzucam_bledny_klucz_i_zamkniety_rok

# Sprawdzamy m.in. kolejność lat, zmiany kodów TERYT oraz zgodność prognoz P002.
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

# Po testach P002 sprawdzamy zmianę liczby JDG (P001) i ryzyko spadku (P003).
# Kontrole obejmują m.in. dostępność cech w czasie i zasady tworzenia rankingu.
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

# Skrypt wykonuje w pamięci notebook 08 z GUS i wybrane notebooki P001–P003.
# Pomija ćwiczenia wymagające ponownego dopasowania modeli.
notebooki-rozwojowe: validate
	$(ROZWOJ) $(GUS)/tests/notebooki_rozwojowe.py

# W make all wycinek powstaje bezpośrednio z archiwów, a validate wykonuje się raz.
# Drugi etap widzi już wydane prognozy walidacyjne. Żaden nie ma dostępu do testu.
WALIDACJA = $(WSPOLNE)/robocze/walidacja
ODTWORZ = $(DR) run --rm --no-deps --pull never -T -w /workspace/03_Problemy_biznesowe \
	-v "$(CURDIR)/$(WALIDACJA):/workspace/$(WALIDACJA):z" rozwoj python -u -m wspolne.odtworz

all: ARCHIWA = --archiwa
all: sql train evaluate

train: validate
	mkdir -p "$(WALIDACJA)"
	$(ODTWORZ) train

evaluate: validate
	mkdir -p "$(WALIDACJA)"
	$(ODTWORZ) evaluate

clean:
	python3 $(WSPOLNE)/odtworz.py clean

# Porównujemy pliki z manifestem wydania 2025-v1. Kontrola nie wymaga lokalnych pakietów modeli.
sprawdz-zamrozenie:
	python3 $(WSPOLNE)/zamrozenie/integralnosc.py --kod

# Po kontroli prognoz sprawdzamy sumy plików archiwum i zapisaną ocenę za 2025 r.
sprawdz-wyniki: sprawdz-zamrozenie
	sha256sum --check --strict --quiet docs/ARCHIWUM.sha256
	python3 $(WSPOLNE)/ocena_2025/kontrola.py

# Szybka kontrola łączy sprawdzenie wyników, próbę SQL i testy walidacji.
# Na końcu uruchamiamy test zamrożonego wydania. Modele pozostają bez zmian.
quick: sprawdz-wyniki sql test-walidacja
	$(PODGLAD) -m pytest -q -p no:cacheprovider $(WSP)/test_zamrozenie.py

# Odtwarzamy opis zamrożenia i trzy analizy wyników. Oryginalne notebooki pozostają bez zmian.
notebooki-wynikowe: sprawdz-wyniki setup
	$(DC) build jupyter
	$(PODGLAD) -m jupyter nbconvert --execute --to notebook --stdout \
		$(WSPOLNE)/notebooks/01_Od_walidacji_do_zamrozenia.ipynb \
		$(WSPOLNE)/ocena_2025/notebooks/01_P001_zmiana.ipynb \
		$(WSPOLNE)/ocena_2025/notebooks/02_P002_rejestracje.ipynb \
		$(WSPOLNE)/ocena_2025/notebooks/03_P003_ryzyko.ipynb >/dev/null

# Zatrzymujemy usługi projektu atlas, także te z profilu rozwoj. Do zatrzymania demo służy make demo-stop.
stop:
	$(DR) stop

# Aplikacja działa niezależnie od JupyterLab i PostgreSQL w osobnym projekcie atlas-demo.
DEMO = docker compose --env-file /dev/null -p $(ATLAS_DEMO_PROJECT) -f compose.demo.yaml
.PHONY: demo demo-dane demo-status demo-test demo-stop demo-restart

# Przed uruchomieniem demo sprawdzamy lokalne pakiety modeli i przygotowujemy
# osobne zestawy danych dla FastAPI i Streamlit.
demo-dane:
	python3 03_Problemy_biznesowe/wspolne/zamrozenie/integralnosc.py --lokalne --kod
	python3 05_Aplikacja/przygotuj.py

# Obie usługi korzystają ze wspólnego obrazu. Po starcie wyświetlamy adres aplikacji.
demo: demo-dane
	$(DEMO) build api
	$(DEMO) up --no-build --pull never --wait -d
	@echo "Atlas JDG · http://$$($(DEMO) port widok 8501)"

# Sprawdzamy tylko projekt atlas-demo.
demo-status:
	$(DEMO) ps

# Zatrzymanie demonstracji pozostawia środowisko analityczne bez zmian.
demo-stop:
	$(DEMO) stop

# Wykorzystujemy istniejący obraz. Po zmianie zależności zbuduj go ponownie poleceniem make demo.
demo-restart: demo-dane
	$(DEMO) restart
	$(DEMO) up --no-build --pull never --wait -d

# Najpierw uruchom make demo. Z kontenera widoku sprawdzamy dostępność API,
# a następnie wykonujemy testy predykcji, danych i interfejsu.
demo-test: sprawdz-zamrozenie
	$(DEMO) exec -T widok python -c 'import httpx; httpx.get("http://api:8000/health", timeout=10, trust_env=False).raise_for_status()'
	$(DEMO) run --rm --no-deps --pull never -T -v "$(CURDIR)/05_Aplikacja/robocze/wzorzec:/wzorzec:ro,z" api python -m pytest -q -p no:cacheprovider test_api.py
	$(DEMO) run --rm --no-deps --pull never -T widok python -m pytest -q -p no:cacheprovider test_dane.py test_widoku.py

# TODO przed oddaniem projektu (wymagania kursu, s. 16–17).
# Poniższe zadania są planowane. Nie można ich jeszcze uruchomić.
# train     — wytrenuj modele na danych rozwojowych i zapisz je w osobnym katalogu roboczym.
# evaluate  — oblicz metryki walidacji czasowej i porównaj je z wynikami referencyjnymi.
# clean     — usuń tylko wygenerowane pliki robocze. Zachowaj dane źródłowe, wolumeny i modele.
# all       — połącz przygotowanie danych, trening, walidację i testy. Sprawdź na czystym klonie.
# Zachowaj oddzielnie zamrożone wydanie 2025-v1 i wyniki jednorazowego testu końcowego.
# Po wdrożeniu dopisz nowe zadania do .PHONY oraz help i usuń ten komentarz.
