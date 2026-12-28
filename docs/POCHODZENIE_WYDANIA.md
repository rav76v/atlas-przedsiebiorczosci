# Skąd pochodzą wyniki Atlasu

Atlas jest odrębnym wydaniem zakończonego projektu badawczego. Punktem odniesienia jest stan archiwum `Projekt_DS` z commitu `3ca5a17873996d82ac3e866fc7ab595475aa31b4`. Lokalne zmiany poza tą rewizją wymagają jawnego wskazania przy włączaniu do wydania.

Historia Git Atlasu dokumentuje dobór materiałów, ich przeniesienie, dostosowanie środowiska i odbiór techniczny. Identyfikatory podane poniżej należą do archiwum. Można je odczytać z dokumentacji i manifestów, ale pobranie Atlasu nie pobiera obiektów Git z tamtego repozytorium.

## Kolejność zdarzeń w archiwum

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

Zapis „test pozostaje zamknięty” w protokole opisuje stan z chwili jego zatwierdzenia. Późniejsze otwarcie zostało udokumentowane osobno. Zachowanie obu zapisów pozwala ustalić, jakie kryteria obowiązywały przed oceną.

## Co można sprawdzić

| Pytanie | Potrzebne materiały |
|---|---|
| Czy zawartość przeniesionych plików odpowiada archiwalnym sumom? | Pliki Atlasu oraz lista SHA-256 wydania |
| Czy kod, konfiguracja, metadane i prognozy są spójne z manifestem zamrożenia? | Komplet źródeł i plików wydania oraz `make sprawdz-zamrozenie` |
| Czy pakiety na dysku odpowiadają zamrożonym modelom? | Dodatkowo lokalne pakiety i wycinek rozwojowy, kontrola `integralnosc.py --lokalne --kod` |
| Czy podane commity były przodkami wersji wynikowej i co dokładnie zmieniono? | Historia Git archiwum źródłowego |

Suma kontrolna wykrywa zmianę bajtów względem zapisanej wartości. Sama nie poświadcza daty powstania prognozy ani tożsamości autora. Sprawdzenie kolejności zdarzeń wymaga niezależnego dostępu do archiwalnej historii.

## Granice odtwarzania

Skrypt `migawka.py` odwołuje się do oryginalnego drzewa Git i sprawdza relację przodka. Historyczne polecenia `git diff` z identyfikatorami archiwum mają sens tylko w tamtym repozytorium. Nie podstawiamy w ich miejsce identyfikatorów Atlasu. Do prezentacji służą istniejące prognozy i zapisane wyniki. Testu nie uruchamia się ponownie.

Nowa dokumentacja i zmiany w konfiguracji uruchomienia należą do wydania. Nie zmieniają historycznych decyzji badawczych. Zakres udziału właściciela, ChatGPT i Codex przedstawia [opis projektu](../README.md).

## Kontrola plików źródłowych

[Lista sum SHA-256](ARCHIWUM.sha256) wskazuje 129 plików do zachowania w oryginalnej postaci. Obejmuje m.in. materiały BDL, wyniki walidacji, prognozy i ranking, zapis oceny oraz wszystkie ścieżki z pól `zrodla` i `sha256` w manifestach treningu i otwarcia. Lista powstała ze spisu rewizji źródłowej przed kopiowaniem tych plików.

Po przeniesieniu kompletu uruchom w katalogu głównym wydania na Linuksie

```bash
sha256sum --check --strict --quiet docs/ARCHIWUM.sha256
```

Kod wyjścia 0 potwierdza zgodność wszystkich pozycji. Do czasu włączenia plików do gałęzi kontrola zgłosi braki. Nie pomijaj brakujących plików przy odbiorze. Ta dodatkowa kontrola uzupełnia oryginalne manifesty. Nie obejmuje prywatnych pakietów modeli ani całej dokumentacji wydania.
