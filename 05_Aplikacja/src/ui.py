"""Formatowanie i wspólne elementy widoku."""

from html import escape
from base64 import b64encode
from math import cos, sin, pi

import altair as alt
import pandas as pd
import streamlit as st
from dane import slownik, przekroj

ZIELEN = "#00796b"
GRANAT = "#335581"
BURSZTYN = "#ca641e"
KOLORY = [ZIELEN, GRANAT, BURSZTYN, "#8662a2"]


def pl(x, n=0):
    if pd.isna(x):
        return "—"
    return f"{x:,.{n}f}".replace(",", " ").replace(".", ",")


def nad(tekst):
    st.html(f'<div class="over">{escape(tekst)}</div>')


def uwaga(tekst):
    st.html(f'<div class="note">{escape(tekst)}</div>')


def kafel(etykieta, tytul, tekst):
    st.html(f'<div class="insight"><div class="over">{escape(etykieta)}</div>'
            f'<b>{escape(tytul)}</b>{escape(tekst)}</div>')


def obraz(svg, opis):
    svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ')
    kod = b64encode(svg.encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{kod}" alt="{escape(opis)}">'


def spark(x):
    v = list(x)
    a, b = min(v), max(v)
    punkty = " ".join(f"{i*200/(len(v)-1):.1f},{31-27*(y-a)/(b-a or 1):.1f}"
                       for i, y in enumerate(v))
    return f"""<svg viewBox="0 0 200 34" preserveAspectRatio="none" aria-hidden="true">
      <polygon points="0,34 {punkty} 200,34" fill="#e1f4ef"/>
      <polyline points="{punkty}" fill="none" stroke="#008372" stroke-width="2.2"/></svg>"""


def liczby(*pola):
    html = ""
    for opis, wartosc, miara, *seria in pola:
        linia = obraz(spark(seria[0]), 'Trend 2012–2024') if seria else ""
        html += (f'<div class="stat"><div>{escape(opis)}</div><strong>{escape(str(wartosc))}</strong>'
                 f'<small>{escape(miara)}</small>{linia}</div>')
    st.html(f'<div class="statgrid">{html}</div>')


def tabela(df, precyzja=2, indeks=False):
    """Liczby pozostają sortowalne, prezentację oddzielam od wartości."""
    if indeks:
        df = df.reset_index()
    liczby = df.select_dtypes(include="number")
    formaty = {k: (lambda x: pl(x)) if pd.api.types.is_integer_dtype(liczby[k])
               else (lambda x: pl(x, precyzja)) for k in liczby}
    st.dataframe(df.style.format(formaty, na_rep="—"), hide_index=True, width="stretch")


def linie(t, jednostka):
    w = t.rename_axis("Rok").reset_index().melt("Rok", var_name="Seria", value_name="Wartość")
    w["Opis"] = w["Wartość"].map(lambda x: pl(x, 2))
    wykres = alt.Chart(w).mark_line(point=True, strokeWidth=2.8).encode(
        x=alt.X("Rok:O", axis=alt.Axis(labelAngle=0), title=None),
        y=alt.Y("Wartość:Q", title=jednostka, scale=alt.Scale(zero=False)),
        color=alt.Color("Seria:N", scale=alt.Scale(range=KOLORY), legend=alt.Legend(orient="bottom",
                        title=None, labelLimit=210)),
        tooltip=["Rok:O", "Seria:N", alt.Tooltip("Opis:N", title=jednostka)])
    rysuj(wykres, 255)


def slupki(t, x, y, kolor=ZIELEN):
    dane = t[[x, y]].copy()
    dane["Opis"] = dane[x].map(lambda v: pl(v, 2))
    wykres = alt.Chart(dane).mark_bar(cornerRadiusEnd=4, color=kolor, size=17).encode(
        y=alt.Y(y, type="nominal", sort="-x", title=None, axis=alt.Axis(labelLimit=200)),
        x=alt.X(x, type="quantitative", title=x),
        tooltip=[alt.Tooltip(y, type="nominal"), alt.Tooltip("Opis:N", title=x)])
    rysuj(wykres, max(130, 30*len(t)))


def rysuj(wykres, wysokosc):
    st.altair_chart(wykres.properties(height=wysokosc).configure_view(stroke=None)
                    .configure_axis(gridColor="#e4eced", labelColor="#365762", titleColor="#365762",
                                    labelFontSize=12, titlePadding=12),
                    width="stretch", theme=None)


def mapa():
    """Kartogram kafelkowy, pozycje orientacyjne od północy do południa."""
    regiony = [("32","ZP",0,1), ("22","PM",1,0), ("28","WM",2,0), ("20","PD",3,1),
               ("04","KP",1,1), ("14","MZ",2,1), ("08","LB",0,2), ("30","WP",1,2),
               ("10","ŁD",2,2), ("06","LU",3,2), ("02","DŚ",0,3), ("16","OP",1,3),
               ("26","ŚW",2,3), ("24","ŚL",1,4), ("12","MP",2,4), ("18","PK",3,4)]
    g = przekroj("woj_kod").query("rok == 2024").set_index("woj_kod")
    nazwy = slownik().reset_index().drop_duplicates("woj_kod").set_index("woj_kod").wojewodztwo
    svg = ""
    for kod, skrot, x, y in regiony:
        v = g.at[kod, "jdg_na_1000"]
        kolor = ["#b8e3d5", "#80cebb", "#329889", "#107465", "#104855"][sum(v >= a for a in (80,90,100,110))]
        tekst = "#103d40" if v < 90 else "#fff"
        cx, cy = 51 + x*76 + (y%2)*38, 45 + y*66
        if kod == "18":
            cx, cy = 317, 243
        punkty = " ".join(f"{cx+41*sin(i*pi/3):.1f},{cy+41*cos(i*pi/3):.1f}" for i in range(6))
        svg += f"""<g fill="{tekst}" text-anchor="middle">
        <title>{escape(nazwy[kod].title())} · {pl(v,1)} JDG / 1000</title>
        <polygon points="{punkty}" fill="{kolor}"/>
        <text x="{cx}" y="{cy-4}" font-weight="550" font-size="12">{skrot}</text>
        <text x="{cx}" y="{cy+15}" font-size="16" font-weight="700">{pl(v,1)}</text></g>"""
    rysunek = f"""<svg style="font-family:sans-serif" viewBox="4 0 357 353" role="img"
    aria-label="Województwa, JDG na tysiąc mieszkańców w 2024 roku">{svg}</svg>"""
    st.html(f"""<div class="map">{obraz(rysunek,"Województwa · skróty nazw i liczba JDG na 1000 osób")}
    <small>JDG na 1000 mieszkańców · 2024<br>Im ciemniejszy kolor, tym wyższy wskaźnik</small></div>""")
