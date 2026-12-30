# Jak przepływają dane w Atlasie

Po wybraniu Turawy w aplikacji można zobaczyć prognozę nowych rejestracji, a po chwili odsłonić rzeczywisty wynik. Obie liczby dotyczą tego samego roku, ale do aplikacji trafiają dwiema drogami. **Model oblicza prognozę z historii gminy. Interfejs odczytuje późniejszy pomiar z zapisanej oceny.**

## Od danych GUS do prognozy

1. **Pozyskanie.** [Skrypt z Playwright](../01_Dane/01_GUS_BDL/src/download.cjs) obsługuje kreator eksportów na stronie Banku Danych Lokalnych. [Drugi skrypt](../01_Dane/01_GUS_BDL/src/metadata.py) pobiera metadane przez API GUS. Dzięki nim można sprawdzić, co mierzy dany wskaźnik.
2. **Przygotowanie.** [Kod budowy panelu](../01_Dane/01_GUS_BDL/src/build.py) łączy dane według kodu TERYT i roku. Pełny panel obejmuje 34 690 obserwacji z lat 2012–2025. Zapisane archiwa pozwalają odtworzyć tę samą wersję danych bez pobierania aktualnych wartości.
3. **Analiza i uczenie.** W części opisowej można badać gminy do 2024 r. Na potrzeby prognozowania wydzielam dane do 2023 r. Po [kontroli jakości](../01_Dane/01_GUS_BDL/notebooks/08_Walidacja_jakosci_danych.ipynb) tworzę cechy i porównuję modele w kolejnych oknach czasowych. [Metodologia](METODOLOGIA.md) wyjaśnia, które dane wolno wykorzystać w każdym oknie.
4. **Ocena.** Dla pięciu wybranych modeli zapisano prognozy przed dołączeniem rzeczywistych wyników. [Ocena za 2025 r.](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md) porównuje modele i proste reguły na tych samych gminach.

## Trzy sposoby pracy

| Cel | Środowisko | Granica dostępu |
|---|---|---|
| Poznać gminę | [JupyterLab i PostgreSQL](../compose.yaml) w projekcie `atlas` | Panel zawiera lata 2012–2025. W opisach gospodarki rozróżniamy dostępność wskaźników w kolejnych latach. |
| Odtworzyć walidację | [Profil rozwoj](../compose.rozwoj.yaml) | Po sprawdzeniu sum proces widzi 29 734 wiersze z lat 2012–2023. Próba importu korzysta z osobnej instancji bazy w pamięci. |
| Sprawdzić model | [Demo](../compose.demo.yaml) w projekcie `atlas-demo` | Streamlit łączy się z API w sieci Compose. Tylko widok ma port na komputerze użytkownika. Nie trzeba uruchamiać bazy ani JupyterLab. |

## Jak powstaje odpowiedź dla Turawy

1. [Skrypt przygotowawczy](../05_Aplikacja/przygotuj.py) tworzy oddzielne zestawy danych dla API i interfejsu. [Kontrola wydania](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) obejmuje również sumy kontrolne pakietów modeli.
2. W Streamlit wybieramy P002, Turawę (`1609132`) i modele do porównania. Po kliknięciu **Prognozuj** interfejs wysyła żądanie do `/predict`. Pydantic sprawdza jego poprawność.
3. [FastAPI](../05_Aplikacja/src/api.py) korzysta ze [wspólnego kodu predykcji](../03_Problemy_biznesowe/wspolne/pakiety.py). Dopasowany wcześniej `Pipeline` przetwarza cechy i oblicza prognozę bez ponownego uczenia. Dla lasu B otrzymujemy 75,31 rejestracji. Powtórzenie ostatniego znanego wyniku daje 66.
4. **Pokaż rzeczywisty wynik** odsłania 56 rejestracji. Prosta reguła była bliżej wyniku. Obie prognozy prowadziły jednak do rezerwacji czterech terminów przy założeniu 5% rynku. To przykład różnicy między błędem modelu a kosztem decyzji.

## Dlaczego przewidziano PostgreSQL

CSV pozwala szybko powtórzyć analizę tego samego panelu. Baza umożliwia kontrolowanie kluczy, łączenie tabel i pracę nad kolejnymi stanami danych. W [części bazodanowej](../01_Dane/database/README.md) można dziś sprawdzić import i zgodność panelu. To dwa różne zastosowania tego samego zbioru.

W przyszłości data ogłoszenia przetargu, korekty i wyniku może decydować o tym, co wiedział przedsiębiorca. Podobnie oferta pracy może zostać wznowiona, a status firmy zmieniony. Projekt [integracji](../01_Dane/integracja/README.md) przewiduje przechowywanie historii zdarzeń i źródeł. Automatyczne aktualizacje i hosting publiczny pozostają poza wersją 1.0.

[Instalacja lokalna](../INSTALL.md) · [Kierunki rozwoju](KONCEPCJA_PROJEKTU.md) · [Pochodzenie wydania](POCHODZENIE_WYDANIA.md)
