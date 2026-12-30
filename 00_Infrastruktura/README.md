# Jak zacząć pracę z Atlasem

Ile osób prowadzących działalność gospodarczą figurowało w rejestrze REGON w Bolesławcu pod koniec 2012 roku? Zanim porównamy polskie gminy i spróbujemy prognozować zmiany, proponuję znaleźć w danych odpowiedź na to jedno pytanie.

Wybrałem Bolesławiec z dwóch powodów. Miasto i otaczająca je gmina wiejska mają tę samą nazwę, a kod miasta zaczyna się od zera. Już przy pierwszym odczycie pliku mamy więc okazję sprawdzić, czy wybraliśmy właściwą gminę i czy Python zachował jej pełny kod.

Do tego ćwiczenia wystarczą [notebook 00](notebooks/00_Sprawdzenie_srodowiska.ipynb) i gotowa tabela z danymi GUS. Poniżej pokazuję, jak uruchomić środowisko, gdzie znaleźć pliki i po czym poznać, że wszystko działa.

**Jeśli masz już skonfigurowane środowisko**, w katalogu głównym projektu wpisz `make up`, otwórz [JupyterLab](http://127.0.0.1:8890/lab) i przejdź do [ćwiczenia z Bolesławcem](#pierwsze-ćwiczenie-z-bolesławcem).

## Po co w tym projekcie Docker?

Chciałem, żeby po pobraniu Atlasu na inny komputer można było otworzyć te same notebooki i pracować z tymi samymi wersjami bibliotek. Przy kilkunastu analizach łatwo stracić czas na ustalanie, dlaczego kod działa na jednym komputerze, a na drugim brakuje mu któregoś pakietu.

Dlatego w [podstawowej konfiguracji Docker Compose](../compose.yaml) rozdzieliłem pracę między dwie usługi.

- **JupyterLab** otwieramy w przeglądarce. Kiedy uruchamiamy komórkę notebooka, kod wykonuje Python w kontenerze `jupyter`. Tam też działają Pandas, Matplotlib i scikit-learn.
- **PostgreSQL** działa w kontenerze `postgres`. Tu możemy przechowywać dane z kolejnych pobrań i za pomocą SQL wybierać z nich to, czego potrzebujemy do konkretnej analizy.

## Po co nam PostgreSQL, skoro mamy już plik CSV?

Do sprawdzenia, ilu przedsiębiorców było w Bolesławcu w 2012 roku, wystarczy jeden plik. Projektując Atlas, chciałem też móc wrócić do tej samej gminy po kilku miesiącach i sprawdzić, **co od tego czasu zmieniło się w lokalnej gospodarce**.

Przedsiębiorcy rejestrują, zawieszają i zamykają działalności. Pracodawcy publikują kolejne oferty pracy. Gmina ogłasza przetarg, po kilku dniach przesuwa termin składania ofert, a później informuje, kto wygrał. Każde z tych zdarzeń wnosi nową informację, a każde źródło udostępnia dane we własnym rytmie.

Weźmy ten przetarg. Jeśli jutro pobierzemy ponownie to samo ogłoszenie, chcemy policzyć je tylko raz. Jeśli zmieni się termin, chcemy zachować obie daty i wiedzieć, kiedy dowiedzieliśmy się o zmianie. A kiedy pojawi się wynik, chcemy powiązać go z właściwym postępowaniem.

Z myślą o takim rozwoju Atlasu wybrałem PostgreSQL. Docelowo skrypty będą regularnie pobierać dane, a w bazie będziemy zapisywać ich źródło, identyfikatory i historię zmian. Dzięki temu będzie można wrócić do Bolesławca i sprawdzić choćby, czy w okresach, gdy gmina ogłaszała więcej przetargów na roboty budowlane, przybywało również ofert pracy w budownictwie na jej terenie.

**W pierwszej wersji Atlasu** pracujemy z rocznymi danymi GUS. Mamy już bazę i mechanizm importu panelu. Regularne pobieranie ogłoszeń o zamówieniach publicznych i ofert pracy planuję w kolejnych wersjach.

Plik `panel.csv` nadal będzie przydatny. Zachowuje konkretną wersję danych, więc za kilka miesięcy będzie można powtórzyć analizę na tych samych liczbach, nawet jeśli w bazie pojawią się już nowsze informacje. Pierwszy notebook czyta ten plik bezpośrednio. Możemy zacząć, nawet gdy baza jest jeszcze pusta.

## Pierwsze uruchomienie

Na komputerze potrzebujemy Dockera z Compose w wersji 2 lub nowszej, GNU Make oraz Pythona 3.11 lub nowszego. Lokalny Python przyda się m.in. do przygotowania ustawień. Biblioteki do analiz instaluje Docker podczas budowy obrazu. Za pierwszym razem potrzebny będzie dostęp do internetu.

Otwórz terminal w katalogu głównym pobranego projektu, tam gdzie znajdują się [Makefile](../Makefile) i [compose.yaml](../compose.yaml). Użyj zwykłego konta z dostępem do Dockera, bez `sudo`.

### 1. Przygotuj ustawienia

```sh
make setup
```

[Skrypt inicjalizacji](config/init_env.py) korzysta z [szablonu](../.env.example) i tworzy w katalogu głównym prywatny plik `.env`. Dobiera identyfikatory użytkownika i grupy, żeby pliki zapisane w JupyterLab dało się później edytować również z poziomu komputera.

W pliku znajdziesz dwie różne wartości. **`JUPYTER_TOKEN`** przyda się za chwilę do logowania w przeglądarce. **`POSTGRES_PASSWORD`** jest hasłem do bazy. Zachowaj je dla siebie. Nie umieszczaj pliku `.env` w repozytorium i nie pokazuj jego zawartości na zrzutach ekranu.

Jeśli masz już `.env`, polecenie zachowa obecne ustawienia. To dobry moment, żeby sprawdzić porty. Jeżeli inny program zajmuje port `8890` albo `55433`, zmień odpowiednio `JUPYTER_PORT` lub `PG_PORT` w swoim pliku `.env`.

### 2. Uruchom usługi i sprawdź połączenie

```sh
make test-infra
make status
```

Pierwsze polecenie samo uruchamia środowisko. Podczas pierwszej budowy obrazu pobieranie bibliotek może potrwać kilka minut. Gdy PostgreSQL zgłosi gotowość, wystartuje JupyterLab.

Następnie `pip check` sprawdzi zgodność zainstalowanych zależności, a [dwa krótkie testy](tests/test_foundation.py) odpowiedzą na pytania, które przydadzą się nam przed analizą.

- Czy Python potrafi zaimportować potrzebne biblioteki?
- Czy z kontenera JupyterLab możemy połączyć się z właściwą bazą i wykonać zapytanie SQL?

W drugim teście wysyłamy do bazy zapytanie `SELECT 1`. PostgreSQL powinien odpowiedzieć liczbą `1`. Nawet zupełnie pusta baza potrafi to zrobić. Dzięki temu w razie problemu z późniejszym importem wiemy już, że samo połączenie działało.

Po wpisaniu `make status` przy obu usługach powinniśmy zobaczyć **`healthy`**. Ten status informuje o gotowości usług. Jakością danych zajmiemy się osobno.

### 3. Otwórz JupyterLab

Wejdź na [http://127.0.0.1:8890/lab](http://127.0.0.1:8890/lab). Jeżeli w pliku `.env` zmieniłeś port, użyj go również w adresie. Przy pierwszym logowaniu skopiuj do pola logowania samą wartość po znaku `=` w wierszu `JUPYTER_TOKEN`.

W panelu plików po lewej stronie otwórz folder `00_Infrastruktura`, następnie `notebooks` i plik `00_Sprawdzenie_srodowiska.ipynb`.

## Pierwsze ćwiczenie z Bolesławcem

W notebooku wybierz **Run → Run All Cells**. Warto na chwilę zatrzymać się przy trzech wynikach.

**Gdzie Python znalazł dane?** Notebook i plik `panel.csv` leżą w różnych katalogach. Funkcja `Path.cwd()` pokazuje bieżący katalog roboczy Pythona. Zwykle będzie to tutaj `/workspace/00_Infrastruktura/notebooks`. Pętla sprawdza kolejno ten katalog i jego katalogi nadrzędne, aż znajdzie plik pod ścieżką `01_Dane/01_GUS_BDL/processed/bdl-v1/panel.csv`. Podczas wyszukiwania katalog roboczy się nie zmienia.

**Czy kod miasta zachował pierwsze zero?** W tabeli powinniśmy zobaczyć `0201011`. To identyfikator TERYT miasta Bolesławiec. Gdyby Pandas odczytał go jako liczbę, zostałoby `201011`. Właśnie dlatego przy wczytywaniu pliku wskazujemy, które kolumny mają zawierać tekst.

**Co oznaczają wymiary tabeli?** Pełny [panel GUS](../01_Dane/01_GUS_BDL/README.md) ma **34 690 wierszy i 86 kolumn**. Jeden wiersz opisuje jedną gminę w jednym roku. Ta sama gmina może więc pojawić się w tabeli wiele razy. Dopiero po wskazaniu kodu i roku oczekujemy dokładnie jednego wiersza.

W notebooku oglądamy już kod, nazwę gminy i rok. Żeby odpowiedzieć na pytanie z początku tej strony, dodaj na końcu notebooka nową komórkę i wybierz również kolumnę `przedsiebiorcy`.

```python
miasto = panel["teryt"] == "0201011"
rok = panel["rok"] == 2012

panel.loc[miasto & rok, ["gmina", "teryt", "rok", "przedsiebiorcy"]]
```

W kolumnie `przedsiebiorcy` powinniśmy zobaczyć **2 773**. Tyle osób fizycznych prowadzących działalność gospodarczą wykazał GUS dla miasta Bolesławiec na koniec 2012 roku. Wśród wpisów mogą być także działalności zawieszone, więc z tej liczby nie dowiemy się, ile firm w grudniu faktycznie obsługiwało klientów.

W ostatnich komórkach zwróć uwagę na jeszcze jedną liczbę. W zestawieniu dla kolumny `pracujacy_grudzien` przy roku 2021 widzimy **0**, a rok później **2 477**. Co właściwie policzyliśmy? Metoda `.count()` podaje, dla ilu gmin mamy pomiar. Liczbę pracujących w każdej z tych gmin znajdziemy w samym panelu. W naszym panelu dane dla tego wskaźnika zaczynają się w 2022 roku. To dobry powód, żeby przed porównaniem gmin sprawdzić, z których lat mamy pomiary.

## Gdzie zapisują się zmiany?

Kiedy zapisujesz notebook 00 w przeglądarce, na komputerze zmienia się ten sam plik, który widzisz w katalogu projektu. Docker udostępnia wybrane katalogi wewnątrz kontenera pod ścieżką `/workspace`. Tam zaczyna się widok plików w JupyterLab.

| Co zapisujemy? | Gdzie trafiają zmiany? |
|---|---|
| Dopisana komórka w notebooku 00 | Do pliku w `00_Infrastruktura/notebooks/` na komputerze. |
| Wyniki ćwiczeń z pozyskiwania danych GUS | Do katalogu `robocze/` wśród notebooków GUS. Oryginalny `panel.csv` jest w JupyterLab tylko do odczytu. |
| Dane zatwierdzone w zwykłych tabelach bazy `atlas` | Do wolumenu Dockera `atlas_pgdata`. Pozostają tam po zatrzymaniu usług. |
| Dane z próby `make sql` | Do tabeli tymczasowej w osobnej bazie. Po sprawdzeniu importu transakcja jest wycofywana. |

W analizach 01, 02, 03, 05 i 06 można zapisywać zmiany w katalogach notebooków. Notebooki segmentacji 07 oraz problemów P001–P003 są w tym środowisku dostępne tylko do odczytu. Jeśli chcesz poeksperymentować z ich kodem, możesz skopiować wybrane komórki do nowego notebooka w `00_Infrastruktura/notebooks/`. Przy przenoszeniu całego notebooka sprawdź też ścieżki do jego modułów i danych.

## Dlaczego PostgreSQL ma dwa adresy?

Załóżmy, że chcesz obejrzeć tę samą tabelę w programie do obsługi baz na komputerze, a chwilę później w notebooku. O wyborze adresu decyduje to, **gdzie działa program, który nawiązuje połączenie**.

| Usługa | Z komputera przy domyślnych ustawieniach | Z innego kontenera w sieci `atlas_default` |
|---|---|---|
| PostgreSQL | `127.0.0.1:55433` | `postgres:5432` |
| JupyterLab | [127.0.0.1:8890](http://127.0.0.1:8890/lab) | `jupyter:8888` |

W notebooku adres `127.0.0.1` prowadziłby do kontenera z Pythonem. Baza działa w sąsiednim kontenerze, dlatego korzystamy z nazwy usługi `postgres`. Docker Compose przekazuje parametry połączenia do środowiska Pythona. Dzięki temu nie musimy wpisywać hasła do komórek notebooka.

Domyślnie zarówno baza, jak i użytkownik nazywają się `atlas`. W [krótkiej instrukcji PostgreSQL](database/README.md) pokazuję, jak otworzyć konsolę SQL, sprawdzić nazwę bazy i policzyć tabele.

## Co jeszcze można sprawdzić?

Do pierwszego ćwiczenia wystarczą kroki opisane powyżej. Jeśli chcesz sprawdzić także drogę od danych do zapisanych wyników modeli, w terminalu uruchom `make quick`. Przydadzą się do tego również narzędzia GNU `sha256sum` i `cmp`.

W tym miejscu pojawią się **dwie różne liczby wierszy**. W JupyterLab oglądaliśmy wszystkie 34 690 obserwacji z lat 2012–2025. Do sprawdzenia wyników walidacji wydzielamy 29 734 obserwacje z lat 2012–2023. W [środowisku rozwojowym](../01_Dane/README.md) kod ma dostęp tylko do wcześniejszych lat panelu. Dzięki temu podczas sprawdzania prognoz historycznych nie może przypadkiem skorzystać z późniejszych pomiarów.

Polecenie `make quick` sprawdza zapisane wyniki, porównuje raport 22 kontroli jakości ze wzorcem, wykonuje próbny import do osobnej bazy i sprawdza walidację modeli. Nie trzeba wcześniej uruchamiać JupyterLab. Modele nie są ponownie trenowane.

<details>
<summary>Jak sprawdzić tylko wybrany etap?</summary>

| Co chcę sprawdzić? | Polecenie |
|---|---|
| Czy z lokalnych archiwów GUS otrzymam te same pliki? | `make sprawdz-bdl` |
| Czy raport jakości danych jest zgodny ze wzorcem? | `make validate` |
| Czy kontrole wykrywają błędne dane i czy działa izolacja? | `make test-jakosc` |
| Czy próbny import do PostgreSQL zachowuje dane z CSV? | `make sql` |
| Czy działają testy pełnego panelu i importu danych? | `make test-dane` |
| Czy poprawnie liczymy wskaźniki i wyszukujemy podobne gminy? | `make test-analizy`, `make test-segmenty` |
| Czy zgadzają się wyniki walidacji i wybór finalistów? | `make test-walidacja` |
| Czy kod i [zamrożone prognozy](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) zgadzają się z manifestem? | `make sprawdz-zamrozenie` |
| Czy [wyniki testu końcowego](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md) są zgodne z prognozami? | `make sprawdz-wyniki` |
| Czy wykonuje się 11 notebooków na danych do 2023 roku? | `make notebooki-rozwojowe` |
| Czy wykonują się cztery notebooki opisujące zamrożenie i ocenę prognoz? | `make notebooki-wynikowe` |

Dwa ostatnie polecenia wykonują notebooki bez nadpisywania ich zawartości. Pełną listę dostępnych zadań wyświetlisz poleceniem `make help`.

</details>

## Jak zakończyć pracę i wrócić do niej jutro?

Zapisz otwarte notebooki i wpisz w terminalu `make stop`. Samo zamknięcie karty przeglądarki pozostawia usługi uruchomione. Kiedy wrócisz do projektu, wykonaj `make up` i ponownie otwórz [JupyterLab](http://127.0.0.1:8890/lab).

**Zapisany notebook zachowa kod i widoczne wyniki.** Po zatrzymaniu kontenera Python straci jednak zmienne, które miał w pamięci. Jeżeli po powrocie zobaczysz komunikat, że zmienna `panel` nie istnieje, wykonaj ponownie komórki od początku.

[Aplikacja demonstracyjna](../05_Aplikacja/README.md) działa jako osobny projekt `atlas-demo`. Do jej uruchamiania i zatrzymywania służą `make demo` i `make demo-stop`. Możesz więc zakończyć pracę w notebookach i nadal pokazywać Atlas w przeglądarce.

## Gdzie zajrzeć dalej?

- Jeśli ciekawi Cię, **skąd wzięła się liczba 2 773**, przejdź do [danych Atlasu](../01_Dane/README.md). W [notebookach GUS 01–06](../01_Dane/01_GUS_BDL/notebooks/README.md) można prześledzić drogę od eksportu GUS do gotowego panelu.
- Jeśli chcesz **przenieść dane z CSV do bazy**, otwórz [notebook 07 o imporcie do PostgreSQL](../01_Dane/01_GUS_BDL/notebooks/07_Import_do_PostgreSQL.ipynb).
- Jeśli chcesz poznać **środowisko Pythona**, zacznij od [listy potrzebnych bibliotek](config/requirements.in). [Pełna lista zależności](../requirements.txt) zawiera też wersje i sumy kontrolne pakietów, których używa Docker podczas budowy obrazu.

<details>
<summary>Co sprawdzić, jeśli na komputerze jest już inna kopia Atlasu?</summary>

Domyślnie Compose używa nazwy projektu `atlas`. Tworzy kontenery `atlas-jupyter-1` i `atlas-postgres-1`, sieć `atlas_default` oraz wolumen `atlas_pgdata`. Druga kopia repozytorium w innym katalogu może nadal korzystać z tych samych zasobów. Jeśli obie instalacje mają działać niezależnie, trzeba rozdzielić nazwy projektów Compose i porty. W Makefile nazwa projektu pochodzi ze zmiennej `ATLAS_PROJECT`. [Przykład dla drugiej kopii](../INSTALL.md#dwie-kopie-na-jednym-komputerze) pokazuje, jak ustawić ją razem z portami.

Przed zmianami sprawdź, z którego wolumenu korzystasz, i zweryfikuj kopię zapasową bazy. Zmiana nazwy użytkownika, hasła lub bazy w `.env` nie aktualizuje istniejącego klastra PostgreSQL. Nie podłączaj dwóch serwerów do tych samych plików bazy.

</details>

## Odtwarzanie i aktualizacja środowiska

[Instrukcja uruchomienia](../INSTALL.md) prowadzi przez `make quick`, `make all` i pracę na osobnych portach. Compose buduje JupyterLab z [aktywnego Dockerfile](Dockerfile). [Plik w katalogu głównym](../Dockerfile) zachowuje treść objętą kontrolą pochodzenia modeli.

[Jak powstaje lista zależności](ZALEZNOSCI.md) wyjaśnia, kiedy uruchomić `make requirements` i dlaczego propozycję nowych wersji zapisujemy oddzielnie.
