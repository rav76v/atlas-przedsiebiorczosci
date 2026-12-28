# Co model wiedział w dniu prognozy?

W symulacji z 31 grudnia 2024 r. dostępne były roczniki do 2023 włącznie. Pięć modeli trenowało na tych samych 24 640 parach gmina–rok. Każda metoda otrzymała tę samą listę 2477 gmin. Kolejność w rankingu ustalono przed poznaniem wyników. Otwórz [lekcję o zamrożeniu](../notebooks/01_Od_walidacji_do_zamrozenia.ipynb) i porównaj [protokół](../../../docs/PROTOKOL_TESTU_KONCOWEGO_2025.md) z [późniejszym rozliczeniem](../ocena_2025/README.md).

| Plik | Jak czytać dane |
|---|---|
| [populacja.csv](2025-v1/populacja.csv) | Kod TERYT jako tekst, rodzaj i ludność w 2023 r. Nazwa nie jest kluczem. |
| [pary.csv](2025-v1/pary.csv) | Wspólne klucze treningowe, rok cech oraz rok etykiety, bez wartości celu. |
| [P001](2025-v1/P001/prognozy.csv) | Zmiana ze znakiem, kierunek −1/0/1 i trzy reguły. Brak ostatniej zmiany uruchamia prognozę zero, niepełne trzy zmiany uruchamiają ostatnią dostępną. |
| [P002](2025-v1/P002/prognozy.csv) | Trzy modele i R(2023). Pole `do_20_tys` wynika z ludności w 2023 r. Niepełna historia oznacza użycie R(2023) zamiast średniej. |
| [P003](2025-v1/P003/prognozy.csv) | Wynik lasu bez wag, alarm od 0,80, brak alarmów, znak ostatniej zmiany, częstość z progiem 1,01 i znak lasu P001. |
| [ranking.csv](2025-v1/P003/ranking.csv) | Ten sam komplet P003 w porządku od miejsca 1 do 2477. TOP 10% to 247 miejsc. Miejsca bez pomiaru pozostają w rankingu. |
| [manifest.json](2025-v1/manifest.json) | Skróty SHA-256 źródeł, wejścia, plików i pięciu lokalnych modeli. W podkatalogach modeli `metadata.json` opisuje kolejność i typy wejść, przekształcenia, parametry i koszt. |

W każdym problemie X jest w `X_B.csv`, dodatkowo w P002 w `X_C.csv`. Oba modele B w P002 mają wspólne X. Pierwszą kolumną jest klucz techniczny. Pipeline otrzymuje tylko kolumny z pola `kolumny` w metadanych. Puste komórki oznaczają braki przed imputacją. Liczby w CSV zachowują precyzję do ponownego wczytania. Zapis przez arkusz kalkulacyjny może zmienić precyzję lub usunąć początkowe zera w TERYT.

## Jak sprawdzić prognozy

Z katalogu głównego uruchom `make sprawdz-zamrozenie`. Polecenie sprawdza pliki, źródła i konfiguracje na podstawie [manifestu](2025-v1/manifest.json). Do lektury wyników i ćwiczenia w JupyterLab wystarczają pliki z repozytorium. Dodatkowy przykład z modelem w pamięci wymaga zaufanych pakietów.

Do kontroli lokalnych modeli potrzebny jest również katalog `modele_lokalne/2025-v1/`. W `wejscie/` są panel rozwojowy i jego manifest. W `wydanie/` są kopia plików z [2025-v1](2025-v1) i pięć plików `pipeline.pkl` obok odpowiadających im metadanych. Poniższe polecenie sprawdza sumy bez ładowania modeli. Nigdy nie wczytuj plików pickle z nieznanego źródła.

```sh
python3 03_Problemy_biznesowe/wspolne/zamrozenie/integralnosc.py --lokalne --kod
```

[Opis kontroli i wersji kodu](../../../docs/POCHODZENIE_WYDANIA.md) wyjaśnia znaczenie identyfikatorów w manifeście. [Kod treningu](trening.py) dokumentuje zakończony eksperyment. Żadne polecenie Make nie powtarza tego treningu.

Dane agregatowe pochodzą z [GUS BDL, bdl-v1](../../../01_Dane/01_GUS_BDL/README.md), eksport z 02.12.2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl). Wskaźniki, historie gmin i prognozy stanowią opracowanie własne.
