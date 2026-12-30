# Referencyjna segmentacja gmin w latach 2020–2024

Materiał historyczny pochodzi z wcześniejszego badania 12 385 obserwacji gmina–rok. W 2024 r. porównano k-średnich dla 2–7 grup na 19 udziałach PKD. Najwyższa średnia sylwetka wyniosła 0,282 dla trzech grup. Przy porównaniu z podziałem Warda na trzy grupy uzyskano sylwetkę 0,260, skorygowany indeks Randa 0,478 i zgodność przypisań dla 2074 z 2477 gmin po dopasowaniu etykiet.

| Profil k-średnich w 2024 | Liczba gmin | Grupa Warda F | Grupa Warda G | Grupa Warda I |
|---|---:|---:|---:|---:|
| Budownictwo (F) | 1085 | 701 | 377 | 7 |
| Handel (G) | 1351 | 2 | 1333 | 16 |
| Zakwaterowanie i gastronomia (I) | 41 | 0 | 1 | 40 |

1651 gmin uzyskało ten sam profil w 20 z 20 prób z odłożeniem danej gminy. W Karpaczu było 195,4 osób prowadzących działalność na 1000 mieszkańców przy medianie 176,4 w pięciu podobnych gminach miejskich.

Zachowano [wzorce k-średnich](gus_reference_2024.json), [wyniki Warda](gus_ward_2024.json) i [wyniki prób stabilności](gus_heldout_2024.json). Oryginały znajdują się pod tymi samymi nazwami w `apps/sources/` w commicie źródłowym wskazanym w [metryce danych](../../../../01_Dane/01_GUS_BDL/README.md). Opis pochodzi z `docs/gus_bdl.md` i z początku `docs/PROJEKT_DS/Wstepne_propozycje.md`.

Oryginalne skrypty `scripts/fit_gus_profiles.py`, `scripts/fit_gus_ward.py` i `scripts/validate_gus_profiles.py` wykorzystują moduły aplikacji źródłowej. Zachowano ich wyniki do odczytu, bez przenoszenia zależności aplikacyjnych i bez ponownego trenowania. Wzorce z 2024 r. służą porównaniom opisowym. Ewentualny eksperyment predykcyjny wymaga uczenia wyłącznie na danych dostępnych w danym oknie treningowym.
