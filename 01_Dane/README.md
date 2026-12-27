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
