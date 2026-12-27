# 07. Segmentacja gospodarcza

[Mapa analizy gospodarki](../README.md) · [Analiza JDG i odtworzenie](01_JDG/README.md) · Zakres **podstawowy, wykonany**

Segmentacja łączy gminy o podobnych właściwościach. Szukam użytecznych punktów odniesienia dla samorządów i osób badających lokalne gospodarki. Sprawdzam osobno trzy pytania, ponieważ podobna struktura usług może towarzyszyć różnej dynamice rozwoju.

| Pytanie | Gdzie szukam odpowiedzi |
|---|---|
| Które branże nadają gminom wspólny profil? | [A. Udziały 19 grup PKD, K-Means i Ward](01_JDG/notebooks/01_Segmentacja_branzowa.ipynb) |
| Które gminy rosną podobnie, ale różnią się stabilnością? | [B. Tempo, wahania i rotacja](01_JDG/notebooks/02_Segmentacja_rozwojowa.ipynb) |
| Czy podobne otoczenie ujawnia różnice w przedsiębiorczości? | [C. Demografia, rynek pracy i budżet](01_JDG/notebooks/03_Segmentacja_spoleczno_gospodarcza.ipynb) |
| Jak znaleźć pięć podobnych gmin i rozpoznać problemy modelu? | [Porównanie z 06, sąsiedzi i odtworzenie historyczne](01_JDG/notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb) |

**Hipotezy z planu.** Przejście z dwóch do trzech grup A pozwoliło opisać osobno mały profil zakwaterowania i gastronomii. Zgodność K-Means i Warda nie rośnie jednak systematycznie wraz z udziałem największej branży. W skrajnych ćwiartkach udziału lidera wynosi 96,3% i 94,7%, a w dwóch środkowych 76,1% i 68,4%.

**Granice interpretacji.** Numer grupy nie określa pozycji w rankingu. Obserwacje blisko granicy mogą zmienić przypisanie po zmianie metody lub próby. Grupy pomagają stawiać pytania o podobieństwo. Nie ustalają przyczyn różnic. W przyszłości można ocenić trwałość profili w kolejnych oknach. Łączna segmentacja wielowymiarowa pozostaje pomysłem.
