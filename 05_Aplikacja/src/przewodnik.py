"""Krótka ścieżka edukacyjna i materiały dla prowadzącego."""

import streamlit as st
from dane import ROOT
from ui import nad, uwaga, kafel

LEKCJE = [
    ("Branże · Bolesławiec", "Czy największa branża zawsze najmocniej wyróżnia gminę?",
     "493 osoby w budownictwie, dwie w górnictwie",
     "W wiejskim Bolesławcu w 2024 r. najliczniejsze było budownictwo. Górnictwo miało najwyższe LQ. "
     "Rzadkość branży w kraju sprawia, że nawet dwie osoby mogą dać wysoki wynik. Sprawdź liczebność i udział razem.",
     "Obszar 05 · koncentracja i specjalizacja", "gmina", "0201022", None),
    ("Turystyka · Karpacz", "Czy Karpacz zawsze jest podobny do Zakopanego?",
     "Trzy sposoby liczenia podobieństwa, trzech sąsiadów",
     "W branżach najbliższe jest Zakopane, w dynamice Radłów, w otoczeniu Wisła. W 41 gminach A3 regresja "
     "opisowa z obszaru 06 zaniżyła wynik 41 razy. Popyt przyjezdnych jest hipotezą. Nie mierzę liczby turystów.",
     "Obszary 06 i 07 · porównanie segmentów 2024", "segmenty", "0206011", None),
    ("Zmiana · Turawa", "Czy las pokonał wszystkie proste reguły?",
     "15,95 dla średniej trzech zmian wobec 17,70 dla lasu",
     "To błędy MAE w teście 2025. W walidacji wygrywała ostatnia zmiana. "
     "Prosta reguła może być konkurencyjna, a wyniku jednego roku nie przenoszę na kolejne. "
     "Porównaj pojedynczy przypadek Turawy z wynikiem całego kraju.",
     "P001 · test 2025", "prognoza", "1609132", "P001"),
    ("Obsada biura · Warszawa", "Czy błąd sumy +0,07% oznacza trafne plany w miastach?",
     "Niemal trafna suma, błąd średnio o 743 rejestracje",
     "W dziesięciu największych gminach przeszacowania i niedoszacowania lasu B się znoszą. "
     "W samej Warszawie prognoza była niższa od pomiaru o 2636. "
     "Do 20 tys. mieszkańców poprawa MAE wynosiła 9,46%. To oddzielna hipoteza eksploracyjna.",
     "P002 · diagnostyka skali w teście 2025", "prognoza", "1465011", "P002"),
    ("Alarmy · Jastarnia", "Czy przy trafności 84,36% można przeoczyć każdy spadek?",
     "Zero alarmów, ale 67 trafień na liście",
     "Przy progu 0,80 las przeoczył wszystkie 381 spadków. Lista TOP 10% trafiła 67 z nich. "
     "Przy tej samej strukturze wielkości losowo oczekiwałbym 43,31. Jastarnia była 73., choć stan się nie zmienił. "
     "Lista wskazuje, od czego zacząć przegląd. Nie zmieniam progu po teście.",
     "P003 · test 2025, ranking zamrożony przed oceną", "ranking", "2211023", None),
]


def spacer(przejdz):
    nad("Wycieczka · pięć pytań o dane")
    n = st.session_state.get("krok", 0)
    temat, pytanie, tytul, tekst, zrodlo, strona, kod, p = LEKCJE[n]
    st.progress((n+1)/len(LEKCJE), text=f"{n+1} z 5  ·  {temat}")
    st.title(pytanie)
    if st.toggle("Odsłoń odpowiedź", key=f"odpowiedz{n}"):
        kafel("Wniosek", tytul, tekst)
        st.caption("Źródło · " + zrodlo)
    a, b, c = st.columns(3)
    if a.button("Wstecz", disabled=n==0, icon=":material/arrow_back:"):
        st.session_state.krok = n-1
        st.rerun()
    if b.button("Sprawdź w aplikacji", icon=":material/open_in_new:"):
        przejdz(strona, kod, **({"problem":p} if p else {}))
    if c.button("Dalej" if n < 4 else "Zakończ", type="primary", icon=":material/arrow_forward:"):
        st.session_state.krok = (n+1)%5
        if n == 4:
            przejdz("start")
        st.rerun()
    st.caption("Po obejrzeniu przykładu wróć przez „Odkrycia”. Zapamiętam numer pytania w tej sesji.")
    with st.expander("Wszystkie pytania"):
        for i, lekcja in enumerate(LEKCJE):
            if st.button(lekcja[1]):
                st.session_state.krok = i
                st.rerun()


def materialy():
    nad("Atlas Przedsiębiorczości w Polsce")
    st.title("O projekcie")
    st.write("W Atlasie porównujemy gminy pod względem przedsiębiorczości rejestrowej. Łączymy dane "
             "Banku Danych Lokalnych GUS z trzema zadaniami prognostycznymi. "
             "Wydanie bdl-v1 z 02.12.2026 jest jedną migawką, która może uwzględniać rewizje.")
    a,b,c = st.tabs(["Metoda i FAQ", "Prezentacja", "Materiały"])
    with a:
        uwaga("JDG oznacza tu osoby fizyczne prowadzące działalność według REGON, także zawieszoną. "
              "Z samej rejestracji nie wynika sprzedaż ani aktywność w każdym miesiącu.")
        st.subheader("Trzy zastosowania uczenia maszynowego")
        st.markdown(
            "1. **Opis zależności.** Regresja liniowa i drzewo regresyjne szacują liczbę JDG "
            "na 1000 mieszkańców w 2024 r. Przy ocenie odkładamy całe powiaty.\n"
            "2. **Segmentacja.** K-Means grupuje gminy bez gotowych etykiet. Dla struktury "
            "branżowej porównujemy też wynik z metodą Warda.\n"
            "3. **Prognozowanie.** W P001 i P002 przewidujemy wielkości liczbowe, "
            "a w P003 rozpoznajemy ryzyko spadku. Oceniamy prognozy na późniejszych latach."
        )
        st.caption("Litery A, B i C oznaczają w segmentacji trzy rodzaje podobieństwa. "
                   "W modelach prognostycznych oznaczają warianty zestawu cech.")
        for pytanie, tekst in [
            ("Co oznacza zawieszenie dla gminy turystycznej?",
             "W Krynicy Morskiej w lipcu 2024 r. było 409 wpisów, w tym 64 zawieszone. "
             "W grudniu odpowiednio 401 i 218. Po odjęciu zostaje 345 i 183. "
             "Zestawienie miesięcznych tablic REGON z obszaru 01 pokazuje, ile ukrywa sam stan rejestru. "
             "Nie mierzy przychodów ani powtarzalności zawieszeń tych samych osób."),
            ("Czy dane za 2024 wpływają na prognozy?",
             "W profilu oglądasz dane do 2024 r. Analiza opisowa mogła inspirować wybór cech. "
             "API korzysta wyłącznie z historii do 2023 r. "
             "Symulujemy decyzję z 31.12.2024. W P001 i P003 stan za 2024 jest dopiero składnikiem oceny."),
            ("Dlaczego te same gminy występują w kilku latach?",
             "Prognoza dotyczy znanych gmin. W kolejnych latach rośnie zakres danych treningowych. "
             "Jak model poradziłby sobie w zupełnie nowych gminach, pozostaje otwartym pytaniem."),
            ("Skąd pięć modeli?",
             "Po walidacji 2020–2023 przyjąłem do trzech modeli na zadanie w granicy 2% od najlepszego "
             "MAE lub AP. To decyzja projektowa. W każdym zadaniu główny był las B. Po treningu na "
             "24 640 parach zamrożono modele, prognozy i ranking. Test odbył się raz, bez ponownego wyboru."),
            ("Dlaczego czasami nie ma wyniku?",
             "W 41 z 2477 gmin zabrakło ciągłości TERYT. Braku pomiaru nie liczymy jako zera. "
             "Zachowany kod też może dotyczyć zmienionego obszaru. Wyniki dotyczą jednego roku."),
            ("Co oznacza ograniczenie zaślepienia?",
             "Przed oceną w dokumentacji jakości ujawnił się jeden przykład dotyczący Supraśla. "
             "Prognozy były już zamrożone. Gmina pozostała w ocenie. Szczegóły są w raporcie testu."),
            ("Czy związek między dwiema cechami oznacza przyczynę?",
             "Nie. Liczby przedsiębiorców i bezrobotnych mogą być duże w tej samej gminie choćby "
             "ze względu na liczbę mieszkańców. Porównuję także wskaźniki względne, z różnymi mianownikami.")]:
            with st.expander(pytanie):
                st.write(tekst)
    with b:
        st.subheader("Trzy przystanki w Atlasie")
        st.write("Zacznij od porównania gmin. Potem sprawdź prognozę przed odsłonięciem pomiaru "
                 "i zobacz, czym różni się miejsce w rankingu od decyzji o alarmie.")
        st.markdown("**Przykładowe wejścia do demo**\n\n"
                    "- [Karpacz i sąsiedzi](/segmenty?teryt=0206011)\n"
                    "- [Rejestracje w Turawie](/prognoza?teryt=1609132&problem=P002)\n"
                    "- [Pozycja Jastarni](/ranking?teryt=2211023)")
    with c:
        st.link_button("Bank Danych Lokalnych GUS", "https://bdl.stat.gov.pl/")
        plik_galezi = ROOT / "galaz.txt"
        main = plik_galezi.is_file() and plik_galezi.read_text(encoding="utf-8").strip() == "main"
        galaz = "main" if main else "wydanie/przygotowanie"
        st.write(f"Dokumentacja na GitHubie · **{galaz}**. Dostęp zależy od uprawnień do repozytorium.")
        st.caption("Tylko otwarcie odnośnika wymaga połączenia z GitHubem. Analizy i prognozy działają lokalnie.")
        for nazwa, plik in [
            ("Aktywność i zawieszenia", "01_Dane/00_Przeglad_zrodel/AKTYWNOSC_I_SEZONOWOSC_JDG.md"),
            ("Raport testu", "docs/WYNIKI_TESTU_KONCOWEGO_2025.md"),
            ("Notebooki oceny", "03_Problemy_biznesowe/wspolne/ocena_2025/README.md"),
            ("Analiza gospodarki", "02_Analiza_gospodarki/README.md"),
            ("Metodologia", "docs/METODOLOGIA.md")]:
            st.link_button(nazwa, f"https://github.com/rav76v/atlas-przedsiebiorczosci/blob/{galaz}/{plik}")
