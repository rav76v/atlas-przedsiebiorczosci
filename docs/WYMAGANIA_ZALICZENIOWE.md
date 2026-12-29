# Przewodnik po projekcie zaliczeniowym

Punktem wyjścia do oceny jest [README](../README.md). Poniżej można prześledzić drogę od pytania biznesowego do prognozy oraz sprawdzić, które elementy pozostają do przygotowania.

| Obszar | Gdzie sprawdzić | Co warto wyjaśnić |
|---|---|---|
| Decyzja i miara sukcesu | [Trzy problemy](../03_Problemy_biznesowe/README.md) | Kto podejmuje decyzję, ile kosztuje pomyłka i kiedy wystarcza reguła historyczna? |
| Karta danych i analiza | [BDL](../01_Dane/01_GUS_BDL/README.md), [licencja](../01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md), [ograniczenia](../01_Dane/01_GUS_BDL/docs/JAKOSC_BDL_V1.md), [analizy](../02_Analiza_gospodarki/README.md) | Stan, przepływy, zawieszenia, dostępność roczników i zmiany granic. |
| Cechy i modele | [P001](../03_Problemy_biznesowe/P001_Prognozowanie_zmiany_liczby_JDG/README.md), [P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/README.md), [P003](../03_Problemy_biznesowe/P003_Ryzyko_spadku_liczby_JDG/README.md) | Konfiguracje i ziarna w plikach config.yaml przy zadaniach. Porównanie algorytmów, wkład cech i uczenie przekształceń na treningu. |
| Ocena | [Metodologia](METODOLOGIA.md), [protokół](PROTOKOL_TESTU_KONCOWEGO_2025.md), [wyniki](WYNIKI_TESTU_KONCOWEGO_2025.md) | Ograniczenia jednego roku, grupy wielkości, koszty, kalibracja, niepełne pokrycie i incydent dotyczący zaślepienia. |
| Odtwarzalność i API | [Instalacja](../INSTALL.md), [Makefile](../Makefile), [architektura](ARCHITEKTURA.md), [Dockerfile API](../05_Aplikacja/Dockerfile) | Wspólny skrypt obsługuje train i evaluate. Archiwalna ocena jest dostępna do kontroli, a pakiety do predykcji autor udostępnia osobno. |
| Green IT | [Metadane zamrożenia](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) | Porównaj czas dopasowania, rozmiar i błąd. Sam czas pracy nie mierzy energii ani emisji. |
| Dwa rozszerzenia end-to-end | [Kontrola jakości](../01_Dane/01_GUS_BDL/src/jakosc.py) i [Streamlit](../05_Aplikacja/README.md) | Pokaż błąd zatrzymujący trening oraz predykcję przez API bez znajomości wyniku. |
| Pokaz | [Plan 12 slajdów i demo](../04_Prezentacja_projektu/KONCEPCJA_PREZENTACJI.md) | 10 minut łącznie z demo i 5 minut na pytania. |

## Co wymaga uwagi przed oddaniem

- Przygotować PDF z 10–15 slajdami, jednostronicowe streszczenie dla odbiorcy nietechnicznego i przećwiczyć pokaz. Demo może działać przez API. Zapisany notebook jest wariantem rezerwowym.
- Wymagania przewidują publiczne repozytorium. Dopóki jest prywatne, trzeba osobno zapewnić dostęp prowadzącemu i rozstrzygnąć tę różnicę. Dostęp do prywatnego repozytorium sam nie spełnia warunku publiczności.
- Właściciel wybrał walidację przyszłości znanych gmin oraz test pięciu z 27 wariantów. Gminy powtarzają się między latami, a pozostałe warianty mają wyniki walidacyjne. To świadome odstępstwa od literalnej interpretacji rozłączności grup i zakresu testowania, bez potwierdzenia prowadzącego. Nie należy dobierać ponownie wariantów po poznaniu testu.
- Wydanie zachowuje układ tematyczny. Odpowiedniki modułów treningu i oceny znajdują się w [części wspólnej](../03_Problemy_biznesowe/wspolne/README.md). Projekt przechowuje metadane w Git, a pliki modeli poza nim. Do demonstracji na drugim komputerze należy dostarczyć sprawdzoną paczkę.
