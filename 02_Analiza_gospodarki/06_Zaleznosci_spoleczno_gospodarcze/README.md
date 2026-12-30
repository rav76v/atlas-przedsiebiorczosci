# 06. Zależności społeczno-gospodarcze

[Analiza gospodarki](../README.md) · [Analiza JDG i notebooki](01_JDG/README.md) · [Wskaźniki i wzory](01_JDG/CECHY.md)

W gminach, w których mieszka więcej osób bezrobotnych, zwykle znajdziemy też więcej przedsiębiorców. Czy to znaczy, że wyższemu bezrobociu towarzyszy większa przedsiębiorczość?

Wystarczy zmienić sposób porównania tych samych 2477 gmin, żeby zobaczyć, jak duże znaczenie ma liczba mieszkańców.

| Co porównujemy w 2024 r. | Korelacja rang Spearmana |
|---|---:|
| Liczbę zarejestrowanych bezrobotnych i liczbę przedsiębiorców | +0,675 |
| Bezrobotnych na 100 osób w wieku produkcyjnym i przedsiębiorców na 1000 mieszkańców | −0,363 |

Duże miasto może mieć więcej osób w obu grupach po prostu dlatego, że jest duże. Po przeliczeniu na odpowiednie grupy ludności widzimy już inną zależność. Z tych danych nie dowiemy się, ilu bezrobotnych założyło działalność.

## Co jeszcze sprawdzamy

W poprzednich częściach poznaliśmy liczbę przedsiębiorców, strukturę branżową i zmiany w czasie. Tutaj zestawiamy te wyniki z demografią, rynkiem pracy, migracjami i finansami samorządów.

| Przypuszczenie | Co pokazały dane z 2024 r. |
|---|---|
| Im większy udział mieszkańców w wieku produkcyjnym, tym więcej JDG na 1000 mieszkańców. | Dla wszystkich gmin zależność była bliska zeru (ρ = −0,017). Wśród gmin wiejskich była dodatnia (ρ = +0,226). |
| Związek przedsiębiorczości z dochodami własnymi gminy na mieszkańca słabnie, gdy osobno porównamy gminy tego samego rodzaju. | Dla wszystkich gmin ρ wyniosło +0,558. W obrębie każdego z trzech rodzajów gmin wynik był niższy, od +0,437 do +0,512. |

To porównania gmin. Sama korelacja nie pozwala ustalić, czy większe dochody gminy sprzyjają przedsiębiorczości, czy przedsiębiorcy przyczyniają się do wzrostu tych dochodów. Obie wielkości mogą też zależeć od innych warunków lokalnych.

## Trzy zastosowania uczenia maszynowego w Atlasie

Pierwsze modele ML pojawiają się już w [trzecim notebooku tej analizy](01_JDG/notebooks/03_Modele_opisowe.ipynb). Wcześniejsze zestawienia, wskaźniki i korelacje pomagają zdecydować, jakie cechy warto w nich sprawdzić.

| Cel | Czego chcemy się dowiedzieć | Metoda |
|---|---|---|
| **06. Opis zależności** | Jak dobrze na podstawie cech gminy z 2024 r. można oszacować liczbę JDG na 1000 mieszkańców w tym samym roku? | Uczenie nadzorowane. Regresja liniowa i drzewo regresyjne. |
| [07. Odkrywanie podobieństw](../07_Segmentacja_gospodarcza/01_JDG/README.md) | Które gminy są podobne pod względem branż, dynamiki lub otoczenia społeczno-gospodarczego? | Uczenie nienadzorowane. K-Means i metoda Warda. PCA pomaga pokazać dane w mniejszej liczbie wymiarów. |
| [03. Problemy biznesowe](../../03_Problemy_biznesowe/README.md) | O ile zmieni się liczba JDG, ile będzie nowych rejestracji i gdzie może wystąpić spadek? | Uczenie nadzorowane. Regresja w P001 i P002 oraz klasyfikacja binarna w P003. |

W części 06 odkładamy do walidacji całe powiaty. W problemach biznesowych przesuwamy się w czasie i sprawdzamy prognozy w późniejszych latach. Ten sam rodzaj modelu może więc służyć do odpowiedzi na dwa różne pytania.

## Co dała analiza błędów

Regresja wieloraka wypadła najlepiej w tym porównaniu, a mimo to wyraźnie zaniżyła wyniki m.in. dla Rewala, Krynicy Morskiej, Łeby i Jastarni. W [porównaniu segmentów](../07_Segmentacja_gospodarcza/01_JDG/notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb) sprawdzamy, czy te cztery gminy to pojedyncze wyjątki, czy część szerszej prawidłowości.
