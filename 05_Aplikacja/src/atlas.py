"""Punkt wejścia Streamlit. Stan wyboru jest wspólny dla wszystkich stron."""

import os
from html import escape
from pathlib import Path

import streamlit as st
from dane import slownik, szereg
from ui import liczby, mapa, pl, kafel, obraz

st.set_page_config(page_title="Atlas JDG · Atlas Przedsiębiorczości w Polsce", layout="wide",
                   page_icon=":material/explore:", initial_sidebar_state="auto")
st.html(Path("styl.css"))
stan = st.session_state


def przejdz(strona, kod=None, **inne):
    parametry = {"teryt": kod or stan.kod, **inne}
    st.switch_page(strony[strona], query_params=parametry)


def start():
    with st.container(key="hero"):
        a, b = st.columns([1.13, 1], gap="medium", vertical_alignment="center")
        with a:
            st.html("""<div class="over">Atlas JDG　 /　 GUS BDL</div>
            <div class="title">Mapa<br>przedsiębiorczości<br><span>w Polsce</span></div>
            <div class="lead">Co wyróżnia Twoją gminę? Poznaj lokalne branże, porównaj podobne miejsca i sprawdź, jak modele poradziły sobie z prognozą na 2025 rok.</div>""")
            if st.button("Poznaj gminę", icon=":material/travel_explore:", type="primary"):
                przejdz("gmina")
            if st.button("Zacznij krótką wycieczkę", icon=":material/play_circle:", type="tertiary"):
                przejdz("odkrycia")
        with b:
            mapa()
    st.header("Polska w liczbach")
    t = szereg()
    r = t.loc[2024]
    liczby(("Przedsiębiorcy", pl(r.przedsiebiorcy), "osób w REGON", t.przedsiebiorcy),
           ("JDG na 1000", pl(r.jdg_na_1000, 1), "mieszkańców", t.jdg_na_1000),
           ("Nowe rejestracje", pl(r.rejestracje), "w ciągu roku", t.rejestracje),
           ("Wyrejestrowania", pl(r.wyrejestrowania), "w ciągu roku", t.wyrejestrowania))
    st.caption("Wartości za 2024 r. · Linie pokazują lata 2012–2024 w osobnych skalach. "
               "REGON obejmuje tu osoby fizyczne prowadzące działalność, także zawieszoną.")
    st.subheader("Od czego chcesz zacząć?")
    wybor("start")
    a, b, c = st.columns(3)
    for kol, numer, tytul, tekst, cel in [
        (a, "01  /  Gospodarka", "Polska i regiony", "Porównaj województwa i zobacz zmiany od 2012 roku.", "polska"),
        (b, "02  /  Laboratorium", "Prognoza na 2025 rok", "Porównaj modele z prostą regułą i zaplanuj pracę biura rachunkowego.", "prognoza"),
        (c, "03  /  Wyniki", "Skuteczność modeli", "Sprawdź, kiedy niższy błąd prognozy pomaga obniżyć koszty.", "wyniki")]:
        with kol:
            kafel(numer, tytul, tekst)
            st.page_link(strony[cel], label=tytul, icon=":material/arrow_forward:")


def wybor(klucz):
    jednostki = slownik()
    pole = "szukaj_" + klucz
    if stan.get(pole) != stan.kod:
        stan[pole] = stan.kod

    def aktualizuj():
        if stan[pole]:
            stan.kod = stan[pole]
            st.query_params["teryt"] = stan.kod
            stan.pop("predykcja", None)
            stan.pop("odslon", None)

    st.selectbox("Wyszukaj gminę po nazwie lub kodzie TERYT", jednostki.index.tolist(),
                 index=None, format_func=jednostki.opis.to_dict().get,
                 on_change=aktualizuj, key=pole)
    with st.expander("Wybierz przez województwo i powiat"):
        a, b, c = st.columns([1, 1.25, 1.45])
        geo = jednostki[jednostki.rok == 2024]
        obecna = jednostki.loc[stan.kod]
        woj = sorted(geo.wojewodztwo.unique())
        region = a.selectbox("Województwo", woj, index=woj.index(obecna.wojewodztwo),
                             format_func=str.title)
        powiaty = sorted(geo.loc[geo.wojewodztwo.eq(region), "powiat"].unique())
        powiat = b.selectbox("Powiat", powiaty, index=powiaty.index(obecna.powiat)
                             if obecna.powiat in powiaty else 0)
        g = geo[geo.wojewodztwo.eq(region) & geo.powiat.eq(powiat)]
        wybrana = c.selectbox("Gmina", list(g.index),
                              index=g.index.get_loc(stan.kod) if stan.kod in g.index else 0,
                              format_func=(g.gmina + " · " + g.rodzaj).to_dict().get)
        if st.button("Zastosuj wybór"):
            przejdz("gmina" if klucz == "start" else klucz, wybrana)
        st.caption("Podział z 2024 r. Wyszukiwarka obejmuje też kody historyczne.")
    if klucz == "start" and st.button("Otwórz profil", icon=":material/arrow_forward:"):
        przejdz("gmina")


def polska():
    from gospodarka import regiony
    regiony()


def gmina():
    from gospodarka import profil
    wybor("gmina")
    profil(stan.kod, przejdz)


def grupy():
    from gospodarka import segmenty
    wybor("segmenty")
    segmenty(stan.kod, przejdz)


def prognoza():
    from laboratorium import prognozuj
    wybor("prognoza")
    prognozuj(stan.kod, przejdz)


def ryzyko():
    from laboratorium import ranking
    ranking(stan.kod, przejdz)


def wyniki():
    from laboratorium import ocena
    ocena()


def odkrycia():
    from przewodnik import spacer
    spacer(przejdz)


def projekt():
    from przewodnik import materialy
    materialy()


menu = [
    ("Eksploracja", [("start", "Start", "home", start), ("polska", "Polska i regiony", "map", polska),
                     ("gmina", "Profil gminy", "location_city", gmina),
                     ("segmenty", "Podobne gminy", "hub", grupy)]),
    ("Modele ML", [("prognoza", "Prognozowanie", "online_prediction", prognoza),
                   ("ranking", "Ranking ryzyka", "format_list_numbered", ryzyko),
                   ("wyniki", "Skuteczność", "analytics", wyniki)]),
    ("Przewodnik", [("odkrycia", "Odkrycia", "explore", odkrycia),
                    ("projekt", "O projekcie", "auto_stories", projekt)])]
strony = {k: st.Page(f, title=n, icon=f":material/{i}:", url_path=k, default=k=="start")
          for _, lista in menu for k, n, i, f in lista}
strona = st.navigation(list(strony.values()), position="hidden")
kod = st.query_params.get("teryt", stan.get("kod", "1609132"))
if kod not in slownik().index:
    st.warning("Nieznany kod TERYT w odnośniku. Pokazuję Turawę.")
    kod = "1609132"
stan.kod = kod
if strona.url_path != "prognoza":
    stan.pop("predykcja", None)
    stan.pop("odslon", None)
with st.sidebar:
    znak = obraz("""<svg width="41" height="41" viewBox="0 0 42 42">
    <rect width="42" height="42" rx="12" fill="#86e4c4"/>
    <path d="M10 31V22M20 31V14M30 31V8" stroke="#103b3b" stroke-width="5"/>
    </svg>""", "Atlas")
    st.html(f"""<div class="brand">{znak}<div>Atlas JDG<small>Gminy w Polsce</small></div></div>""")
    for sekcja, lista in menu:
        st.html(f'<div class="sect">{sekcja}</div>')
        for k, *_ in lista:
            st.page_link(strony[k], width="stretch", query_params={"teryt": stan.kod})
    r = slownik().loc[stan.kod]
    st.html(f'<div class="memo">Wybrana gmina<b>{escape(r.gmina)}</b>{escape(r.rodzaj)} · {stan.kod}</div>')
    if os.getenv("ATLAS_PUBLIC") == "1":
        with st.expander("Materiały i kod", icon=":material/menu_book:"):
            st.markdown(
                "[Przewodnik](/materialy/)  \n"
                "[Slajdy interaktywne](/materialy/Atlas_prezentacja.html)  \n"
                "[Prezentacja PDF](/materialy/Atlas_prezentacja.pdf)  \n"
                "[Streszczenie PDF](/materialy/Atlas_streszczenie.pdf)  \n"
                "[Kod na GitHubie](https://github.com/rav76v/atlas-przedsiebiorczosci)"
            )
strona.run()
st.divider()
st.caption("Atlas JDG  ·  GUS BDL  ·  REGON  ·  bdl-v1  /  Symulacja historyczna 2025-v1")
