# Wydania danych dla odbiorców

Katalog przewiduję na opis i przygotowanie zbiorów przekazywanych do dalszej pracy, np. tabeli dla kilku badań. Nie utworzyłem jeszcze żadnego takiego wydania.

Przy eksporcie podam odbiorcę, jednostkę obserwacji, okres, zastosowane filtry, wersje źródeł i sposób odtworzenia pliku. Dodam słownik pól, liczbę wierszy, sumę kontrolną oraz warunki dalszego wykorzystania. Pozwoli to sprawdzić, czy dwie osoby analizują tę samą wersję.

Oryginalne eksporty GUS i referencyjny panel `bdl-v1` pozostają w [katalogu źródła](../01_GUS_BDL/README.md). Nie tworzę tutaj drugiej kopii panelu.

Przykładowy odbiorca chce porównać gminy z dwóch roczników. Przygotowałbym CSV z kodem TERYT jako tekstem, definicją braków i datą dostępności każdego pomiaru. Po ponownym odczycie sprawdziłbym wiodące zera, unikalność par gmina–rok oraz zgodność liczników i mianowników z [danymi po integracji](../integracja/README.md).
