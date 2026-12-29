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

Pracuj w katalogu głównym. Zobacz [README](README.md) i [instrukcję środowiska](00_Infrastruktura/README.md). Używaj GNU Make, Pythona 3.11+ i Docker Compose v2.

- `make help` pokazuje dostępne polecenia. `make quick` sprawdza dane rozwojowe, próbny import SQL, walidację, zamrożenie i zapisane wyniki bez treningu.
- `make sprawdz-zamrozenie` weryfikuje zapis prognoz i kodu. `make sprawdz-wyniki` dodatkowo kontroluje sumy i spójność zapisanego rozliczenia.
- [Atlas JDG](05_Aplikacja/README.md) korzysta z zaufanych lokalnych pakietów modeli zgodnych z manifestem. Używaj `make demo`, `make demo-status`, `make demo-test` i `make demo-stop`. Utrzymuj osobny projekt Compose `atlas-demo`. Publikuj tylko port lokalny widoku, domyślnie 8502.
- Środowisko analityczne zatrzymuj przez `make stop`. Nie usuwaj wolumenów. Przed startem sprawdź nazwy projektów Compose i dostępność portów.

## Kod, dane i testy

- Zachowuj dotychczasowe nazewnictwo w modułach Python, oryginalne nazwy kolumn i identyfikatory źródeł. TERYT przechowuj jako tekst. Ścieżki wyznaczaj względem projektu. Zmiany w logice sprawdzaj testami pytest dla danego obszaru.
- W notebookach przedstaw pytanie, zakres danych, wynik i ograniczenia. Po zmianie kodu sprawdź zależne komórki w czystym środowisku, o ile nie uruchamiają zamkniętego eksperymentu. Nie przeliczaj poprawnych wyników na potrzeby formatowania.
- Zachowaj dokładną treść plików wydania `bdl-v1`, protokołu, źródeł objętych manifestem, prognoz `2025-v1` i wyników testu. Nie dopasowuj ponownie zamrożonych modeli, nie otwieraj testu ani nie zmieniaj kryteriów. Do odtworzenia samej walidacji służy `make all` w oddzielnym katalogu roboczym. Jeśli suma kontrolna się różni, przerwij przetwarzanie i ustal przyczynę. Zachowaj pierwotny wzorzec.
- Nie zapisuj sekretów, binarnych modeli, prywatnych notatek, materiałów szkoleniowych ani zrzutów baz w Git lub obrazach. Sprawdź również wyniki i metadane notebooków, ilustracje i adresy URL. Nie wczytuj niezaufanych plików pickle.

## Git i dokumentacja

Rozpocznij od `git status --short --branch`. Zachowaj cudze zmiany. Pracuj na gałęzi tematycznej i dodawaj jawnie wybrane ścieżki. Przed commitem wykonaj `git diff --cached --check` i przejrzyj zawartość indeksu. Przed wysłaniem sprawdź cały zakres commitów, odbiorcę i widoczność repozytorium. Zachowaj rzeczywiste daty i autorstwo. Nie przepisuj historii.

Pisz po polsku. W tym samym zakresie aktualizuj instrukcje, odnośniki i opis ograniczeń. W PR opisz pochodzenie zmian, wykonane kontrole oraz czego nie sprawdzono. Rozdzielaj wyniki historyczne od wyników testów technicznych wydania.
