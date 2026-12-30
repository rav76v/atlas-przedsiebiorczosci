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
