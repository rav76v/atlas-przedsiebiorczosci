"""Od sum regionalnych do profilu jednej gminy i sąsiedztwa w przestrzeni cech."""

import pandas as pd
import streamlit as st
import dane
from ui import pl, nad, liczby, linie, slupki, tabela, kafel, uwaga

MIARY = {"jdg_na_1000": "JDG na 1000 mieszkańców", "przedsiebiorcy": "Przedsiębiorcy",
         "rejestracje": "Rejestracje", "wyrejestrowania": "Wyrejestrowania",
         "ludnosc": "Mieszkańcy", "hhi": "HHI", "cr3_pct": "CR3 (%)",
         "bezrobotni_na_100_prod": "Bezrobotni na 100 osób w wieku produkcyjnym",
         "migracje_na_1000": "Saldo migracji na 1000 osób"}
WYMIARY = {"A": "Struktura branżowa", "B": "Dynamika rozwoju", "C": "Otoczenie"}


def opis(t, nazwa, rok):
    w = t.loc[rok]
    st.header(f"{nazwa} · {rok}")
    liczby(("Przedsiębiorcy", pl(w.przedsiebiorcy), "osób w REGON"),
           ("Mieszkańcy", pl(w.ludnosc), "osób"),
           ("JDG na 1000", pl(w.jdg_na_1000, 1), "mieszkańców"),
           ("Saldo zdarzeń", pl(w.rejestracje - w.wyrejestrowania), "rejestracje − wyrejestrowania"))
    st.caption(f"Rejestracje {pl(w.rejestracje)}  ·  Wyrejestrowania {pl(w.wyrejestrowania)}  ·  "
               "Stan obejmuje również działalności zawieszone.")
    a, b = st.columns(2, gap="large")
    with a:
        st.subheader("Zmiana w czasie")
        pole = st.selectbox("Wskaźnik na wykresie", list(MIARY), format_func=MIARY.get)
        dane_wykresu = t.loc[:rok, [pole]].rename(columns={pole: nazwa})
        linie(dane_wykresu, MIARY[pole])
        if rok-1 in t.index:
            zmiana = w.przedsiebiorcy - t.loc[rok-1, "przedsiebiorcy"]
            st.write(f"Roczna zmiana stanu JDG wyniosła **{pl(zmiana)}**. Saldo wpisów i wykreśleń "
                     "może się różnić m.in. z powodu zmian adresów lub granic.")
        else:
            st.caption("Brakuje poprzedniego rocznika dla tej jednostki.")
    with b:
        st.subheader("Struktura branżowa")
        p = dane.branze(w)
        tryb = st.radio("Pokaż według", ["JDG", "LQ"], horizontal=True)
        if p[tryb].notna().any():
            slupki(p.nlargest(7, tryb), tryb, "Branża")
            lider = p.iloc[0]
            specjalnosc = p.nlargest(1, "LQ").iloc[0]
            st.write(f"Najwięcej osób — **{lider['Branża']}** ({pl(lider.JDG)}). "
                     f"Najwyższe LQ — **{specjalnosc['Branża']}** ({pl(specjalnosc.LQ,2)}, "
                     f"{pl(specjalnosc.JDG)} osób).")
        else:
            st.info("W tym roku nie ma pełnego profilu 19 branż.")
    with st.expander("Koncentracja, specjalizacja i wszystkie 19 grup PKD"):
        st.write(f"**HHI {pl(w.hhi,4)}** · suma kwadratów udziałów. Im bliżej 1, tym silniejsza "
                 f"koncentracja. **CR3 {pl(w.cr3_pct,2)}%** to udział trzech największych branż.")
        st.write("Dzielę przez sumę 19 sekcji. LQ porównuje udział lokalny z krajowym w tym samym "
                 "roku. LQ równe 2 oznacza dwa razy większy udział. Sprawdź również liczebność. "
                 "W Polsce jako całości LQ każdej branży wynosi 1.")
        tabela(p)
    with st.expander("Otoczenie społeczno-gospodarcze i kompletność danych"):
        liczby(("Gęstość", pl(w.gestosc_zaludnienia,1), "osób na km²"),
               ("Wiek produkcyjny", pl(w.wiek_prod_pct,1), "% mieszkańców"),
               ("Bezrobotni", pl(w.bezrobotni_na_100_prod,2), "na 100 osób w wieku produkcyjnym"),
               ("Dochody własne", pl(w.wlasne_pct,1), "% dochodów budżetu"))
        if "placa_powiat_zl" in w:
            st.write(f"Wynagrodzenie w **powiecie** — {pl(w.placa_powiat_zl,2)} zł. "
                     "Nie jest to bezpośredni pomiar w gminie.")
        st.write("Wskaźnik bezrobotnych ma inny mianownik niż stopa bezrobocia. "
                 "W agregatach liczę relacje sum. Braki pozostają puste, m.in. migracje w 2015. "
                 "Porównania ludności na przełomie 2019/2020 ogranicza zmiana metody GUS.")
        st.caption("Obszar 06 · w 2024 r. korelacja rang między JDG na 1000 mieszkańców i udziałem "
                   "osób w wieku produkcyjnym wynosiła −0,017 dla ogółu gmin i +0,226 na wsi. "
                   "Zależność może zmieniać się po podziale na grupy. Nie wynika z niej przyczyna.")
        tabela(t.loc[:rok, list(MIARY)].rename(columns=MIARY), indeks=True)


def regiony():
    nad("Analiza gospodarki · 2012–2024")
    st.title("Polska i regiony")
    wybor = st.segmented_control("Poziom", ["Polska", "Województwo", "Powiat"],
                                 required=True, default="Polska")
    a, b, c = st.columns(3)
    rok = a.selectbox("Rok odniesienia", range(2024, 2011, -1))
    h = dane.csv("historia")
    t = h[h.rok == rok]
    poziom, kod, nazwa = "", "", "Polska"
    if wybor != "Polska":
        regiony = t.drop_duplicates("woj_kod").set_index("woj_kod").wojewodztwo.str.title().to_dict()
        kod = b.selectbox("Województwo", sorted(regiony), format_func=regiony.get)
        poziom, nazwa = "woj_kod", regiony[kod]
        if wybor == "Powiat":
            lista = t[t.woj_kod == kod].drop_duplicates("powiat_kod").set_index("powiat_kod").powiat.to_dict()
            kod = c.selectbox("Powiat", sorted(lista), format_func=lista.get)
            poziom, nazwa = "powiat_kod", lista[kod]
    opis(dane.szereg(poziom, kod), nazwa, rok)
    st.header("Województwa w liczbach")
    m = dane.przekroj("woj_kod")
    nazwy = t.drop_duplicates("woj_kod").set_index("woj_kod").wojewodztwo.str.title()
    g = m[m.rok == rok].set_index("woj_kod").join(nazwy).sort_values("jdg_na_1000", ascending=False)
    tabela(g[["wojewodztwo", "n", *MIARY]].rename(columns={**MIARY, "n":"Gminy","wojewodztwo":"Region"}))
    st.caption("Kliknij nagłówek kolumny, aby zmienić sortowanie. Granice i skład regionów mogły się zmieniać.")


def profil(kod, przejdz):
    g = dane.slownik().loc[kod]
    t = dane.szereg("teryt", kod)
    nad(f"Profil gminy  /  {g.wojewodztwo}  /  {g.rodzaj}  /  {kod}")
    if g.rok < 2024:
        st.warning(f"Kod występował ostatnio w {g.rok} r. Nie łączę różnych kodów po nazwie.")
    rok = st.select_slider("Rok odniesienia", options=t.index.tolist(), value=int(g.rok)) if len(t)>1 else int(g.rok)
    opis(t, g.gmina, rok)
    st.header("Punkt odniesienia")
    co = st.radio("Z czym porównujesz?", ["Powiat", "Województwo", "Polska", "Inna gmina", "Podobna branżowo"],
                  horizontal=True)
    sl = dane.slownik()
    if co in ("Powiat", "Województwo", "Polska"):
        pole = {"Powiat":"powiat_kod", "Województwo":"woj_kod", "Polska":""}[co]
        drugi = dane.szereg(pole, g[pole] if pole else "")
        nazwa = {"Powiat":g.powiat, "Województwo":g.wojewodztwo.title(), "Polska":"Polska"}[co]
    else:
        opcje = sl.index.drop(kod)
        if co == "Podobna branżowo":
            if kod not in dane.segmenty().index:
                st.info("Brak profilu A z 2024 roku dla tego kodu.")
                return
            opcje = dane.sasiedzi(kod, "A").index
            st.caption("Dobór według profilu z 2024 r., także przy oglądaniu wcześniejszych lat.")
        k = st.selectbox("Druga gmina", opcje.tolist(), format_func=sl.opis.to_dict().get)
        drugi = dane.szereg("teryt", k)
        nazwa = sl.loc[k].gmina + " · " + k
    if rok not in drugi.index:
        st.info("Druga jednostka nie ma pomiaru w wybranym roku.")
    else:
        a = pd.DataFrame({g.gmina:t.loc[rok, list(MIARY)], nazwa:drugi.loc[rok, list(MIARY)]},
                         dtype=float).rename(index=MIARY)
        linie(pd.concat([t.jdg_na_1000.rename(g.gmina), drugi.jdg_na_1000.rename(nazwa)],
                        axis=1).sort_index().loc[:rok], "JDG na 1000 mieszkańców")
        tabela(a.rename_axis("Wskaźnik"), 3, True)
    if kod in dane.segmenty().index:
        r = dane.segmenty().loc[kod]
        st.write("**Profile 2024** · " + " / ".join(str(r[k]) if pd.notna(r[k]) else "brak B" for k in "ABC"))
    a, b = st.columns(2)
    if a.button("Znajdź podobne gminy", icon=":material/hub:"):
        przejdz("segmenty")
    if b.button("Wypróbuj modele", type="primary"):
        przejdz("prognoza")


def segmenty(kod, przejdz):
    nad("Segmentacja gospodarcza  /  2024")
    st.title("Co znaczy podobna gmina?")
    t = dane.segmenty()
    if kod in t.index:
        r = t.loc[kod]
        for kol, p in zip(st.columns(3), "ABC"):
            with kol:
                kafel(WYMIARY[p], r[p], r["profil_" + p]) if pd.notna(r[p]) else kafel(
                    WYMIARY[p], "Brak B", "Brakuje pełnych pięciu zmian dla tego kodu.")
    else:
        st.info("Wybranego kodu nie było w przekroju 2024. Poniżej pokazuję wszystkie profile.")
    st.caption("A, B i C to trzy sposoby porównania gmin. W prognozach te same litery oznaczają zestawy cech modeli.")
    w = st.segmented_control("Porównaj według", list("ABC"), format_func=WYMIARY.get,
                             default="A", required=True)
    st.write({"A":"Porównuję 19 udziałów PKD w 2024 r. w punktach procentowych.",
              "B":"Porównuję średnie tempo, zmienność i rotację w latach 2020–2024. Dla 73 gmin brakuje pełnej historii od 2019 r.",
              "C":"Porównuję gęstość, strukturę wieku, bezrobocie, migracje i dochody własne w 2024 r."}[w])
    if kod in t.index and pd.notna(t.at[kod,w]):
        blisko = dane.sasiedzi(kod, w)
        st.subheader("Pięć najbliższych gmin")
        st.write("Najbliżej · " + blisko.iloc[0].gmina + " · odległość " + pl(blisko.iloc[0].odleglosc,3))
        tabela(blisko[["gmina","odleglosc","A","B","C","jdg_na_1000"]].rename(
            columns={"gmina":"Gmina","odleglosc":"Odległość","jdg_na_1000":"JDG / 1000"}).rename_axis("TERYT"),3,True)
        st.caption("Mniejsza odległość oznacza większe podobieństwo w wybranym zestawie cech. "
                   "Odległości z różnych wariantów mają różne skale.")
        wybrany = st.selectbox("Przejdź do profilu sąsiada", blisko.index.tolist(),
                               format_func=dane.slownik().opis.to_dict().get)
        if st.button("Otwórz sąsiada", icon=":material/arrow_forward:"):
            przejdz("gmina", wybrany)
    st.subheader("Profile w Polsce")
    for klucz, grupa in t.groupby(w):
        st.markdown(f"**{klucz} · {grupa['profil_'+w].iloc[0]}** — {pl(len(grupa))} gmin")
        st.caption(f"Mediana JDG na 1000 mieszkańców {pl(grupa.jdg_na_1000.median(),2)} · "
                   f"Przykłady według TERYT — {', '.join(grupa.gmina.head(3))}")
    if w == "A":
        uwaga("We wszystkich 41 gminach profilu A3 regresja opisowa zaniżyła liczbę JDG "
              "na 1000 mieszkańców w 2024 r. Każdą gminę oceniano po wyłączeniu jej powiatu "
              "z treningu. Znaczenie klientów spoza gminy pozostaje hipotezą.")
    elif w == "B":
        uwaga("Profile B3 i B4 mają podobne mediany tempa wzrostu, ale w B3 roczne tempo "
              "silniej się waha. Samo średnie tempo nie opisuje stabilności wzrostu.")
    else:
        uwaga("Do podziału C wykorzystano cechy otoczenia. Liczba JDG na 1000 mieszkańców "
              "służy tu do porównania gotowych grup i nie decydowała o przypisaniu gminy.")
    with st.expander("Jak działa K-Means i dlaczego sąsiedzi się zmieniają?"):
        st.write("K-Means przypisał gminy do najbliższych centrów w przestrzeni cech. "
                 "Numery nie są oceną jakości. W B i C standaryzuję cechy do wspólnej skali. "
                 "Dla Karpacza w A najbliższe jest Zakopane, w B Radłów, w C Wisła. "
                 "Podobny udział gastronomii nie przesądza o tempie wzrostu czy migracji. "
                 "Korzystam z zapisanych przypisań obszaru 07. Nie są to dane wejściowe prognozy.")
