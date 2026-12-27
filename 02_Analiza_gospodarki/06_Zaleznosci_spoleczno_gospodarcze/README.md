# 06. Zależności społeczno-gospodarcze

[Mapa analizy gospodarki](../README.md) · [Analiza JDG](01_JDG/README.md) · Zakres **podstawowy**

Badam, czy wartości dwóch cech zmieniają się razem i czy związek pozostaje widoczny po podziale na porównywalne grupy. Pozwala to odróżnić prawidłowości wspólne dla wielu gmin od efektu ich wielkości lub struktury. Wyniki mogą podpowiedzieć, które uwarunkowania warto uwzględnić w diagnozie lokalnej.

## Pytania i hipotezy do sprawdzenia

| Pytanie | Przykładowa hipoteza |
|---|---|
| Jak przedsiębiorczość współwystępuje ze strukturą wieku? | Gminy o większym udziale ludności w wieku produkcyjnym mają więcej przedsiębiorców na 1000 mieszkańców. |
| Czy siła związku z dochodami zależy od rodzaju gminy? | Związek jest słabszy po oddzielnym rozpatrzeniu gmin miejskich i wiejskich. |

## Jak czytam wynik

Na wykresie rozrzutu sprawdzam kształt zależności i punkty skrajne. Korelacja Pearsona opisuje kierunek oraz siłę zależności liniowej. Korelacja rang Spearmana porównuje uporządkowanie gmin i pomaga przy zależności monotonicznej, także zakrzywionej. Wynik bliski zeru może ukrywać związek nieliniowy.

Prosta regresja może opisać przeciętną różnicę między gminami.

**Rozszerzenie.** W [modelach opisowych](01_JDG/notebooks/03_Modele_opisowe.ipynb) porównałem regresję z płytkim drzewem. Drzewo podzieliło gminy według kilku warunków i przypisało im średnie z grup treningowych. Taki opis pomaga formułować hipotezy, a sam w sobie nie rozstrzyga kierunku wpływu. Wspólny mianownik dwóch wskaźników może dodatkowo wytworzyć pozorną zależność.

W przyszłości dane o dojazdach do pracy pozwoliłyby sprawdzić, czy sytuacja na lokalnym rynku pracy zależy również od sąsiednich ośrodków.
