# 01. Dane Atlasu

Skąd wiadomo, że wartość w panelu dotyczy właściwej gminy i roku? Prześledź przykład miasta Bolesławiec, oznaczonego kodem `0201011`. W eksporcie P3007 na koniec 2012 r. raportowano 2773 osoby fizyczne prowadzące działalność gospodarczą. Tę liczbę można prześledzić od zapisu w archiwum aż do połączonej tabeli.

| Chcę… | Od czego zacząć |
|---|---|
| Obejrzeć dane | [Notebook 00](../00_Infrastruktura/notebooks/00_Sprawdzenie_srodowiska.ipynb) pokazuje typy kolumn i kompletność pomiarów. |
| Sprawdzić znaczenie liczby | [Przegląd źródeł](00_Przeglad_zrodel/README.md) wyjaśnia wpływ zawieszeń i sezonowości. |
| Odtworzyć panel krok po kroku | [Lekcje 01–06](01_GUS_BDL/notebooks/README.md) prowadzą od definicji przez czyszczenie i łączenie do porównania CSV. |
| Sprawdzić wydanie bez notebooków | W katalogu głównym uruchom `make sprawdz-bdl`. [Instrukcja bdl-v1](01_GUS_BDL/README.md) opisuje zakres kontroli. |
| Sprawdzić ograniczenia i zasady wykorzystania | [Jakość i porównywalność](01_GUS_BDL/docs/JAKOSC_BDL_V1.md) oraz [źródło i licencja](01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md). |

Panel zawiera 34 690 par gmina–rok za lata 2012–2025. Do modeli w symulacji na 2025 r. dopuszczono dane wejściowe i etykiety do 2023 r. Pełny panel służy tutaj do pokazania jego budowy i kontroli zawartości. Odtworzenie go nie uruchamia oceny prognoz.

## Jaki zbiór trafi do programu?

W projekcie Compose `atlas` JupyterLab i PostgreSQL służą do pracy interaktywnej. Lekcje 01–07 odtwarzają pełny panel. [Lekcja 07](01_GUS_BDL/notebooks/07_Import_do_PostgreSQL.ipynb) wymaga pliku z lekcji 06. Wykonuje import 34 690 wierszy w schemacie tymczasowym i wycofuje transakcję. Domyślne polecenia nie zapisują tabeli na stałe.

Profil `rozwoj` ma oddzielną sieć wewnętrzną. Na hoście [skrypt](01_GUS_BDL/src/rozwoj.py) wycina lata 2012–2023 i weryfikuje sumę. Usługa kontrolna widzi ten wycinek, kod, testy, ćwiczenie 08, materiały P001–P003, wyniki walidacji 2020–2023 i miejsce na raport. Pełny panel, archiwa, segmentacja opisowa 2024, zamrożenie i ocena 2025 pozostają poza usługą. [Wspólne reguły](../03_Problemy_biznesowe/wspolne/README.md) opisują pracę z prognozami. Do próby SQL uruchamiana jest usługa `postgres-proba` bez portu hosta, z danymi w pamięci. Zatrzymanie tej usługi kończy próbę. Wolumen `atlas_pgdata` pozostaje niezależny.

- `make data` dodatkowo odbudowuje wycinek z archiwów offline.
- `make validate` porównuje nowy raport z [raportem referencyjnym](01_GUS_BDL/docs/jakosc_rozwoj.csv). Plik roboczy znajduje się w `01_GUS_BDL/work/raporty/jakosc.csv`.
- `make sql` wymaga udanej walidacji i porównuje eksport z PostgreSQL z CSV. [Kod próby](database/proba_rozwojowa.py) sprawdza także wycofanie tabeli.
- `make test-jakosc` wykonuje [ćwiczenie 08](01_GUS_BDL/notebooks/08_Walidacja_jakosci_danych.ipynb) w izolacji. Po otwarciu lekcji w pełnym JupyterLab funkcja wczytująca filtruje lata programowo.

`make notebooki-rozwojowe` po walidacji wykonuje [listę 11 lekcji](01_GUS_BDL/tests/notebooki_rozwojowe.py). Są to ćwiczenie 08, lekcje 01–03 każdego problemu i lekcja 06 P002. Każda ma osobne jądro, a wynik pozostaje w pamięci. Lekcje 04–05 zawierają trening i pomijamy je w tej kontroli.

**Wynik walidacji.** Spośród 22 kontroli 16 zakończyło się wynikiem OK, trzy WARNING i trzy INFO. Nie było ERROR. Ostrzeżenia dotyczą historycznych luk źródłowych, rozbieżności sum branż i krótkiej historii kodu. Liczby problemów mogą się pokrywać. ERROR zatrzymuje obliczenia. Niezależnie od poziomu komunikatu niezgodność pliku z utrwalonym raportem zatrzymuje kontrolę odtwarzalności wydania.

## Jak rozszerzyć obraz lokalnego rynku

Dziś porównujemy gminy z [BDL](01_GUS_BDL/README.md). Czy tam, gdzie przybywa działalności budowlanych, rośnie też liczba zamówień na roboty i ofert pracy? Takie pytanie wymagałoby [dodatkowych źródeł](00_Przeglad_zrodel/README.md). Najpierw trzeba dobrać [reguły łączenia zdarzeń](integracja/README.md), a potem określić, co ma przedstawiać [zbiór przekazany odbiorcy](exports/README.md).
