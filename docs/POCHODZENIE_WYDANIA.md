# Jak sprawdzić, co było wiadomo przed oceną?

W prognozie na 2025 r. model mógł korzystać z historii do 2023 r. Liczba przedsiębiorców w 2024 r. była potrzebna później, aby zmierzyć zmianę między 2024 a 2025 r. [Lekcja o zamrożeniu](../03_Problemy_biznesowe/wspolne/notebooks/01_Od_walidacji_do_zamrozenia.ipynb) pokazuje, jak oddzielono te dwa momenty.

| Pytanie | Gdzie szukać odpowiedzi |
|---|---|
| Co wolno było wykorzystać i jak zdefiniowano sukces? | [Protokół przed oceną](PROTOKOL_TESTU_KONCOWEGO_2025.md) oraz [źródła GUS i licencja](../01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md) |
| Które gminy wybrano i co przewidywały modele? | [Populacja, cechy, prognozy i ranking](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) oraz [manifest pięciu modeli](../03_Problemy_biznesowe/wspolne/zamrozenie/2025-v1/manifest.json) |
| Co porównano po poznaniu wyników? | [Zapis otwarcia](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/otwarcie.json), [manifest wyników](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/manifest.json) i [interpretacja](WYNIKI_TESTU_KONCOWEGO_2025.md) |

## Zakres kontroli

W katalogu głównym uruchom `make sprawdz-wyniki` z Pythonem 3.11+, GNU Make i GNU `sha256sum`. Polecenie kontroluje manifest prognoz i jego źródła, sprawdza [129 sum SHA-256](ARCHIWUM.sha256) oraz weryfikuje spójność zapisanych miar i rankingu. Działa bez Dockera, prywatnych pakietów i ponownego otwierania testu. [Kontrola lokalnych pakietów](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) wymaga dodatkowo pięciu plików modeli i danych wejściowych.

Suma kontrolna wykrywa zmianę zawartości względem wzorca. Sama nie poświadcza autorstwa ani daty prognozy. [Raport](WYNIKI_TESTU_KONCOWEGO_2025.md) wyjaśnia też ograniczenie zaślepienia związane z pojedynczym przykładem Supraśla.

## Chronologia badań

Atlas przedstawia wyniki wcześniejszego projektu badawczego autora (`Projekt_DS`, stan `3ca5a17873996d82ac3e866fc7ab595475aa31b4`). Poniższe identyfikatory należą do jego prywatnej historii Git. Sprawdzenie kolejności commitów lub odtworzenie historycznego drzewa za pomocą [migawka.py](../03_Problemy_biznesowe/wspolne/zamrozenie/migawka.py) wymaga dostępu do tej historii. Do sprawdzenia plików i czytania wyników wystarcza Atlas.

| Commit | Znaczenie |
|---|---|
| `54c046a` | Wersja odniesienia przed korektą populacji TERYT. Trzy protokoły eksperymentów i 22 pliki z katalogów wyników P001–P003 są zgodne bajtowo z tą wersją |
| `aad8737` | Stan projektu z regułą wyboru pięciu finalistów po walidacji |
| `3e29193` | Zatwierdzenie protokołu i zgoda na trening przed poznaniem wyników |
| `805d4ea` | Wersja kodu wskazana przez manifest treningu |
| `0801db7` | Utrwalenie prognoz i rankingu w wydaniu 2025-v1 |
| `af52e8b` | Dokumentacja zamrożenia |
| `854d505` | Odrębna zgoda i przygotowanie oceny |
| `b9bcb66` | Kod oceny wskazany w zapisie otwarcia |
| `584e3c0` | Wyniki jednorazowego testu i manifest |
| `3ca5a17` | Stan materiałów po przygotowaniu lokalnej aplikacji |

Zdanie „Test pozostaje zamknięty” w protokole opisuje stan z chwili zatwierdzenia zasad. Odrębna decyzja umożliwiła jednorazową ocenę 21 grudnia 2026 r. Wynik nie zmienił wyboru modeli, progów ani kryteriów sukcesu.
