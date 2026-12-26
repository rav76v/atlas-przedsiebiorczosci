# Atlas Przedsiębiorczości w Polsce

Projekt pokazuje strukturę gospodarki gmin oraz wyniki trzech zadań prognostycznych opartych na danych BDL GUS. Aplikacja Atlas JDG prezentuje historyczną symulację. Zasady poniżej obowiązują również przy pracy bez narzędzi AI.

## Mapa i architektura

| Katalog | Odpowiedzialność |
|---|---|
| `00_Infrastruktura` | Konfiguracja środowiska, JupyterLab i testy infrastruktury |
| `01_Dane` | Archiwa GUS, przygotowanie panelu, walidacja jakości i PostgreSQL |
| `02_Analiza_gospodarki` | Analizy opisowe, segmentacja gmin i podobieństwo |
| `03_Problemy_biznesowe` | Protokoły, kod ML, walidacja, zamrożone prognozy i zapis oceny |
| `04_Prezentacja_projektu` | Materiały prezentacyjne |
| `05_Aplikacja` | Przygotowanie danych demo, FastAPI, Pydantic i Streamlit |
| `docs` | Metodologia, pochodzenie wydania, wyniki i ograniczenia |

Środowisko analityczne i demo mają osobne projekty Docker Compose. Demo działa bez JupyterLab. Interfejs wysyła żądanie do API, które stosuje wcześniej dopasowany pipeline. Kod obliczania cech pozostaje wspólny dla analizy i predykcji. Dane wejściowe prognozy i późniejszy pomiar udostępniaj rozdzielnie.

## Praca lokalna

W trakcie migracji katalogi i polecenia pojawiają się etapami. Sprawdź zakres w [README](README.md) i pracuj w katalogu głównym. Po włączeniu Makefile do wydania użyj GNU Make, Pythona 3 i Docker Compose v2.

- `make help` pokazuje dostępne polecenia. `make quick` sprawdza dane rozwojowe, PostgreSQL i wybrane testy bez treningu.
- `make sprawdz-zamrozenie` weryfikuje zapis prognoz i kodu. Nie pobiera modeli z sieci.
- Do demo potrzebne są zaufane lokalne pakiety modeli zgodne z manifestem. Użyj kolejno `make demo`, `make demo-status`, `make demo-test` i `make demo-stop`.
- Środowisko analityczne zatrzymuj przez `make stop`. Nie usuwaj wolumenów. Przed startem sprawdź nazwy projektów Compose i dostępność portów.
- Do kontroli wydania nie używaj `make all`. Pełny przebieg obejmuje kosztowne dopasowanie modeli walidacyjnych.

## Kod, dane i testy

- Zachowuj dotychczasowe nazewnictwo w modułach Python, oryginalne nazwy kolumn i identyfikatory źródeł. TERYT przechowuj jako tekst. Ścieżki wyznaczaj względem projektu. Zmiany w logice sprawdzaj testami pytest dla danego obszaru.
- W notebookach przedstaw pytanie, zakres danych, wynik i ograniczenia. Po zmianie kodu sprawdź zależne komórki w czystym środowisku, o ile nie uruchamiają zamkniętego eksperymentu. Nie przeliczaj poprawnych wyników na potrzeby formatowania.
- Zachowaj dokładną treść plików wydania `bdl-v1`, protokołu, źródeł objętych manifestem, prognoz `2025-v1` i wyników testu. Nie dopasowuj modeli ponownie, nie otwieraj testu ani nie zmieniaj kryteriów. Rozbieżność sum zatrzymuje migrację danego materiału. Ustal przyczynę przed dalszą pracą.
- Nie zapisuj sekretów, binarnych modeli, prywatnych notatek, materiałów szkoleniowych ani zrzutów baz w Git lub obrazach. Sprawdź również wyniki i metadane notebooków, ilustracje i adresy URL. Nie wczytuj niezaufanych plików pickle.

## Git i dokumentacja

Rozpocznij od `git status --short --branch`. Zachowaj cudze zmiany. Pracuj na gałęzi tematycznej i dodawaj jawnie wybrane ścieżki. Przed commitem wykonaj `git diff --cached --check` i przejrzyj zawartość indeksu. Przed wysłaniem sprawdź cały zakres commitów, odbiorcę i widoczność repozytorium. Zachowaj rzeczywiste daty i autorstwo. Nie przepisuj historii.

Pisz po polsku. W tym samym zakresie aktualizuj instrukcje, odnośniki i opis ograniczeń. W PR opisz pochodzenie zmian, wykonane kontrole oraz czego nie sprawdzono. Rozdzielaj wyniki historyczne od wyników testów technicznych wydania.
