# Ile działalności pozostaje niezawieszonych w ciągu roku?

**Analiza ograniczeń panelu przed P002 · 18 grudnia 2026 r.** Korzystam z GUS BDL, publikacji REGON oraz dokumentacji CEIDG i ZUS. Obliczenia kończę na 2024 r. Dla 2025 r. sprawdzam wyłącznie dostępność i metadane. Przeliczenia pochodzą z analizy wykonanej w projekcie. Zestawienie ma charakter opisowy. Dane uzupełniające nie weszły do wydania bdl-v1.

**Wniosek.** W panelu mierzę *przedsiębiorczość rejestrową*. W Krynicy Morskiej w grudniu 2024 r. wśród 401 osób ujętych w REGON było 218 z zawieszoną działalnością. W lipcu spośród 409 wpisów 64 miały status zawieszenia. Po odjęciu otrzymałem odpowiednio **183 i 345**. Średnia z dwunastu stanów wyniosła **226,92**. Każda z tych liczb odpowiada na inne pytanie. Żadna nie mówi, ile osób osiągnęło przychód, wynajęło pokój czy zapłaciło składkę.

[Co mierzy panel](#1-co-mierzy-panel) · [Źródła GUS](#2-gdzie-gus-pokazuje-zawieszenia) · [Osiem gmin](#3-kontrola-w-ośmiu-gminach) · [Wskaźniki](#4-jakie-wskaźniki-mogę-policzyć) · [CEIDG](#5-ceidg) · [ZUS](#6-zus) · [Turystyka i mieszkalnictwo](#7-turystyka-i-mieszkalnictwo) · [Konsekwencje](#8-co-to-zmienia-w-projekcie)

## 1. Co mierzy panel

### Jednostka i adres

- **Potwierdzone.** [Rejestr REGON](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/podmioty-i-dane-objete-rejestrem/) obejmuje m.in. przedsiębiorców będących osobami fizycznymi, wspólników spółek cywilnych rejestrowanych indywidualnie, inne osoby pracujące na własny rachunek oraz indywidualne gospodarstwa rolne. W [badanych tablicach osób fizycznych](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t04_dane_teryt_pkd_fizyczne.xml) GUS wyłącza prowadzących **wyłącznie** indywidualne gospodarstwa rolne. „JDG” to nasz skrót. Liczę osoby ujęte w określonym przekroju REGON. Jedna osoba może mieć kilka miejsc działalności, a sama spółka cywilna należy do innej kategorii. Zakres różni się od zbioru osób wpisanych do CEIDG.
- **Reguła publikacyjna GUS.** Dla krajowych osób fizycznych GUS stosuje miejsce zamieszkania, dla zagranicznych miejsce prowadzenia działalności. Tak opisuje to [US w Warszawie, uwagi do REGON](https://warszawa.stat.gov.pl/files/gfx/warszawa/pl/defaultaktualnosci/760/5/26/1/panorama_dzielnic_warszawy_2025v08_internet.pdf#page=149). [Uwagi US w Poznaniu do REGON za 2021 r.](https://poznan.stat.gov.pl/files/gfx/poznan/pl/defaultaktualnosci/749/4/10/1/regon_2021.pdf#page=6) wskazują zmianę miejsca zamieszkania osoby jako źródło przesunięć terytorialnych. Sam rejestr ma kilka adresów. W metadanych 271512 nie znalazłem szczegółowego algorytmu rozstrzygania braków i wyjątków dla każdego rocznika. Nie mogę zatem uznać adresu obiektu noclegowego, korespondencji ani każdego adresu CEIDG za lokalizację wpisu w panelu.
- **Granica interpretacji.** 401 / 1157 × 1000 = 346,59 wpisu na tysiąc mieszkańców Krynicy Morskiej. Nie znam powiązań osób z gospodarstwami domowymi, ich wieku ani sytuacji małżeńskiej. Zastąpienie całej ludności liczbą osób w wieku produkcyjnym też nie pozwoliłoby ustalić odsetka przedsiębiorców w tej grupie.

### Jak odczytuję metadane BDL

| Pole w [słowniku panelu](../01_GUS_BDL/processed/bdl-v1/slownik.csv) | Zbiór i identyfikatory GUS BDL | Co liczę na poziomie gminy |
|---|---|---|
| `przedsiebiorcy` | [P3007](https://bdl.stat.gov.pl/api/v1/subjects/P3007), [271512](https://bdl.stat.gov.pl/api/v1/variables/271512) | „rok”, „ogółem”, stan na 31 XII. W latach 2012–2025 są też odczyty po I kwartale 271513, I półroczu 271511 i trzech kwartałach 271514. Nie sumuję stanów z kolejnych dat. |
| `stan_A`…`stan_STU` | [P3007, lista zmiennych](https://bdl.stat.gov.pl/api/v1/variables?subject-id=P3007&page-size=100) | Ten sam okres i forma, według przeważającej działalności PKD 2007. Jedna osoba nie jest liczona osobno w każdej deklarowanej branży. |
| `rejestracje`, `wyrejestrowania` | [P2823 · 153362](https://bdl.stat.gov.pl/api/v1/variables/153362), [P2824 · 153390](https://bdl.stat.gov.pl/api/v1/variables/153390) | Osoby fizyczne prowadzące działalność, sektor prywatny, odpowiednio nowe wpisy i wykreślenia w roku. W panelu 2012–2025. |
| `rej_*`, `wyr_*` | [P3940](https://bdl.stat.gov.pl/api/v1/subjects/P3940) 1611712–1611731, [P3942](https://bdl.stat.gov.pl/api/v1/subjects/P3942) 1611897–1611916 | Roczne zdarzenia według formy prawnej i sekcji od 2019 r. Dwie ostatnie pozycje każdej serii dodaję do wspólnej grupy STU. Lata przed 2019 r. pozostawiam bez wartości. |

Roczne identyfikatory stanu według sekcji można odczytać bez zgadywania kolejności API.

| A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|
| 271508 | 271504 | 271500 | 271496 | 271492 | 271488 | 271484 | 271480 | 271476 | 271472 |

| K | L | M | N | O | P | Q | R | STU |
|---|---|---|---|---|---|---|---|---|
| 271516 | 271468 | 271464 | 271460 | 271456 | 271452 | 271448 | 271444 | 271440 |

**Czy zawieszeni są wliczeni?** Taką interpretację stanu potwierdzają łącznie trzy przesłanki. [GUS w informacji za grudzień 2024](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/8/58/1/informacja_o_podmiotach_gospodarki_narodowej_wpisanych_do_rejestru_regon_-_grudzien_2024.pdf#page=1) liczy zawieszonych jako część wszystkich wpisanych. [BIP GUS](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/liczba-podmiotow-w-rejestrze-regon-tablice/) potwierdza pełny zakres tablic miesięcznych. W części 3 sprawdzam liczbowo, z którym stanem zgadza się 271512. To **mocny wniosek pośredni o P3007**, bo sama karta zmiennej nie wymienia statusów. Dotyczy też interpretacji sekcji. Nie mam podziału każdej z nich na zawieszonych i pozostałych w gminie.

**Na jak długo?** [Art. 23 ust. 1 Prawa przedsiębiorców](https://eli.gov.pl/api/acts/DU/2018/646/text/T/D20180646L.pdf#page=5) dopuszcza czas nieokreślony dla wpisanych do CEIDG. Nie przenoszę tej reguły automatycznie na lata sprzed ustawy z 2018 r. Nie znalazłem w tablicach filtra długości przerwy. Wnioskuję, że dopóki wpis pozostaje w badanej populacji z oznaczeniem zawieszenia, może wchodzić do obu stanów również po wielu latach. Brak planowanej daty wznowienia i wieloletnia przerwa to dwie różne cechy. Nie znam ich liczebności.

**Co zmienia stan?** GUS ewidencjonuje oddzielnie zawieszenie, wznowienie, zakończenie, wykreślenie oraz informacje o upadłości i likwidacji. Samo zawieszenie lub wznowienie zmienia status istniejącego wpisu. Nie liczyłbym go jako nowego wpisu ani wykreślenia. Rejestr może zostać zaktualizowany także po śmierci osoby, po korekcie lub po zmianie adresu. Nie przyjmuję, że każde postępowanie powoduje automatyczne usunięcie osoby. Rozróżnienie pól widać również w formularzu RG-OF w [roczniku GUS 2024](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/1/29/1/zmiany_strukturalne_grup_podmiotow_gospodarki_narodowej_w_rejestrze_regon_2024.pdf).

**Czy to dokładnie ta sama populacja?** Porównuję zbliżony zakres osób, ale w P2823/24 występuje dodatkowe kryterium sektora, w P3940/42 forma prawna, a w P3007 zasób na dzień. Nie mam dowodu pełnej tożsamości filtrów ani identyfikatorów łączących osoby. Ktoś może wejść i wyjść w jednym roku. Przeprowadzka może zmienić stany dwóch gmin bez nowego wpisu. Zmiana PKD może przesunąć osobę między branżami. Brak klasyfikacji też ma znaczenie. W 2024 r. w 12 gminach suma 19 sekcji różniła się od ogółu według [raportu jakości](../01_GUS_BDL/docs/JAKOSC_BDL_V1.md). Nie wyliczam zawieszeń z różnicy między zmianą stanu a saldem wpisów.

## 2. Gdzie GUS pokazuje zawieszenia

**Najważniejsze rozróżnienie.** [BIP GUS wyjaśnia trzy sposoby liczenia](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/liczba-podmiotow-w-rejestrze-regon-tablice/). Miesięczne tablice REGON obejmują wpisy niezależnie od aktywności prawno-ekonomicznej. Osobna publikacja kwartalna prezentuje podmioty deklarujące prowadzenie działalności. Dashboard pokazuje zdarzenia na podstawie bieżącego rejestru. Określenie „kwartalne” w nazwie grupy BDL samo w sobie nie identyfikuje żadnej z tych publikacji.

| Źródło i sposób dostępu | Co faktycznie znalazłem | Zasięg, okres i przydatność |
|---|---|---|
| GUS BDL, [API P3007](https://bdl.stat.gov.pl/api/v1/variables?subject-id=P3007&page-size=100) i [eksport projektu](../01_GUS_BDL/README.md) | Cztery okresy × 20 kategorii łącznie z ogółem. Bez osobnej zmiennej statusu w tej podgrupie. | Gminy, powiaty i województwa, 2012–2025. Niski koszt, panel już istnieje. Zachowuję jako podstawę. |
| GUS, [miesięczna informacja REGON](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2024,4,92.html), arkusz lub XML | [T4](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t04_dane_teryt_pkd_fizyczne.xml) osoby fizyczne według sekcji, [T10](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t10_dane_teryt_sfp.xml) wpisani według form, [T12](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t12_dane_teryt_sfp_zawieszone.xml) zawieszeni według form. | Gminy, powiaty, podregiony, województwa. W XML poziomy nadrzędne są też kodami służącymi do grupowania wierszy. Najlepszy kandydat do badania sezonowości. Dwie tablice na miesiąc, ok. 7 MB XML łącznie w XII 2024. |
| Ta sama publikacja, inne przekroje | [T6](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t06_dane_teryt_sfp_nowe.xml) nowe i [T8](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t08_dane_teryt_sfp_skreslone.xml) wykreślone według terytorium i form. T5, T7, T9 i [T11](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/92/1/202412_t11_dane_pkd_sfp_zawieszone.xml) odpowiednio nowe, wykreślone, wpisane i zawieszone według PKD i form. | W T11 znalazłem sekcję i dział dla kraju, bez gminy. T12 ma gminę bez PKD. Nie da się z tych dwóch rozkładów odzyskać liczby zawieszonych w sekcji I w Rewalu. Koszt niski jako kontekst krajowy. |
| GUS, [informacja kwartalna za 2024 r.](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/kwartalna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-rok-2024,7,14.html), [arkusz na 31 XII](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/7/14/1/tablice_kwartalne_regon_20241231.xlsx) | T1 ogół podmiotów według województw i PKD, T5 podstawowe formy prawne, w tym osoby fizyczne, według PKD. T11 rozbija formy także według przewidywanego zatrudnienia. | [Archiwum od III kwartału 2015](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/kwartalna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-rok-2015,7,1.html) do [IV kwartału 2025](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/kwartalna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-rok-2025,7,15.html) w badanym oknie. Nie znalazłem przekroju osoba fizyczna × gmina. Tylko porównanie definicji, niski koszt. Nie odejmuję tych liczb od P3007. |
| GUS, roczne „Zmiany strukturalne…”, [2012](https://stat.gov.pl/cps/rde/xbcr/gus/pgwf_zmiany_strukturalne_grup_podmiotow_2012.pdf#page=124), [2013](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/1/12/8/pgwf_zmiany_strukturalne_grup_podmiotow_2013.pdf), [archiwum i 2024](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/zmiany-strukturalne-grup-podmiotow-gospodarki-narodowej-w-rejestrze-regon-2024-r-,1,29.html) | Zawieszeni na 31 XII, wybrane formy prawne osobno według PKD oraz według województw i podregionów. W 2024 r. to T10 i T11, inne niż miesięczne. | Potwierdziłem przekroje w wydaniach 2012–2024, w archiwum jest też [2025](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/zmiany-strukturalne-grup-podmiotow-gospodarki-narodowej-w-rejestrze-regon-2025-r-,1,30.html). Dobre tło historyczne. Koszt średni z uwagi na zmiany numeracji i formatu. Nie uzupełnię stąd wcześniejszych gmin. |
| GUS, [dashboard gospodarczy](https://dashboard.stat.gov.pl/) i [zasady naliczania](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/liczba-podmiotow-w-rejestrze-regon-tablice/) | Zawieszenia i wznowienia według dat widocznych w bazie w dniu naliczania. Dostępny jest też [interfejs REGON](https://bip.stat.gov.pl/dzialalnosc-statystyki-publicznej/rejestr-regon/interfejsyapi/) do wyszukiwania podmiotów. | Bieżące zestawienia zdarzeń, kontekst ogólnopolski. Nie potwierdziłem pełnego szeregu dziennego ani miesięcznego dla osób fizycznych według gmin i PKD z lat 2012–2025. Niski koszt podglądu, wysoki rekonstrukcji. GUS przestrzega przed łączeniem różnych sposobów naliczania. |
| GUS, [przedsiębiorstwa aktywne, IV kw. 2024](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5502/42/1/1/przedsiebiorstwa_aktywne_w_4_kwartale_2024_r..pdf) | Osobne opracowanie o przedsiębiorstwach, m.in. według siedziby i wielkości, z różnymi formami prawnymi. | Kraj i województwa, kwartalnie. Potwierdziłem wskazane wydanie. Do krótkiego porównania pojęć. Nie znalazłem tu gminnej serii niezawieszonych JDG 2012–2025. |

### Od kiedy mogę zestawić T10 z T12?

- [2012](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-styczen-grudzien-2012,4,1.html)–[2017](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-styczen-grudzien-2017,4,6.html) mają roczne paczki miesięcznych tablic. Od [2018](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-styczen-2018,4,7.html) są osobne strony miesięcy. Sprawdziłem wykaz plików i próbki starszych arkuszy. Nie potwierdziłem porównywalnego szeregu zawieszeń gminnych dla tego okresu.
- W [marcu 2020](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-marzec-2020,4,33.html) lista XML kończy się na T10. W [kwietniu 2020](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-kwiecien-2020,4,34.html) dochodzą T11 i T12. W archiwum sprawdziłem odnośniki do obu potrzebnych XML za **69 miesięcy od IV 2020 do XII 2025**. To dostępność plików. Kontrolę wartości opisuję poniżej. [Grudzień 2025](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2025,4,105.html) służy wyłącznie do sprawdzenia wykazu.
- W T12 z IV 2020 oraz w próbkach z lat 2021–2024 potwierdziłem kolumnę osób fizycznych. Do badań przed testem końcowym dostępne są **cztery pełne lata 2021–2024** i trzy pełne kwartały 2020 r. Nie uzupełniam I kwartału zerami. Koniec kwartału mogę wybrać z publikacji miesięcznej, zachowując tę samą definicję. Od stycznia 2025 w metadanych uwzględniam przejście PKD 2007/2025 i zasady przekodowania GUS.

## 3. Kontrola w ośmiu gminach

**Hipoteza.** Jeżeli wiele działalności w danej gminie zawiesza się poza latem, odczyt niezawieszonych na 31 XII może być niższy od przeciętnego odczytu w roku. Sam poziom P3007 tej hipotezy nie testuje.

Wybrałem cztery gminy z dużym niedoszacowaniem w 06, dwie górskie i dwie wiejskie z powiatu bolesławieckiego. W Gromadce sekcja I to 6 z 278 wpisów, a w Warcie Bolesławieckiej 13 z 620. To celowe punkty porównania o małym udziale zakwaterowania i gastronomii. Nie dopasowałem ich statystycznie i nie zakładam braku turystów.

### Jak odtworzyłem pomiar

1. W [archiwum miesięcznym](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-grudzien-2024,4,92.html) wybrałem każdy miesiąc 2024 r. oraz lipiec i grudzień 2020–2023. Sprawdziłem okresy w nagłówkach XML. Numery stron nie zawsze odpowiadają kolejności miesięcy. Korzystam z 20 par plików. [Lipiec 2024](https://stat.gov.pl/obszary-tematyczne/podmioty-gospodarcze-wyniki-finansowe/zmiany-strukturalne-grup-podmiotow/miesieczna-informacja-o-podmiotach-gospodarki-narodowej-w-rejestrze-regon-lipiec-2024,4,87.html) jest przykładem odczytu sezonowego.
2. Łączę jako tekst `TERYT_WO_kod` + `TERYT_POW_kod` + `TERYT_GMI_kod` (2 + 2 + 3 znaki). Z obu tablic biorę **wyłącznie** `osoby_fizyczne_prowadzace_dzialalnosc_gospodarcza`. W T10 oznaczam tę liczbę przez **R**, w T12 przez **S**. Liczę **U = R − S** w tym samym miesiącu, na tym samym terytorium, z identycznym wyłączeniem rolniczym. Kolumna ogółem T12 zawiera też podmioty innych form.
3. W [T12 za wrzesień 2024](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/89/1/202409_t12_dane_teryt_sfp_zawieszone.xml) pominąłem 3897 dodatkowych wierszy bez kodów terytorialnych. Nie wolno ich sumować ani dopisywać kodu z poprzedniego wiersza. Dla wszystkich 3936 wierszy z kodem potwierdziłem zgodność S z [arkuszem XLS](https://stat.gov.pl/download/gfx/portalinformacyjny/pl/defaultaktualnosci/5504/4/89/1/tablice_internet_wrzesien_2024.xls), karta T12, wiersz „b” na 30 IX, kolumna N. Wiersz „a” dotyczy sierpnia.
4. Dla kontroli technicznej 2024 r. dobieram całe gminy z panelu. Dla rodzaju 3 pomijam części 4 i 5. We Wrocławiu, Łodzi, Krakowie, Warszawie i Poznaniu sumuję wiersz miasta z dzielnicami lub delegaturami **w obu tablicach**. Przykład z grudnia pokazuje skalę ryzyka. Wiersz Warszawy pod kodem `1465011` ma 91, po doliczeniu 18 dzielnic otrzymuję 316 630, zgodnie z panelem. Tego wyjątku nie przenoszę na inne formaty bez kontroli.
5. Uzyskałem 2477 par w każdym z 12 miesięcy 2024 r. i wszędzie `0 ≤ S ≤ R`. W grudniu po tym grupowaniu T4 i T10 są zgodne we wszystkich gminach. T10 i 271512 są identyczne dla **2466 z 2477**, w tym dla całej ósemki. Dla porównania **U z grudnia nie zgadza się z 271512 w żadnej z 2477 gmin**. Różnicy między wpisanymi i niezawieszonymi nie można więc pominąć.
6. We wszystkich ośmiu gminach sprawdziłem także 19 grup PKD T4 względem panelu. Porównałem pola A–R, a dla STU dodałem widoczne w XML kolumny `DZIAL_S` i `DZIAL_U`. W tej edycji nie ma osobnej kolumny T. Zgadza się 152/152 wartości. W Zakopanem w obu źródłach suma branż wynosi 4867 wobec 4868 ogółem. Nie przypisuję tej jednej osoby do żadnej branży.
7. Pozostałe różnice **panel minus T10** wynoszą w gminach Chełm +1 i Sawin −1, Dobrzeń Wielki −8 i Opole +8, Głogów Małopolski −2, Tyczyn −23 i Rzeszów +25, Manowo −34, Mielno −9, Sianów +9 i Koszalin +34. Ich suma to zero. To sygnał do sprawdzenia wersji terytorium i korekt GUS. Nie ustaliłem przyczyny. **Nie odejmuję T12 od panelu**, nawet gdy suma krajowa się zgadza.

### Dlaczego liczy się cały rok

| Gmina | TERYT | R w XII | S w XII | S/R w XII | U w VII | U w XII | Średnia U z 12 miesięcy | XII wobec średniej |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Krynica Morska | `2210011` | 401 | 218 | 54,36% | 345 | 183 | 226,92 | -19,35% |
| Rewal | `3205072` | 1297 | 762 | 58,75% | 1087 | 535 | 659,58 | -18,89% |
| Łeba | `2208021` | 1042 | 501 | 48,08% | 874 | 541 | 609,75 | -11,28% |
| Jastarnia | `2211023` | 1012 | 735 | 72,63% | 838 | 277 | 432,00 | -35,88% |
| Zakopane | `1217011` | 4868 | 1004 | 20,62% | 3955 | 3864 | 3842,50 | 0,56% |
| Karpacz | `0206011` | 809 | 182 | 22,50% | 649 | 627 | 641,50 | -2,26% |
| Gromadka | `0201032` | 278 | 72 | 25,90% | 211 | 206 | 212,25 | -2,94% |
| Warta Bolesławiecka | `0201062` | 620 | 164 | 26,45% | 448 | 456 | 448,17 | 1,75% |

W czterech wybranych gminach nadmorskich grudzień wypada od 11,28% do 35,88% poniżej średniej. W Jastarni stan wpisanych zmalał między lipcem i grudniem tylko o 8, a niezawieszonych o 561. Zmiana o 561 nie oznacza 561 zawieszeń. Nie śledzę przejść poszczególnych osób.

<details>
<summary>Wszystkie stany U na koniec miesiąca w 2024 r. i kontrola obliczeń</summary>

| Gmina | I | II | III | IV | V | VI | VII | VIII | IX | X | XI | XII |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Krynica Morska | 182 | 183 | 185 | 195 | 243 | 280 | 345 | 328 | 232 | 187 | 180 | 183 |
| Rewal | 524 | 526 | 542 | 572 | 659 | 811 | 1087 | 926 | 636 | 552 | 545 | 535 |
| Łeba | 533 | 528 | 527 | 545 | 595 | 665 | 874 | 824 | 595 | 547 | 543 | 541 |
| Jastarnia | 276 | 274 | 282 | 316 | 447 | 631 | 838 | 815 | 444 | 300 | 284 | 277 |
| Zakopane | 3924 | 3883 | 3746 | 3745 | 3797 | 3829 | 3955 | 3970 | 3893 | 3758 | 3746 | 3864 |
| Karpacz | 661 | 654 | 636 | 636 | 647 | 654 | 649 | 648 | 635 | 630 | 621 | 627 |
| Gromadka | 220 | 217 | 214 | 211 | 210 | 213 | 211 | 214 | 212 | 209 | 210 | 206 |
| Warta Bolesławiecka | 441 | 443 | 446 | 441 | 444 | 444 | 448 | 447 | 451 | 458 | 459 | 456 |

| Gmina | Średnia z 4 końców kwartałów | Min | Maks | Rozstęp | CV | Lato − zima |
|---|---:|---:|---:|---:|---:|---:|
| Krynica Morska | 220,00 | 180 | 345 | 165 | 25,35% | 135,00 |
| Rewal | 631,00 | 524 | 1087 | 563 | 26,80% | 413,00 |
| Łeba | 582,00 | 527 | 874 | 347 | 18,70% | 253,67 |
| Jastarnia | 408,50 | 274 | 838 | 564 | 47,26% | 485,67 |
| Zakopane | 3833,00 | 3745 | 3970 | 225 | 2,09% | 27,67 |
| Karpacz | 638,00 | 621 | 661 | 40 | 1,85% | 3,00 |
| Gromadka | 211,25 | 206 | 220 | 14 | 1,68% | -1,67 |
| Warta Bolesławiecka | 449,25 | 441 | 459 | 18 | 1,37% | -0,33 |

</details>

W Zakopanem wysokie były zarówno stany styczniowy, jak i lipcowy i sierpniowy. Grudzień był blisko średniej. Karpacz miał maksimum w styczniu. Nie zakładam jednego sezonu dla gór. Pomiar kwartalny pomija lipiec i sierpień. W Krynicy Morskiej najwyższy z czterech odczytów kwartalnych wyniósł 280, a miesięcznych 345.

### Czy kontrast lipiec–grudzień powtórzył się wcześniej?

W każdej kolumnie odejmuję od lipca grudzień **tego samego roku**. Dodatnia liczba oznacza więcej niezawieszonych w lipcu. Dwa odczyty nie wystarczą do obliczenia średniej rocznej.

| Gmina | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|---:|
| Krynica Morska | 162 | 167 | 171 | 171 | 162 |
| Rewal | 550 | 542 | 586 | 566 | 552 |
| Łeba | 300 | 384 | 378 | 364 | 333 |
| Jastarnia | 585 | 564 | 559 | 579 | 561 |
| Zakopane | 193 | 84 | 106 | 114 | 91 |
| Karpacz | 15 | 18 | 23 | 9 | 22 |
| Gromadka | -3 | -1 | -1 | -8 | 5 |
| Warta Bolesławiecka | -23 | -2 | -10 | 10 | -8 |

W czterech gminach nadmorskich znak powtórzył się w 20 z 20 porównań. W obu górskich też, choć przy znacznie mniejszych różnicach względem liczby wpisów. W dwóch gminach porównawczych znak bywał przeciwny. Dane wspierają hipotezę o znaczeniu daty pomiaru dla wybranych gmin. Dobór skrajnych przypadków, trend w trakcie roku, wyjątkowy okres 2020–2021, zmiany adresów i granic ograniczają uogólnienie. Stały kod nie gwarantuje stałych granic. Nie identyfikuję przyczyny ani liczby regularnie zawieszających się osób.

## 4. Jakie wskaźniki mogę policzyć

| Pytanie | Definicja i warunki | Wymagane dane |
|---|---|---|
| Ile jest niezawieszonych i jaki odsetek wpisów jest zawieszony? | `Uₘ = Rₘ − Sₘ`, `100 × Sₘ / Rₘ` przy Rₘ > 0. Nieobecny wiersz oznacza brak pomiaru. | Jedna zgodna para agregatów T10 i T12. |
| Jaki jest przeciętny stan w roku i kwartale? | Średnia z 12 końców miesięcy. W kwartale średnia z trzech końców miesięcy. Alternatywny szacunek roczny to średnia z III, VI, IX i XII. Nie jest to średnia dzienna ani liczba unikalnych osób w roku. | Komplet odczytów danej częstotliwości. Nie porównuję 9 miesięcy 2020 r. z pełnym rokiem. |
| Jak duże są wahania? | Minimum, maksimum i ich miesiące. Jako amplitudę opisową przyjmuję rozstęp `max(U) − min(U)`. Względna zmienność `CV = 100 × odchylenie standardowe U / średnia U`, z dzielnikiem 12 w wariancji i dodatnią średnią. | 12 stanów. Trend i jednorazowy skok też zwiększają te miary. Do stwierdzenia sezonowości potrzeba powtarzalności między latami. |
| Jak duża jest różnica sezonów? | Średnia VI–VIII minus średnia XII, I, II tego samego roku kalendarzowego. Do badania ciągłej zimy połączę XII poprzedniego roku z I–II. Odchylenie grudnia to `100 × (U₁₂ / średnia U − 1)`. | Agregaty miesięczne. Nie korzystam ze stycznia następnego roku. |
| Ile przerw trwa długo? | Propozycja robocza to ciągła przerwa co najmniej 12 lub 24 miesiące na dzień obserwacji. Potrzebuję daty początku bieżącego zawieszenia oraz potwierdzenia ciągłości. | Dane jednostkowe albo gotowa tablica stażu zawieszenia. Sam stan S nie wystarcza. |
| Ile osób regularnie wraca? | Przykładowo co najmniej jeden pełny cykl zawieszenie–wznowienie w podobnych miesiącach w trzech kolejnych latach. Osobno oznaczyłbym obserwacje ucięte na początku lub końcu historii. | Pełna historia na stałym identyfikatorze albo gotowy agregat policzony przez instytucję. Zmiana S jest wynikiem netto wielu zdarzeń. |

## 5. CEIDG

**Czy mogę dzisiaj odtworzyć wszystkie zawieszenia i wznowienia od 2012 r.?** Nie potwierdziłem takiej możliwości w publicznym eksporcie ani API v3. Dwa identyczne dzisiejsze wpisy z tą samą datą ostatniego wznowienia mogą mieć zupełnie inną liczbę przerw w poprzednich latach. Brakuje też historycznych adresów i przeważającego PKD na każdą datę.

| Źródło MRiT | Poziom, okres, sposób dostępu | Przydatność i nakład |
|---|---|---|
| [Hurtownia Danych Biznes.gov.pl i CEIDG](https://dane.biznes.gov.pl/), [zbiór 646](https://api.dane.gov.pl/1.4/datasets/646), [zasób 41180](https://api.dane.gov.pl/1.4/resources/41180) | Wpisy przedsiębiorców w CEIDG, bieżące paczki według województwa, adres i PKD, gdy podane. Konto Biznes.gov.pl, dostęp bezpłatny. Aktualizacja dzienna. [Instrukcja](https://api.dane.gov.pl/media/resources/20220906/Instrukcja_uzytkownika_Hurtowni_danych.pdf#page=11) opisuje stan poprzedniego dnia i zwykle 7 dni przechowywania plików, zależnie od raportu. | Najtańsza droga do własnych przekrojów od teraz. Pobranie jednej edycji to rząd godzin z kontrolą plików. Uzgodnienie statusów, niejednoznacznych adresów i TERYT wymaga osobnego etapu. Nie potwierdziłem katalogu migawek 2012–2025. |
| [API HD v3, dokumentacja](https://akademia.biznes.gov.pl/hurtownia-danych-instrukcje-i-dokumentacja/), [pakiet v1.4](https://pliki.biznes.gov.pl/akademia/20260422/Dokumentacja_dla_integratorow_API_HD_v3.7z) | Po uzyskaniu dostępu, token JWT. `/firmy` filtruje m.in. po dacie rozpoczęcia. `/firma` zwraca status, adresy, PKD, pola `dataZawieszenia` i `dataWznowienia`. `/zmiana` podaje identyfikatory zmienionych wpisów, zalecane okno do 5 dni. `/raporty` oraz `/raport/{id}` służą do paczek. | Dane jednostkowe w skali kraju. Daty nie są listą wszystkich przedziałów statusu. Filtr startu nie odtwarza stanu na dzień. Wysoki koszt pełnego odczytu. Do weryfikacji próby lub dalszej obserwacji zmian. |
| [dane.gov.pl, zbiór 745](https://api.dane.gov.pl/1.4/datasets/745), [arkusz I 2024](https://api.dane.gov.pl/media/resources/20240202/Wnioski_z%C5%82o%C5%BCone_w_CEIDG_w_podziale_na_rodzaj_i_p%C5%82e%C4%87_2024-01.xlsx) | Miesięczne pliki zbiorcze o wnioskach, w katalogu m.in. 2017, 2020–2025. W arkuszu są daty, płeć, zawieszenie i wznowienie. [Zbiór 1654](https://api.dane.gov.pl/1.4/datasets/1654) opisuje aktywne działalności według województw, zasób z 2019 r. | Niski koszt pobrania. Ogólnopolskie wnioski i regionalne zestawienia nie dają statusu osób w gminie. Dzień złożenia i data skutku mogą się różnić. Nie zakładam pełnej ciągłości lat. |

### Co wnosi wcześniejsza próba techniczna

Z wcześniejszego rozpoznania CEIDG w projekcie Manager wykorzystałem wyłącznie wyniki kontroli technicznej z listopada 2026 r. W 17 paczkach terytorialnych (16 województw i brak województwa) odnotowano 3 583 044 wiersze. W próbie były wpisy aktywne, zawieszone oraz dotyczące działalności wyłącznie w spółce. Nie stwierdzono tam pełnego pokrycia wykreślonych ani identyfikatora UUID wpisu. W paczce bez województwa 735 042 z 735 051 wierszy nie miało gminy. Samo odrzucenie takich wierszy może obciążyć wyniki. Nazwa gminy nie wystarczy do połączenia, a miejsce wykonywania działalności nie musi pokrywać się z miejscem zamieszkania. Nie przenoszę danych firm.

Dla ilustracji skali pełnej listy API, przy około 6,36 mln pozycji w licznikach obejmujących różne statusy, strona 25 daje około 254 400 zapytań. Szczegóły w sprawdzonych paczkach po 5 dałyby **kolejne** 1 272 000. Przy limicie dokumentacji 1000 żądań na 60 minut daje to teoretycznie ok. 10,6 i 53 dób ciągłej pracy, przy jednym wywołaniu co 10 s ok. 29,5 i 147,2 doby. To inny zakres niż raport zbiorczy. Nakładanie się stron, zmiany rejestru podczas pobierania i powtórzenia ograniczają kompletność. Są to scenariusze kosztu, nie gwarantowane wielkości stron ani czasy.

**Warunki i historia.** W metadanych 646 i 745 figuruje [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl) oraz wymóg czasu pozyskania. Przy dalszym użyciu podam źródło, datę, licencję i zakres zmian. Dla każdej paczki i osobnego kanału sprawdzę warunki udostępnienia oraz ochronę danych osobowych. [Art. 47 i 49 ustawy o CEIDG](https://eli.gov.pl/api/acts/DU/2026/30/text/O/D20260030.pdf#page=21) mają znaczenie dla uzgodnień innego sposobu dostępu i usuwania danych sprzed wykreślenia po 10 latach. Nie zakładam bezterminowej dostępności historii. Zachowana migawka odpowie o statusie widocznym danego dnia. Do odtworzenia stanu po korektach potrzebne są wersje z datą skutku i datą pozyskania. Same okresowe kopie mogą pominąć krótki cykl między odczytami.

## 6. ZUS

**Trzy różne pomiary.** Zgłoszenie mówi, z jakiego tytułu osoba figuruje w ubezpieczeniu. Obowiązek i wysokość należnej składki zależą od przepisów, okresu i zbiegu tytułów. Zapłatę za konkretny okres potwierdziłyby dane o rozliczeniu wpłaty. Wpłata może dotyczyć wcześniejszej należności. Z żadnej z tych informacji nie wyliczę przychodu przedsiębiorcy. Płatnik może zgłaszać wiele osób, a jedna osoba mieć kilka tytułów.

| Potrzebny przekrój | Co mogę sprawdzić w ZUS | Ograniczenie dla gminy |
|---|---|---|
| Zdrowotne z działalności | [Portal Statystyczny ZUS, zdrowotne](https://psz.zus.pl/kategorie/ubezpieczeni/ubezpieczenie-zdrowotne), m.in. plik miesięczny za 2024 r., [powiaty w 2019 r.](https://api.dane.gov.pl/1.4/datasets/1902), [arkusz II kw. 2023](https://api.dane.gov.pl/media/resources/20240229/Ubezpieczeni_ubez_zdrowotne_wg_woj._II_kw_2023.xlsx). | Tabela terytorialna obejmuje ogół ubezpieczonych. Potrzebuję jednoczesnego filtra tytułu działalności, gminy i dnia. |
| Emerytalne i rentowe z działalności | [Portal ZUS](https://psz.zus.pl/kategorie/ubezpieczeni/ubezpieczenia-emerytalne-i-rentowe), [2019](https://api.dane.gov.pl/1.4/datasets/1896), [zbiór 3637](https://api.dane.gov.pl/1.4/datasets/3637) z kwartalnymi stanami 2021–2023. [Tytuły w kraju](https://api.dane.gov.pl/media/resources/20240229/Ubezpieczeni_ubez_emer_rentowe_wg_tyt_ubezp._IV_kw._2023.xlsx) i [powiaty](https://api.dane.gov.pl/media/resources/20240229/Ubezpieczeni_ubez_emer_rentowe_wg_woj._II_kw_2023.xlsx) to osobne tablice. | Szeroka grupa obejmuje też współpracujących. Emerytalne i rentowe to dwa ubezpieczenia społeczne. Nie sumuję rodzajów ubezpieczeń ani nie rozdzielam krajowych proporcji na gminy. |
| Ulga na start | Od 2018 r., m.in. kod 05 40. [ZUS o uldze i preferencjach](https://www.zus.pl/-/ulga-na-start-preferencyjna-podstawa-dzialalnosc-nieewidencjonowana-jakie-sa-warunki-uprawnienia-i-skutk-1). Co do zasady pozostaje zgłoszenie zdrowotne, bez społecznych z tej działalności. | Liczba wyłącznie w społecznych pomija tę grupę. Porównanie łącznych liczb ubezpieczonych nie wyodrębnia korzystających z ulgi. |
| Zasady ogólne, preferencje, mała działalność | W krajowym arkuszu tytułów odrębne podgrupy podstawy 60% przeciętnego wynagrodzenia, 30% minimalnego oraz małej działalności. Przykładowe początki [kodów ZUS](https://psz.zus.pl/documents/10182/167567/Ogolne_dok_ubezp.pdf/62e208ac-6655-4a81-bed3-e59298aef6a4#page=83) odpowiednio 05 10/12, 05 70/72, 05 90/92. | Kody trzeba ustalać dla rocznika. [Mały ZUS Plus od lutego 2020](https://www.zus.pl/-/-maly-zus-plus-od-1-lutego-2020-r-wyjasnienia-z-przykladami) ma poprzednika. Kategorie podstawy wymiaru nie dowodzą ani „połowy ZUS”, ani terminowej wpłaty. |
| Działalność i zatrudnienie | [ZUS o zbiegu tytułów](https://www.zus.pl/en/pracujacy/system-ubezpieczen-spolecznych-w-polsce/zbieg-tytulow-do-ubezpieczen-spolecznych). Potrzebna liczba różnych osób z równoczesnymi tytułami w tym samym dniu. | Etat może zmienić obowiązek społecznych z działalności. Dwa osobne zestawienia nie dają liczby osób w części wspólnej. |

Sprawdziłem także starsze zasoby [2013](https://api.dane.gov.pl/1.4/datasets/208)–[2016](https://api.dane.gov.pl/1.4/datasets/466), [rocznik ZUS 2021–2023](https://www.zus.pl/documents/10182/167642/0600_25%2BRocznik%2Bstatystyczny%2B2021_2023.pdf/dbae306d-f987-0359-ed4d-80a4bca948bf?t=1776337313152) oraz [3636 o płatnikach](https://api.dane.gov.pl/1.4/datasets/3636). W publicznych zestawieniach nie potwierdziłem pełnej kombinacji **gmina × miesiąc × tytuł działalności × ulga lub zbieg** w latach 2012–2025 ani zestawienia wpłat tej populacji. Koszt sprawdzenia gotowego arkusza jest niski. Uzyskanie porównywalnego szeregu wymagałoby ustalenia zakresu z ZUS. Nie łączę liczb ZUS z R przez odejmowanie.

**Możliwy wniosek edukacyjny.** [BIP ZUS opisuje dostęp do informacji](https://bip.zus.pl/pl/obsluga-klienta/ogolne-zasady-zalatwiania-spraw/dostep-do-informacji-publicznej) oraz [ponowne wykorzystanie](https://bip.zus.pl/pl/obsluga-klienta/ogolne-zasady-zalatwiania-spraw/ponowne-wykorzystywanie-informacji-sektora-publicznego). Najpierw zapytałbym o istniejący agregat dla ośmiu gmin za 2024 r. według miejsca zamieszkania, na końce miesięcy. Poprosiłbym o liczby unikalnych osób bez współpracujących, osobne grupy tytułów, znaczenie braków, zasady utajnienia, wersję kodów i datę aktualizacji. Alternatywą są powiaty i końce kwartałów. Cel edukacyjny nie gwarantuje przygotowania nowego przekroju. Możliwe są ograniczenia i koszt przygotowania. **Nie wysłałem wniosku.**

## 7. Turystyka i mieszkalnictwo

Sprawdziłem konkretne odpowiedzi API BDL, bo sam opis poziomu terytorialnego całej podgrupy może wprowadzić w błąd. [Poziom 6](https://bdl.stat.gov.pl/api/v1/levels?page-size=100) obejmuje także części gmin, poziom 5 to powiat, a 3 to region statystyczny, którego nie zawsze można utożsamić z województwem. Koszt dotyczy rozpoznania i połączenia istniejących agregatów.

| Zasób GUS i zmienne | Pomiar i pokrycie | Zalecenie |
|---|---|---|
| [P3186](https://bdl.stat.gov.pl/api/v1/subjects/P3186), [289548 obiekty](https://bdl.stat.gov.pl/api/v1/variables/289548), [289506 miejsca](https://bdl.stat.gov.pl/api/v1/variables/289506), całoroczne 289527 i 289485 | Stan na 31 VII, gminy 2012–2025. KT-1 obejmuje obiekty z co najmniej 10 miejscami. | Niski koszt. Najlepszy prosty opis pojemności bazy. Miejsca na 1000 mieszkańców nie mierzą liczby gości. |
| [P2017](https://bdl.stat.gov.pl/api/v1/subjects/P2017), [40909 korzystający](https://bdl.stat.gov.pl/api/v1/variables/40909), [40921 udzielone noclegi](https://bdl.stat.gov.pl/api/v1/variables/40921) | Sumy roczne KT-1. W badanym okresie gminy do 2014 r. Od 2015 r. GUS ograniczył zejście terytorialne z powodu tajemnicy statystycznej. W zależności od kategorii są powiaty, podregiony lub województwa. | Niski koszt jako kontekst powiatowy do 2025 r. Turyści korzystający z obiektów mogą być policzeni w kilku miejscach. Liczba noclegów zależy też od długości pobytu. |
| [P3350 · 399257](https://bdl.stat.gov.pl/api/v1/variables/399257), [P2396 · 60298](https://bdl.stat.gov.pl/api/v1/variables/60298) | Wykorzystanie miejsc w % i noclegi na 1000 ludności, rocznie na poziomie powiatu w latach 2012–2025. Obłożenie odnosi się do dostępnych miejsc i okresów działania obiektów. | Niski koszt. Nie dzielę noclegów przez lipcową liczbę miejsc razy 365. Nie przypisuję ruchu całego powiatu każdej jego gminie. |
| [P2882](https://bdl.stat.gov.pl/api/v1/subjects/P2882), przykładowy styczeń 201925, 201916, 201922 | Korzystający, noclegi i obłożenie według miesięcy, 2012–2025, poziom regionów. [P4625](https://bdl.stat.gov.pl/api/v1/subjects/P4625) 1752741 obejmuje obszary nadmorskie od 2020 r. na poziomie regionalnym. | Średni koszt. Do porównań profilu miesięcznego regionu. Nie da się nim oddzielić sąsiednich gmin. |
| [GUS, gminy nadmorskie, VII–VIII 2024](https://stat.gov.pl/files/gfx/portalinformacyjny/pl/defaultaktualnosci/5494/12/8/1/turystyczne_obiekty_noclegowe_na_obszarach_nadmorskich_w_lipcu_i_sierpniu_2024_r.pdf#page=7) | Sezonowe zestawienie dla wybranych gmin, m.in. Rewal i Łeba. To wyjątek od ograniczeń powszechnego szeregu gminnego. | Niski koszt ręcznego sprawdzenia. Przydatne do prezentacji. Brakuje analogicznego pełnego kalendarza dla wszystkich gmin. |
| [P4249](https://bdl.stat.gov.pl/api/v1/subjects/P4249) 1644316–1644318 | KT-2, obiekty poniżej 10 miejsc. Miejsca w lipcu, roczni korzystający i noclegi, 2019–2025, region. [Metodologia GUS](https://stat.gov.pl/files/gfx/portalinformacyjny/pl/defaultaktualnosci/5494/15/1/1/zeszyt_metodologiczny_statystyka_turystycznej_bazy_noclegowej.pdf#page=4) opisuje badanie reprezentacyjne. | Niski koszt w regionie. Nie uzyskam stąd liczby domów wynajmujących pokoje w konkretnej gminie. |
| [P2909 · 196565](https://bdl.stat.gov.pl/api/v1/subjects/P2909) oraz [NSP 2021 P4396](https://bdl.stat.gov.pl/api/v1/subjects/P4396) 1723984 i 1723985 | W gminach co roku 2012–2025 budynki z przynajmniej jednym mieszkaniem, również niemieszkalne. W spisie zamieszkane budynki mieszkalne z jednym lub dwoma mieszkaniami według powiatu. | Niski koszt przybliżenia, wysoki koszt dokładnej rekonstrukcji. Nie potwierdziłem porównywalnego rocznego zasobu **domów jednorodzinnych** dla gmin. Oddania do użytkowania opisują przyrost, nie zasób. |
| [NSP 2021 P4287](https://bdl.stat.gov.pl/api/v1/subjects/P4287) 1652549 ogółem, 1652550–1652554 kolejno 1, 2, 3, 4, 5+ osób | Gminy na 31 III 2021, [koncepcja mieszkaniowa](https://stat.gov.pl/files/gfx/portalinformacyjny/pl/defaultaktualnosci/6582/1/1/1/kompendium_wiedzy_o_spisach_powszechnych_rundy_2020-2021.pdf#page=92). Osoby w jednym mieszkaniu tworzą gospodarstwo według przyjętej definicji. | Niski koszt jednego przekroju. Nie jest to seria roczna ani powiązanie wpisów z rodzinami. Do prognozy dopiero po dacie publikacji. |

**Kontrola kompletności.** Z odpowiedzi [API dla miejsc, 2024](https://bdl.stat.gov.pl/api/v1/data/by-variable/289506?year=2024&unit-level=6&page-size=100&page=0) oraz analogicznych zapytań o obiekty i gospodarstwa pobrałem kolejne strony. Z 12-znakowego identyfikatora BDL w tych odpowiedziach połączyłem znaki 3–4 i ostatnie 5. Sprawdziłem unikalność i nazwy na liście całych gmin z właściwego roku. Nie przenoszę tej reguły na inne systemy identyfikacji.

- Dla obiektów i miejsc w 2024 r. z 3918 wierszy każdej zmiennej dopasowałem 2477 gmin. W obu seriach 1549 gmin ma dodatnią wartość, 928 ma zero z atrybutem 0. Nie dowodzi to braku kwater poniżej progu KT-1. Przykład z Krynicy Morskiej to **67 obiektów i 4908 miejsc**, przy 231 osobach w sekcji I w panelu. Obiekt, miejsce i osoba to trzy jednostki. Sekcja I obejmuje też gastronomię.
- Dla 40909 i 40921 zapytanie gminne zwróciło po 3714 rekordów w 2014 r. (wraz z częściami), po zero w 2015 i 2024 r. [Powiaty w 2024 r.](https://bdl.stat.gov.pl/api/v1/data/by-variable/40921?year=2024&unit-level=5&page-size=100&page=0) dały po 380 wierszy. Dla noclegów 357 miało atrybut 1, jeden atrybut 0 i 22 atrybut 91. [Słownik atrybutów](https://bdl.stat.gov.pl/api/v1/attributes?page-size=100) oznacza 91 symbolem „x”. Obejmuje m.in. brak informacji i tajemnicę. Takich zer technicznych nie traktuję jako zaobserwowanego braku noclegów.
- W [opisie BDL](https://bdl.stat.gov.pl/BDL/dane/podgrup/temat/18/383/3350) GUS wskazuje utajnienie wykorzystania przy mniej niż trzech jednostkach. Od 2016 r. w KT-1 występuje imputacja dla części brakujących odpowiedzi. Porównania w czasie wymagają kontroli tej zmiany.
- W [1652550 dla NSP 2021](https://bdl.stat.gov.pl/api/v1/data/by-variable/1652550?year=2021&unit-level=6&page-size=100&page=0) dopasowałem 2477 z 2477 gmin, wszystkie z atrybutem 1. Nie sprawdzałem kompletu komórek każdej kategorii i każdego roku. Nie przenoszę wyniku spisu na rok 2024.

## 8. Co to zmienia w projekcie

| Etap | Jak będę czytał wynik |
|---|---|
| 01 · Populacja | Liczba wpisanych na 1000 mieszkańców opisuje nasycenie rejestrowe. Licznik może obejmować wieloletnie przerwy. Mianownik nie obejmuje wszystkich klientów. |
| 02 · Branże | Udział sekcji I opisuje przeważającą branżę wpisanych. Nie znam rozkładu zawieszeń po sekcjach w gminie. Proporcjonalne rozdzielenie S założyłoby wynik, który chcę zbadać. |
| 03 · Dynamika | Duża zmiana U może współistnieć z małą zmianą R. Rotacja wpisów pomija powtarzalne przerwy. Nie utożsamiam wyrejestrowań z zamknięciem na zimę. |
| 05 · Koncentracja i specjalizacja | HHI, CR3 i LQ dotyczą struktury rejestrowej. Z samego S ogółem nie ustalę, czy koncentracja wśród niezawieszonych jest większa czy mniejsza. |
| 06 · Zależności | Model opisuje liczbę wpisanych na 1000 mieszkańców. Brak ruchu odwiedzających w danych i mały mianownik mogą być ważne. Nie mam dowodu przyczynowego. |
| 07 · Segmentacja | A grupuje według struktury wpisów, B według ich dynamiki, C według otoczenia. Nie zmieniam nazw ani przypisań. Status rejestrowy i sezonowość byłyby oddzielnym opisem segmentów. |
| P002 | Liczba nowych rejestracji w następnym roku nie obejmuje samych wznowień. Dla biura rachunkowego to ograniczenie przy szacowaniu popytu na obsługę po przerwie. |
| P001 i P003 | Zmiana R oraz ryzyko spadku R nie mierzą odpowiednio zmiany i ryzyka spadku U. Zastąpienie celu przez U zmieniłoby pytanie i skróciło historię. |

### Co oznacza błąd w A3

W porównaniu segmentów gospodarczych regresja z 06 zaniżyła wynik we wszystkich 41 gminach A3 przy walidacji na odłożonych powiatach. MAE wynosi 78,06 wpisu na tysiąc mieszkańców, a po pominięciu czterech wskazanych gmin nadal 62,16. Skrajne przypadki nie wyczerpują problemu.

W Krynicy Morskiej po zmianie definicji na grudniowe U dostałbym 158,17 na tysiąc zamiast 346,59. Nie wiadomo, ilu z 218 zawieszonych było w sekcji I. Nawet przy 231 wpisach w tej sekcji nie wolno odjąć od nich wszystkich 218. **Nie jest to poprawa modelu.** Zmieniłem wielkość, którą opisuję. Nie porównuję nowej miary z predykcją dla starej. Dane wspierają hipotezę sezonowej zmienności statusów, ale nie rozstrzygają, ile błędu wynika z zawieszeń, obsługi przyjezdnych, lokalizacji działalności, wielkości populacji czy innych cech.

W ewentualnym późniejszym porównaniu zachowam ten sam cel i te same powiaty walidacyjne. Najpierw rozważyłbym niezależnie mierzoną pojemność bazy noclegowej. Udział sekcji I i udział S wykorzystują R w mianowniku, a U zawiera R wprost. Przy objaśnianiu współczesnego R na mieszkańca trzeba wykluczyć mechaniczne ujawnianie wyniku. Ponowne dopasowanie klastrów tylko na treningu samo nie rozwiąże tego problemu. Dla prognoz użyję wyłącznie stanów opublikowanych przed decyzją, z kontrolą rewizji, rocznika TERYT oraz daty dostępności każdej cechy. Nie wykorzystam etykiet z 2024 r. w prognozie wcześniejszych lat.

Źródłem przeliczeń w częściach 1–4 i 7 jest Główny Urząd Statystyczny, REGON i BDL, dostęp 18.12.2026. Wybrałem okresy i jednostki, uzgodniłem terytoria oraz obliczyłem różnice, udziały i statystyki. Przy dalszym użyciu zachowam [warunki GUS](https://bip.stat.gov.pl/kontakt/ponowne-wykorzystywanie-informacji-sektora-publicznego/) oraz [metrykę wydania BDL](../01_GUS_BDL/README.md).
