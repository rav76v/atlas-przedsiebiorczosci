# GUS BDL · źródło i warunki wykorzystania

## Jak podpisać dane

> Źródło danych – Główny Urząd Statystyczny, [Bank Danych Lokalnych](https://bdl.stat.gov.pl/bdl/start), eksporty i metadane pozyskane 2 grudnia 2026 r., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl). Opracowanie Atlasu obejmuje dobór wskaźników i roczników, ujednolicenie kodów i sekcji, integrację tablic oraz wyliczenie miar zmiany.

Dane panelu dotyczą lat 2012–2025. W tej edycji trzeba odróżnić trzy daty.

| Co opisuje data | Gdzie jej szukać |
|---|---|
| Okres pomiaru | Pole roku, a przy stanie także definicja momentu pomiaru |
| Aktualizacja zbioru w źródle | Metadane poszczególnych podgrup w [archiwum metadanych](../raw/bdl-v1/metadane_i_proba.zip). GUS aktualizuje podgrupy w różnych terminach. |
| Wytworzenie i pozyskanie eksportu | 2 grudnia 2026 r. Nazwa każdego eksportu zawiera znacznik czasu w formacie `RRRRMMDDggmmss`. |

Przy dalszym wykorzystaniu zachowaj oznaczenie źródła, czasu wytworzenia i pozyskania, wskaż wprowadzone zmiany oraz dołącz odnośnik do licencji. [Zasady ponownego wykorzystywania informacji GUS](https://bip.stat.gov.pl/kontakt/ponowne-wykorzystywanie-informacji-sektora-publicznego/). Odpowiedzialność za obliczenia i wnioski ponoszą autorzy opracowania. Licencja wskazana przez BDL dotyczy danych źródłowych. Kod projektu i inne publikacje przywołane w analizie mają odrębne pochodzenie.

## Co zachowano

W [katalogu surowych danych](../raw/bdl-v1/) jest 15 oryginalnych eksportów CSV w ZIP z kreatora BDL oraz przygotowany w projekcie pakiet 45 plików JSON. Pakiet zawiera odpowiedzi API z opisami podgrup i zmiennych oraz dane do sprawdzenia sum gmin w powiecie bocheńskim. Katalog ma łącznie 34 088 652 bajty.

Identyfikatory podgrup i filtry są zapisane w [sources.json](../src/sources.json). W pierwotnym procesie [skrypt eksportu](../src/download.cjs) obsługiwał kreator, a [skrypt metadanych](../src/metadata.py) odczytywał API. Archiwa umożliwiają pracę bez kolejnego połączenia z GUS. Ponowne pobranie byłoby osobną edycją, ponieważ wartości historyczne podlegają rewizjom.

## Droga do wydania Atlasu

Dane i kod przygotowania pochodzą z wcześniejszego prywatnego projektu autora. Zostały wcześniej wyodrębnione do projektu badawczego, a następnie przeniesione do Atlasu. Pierwotne identyfikatory pozwalają rozróżnić te etapy.

| Materiał | Identyfikator pierwotnej rewizji |
|---|---|
| Eksporty i metadane GUS | `b701de02a837942d7e1208b49005c2d4c400b589` |
| Wydanie tabel i kod przygotowania | `88301f9df3a1816ede969c64d8fe5a2feaa8ffc3` |
| Punkt pobrania materiałów do projektu badawczego | `a5f3ec1e8f103286b97c296810e9217fcfded1fc` |

Powyższe identyfikatory pochodzą z opisu źródłowego. [Pochodzenie wydania Atlasu](../../../docs/POCHODZENIE_WYDANIA.md) wyjaśnia, które kontrole są możliwe bez dostępu do wcześniejszych repozytoriów.
