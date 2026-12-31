# Atlas Przedsiębiorczości w Polsce

[Instrukcja dla Linuksa](INSTALL.md) · [Windows 11 w PDF](Atlas_Instrukcja_Windows.pdf) · [Materiały do samodzielnego przejrzenia](04_Prezentacja_projektu/README.md)

## Windows 11 · przygotowanie środowiska

Do obejrzenia slajdów, streszczenia i przewodnika wystarczy przeglądarka. Otwórz pobrany plik `Atlas_podglad.html` z katalogu `04_Prezentacja_projektu`. Umieść obok niego slajdy HTML i oba pliki PDF, aby działały odnośniki.

**Chcesz uruchomić projekt?** Na komputerze x86-64 z Windows 11 użyj Ubuntu w WSL 2 oraz Docker Desktop. WSL pozwala wykonywać linuksowe polecenia projektu, a aplikację otworzysz w przeglądarce Windows. Jeśli to środowisko już działa, przejdź do kroku 3.

**Zakres weryfikacji.** Projekt sprawdzono na Linuksie. Instrukcję dla Windows opracowano na podstawie konfiguracji Atlasu i dokumentacji producentów. Uruchomienie na Windows wymaga jeszcze próby na tym systemie.

### 1. PowerShell w Windows · instalacja WSL

Otwórz PowerShell jako administrator. Przy pierwszej instalacji wykonaj poniższe polecenie. Jeśli korzystasz już z Ubuntu w WSL 2 i masz Python 3.11 lub nowszy, pomiń instalację dystrybucji.

```powershell
wsl --install -d Ubuntu-24.04
```

Po instalacji uruchom ponownie komputer, otwórz Ubuntu z menu Start i utwórz konto użytkownika. Wróć do PowerShell i sprawdź wersję WSL oraz listę dystrybucji.

```powershell
wsl --update
wsl --list --verbose
```

W wierszu Ubuntu kolumna **VERSION** powinna zawierać 2. Numer wersji samego WSL sprawdzisz przez `wsl --version`. Jeśli widzisz 1, sprawdź [instrukcję zmiany wersji WSL](https://learn.microsoft.com/pl-pl/windows/wsl/basic-commands).

### 2. Windows · Docker Desktop

Pobierz [Docker Desktop dla Windows](https://docs.docker.com/desktop/setup/install/windows-install/) i sprawdź wymagania, w tym wirtualizację sprzętową. Uruchom program w trybie kontenerów linuksowych. W ustawieniach wybierz **Use the WSL 2 based engine**, jeśli opcja jest widoczna.

W **Settings → Resources → WSL Integration** włącz integrację z wybraną dystrybucją Ubuntu i zastosuj zmiany. Pozostaw Docker Desktop uruchomiony. W tym wariancie wystarczy jeden silnik Dockera dostarczony przez Docker Desktop.

[Instalacja WSL](https://learn.microsoft.com/pl-pl/windows/wsl/install) · [Integracja Docker Desktop z WSL 2](https://docs.docker.com/desktop/features/wsl/)

<!-- page -->

## Pobranie projektu i kontrola wyników

Od tego miejsca wpisuj polecenia w **terminalu Ubuntu**. Przy pierwszym pobieraniu projektu, obrazów i pakietów potrzebujesz internetu. Wszystkie polecenia `make` wykonuj jako zwykły użytkownik w katalogu z plikiem `Makefile`.

### 3. Ubuntu · narzędzia i połączenie z Dockerem

```bash
sudo apt update
sudo apt install -y git make python3 coreutils
python3 --version
docker version
docker compose version
```

Sprawdź, czy Python ma wersję co najmniej 3.11, a polecenie `docker version` pokazuje sekcje **Client** i **Server**. Atlas wymaga Compose obsługującego `--wait` oraz `start_interval`. Biblioteki analityczne zostaną zainstalowane w obrazie Dockera.

### 4. Ubuntu · pobranie Atlasu

Zapisz repozytorium w katalogu domowym Ubuntu. Przy pracy z kontenerami Docker [zaleca linuksowy system plików](https://docs.docker.com/desktop/features/wsl/best-practices/). Jeśli repozytorium jest prywatne, potrzebujesz dostępu do niego również w Ubuntu.

```bash
cd ~
git clone --branch main \
  https://github.com/rav76v/atlas-przedsiebiorczosci.git atlas
cd ~/atlas
make help
make sprawdz-wyniki
```

Polecenie pobiera główną gałąź `main`. Jeśli masz już właściwą kopię projektu, przejdź do jej katalogu i wykonaj tylko dwa ostatnie polecenia.

**Co sprawdzasz?** `make sprawdz-wyniki` kontroluje integralność zapisanych prognoz i wyników testu za 2025 r. Działa bez Dockera i bez pakietu modeli. Jeżeli kontrola zgłasza błąd, sprawdź wersję projektu i kompletność plików przed dalszą pracą.

### 5. Wybierz, co chcesz uruchomić

- **Aplikacja z prognozami** — przejdź do kroku 6. Potrzebujesz osobnej paczki modeli od autora. Możesz pominąć uruchamianie JupyterLab i PostgreSQL.
- **Notebooki i analizy** — przejdź do kroku 7. Dane GUS są w repozytorium.
- **Szybka kontrola techniczna** — użyj `make quick`. Docker wykona m.in. próbę importu do PostgreSQL i testy walidacji bez ponownego trenowania modeli.

<!-- page -->

## Atlas JDG i notebooki

### 6. Aplikacja · prognoza dla Turawy

Pobierz [Atlas-2025-v1.zip](https://github.com/rav76v/atlas-przedsiebiorczosci/releases/download/v1.0.0/Atlas-2025-v1.zip) z GitHub Releases. To oddzielna paczka z modelami. Zawiera pliki pickle, dlatego zweryfikuj nadawcę i sumę przed rozpakowaniem. W Ubuntu otwórz katalog domowy w Eksploratorze Windows.

```bash
cd ~
explorer.exe .
```

Skopiuj ZIP do otwartego okna bez rozpakowywania. Wróć do Ubuntu. Poniższe polecenia zakładają świeżą kopię w `~/atlas`. Rozpakowanie nastąpi po poprawnej kontroli sumy i tylko wtedy, gdy katalog `modele_lokalne` jeszcze nie istnieje.

```bash
cd ~/atlas
pakiet="$HOME/Atlas-2025-v1.zip"
suma=bf247a6190506c6fab8f277cc028fd5a687cec4753d05ac6de213f39c4253318
printf '%s  %s\n' "$suma" "$pakiet" | sha256sum -c - &&
    test ! -e modele_lokalne &&
    python3 -m zipfile -e "$pakiet" . &&
    make demo
```

Po starcie otwórz [Atlas JDG](http://127.0.0.1:8502/) lub [prognozę dla Turawy](http://127.0.0.1:8502/prognoza?teryt=1609132&problem=P002). W zadaniu P002 kliknij **Prognozuj**. Las losowy B powinien wskazać **75,31** rejestracji. Po kliknięciu **Pokaż rzeczywisty wynik** zobaczysz **56** rejestracji w 2025 r.

Stan usług sprawdzisz przez `make demo-status`, a testy przez `make demo-test`. Zatrzymaj aplikację poleceniem `make demo-stop`. Przy kolejnym uruchomieniu w katalogu projektu wystarczy `make demo`.

### 7. JupyterLab i PostgreSQL · opcjonalnie

```bash
cd ~/atlas
make test-infra
make status
```

Otwórz [JupyterLab](http://127.0.0.1:8890/lab). Z prywatnego pliku `.env` w katalogu projektu skopiuj wyłącznie wartość `JUPYTER_TOKEN` do pola logowania. W folderze `00_Infrastruktura/notebooks` otwórz `00_Sprawdzenie_srodowiska.ipynb` i wybierz **Run → Run All Cells**. Po zapisaniu pracy wykonaj `make stop`.

Opcjonalne `make all` odtwarza walidację z lat 2020–2023. Wyniki testu końcowego za 2025 r. pozostają zapisane. Pozostałe polecenia opisuje [instrukcja uruchomienia](INSTALL.md).

<!-- page -->

## Gdy coś nie działa

### Ubuntu nie widzi Dockera lub polecenia make

Sprawdź, czy polecenia wykonujesz w Ubuntu. Jeśli widzisz komunikat `make: command not found`, wykonaj krok 3. W razie braku połączenia z serwerem Docker uruchom Docker Desktop i sprawdź integrację z właściwą dystrybucją. Otwórz nowy terminal Ubuntu i wykonaj `docker version`.

Jeśli w ustawieniach brakuje integracji WSL, sprawdź tryb kontenerów linuksowych i silnik WSL 2. Przy błędach dotyczących `start_interval` lub `--wait` zaktualizuj Docker Desktop.

### GitHub zgłasza brak repozytorium lub gałęzi

Sprawdź, czy masz dostęp do [repozytorium Atlasu](https://github.com/rav76v/atlas-przedsiebiorczosci) i czy podano nazwę gałęzi `main`. Zalogowanie do GitHuba w przeglądarce Windows nie zawsze wystarcza do pobrania kodu przez Git w Ubuntu. Jeśli otrzymałeś od autora pełny katalog projektu, możesz pracować bez klonowania.

### Po sprawdzeniu paczki nic się nie uruchomiło

Jeśli suma jest błędna, przerwij pracę i uzyskaj właściwy plik od autora. Przy błędzie ścieżki sprawdź, czy ZIP leży bezpośrednio w katalogu domowym Ubuntu i ma oryginalną nazwę.

Jeżeli suma jest poprawna, a katalog `modele_lokalne` już istnieje, warunek bezpieczeństwa zatrzyma rozpakowanie. Przy kompletnej, zaufanej kopii wykonaj `make demo`. Gdy pliki są niepełne, użyj nowej kopii projektu i zachowaj poprzednią.

### Port 8502 jest zajęty

W katalogu projektu ustaw inny port w tym samym terminalu Ubuntu, uruchom demo i sprawdź stan obu usług.

```bash
export ATLAS_PORT=8503
make demo
make demo-status
```

Otwórz [Atlas na porcie 8503](http://127.0.0.1:8503/). Zachowaj ustawienie portu do zakończenia sesji. Do zatrzymania służy `make demo-stop`.

### Jak wrócić do projektu kolejnego dnia?

Uruchom Docker Desktop i Ubuntu. Wejdź do katalogu projektu przez `cd ~/atlas`. Wybierz `make demo` dla aplikacji albo `make up` dla JupyterLab i PostgreSQL. Pakiet modeli wystarczy rozpakować raz.
