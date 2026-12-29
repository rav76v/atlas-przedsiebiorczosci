# Jak przepływają dane w Atlasie

Wersja 1.0 łączy badanie gospodarki z symulacją decyzji. Obie części korzystają z panelu BDL. Różnią się zakresem informacji, które wolno pokazać w chwili prognozy.

```text
Archiwa GUS → panel gmina–rok → analizy w JupyterLab i praca z PostgreSQL
                   ↓
       wycinek do 2023 → kontrola danych → okna walidacji → raporty robocze

wydanie 2025-v1 → historia i modele → FastAPI /predict → Streamlit
zapis oceny 2025 → późniejszy pomiar ───────────────────→ po odsłonięciu
```

## Trzy sposoby pracy

| Cel | Środowisko | Granica dostępu |
|---|---|---|
| Poznać gminę | [JupyterLab i PostgreSQL](../compose.yaml) w projekcie `atlas` | Panel zawiera lata 2012–2025. W opisach gospodarki rozróżniamy dostępność wskaźników w kolejnych latach. |
| Odtworzyć walidację | [Profil rozwoj](../compose.rozwoj.yaml) | Po sprawdzeniu sum proces widzi 29 734 wiersze z lat 2012–2023. Próba importu korzysta z osobnej instancji bazy w pamięci. |
| Sprawdzić model | [Demo](../compose.demo.yaml) w projekcie `atlas-demo` | Streamlit łączy się z API w sieci Compose. Tylko widok ma port na komputerze użytkownika. Nie trzeba uruchamiać bazy ani JupyterLab. |

## Jak powstaje odpowiedź dla Turawy

1. [Skrypt przygotowawczy](../05_Aplikacja/przygotuj.py) tworzy osobne zestawy dla API i interfejsu. [Weryfikacja wydania](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) obejmuje też sumy pakietów przed ich załadowaniem.
2. Użytkownik wybiera P002 i TERYT `1609132`. Pydantic sprawdza żądanie. [FastAPI](../05_Aplikacja/src/api.py) używa [tego samego kodu predykcji](../03_Problemy_biznesowe/wspolne/pakiety.py), który obsługuje prognozy wielu gmin.
3. Na ekranie widać trzy prognozy i ostatnią znaną liczbę rejestracji. Dopiero przycisk odsłonięcia wyniku pozwala porównać je z pomiarem. Odczyt zapisanego rozliczenia nie uruchamia nowego testu.

## Dlaczego przewidziano PostgreSQL

CSV pozwala szybko powtórzyć analizę tego samego panelu. Baza umożliwia kontrolowanie kluczy, łączenie tabel i pracę nad kolejnymi stanami danych. W [części bazodanowej](../01_Dane/database/README.md) można dziś sprawdzić import i zgodność panelu. To dwa różne zastosowania tego samego zbioru.

W przyszłości data ogłoszenia przetargu, korekty i wyniku może decydować o tym, co wiedział przedsiębiorca. Podobnie oferta pracy może zostać wznowiona, a status firmy zmieniony. Projekt [integracji](../01_Dane/integracja/README.md) przewiduje przechowywanie historii zdarzeń i źródeł. Automatyczne aktualizacje i hosting publiczny pozostają poza wersją 1.0.

[Instalacja lokalna](../INSTALL.md) · [Kierunki rozwoju](KONCEPCJA_PROJEKTU.md) · [Pochodzenie wydania](POCHODZENIE_WYDANIA.md)
