# Pochodzenie wydania i weryfikacja prognoz

W Atlasie rok 2025 pojawia się zarówno w [protokole](PROTOKOL_TESTU_KONCOWEGO_2025.md), w którym test jest jeszcze zamknięty, jak i w [raporcie z gotowymi wynikami](WYNIKI_TESTU_KONCOWEGO_2025.md). Oba dokumenty opisują kolejne etapy tego samego eksperymentu.

## Trzy daty ważne dla interpretacji wyników

- **31 grudnia 2024 r.** to symulowany dzień decyzji. Przyjąłem, że ostatnie dostępne dane roczne dotyczą 2023 r. Z tej historii powstały prognozy na rok 2025.
- **2 grudnia 2026 r.** to data wydania danych `bdl-v1` użytych w badaniu retrospektywnym. Dane historyczne mogły już zawierać korekty GUS.
- **21 grudnia 2026 r.** odbyła się jednorazowa ocena zapisanych prognoz. Na tym etapie do obliczenia rzeczywistej zmiany liczby JDG potrzebne były stany z końca 2024 i 2025 r. Po ocenie nie zmieniałem wyboru modeli, progów ani kryteriów sukcesu.

[Notebook o zamrożeniu prognoz](../03_Problemy_biznesowe/wspolne/notebooks/01_Od_walidacji_do_zamrozenia.ipynb) pokazuje, jak oddzielić przygotowanie prognozy od jej oceny.

| Pytanie | Gdzie szukać odpowiedzi |
|---|---|
| Co wolno było wykorzystać i jak zdefiniowano sukces? | [Protokół przed oceną](PROTOKOL_TESTU_KONCOWEGO_2025.md) oraz [źródła GUS i licencja](../01_Dane/01_GUS_BDL/docs/ZRODLO_I_LICENCJA.md) |
| Które gminy wybrano i co przewidywały modele? | [Populacja, cechy, prognozy i ranking](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) oraz [manifest pięciu modeli](../03_Problemy_biznesowe/wspolne/zamrozenie/2025-v1/manifest.json) |
| Co porównano po poznaniu wyników? | [Zapis otwarcia](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/otwarcie.json), [manifest wyników](../03_Problemy_biznesowe/wspolne/ocena_2025/wyniki/manifest.json) i [interpretacja](WYNIKI_TESTU_KONCOWEGO_2025.md) |

## Jak sprawdzić zapisane wyniki

W katalogu głównym projektu wystarczy uruchomić jedno polecenie.

```bash
make sprawdz-wyniki
```

Do tej kontroli potrzebne są Python 3.11 lub nowszy, GNU Make i GNU `sha256sum`. Polecenie sprawdza manifest prognoz, jego pliki źródłowe, [129 sum kontrolnych](ARCHIWUM.sha256) oraz zgodność zapisanych miar i rankingu. Można je wykonać bez Dockera i bez ponownego trenowania modeli. [Kontrola lokalnych pakietów](../03_Problemy_biznesowe/wspolne/zamrozenie/README.md) wymaga dodatkowo pięciu plików modeli i danych wejściowych.

**Co potwierdza taka kontrola?** Można ustalić, czy zawartość plików odpowiada zapisanym wzorcom. Same sumy kontrolne nie potwierdzają autorstwa, daty sporządzenia prognoz ani tego, jakie informacje widział autor. [Raport](WYNIKI_TESTU_KONCOWEGO_2025.md) opisuje przypadek Supraśla, którego pojedynczy wynik pojawił się podczas wyszukiwania przed oceną.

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
