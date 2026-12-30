# Atlas Przedsiębiorczości w Polsce

Atlas służy do porównywania lokalnych gospodarek i oceny przydatności prognoz w decyzjach biznesowych. Pilotaż obejmuje osoby fizyczne prowadzące działalność gospodarczą według statystyk REGON publikowanych w Banku Danych Lokalnych GUS. Zakres badania i wyniki opisuje [README.md](README.md).

## Założenia badawcze

- Jedna obserwacja w panelu to gmina w danym roku. Kody TERYT przechowuj jako tekst. Rozróżniaj stan na koniec roku, rejestracje i wyrejestrowania. Wpis w REGON może dotyczyć zawieszonej działalności.
- W analizach opisowych badaj różnice między gminami. W zadaniach prognostycznych porównuj modele z prostą regułą odniesienia, zachowując chronologię i dostępność danych w dniu prognozy.
- Zmiany celu badania i kryteriów oceny uzgadniaj z autorem. Zachowaj panel `bdl-v1`, protokół, pliki objęte manifestem, prognozy `2025-v1` i wyniki zakończonego testu. Nowe eksperymenty zapisuj oddzielnie.

## Organizacja projektu

| Katalog | Zakres |
|---|---|
| `00_Infrastruktura` | Środowisko Docker, JupyterLab i PostgreSQL |
| `01_Dane` | Źródła, pobieranie, przygotowanie i kontrola danych, import do bazy |
| `02_Analiza_gospodarki` | Charakterystyka gmin, struktura branżowa, dynamika i segmentacja |
| `03_Problemy_biznesowe` | Osobne zadania, modele, prognozy i ocena ich przydatności |
| `04_Prezentacja_projektu` | Prezentacja i materiały demonstracyjne |
| `05_Aplikacja` | Interfejs Streamlit, API w FastAPI i walidacja danych w Pydantic |
| `docs` | Metodologia, protokoły badań, wyniki i ograniczenia |

Każde zagadnienie ma własny katalog z notebookami, kodem i wynikami. Wspólne obliczenia umieszczaj w modułach Pythona. Kolejne źródła, np. KRS, dodawaj osobno w `01_Dane`, zachowując możliwość odtworzenia pilotażu z samych danych GUS.

## Środowisko i praca z kodem

- Pracuj w katalogu głównym. Środowisko wymaga Pythona 3.11+, GNU Make i Dockera z Compose v2. Dostępne polecenia pokazuje `make help`.
- JupyterLab i PostgreSQL działają w oddzielnych kontenerach. Demo ma własny projekt Compose. Zachowaj wolumeny bazy. Nie wystawiaj bazy, JupyterLab ani API w publicznej sieci.
- Przed wczytaniem pakietu modeli potwierdź jego pochodzenie i sumę SHA-256. Korzystaj ze wspólnego kodu przygotowania cech. Oddziel wejście prognozy od późniejszego pomiaru.
- Pisz po polsku. Po zmianie kodu wykonaj odpowiednie testy. Przy redakcji dokumentacji sprawdź odnośniki i zachowaj wyniki notebooków.
- Do kontroli wydania użyj `make sprawdz-wyniki`. Nie powtarzaj treningu końcowego ani oceny 2025. W razie rozbieżności ustal jej przyczynę. Zachowaj wzorcowe sumy i pliki objęte kontrolą, w tym komentarze w chronionym kodzie.
- Przed pracą sprawdź `git status --short --branch`. Zachowaj lokalne zmiany użytkownika. Dodawaj wybrane pliki lub fragmenty. Sprawdź zawartość indeksu i wykonaj `git diff --cached --check`.
- Nie umieszczaj w Git ani w obrazach Dockera plików `.env`, sekretów, prywatnych materiałów, kopii baz i binarnych modeli. Sprawdź też wyniki notebooków, ilustracje i metadane.

## Materiały kursowe i dodatkowe wskazówki

Katalog `_KURS_DS/` jest prywatny i opcjonalny. Projekt musi działać również bez niego. Trzymaj się metod i nazewnictwa z kursu. Jeśli proponujesz inną metodę, krótko uzasadnij jej wybór.
