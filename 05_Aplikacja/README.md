# Atlas JDG · Mapa przedsiębiorczości w Polsce

Czy podobne branże oznaczają podobne tempo rozwoju? Czy biuro rachunkowe może oprzeć plan pracy na prognozie rejestracji? W Atlasie porównujemy gminy, pięć modeli oraz koszty błędów. JDG oznacza tutaj osoby fizyczne prowadzące działalność według REGON, również zawieszoną. Sam wpis nie mierzy sprzedaży ani liczby klientów. Dane pochodzą z [Banku Danych Lokalnych GUS](https://bdl.stat.gov.pl/), wydanie [bdl-v1](../01_Dane/01_GUS_BDL/README.md).

## Co można sprawdzić w aplikacji

| Widok | Przykład | Co warto zaobserwować |
|---|---|---|
| Profil gminy | Bolesławiec, gmina wiejska | Liczba wpisów i specjalizacja względem kraju (LQ) mogą wskazać różne branże. |
| Podobne gminy | Karpacz | Zmiana cech wpływa na odległości między gminami. |
| Prognozowanie | Turawa, P002 | Z danych historycznych powstaje cecha modelu. Prognozę przekładamy na decyzję i jej koszt. |
| Ranking ryzyka | Jastarnia, P003 | Ta sama ocena może wystarczyć do wejścia do TOP 10% i pozostać poniżej progu alarmu. |
| Skuteczność | P001–P003 | Wynik jednej gminy warto zestawić z walidacją i testem na całej próbie. |

**Zakres danych.** W opisach gmin można sięgnąć do 2024 r. W prognozie na 2025 r. symulujemy decyzję z 31 grudnia 2024 r. i korzystamy z historii do 2023 r. Zapisany pomiar służy do późniejszej oceny. [Metodologia](../docs/METODOLOGIA.md) wyjaśnia podział danych i wybór pięciu modeli.

## Start na komputerze z pakietami

Przygotuj Linux x86-64, Python 3.11+ na hoście, GNU Make, Docker Engine i Compose z obsługą `--wait` i `start_interval`. Pierwsza budowa pobiera obraz i pakiety z przypiętymi sumami. W katalogu głównym projektu wykonaj kolejno

```bash
make demo
make demo-status
make demo-test
```

Otwórz [Atlas JDG](http://127.0.0.1:8502). Polecenie `make demo` wyświetla adres po starcie. Jeśli port jest zajęty, wybierz inny, np. `ATLAS_PORT=8503 make demo`. Przy kolejnych poleceniach zachowaj tę samą wartość. Adresy w tym przewodniku zakładają port domyślny.

**Pakiety lokalne.** Do wykonania prognozy potrzebujesz zaufanej kopii katalogów `modele_lokalne/2025-v1/wejscie` oraz `modele_lokalne/2025-v1/wydanie` w katalogu głównym projektu. [Opis plików i sum kontrolnych](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) podaje oczekiwany układ. Pakiety są przekazywane osobno przez autora. Nie wczytuj obcych plików pickle. Brak lub niezgodność pliku zatrzymuje start. Bez pakietów można czytać [wyniki i wykresy](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md) oraz uruchomić `make sprawdz-wyniki`.

## Pierwsze trzy minuty

1. **[Karpacz](http://127.0.0.1:8502/segmenty?teryt=0206011).** Zmieniaj kryterium podobieństwa. Branże prowadzą do Zakopanego, dynamika do Radłowa, otoczenie do Wisły. Każdy z trzech opisów odpowiada na inne pytanie. Segmenty opisują 2024 r.
2. **[Turawa](http://127.0.0.1:8502/prognoza?teryt=1609132&problem=P002).** Rozwiń **Z czego model wylicza prognozę?** W latach 2021–2023 odnotowano kolejno 90, 75 i 66 rejestracji. Ich średnia (77) to jedna z cech. Naciśnij **Prognozuj** i porównaj las B (75,31) z prostą regułą (66). Wybierz liczbę miejsc w biurze, a następnie **Pokaż rzeczywisty wynik**. W symulacji 56 rejestracji oznacza trzy miejsca. Przy czterech koszt wynosi 100 zł, przy dwóch 400 zł. Zmiana planu pozwala porównać koszty przy tej samej prognozie.
3. **[Jastarnia](http://127.0.0.1:8502/prognoza?teryt=2211023&problem=P003).** Wywołaj prognozę i przejdź do rankingu. Gmina była 73. na liście, ale nie przekroczyła progu 0,80. Ułożenie kolejki do analizy i automatyczny alarm to dwie różne decyzje.

Przydatny przypadek graniczny to [Bolesławiec, TERYT 1018012](http://127.0.0.1:8502/prognoza?teryt=1018012&problem=P002). Prognoza istnieje, lecz brakuje porównywalnego pomiaru. Sprawdź też miasto 0201011 i gminę wiejską 0201022. Wyszukiwarka po nazwie lub kodzie obejmuje historię, a wybór przez województwo i powiat korzysta z podziału z 2024 r.

W przykładzie P002 trzy lata muszą być kolejne i dotyczyć tego samego kodu TERYT. Przy braku pełnego okna cecha przyjmuje liczbę rejestracji z 2023 r., zgodnie z [przygotowaniem cech P002](../03_Problemy_biznesowe/P002_Prognozowanie_nowych_rejestracji_JDG/src/dane_p002.py). Zero jest poprawnym pomiarem. Plan liczby miejsc pozostaje w sesji Streamlit. Jego zmiana nie wysyła nowego zapytania do API. Ukrycie pomiaru ukrywa też koszt.

### Od jednej gminy do całej próby

W widoku **Skuteczność** wybierz P002. Porównaj w tabelach grupy „do 20 tys.” i „ponad 20 tys.”. W pierwszej las B obniżył średni błąd bezwzględny (MAE) o 9,46% względem reguły historycznej. W drugiej MAE wzrosło o 22,90%. Przy założonych kosztach dało to odpowiednio 34 900 zł oszczędności i 76 100 zł dodatkowego kosztu. Wykres walidacji i testu nadal dotyczy całej porównywalnej próby w danym okresie.

Podział przy 20 tys. mieszkańców wynikał z analizy walidacji. [Raport testu](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md) podaje główne kryteria i ograniczenia tej obserwacji. Kwoty opisują symulację, a rzeczywisty udział biura w rynku pozostaje nieznany.

### Dokumentacja w aplikacji

W **O projekcie → Materiały** znajdziesz pięć odnośników do GitHuba. Podczas przygotowania demo skrypt odczytuje lokalną nazwę gałęzi. Dla bieżącego szkicu PR używa `wydanie/przygotowanie`. Po scaleniu i przejściu na `main` wykonaj `make demo-restart`, aby odnośniki prowadziły do `main`. W kopii bez Git domyślną gałęzią jest `wydanie/przygotowanie`. Do odczytu dokumentów potrzebne są odpowiednie uprawnienia. Aplikacja działa bez połączenia z GitHubem.

## Obsługa usług

| Polecenie | Działanie |
|---|---|
| `make demo-dane` | Sprawdza sumy i przygotowuje zestawy plików w ignorowanym przez Git katalogu `05_Aplikacja/robocze`. |
| `make demo` | Przygotowuje dane, buduje obraz i czeka na gotowość obu usług. |
| `make demo-status` | Pokazuje stan kontenerów. Oba powinny mieć status `healthy`. |
| `make demo-test` | Przy działającym API sprawdza pięć modeli względem prognoz, agregaty i interakcje w widoku. |
| `make demo-restart` | Ponownie sprawdza dane i restartuje usługi, np. po zmianie kodu. Po zmianie zależności użyj `make demo`. |
| `make demo-stop` | Zatrzymuje obie usługi demo. Ponowny start przez `make demo`. |

## Od kliknięcia do prognozy

[Streamlit](src/atlas.py) tworzy strony z funkcji Pythona. Strony współdzielą wybraną gminę w stanie sesji. Parametry adresu `teryt` i `problem` pozwalają zacząć od konkretnego przykładu. Aplikacja przechowuje często używane [tabele](src/dane.py) w pamięci, a wynik zapytania w sesji. Zmiana zadania, gminy lub modelu czyści poprzednią prognozę i ukrywa pomiar.

Po kliknięciu [widok](src/laboratorium.py) wysyła żądanie HTTP do [FastAPI](src/api.py). Pydantic sprawdza pola i typy. API korzysta z tych samych [funkcji predykcji](../03_Problemy_biznesowe/wspolne/pakiety.py) co eksperymenty. Przy starcie ładuje pięć sprawdzonych pakietów. Przy żądaniu oblicza prognozę z historii gminy. Miejsce w rankingu odczytuje z zapisanej listy krajowej. Późniejszy pomiar widok odczytuje oddzielnie z [wyników oceny](../docs/WYNIKI_TESTU_KONCOWEGO_2025.md).

[Docker Compose](../compose.demo.yaml) uruchamia projekt `atlas-demo` bez JupyterLab, PostgreSQL i analitycznego `.env`. [Przygotowanie danych](przygotuj.py) rozdziela katalogi montowane tylko do odczytu. API widzi historię do 2023 r., pakiety i ranking. Widok ma historię opisową do 2024 r., segmenty i wyniki, bez modeli. Do obrazu trafiają zależności z przypiętymi sumami. Port FastAPI 8000 pozostaje wewnątrz sieci Compose, a port widoku jest dostępny na interfejsie lokalnym.

Jeśli API nie odpowiada, prognoza nie jest zastępowana zapisaną wartością. Profile i raporty pozostają dostępne. Sprawdź `make demo-status` i `docker compose --env-file /dev/null -p atlas-demo -f compose.demo.yaml logs --tail 30 api widok`. Po przywróceniu API naciśnij ponownie **Prognozuj**.

## Jak sprawdzić API bez interfejsu

Po uruchomieniu demo wyślij przykładowe żądanie z kontenera widoku. W odpowiedzi otrzymasz prognozę trzech modeli i regułę, bez rzeczywistej liczby rejestracji.

```bash
docker compose --env-file /dev/null -p atlas-demo -f compose.demo.yaml exec -T widok python -c \
'import httpx; print(httpx.post("http://api:8000/predict", json={"teryt":"1609132","problem":"P002","model":"wszystkie"}, timeout=15).json())'
```

`GET /health` sygnalizuje gotowość. `POST /predict` przyjmuje tekstowy kod TERYT i problem. Pole `model` jest opcjonalne, domyślnie API zwraca wszystkie modele tego problemu.

| Problem | Identyfikatory | Co porównujemy |
|---|---|---|
| P001 | `B_las` | Zmianę stanu z zerem, ostatnią zmianą i średnią trzech zmian |
| P002 | `B_las`, `C_las`, `B_boosting` | Rejestracje z wynikiem z 2023 r. |
| P003 | `B_las_bez` | Ocenę ryzyka, alarm ≥ 0,80, reguły i pozycję z listy 2477 gmin |

Model wejścia odrzuca m.in. kod liczbowy, obce pola i inny problem. Błędne żądanie lub model spoza problemu daje HTTP 422, poprawnie zapisany kod spoza populacji daje HTTP 404. Dane do oceny znajdują się tylko po stronie widoku.

[Jak dzielimy dane w czasie](../docs/METODOLOGIA.md) · [Źródła i ograniczenia danych](../01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md)

## Demo z czystego klonu

[Instalacja na drugim komputerze](../INSTALL.md#demo-na-innym-komputerze) opisuje osobną paczkę od autora i sprawdzenie jej sumy przed rozpakowaniem. Gdy nie masz pakietów, przejdź do [zapisanych wyników](../03_Problemy_biznesowe/wspolne/ocena_2025/README.md).
