# Dane GUS w Atlasie przedsiębiorczości

Dane do [panelu gmin](../processed/bdl-v1/panel.csv) pochodzą z [Banku Danych Lokalnych (BDL)](https://bdl.stat.gov.pl/bdl/start) Głównego Urzędu Statystycznego. Wydanie `bdl-v1` obejmuje lata **2012–2025**. Pliki źródłowe wygenerowano i pobrano **2 grudnia 2026 r.**

GUS publikuje poszczególne wskaźniki w osobnych tablicach. W Atlasie połączyłem je według gminy i roku, ujednoliciłem kody terytorialne oraz podział na branże. Na tej podstawie obliczyłem trzy dodatkowe miary – zmianę liczby przedsiębiorców, saldo rejestracji i różnicę między nimi.

## Podpis pod tabelą lub wykresem

> Opracowanie własne na podstawie danych GUS z [Banku Danych Lokalnych](https://bdl.stat.gov.pl/bdl/start). Eksporty wygenerowano i pobrano 2 grudnia 2026 r. Dane źródłowe na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl).

W tytule tabeli lub wykresu podaj okres, którego dotyczą wyniki. Jeśli pokazujesz własne obliczenia, dopisz krótko, co zostało przeliczone. Na przykład pod wykresem porównującym gminy można dodać zdanie „Liczbę zarejestrowanych przedsiębiorców przeliczono na 1000 mieszkańców każdej gminy”.

## Zasady korzystania z danych

Licencja **Creative Commons Uznanie autorstwa 4.0** pozwala kopiować, udostępniać i przetwarzać dane, również w celach komercyjnych. Przy ich dalszym wykorzystaniu podaj źródło, datę wytworzenia i pobrania plików, dołącz odnośnik do licencji i opisz wprowadzone zmiany.

Za obliczenia, prognozy i wnioski przedstawione w Atlasie odpowiadam jako autor projektu. Licencja danych GUS nie obejmuje automatycznie kodu Atlasu ani materiałów z innych źródeł.

[Warunki korzystania z danych BDL](https://api.stat.gov.pl/home/bdlapi) · [Zasady ponownego wykorzystywania informacji GUS](https://bip.stat.gov.pl/kontakt/ponowne-wykorzystywanie-informacji-sektora-publicznego/) · [Warunki licencji CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl)

## Daty pomiaru, aktualizacji i pobrania

Liczba przedsiębiorców w Bolesławcu na koniec 2012 r. pochodzi z pliku pobranego w 2026 r. Przy odtwarzaniu analizy warto odróżnić te dwie daty i sprawdzić jeszcze, kiedy GUS zaktualizował tablicę.

| Data | Znaczenie w Atlasie |
|---|---|
| Okres pomiaru | Kolumna `rok` wskazuje rok obserwacji. Stan rejestru dotyczy końca roku, a liczba nowych rejestracji obejmuje cały rok. |
| Aktualizacja w BDL | GUS aktualizuje poszczególne tablice w różnych terminach. Daty aktualizacji znajdziesz w [archiwum metadanych](../raw/bdl-v1/metadane_i_proba.zip). |
| Wygenerowanie i pobranie pliku | W tym wydaniu oba zdarzenia miały miejsce 2 grudnia 2026 r. Końcówka nazwy pliku ZIP wskazuje dokładny czas wygenerowania eksportu. |

GUS może korygować także dane historyczne. Dlatego do odtworzenia wyników używam zapisanych plików. Sama data ostatniej aktualizacji nie wystarcza do ustalenia, kiedy dana wartość po raz pierwszy była dostępna. To ważne ograniczenie przy ocenie prognoz na podstawie danych z wcześniejszych lat.

<details>
<summary>Pliki źródłowe i sposób pobrania</summary>

W [katalogu danych źródłowych](../raw/bdl-v1/) znajduje się 16 archiwów ZIP.

- **15 oryginalnych eksportów CSV** pobrano przez kreator BDL. [Skrypt pobierający](../src/download.cjs) korzysta z [listy podgrup i filtrów](../src/sources.json).
- **Jedno dodatkowe archiwum** zawiera 45 plików JSON z odpowiedziami API BDL pobranymi przez [skrypt w Pythonie](../src/metadata.py). Są wśród nich opisy wskaźników oraz dane dla miejscowości wykorzystane do [sprawdzenia wyników dla dziewięciu gmin w powiecie bocheńskim](../processed/bdl-v1/proba_bochenska.csv).

Przykładowo w nazwie `PODM_3007_CREL_20261202152103.zip` liczba `3007` wskazuje podgrupę BDL, a `20261202152103` oznacza 2 grudnia 2026 r., godz. 15:21:03. [Wykaz eksportów](../processed/bdl-v1/manifest.json) łączy nazwy plików z adresami tablic GUS. [Sumy kontrolne](../SHA256SUMS) pozwalają sprawdzić, czy zawartość plików się zmieniła.

</details>

<details>
<summary>Pochodzenie danych i kodu</summary>

Eksporty i kod przygotowania panelu pochodzą z wcześniejszego etapu projektu. Poniższe identyfikatory wskazują wersje zapisane w pierwotnym repozytorium.

| Materiał | Identyfikator zmiany w Git |
|---|---|
| Eksporty i metadane GUS | `b701de02a837942d7e1208b49005c2d4c400b589` |
| Tabele wynikowe i kod przygotowania panelu | `88301f9df3a1816ede969c64d8fe5a2feaa8ffc3` |
| Wersja wykorzystana w projekcie badawczym | `a5f3ec1e8f103286b97c296810e9217fcfded1fc` |

[Historia wydania](../../../docs/POCHODZENIE_WYDANIA.md) opisuje, które elementy można zweryfikować bez dostępu do wcześniejszych repozytoriów.

</details>

[Wróć do opisu panelu](../README.md) · [Przejdź do raportu jakości](JAKOSC_BDL_V1.md)
