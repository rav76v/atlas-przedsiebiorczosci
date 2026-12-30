-- Definicja tabeli dla wydania bdl-v1. Jeden wiersz opisuje gminę w jednym roku.
-- Zachowujemy nazwy i kolejność 86 kolumn z panel.csv, bo przy imporcie
-- PostgreSQL porównuje nagłówek pliku z definicją tabeli (HEADER MATCH).
--
-- Ten plik tworzy pustą tabelę. Skrypt import_gus.py wczytuje do niej dane
-- i porównuje wynik z CSV. O tym, czy tabela pozostanie w bazie po zakończeniu
-- operacji, decyduje sposób uruchomienia importu.
CREATE TABLE gus_bdl_v1 (
    -- Kody zapisujemy jako tekst, aby np. 0201011 zachował początkowe zero.
    -- Ostatnia cyfra oznacza gminę miejską (1), wiejską (2) lub miejsko-wiejską (3).
    teryt text NOT NULL CHECK (teryt ~ '^[0-9]{6}[123]$'),
    rok smallint NOT NULL CHECK (rok BETWEEN 2012 AND 2025),
    gmina text NOT NULL,
    -- CHECK odrzuci wiersz, jeśli kod województwa lub powiatu
    -- będzie się różnić od odpowiedniego początku kodu gminy.
    woj_kod text NOT NULL CHECK (woj_kod = left(teryt, 2)),
    wojewodztwo text NOT NULL,
    powiat_kod text NOT NULL CHECK (powiat_kod = left(teryt, 4)),
    powiat text NOT NULL,
    rodzaj text NOT NULL CHECK (rodzaj IN ('miejska', 'wiejska', 'miejsko-wiejska')),

    -- Stan rejestrowy na koniec roku obejmuje również działalności zawieszone.
    -- Rejestracje i wyrejestrowania liczymy w ciągu całego roku.
    przedsiebiorcy integer NOT NULL,
    rejestracje integer NOT NULL,
    wyrejestrowania integer NOT NULL,

    -- Stan w 19 grupach PKD. W zapytaniach zachowujemy cudzysłowy,
    -- bo PostgreSQL zamienia niecytowane nazwy kolumn na małe litery.
    -- STU to wspólna grupa dla sekcji S, T i U.
    "stan_A" integer,
    "stan_B" integer,
    "stan_C" integer,
    "stan_D" integer,
    "stan_E" integer,
    "stan_F" integer,
    "stan_G" integer,
    "stan_H" integer,
    "stan_I" integer,
    "stan_J" integer,
    "stan_K" integer,
    "stan_L" integer,
    "stan_M" integer,
    "stan_N" integer,
    "stan_O" integer,
    "stan_P" integer,
    "stan_Q" integer,
    "stan_R" integer,
    "stan_STU" integer,

    -- Rejestracje według branż są dostępne od 2019 r.
    -- NULL oznacza brak pomiaru, a 0 oznacza, że nie było rejestracji.
    "rej_A" integer,
    "rej_B" integer,
    "rej_C" integer,
    "rej_D" integer,
    "rej_E" integer,
    "rej_F" integer,
    "rej_G" integer,
    "rej_H" integer,
    "rej_I" integer,
    "rej_J" integer,
    "rej_K" integer,
    "rej_L" integer,
    "rej_M" integer,
    "rej_N" integer,
    "rej_O" integer,
    "rej_P" integer,
    "rej_Q" integer,
    "rej_R" integer,
    "rej_STU" integer,

    -- Wyrejestrowania w tym samym podziale branżowym, również od 2019 r.
    "wyr_A" integer,
    "wyr_B" integer,
    "wyr_C" integer,
    "wyr_D" integer,
    "wyr_E" integer,
    "wyr_F" integer,
    "wyr_G" integer,
    "wyr_H" integer,
    "wyr_I" integer,
    "wyr_J" integer,
    "wyr_K" integer,
    "wyr_L" integer,
    "wyr_M" integer,
    "wyr_N" integer,
    "wyr_O" integer,
    "wyr_P" integer,
    "wyr_Q" integer,
    "wyr_R" integer,
    "wyr_STU" integer,

    -- Ludność, trzy grupy wieku, bezrobocie, powierzchnia i zmiany demograficzne.
    ludnosc integer,
    wiek_przed integer,
    wiek_prod integer,
    wiek_po integer,
    bezrobotni integer,
    powierzchnia_ha integer,
    zameldowania integer,
    wymeldowania integer,
    saldo_migracji integer,
    przyrost_naturalny integer,

    -- Kwoty przechowujemy z dokładnością do grosza. Wynagrodzenie dotyczy
    -- całego powiatu, a trzy pozycje budżetowe odnoszą się do gminy.
    placa_powiat_zl numeric(18, 2),
    dochody_zl numeric(18, 2),
    dochody_wlasne_zl numeric(18, 2),
    wydatki_inwest_zl numeric(18, 2),

    -- Pracujący według gminy zamieszkania w grudniu. Seria zaczyna się w 2022 r.
    pracujacy_grudzien integer,

    -- Te trzy miary obliczamy przed importem. Zmiana stanu wymaga dwóch
    -- kolejnych lat pod tym samym kodem. Saldo rejestracji można obliczyć
    -- już dla pierwszego roku, bo oba przepływy dotyczą tego samego roku.
    zmiana_stanu integer,
    saldo_rejestracji integer NOT NULL,
    roznica_stan_saldo integer,

    -- Ten sam kod może wystąpić w wielu latach, ale tylko raz w danym roku.
    PRIMARY KEY (teryt, rok)
);
