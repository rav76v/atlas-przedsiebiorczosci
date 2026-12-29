# Skąd bierze się requirements.txt

Autor wybiera biblioteki potrzebne do analiz w [requirements.in](config/requirements.in). Program [uv pip compile](https://docs.astral.sh/uv/pip/compile/) dobiera zgodne wersje wraz z zależnościami pośrednimi. Docker instaluje pakiety z zaakceptowanego [requirements.txt](../requirements.txt). Samo uruchomienie Atlasu ani zmiana komentarzy w pliku wejściowym nie wymaga generowania listy.

## Jak odtworzyć listę

W głównym katalogu projektu uruchom `make requirements`. Potrzebujesz Bash, tar, Dockera, dostępu do sieci i miejsca na plik roboczy. [Skrypt](config/requirements.sh) używa obrazu bazowego z [Dockerfile](Dockerfile), Pythona 3.13 i uv 0.9.28. Do jednorazowego kontenera trafiają tylko obie listy. W katalogu głównym kontenera wykonuje się odpowiednik polecenia

```sh
uv pip compile --no-header --generate-hashes --universal --python-version 3.13 \
    tmp/requirements.in --output-file tmp/requirements.txt --quiet
```

W pliku wyjściowym w kontenerze jest już kopia zatwierdzonej listy. Dzięki temu uv preferuje zapisane wersje, jeśli nadal spełniają wymagania. W próbie z niezmienionym zestawem bibliotek wynik był identyczny bajt po bajcie. Historia oryginalnego pliku nie zawiera polecenia jego utworzenia. Powyższa recepta jest sprawdzonym sposobem odtworzenia. Z czasem na wynik mogą wpłynąć nowe pliki udostępnione w indeksie.

- `# via` wskazuje, skąd bierze się zależność. `tmp/requirements.in` to nazwa kopii roboczej.
- [Rozwiązywanie dla wielu platform](https://docs.astral.sh/uv/concepts/resolution/) zachowuje warunki wyboru bibliotek, np. zależne od systemu. Instalator ocenia je wewnątrz kontenera.
- Sumy SHA-256 dotyczą konkretnych plików dystrybucyjnych. Jedna wersja biblioteki może mieć wiele plików dla różnych platform, wersji Pythona i architektur. Obecność sumy nie potwierdza działania Atlasu na każdej z nich.
- [pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) wypisuje stan bieżącego środowiska. Taki spis pomija warianty potrzebne tylko na innym systemie, uzasadnienia zależności i sumy dystrybucji.

## Jak przygotować zmianę

1. Dodaj bibliotekę bezpośrednią w pliku wejściowym i uruchom `make requirements`. Jeśli chcesz też odświeżyć **wszystkie** dopuszczalne wersje, użyj `make requirements UPGRADE=1`. Ograniczenia z pliku wejściowego nadal obowiązują.
2. Każda próba zapisuje osobny plik w `00_Infrastruktura/work/zaleznosci.XXXXXXXX/`. Polecenie wyświetli rzeczywistą ścieżkę i sposób porównania. Sprawdź również zmiany pośrednie.
3. Propozycję sprawdzaj w osobnej kopii dla przyszłego wydania. Po podstawieniu pliku jako `requirements.txt` przebuduj obraz, wykonaj `make test-infra` i testy zmienionego obszaru. Zachowaj stare środowisko do weryfikacji wyników z 2025 r. Zmiana listy objętej manifestem naruszy zgodność z tym wydaniem. Nie aktualizuj jego sum w celu ukrycia różnicy.

Aplikacja ma [własną listę zależności](../05_Aplikacja/requirements.lock). To polecenie dotyczy środowiska analitycznego.
