# Atlas Przedsiębiorczości w Polsce

Ile miejsc dla nowych klientów powinno przygotować biuro rachunkowe w Turawie? Na przykładzie tej decyzji można prześledzić drogę od danych GUS przez prognozę po koszt błędu. Materiały obejmują też segmentację gmin, prognozowanie zmiany liczby JDG i ocenę ryzyka spadku.

## Materiały do samodzielnego przejrzenia

Zacznij od [przewodnika po Atlasie](Atlas_podglad.html). Pobierz oba pliki HTML i oba pliki PDF z tego katalogu do jednego folderu. Otwórz przewodnik w przeglądarce. Przejścia między tymi czterema materiałami działają bez internetu. Odnośniki do kodu i notebooków wymagają dostępu do repozytorium, a do lokalnego demo potrzebna jest uruchomiona aplikacja.

- [Streszczenie projektu](Atlas_streszczenie.pdf) mieści na jednej stronie najważniejsze wyniki i rekomendację dla biura.
- [Prezentacja PDF](Atlas_prezentacja.pdf) zawiera 13 slajdów. Wyjaśnia dobór cech, walidację, wyniki i ograniczenia modeli.
- [Wersja interaktywna HTML](Atlas_prezentacja.html) zawiera te same slajdy i ćwiczenie z Turawy. Do wykonania ćwiczenia wystarczy sam plik HTML. Do nawigacji służą spis slajdów, przyciski i strzałki klawiatury.
- [Przewodnik po przykładach](KONCEPCJA_PREZENTACJI.md) łączy pytania ze slajdów z analizami i wynikami w repozytorium.

## Sprawdź prognozę samodzielnie

W interaktywnej prezentacji HTML wybierz **Ćwiczenie z Turawy**. Wpisz liczbę miejsc i sprawdź koszt. Ćwiczenie korzysta z zapisanych wartości. Zmiana liczby miejsc wpływa tylko na koszt symulowanej decyzji.

[Notebook P002](../03_Problemy_biznesowe/wspolne/ocena_2025/notebooks/02_P002_rejestracje.ipynb) pozwala prześledzić wyniki bez uruchamiania API. Do obliczenia prognozy modelem służy [aplikacja Atlas JDG](../05_Aplikacja/README.md). Pakiety modeli są udostępniane osobno. Po [uruchomieniu lokalnego demo](../INSTALL.md#demo-na-innym-komputerze) można otworzyć [Turawę w P002](http://127.0.0.1:8502/prognoza?teryt=1609132&problem=P002) lub [Jastarnię w P003](http://127.0.0.1:8502/prognoza?teryt=2211023&problem=P003).

**Uruchomienie aplikacji** · [Linux](../INSTALL.md) · [Windows 11 i WSL 2](../INSTALL_WINDOWS.md) · [Instrukcja Windows w PDF](../Atlas_Instrukcja_Windows.pdf)

## Zapisane widoki aplikacji

Zrzuty pokazują wcześniejszy układ aplikacji. W bieżącej wersji można też samodzielnie zaplanować liczbę miejsc w biurze przed odsłonięciem wyniku.

[Ekran główny](zrzuty/glowna.png) · [Turawa](zrzuty/turawa.png) · [Ranking ryzyka](zrzuty/lista.png) · [Widok mobilny](zrzuty/telefon.png)

![Prognozy nowych rejestracji dla Turawy](zrzuty/turawa.png)
