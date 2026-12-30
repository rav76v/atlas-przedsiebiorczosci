# 07. Segmentacja gospodarcza gmin

[Analiza gospodarki](../README.md) · [Wyniki i metody dla JDG](01_JDG/README.md) · [Tabela segmentów](01_JDG/results/segmenty_2024.csv)

**Która gmina najbardziej przypomina Karpacz?** Jeśli interesują nas branże, na pierwszym miejscu jest Zakopane. Gdy porównamy tempo rozwoju, wahania i rotację przedsiębiorców, najbliżej będzie Radłów. Pod względem warunków społeczno-gospodarczych wygrywa Wisła.

Każda z tych odpowiedzi przyda się w innej sytuacji. Ktoś, kto chce porównać lokalny rynek usług, prawdopodobnie wybierze inne gminy niż osoba analizująca stabilność wzrostu. Dlatego przygotowałem trzy osobne segmentacje.

| Wariant | Co porównujemy | Gminy | Profile |
|---|---|---:|---:|
| [A. Struktura branżowa](01_JDG/notebooks/01_Segmentacja_branzowa.ipynb) | Udziały 19 grup PKD w 2024 r. | 2477 | 3 |
| [B. Dynamika rozwoju](01_JDG/notebooks/02_Segmentacja_rozwojowa.ipynb) | Pięć rocznych zmian w latach 2020–2024, ich zmienność i rotację | 2404 | 4 |
| [C. Otoczenie gminy](01_JDG/notebooks/03_Segmentacja_spoleczno_gospodarcza.ipynb) | Gęstość zaludnienia, wiek mieszkańców, bezrobocie, migracje i finanse w 2024 r. | 2477 | 3 |

## Jak powstają profile

W [obszarze 06](../06_Zaleznosci_spoleczno_gospodarcze/README.md) model uczył się na przykładach gmin, dla których znaliśmy wartość do oszacowania. Tutaj stosujemy **uczenie nienadzorowane**. W danych GUS nie ma kolumny z prawidłowym profilem gospodarczym gminy.

Wybieramy cechy i sposób mierzenia odległości. Algorytm K-Means grupuje gminy tak, aby w obrębie grup były do siebie możliwie podobne. Dopiero po obejrzeniu wyników nadajemy grupom nazwy. W wariancie A dodatkowo porównujemy ten podział z wynikiem hierarchicznej metody Warda.

Kod A3 oznacza profil z dużym udziałem zakwaterowania i gastronomii. Nie jest to trzecie miejsce w rankingu. Gmina leżąca blisko granicy dwóch grup może mieć bardzo podobnego sąsiada po drugiej stronie tej granicy.

## Co zyskaliśmy dzięki segmentacji

- **Branże.** Przy trzech grupach udało się wyodrębnić 41 gmin o charakterystycznym profilu A3. We wszystkich 41 regresja z obszaru 06 zaniżyła liczbę JDG na 1000 mieszkańców.
- **Rozwój.** W profilach B3 i B4 mediana średniego rocznego tempa wzrostu wyniosła odpowiednio 4,53% i 4,64%. W B3 wahania były jednak ponad dwukrotnie większe.
- **Otoczenie.** Przy tworzeniu profili C celowo pominąłem informacje o JDG. Po podziale okazało się, że gminy z C2 i C3 mają zbliżony poziom przedsiębiorczości, ale różnią się tempem wzrostu.

[Porównanie segmentów i wyszukiwarka podobnych gmin](01_JDG/notebooks/04_Porownanie_segmentow_i_podobne_gminy.ipynb) łączy te wyniki. Można tam prześledzić przykład Karpacza oraz sprawdzić, skąd wiadomo, że problem z oszacowaniem w A3 dotyczy całej grupy.

## Ograniczenia i dalszy rozwój

Grupy opisują przedsiębiorczość rejestrową. Nie znamy obrotów firm ani miejsca zamieszkania ich klientów. Samo podobieństwo gmin nie wyjaśnia przyczyn różnic między nimi.

W przyszłości warto sprawdzić, czy po przesunięciu okresu badania gminy nadal trafiają do podobnych grup. **Segmentacja D** to pomysł na wspólny podział uwzględniający wszystkie trzy obszary. Przed takim badaniem trzeba ustalić ich względne wagi, bo same branże zajmują aż 19 kolumn. W wersji 1.0 pozostają trzy odrębne podziały.
