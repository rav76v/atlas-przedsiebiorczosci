"""Laboratorium. Predykcje przychodzą wyłącznie z API, pomiary z zapisu oceny."""

import os
from time import perf_counter

import altair as alt
import httpx
import pandas as pd
import streamlit as st
from dane import csv, slownik, zasoby, MODELE, GRUPY
from dane import koszt_planu, miejsca, rejestracje_przed_decyzja, typowe_rej
from ui import pl, nad, uwaga, liczby, tabela, slupki, rysuj, ZIELEN, GRANAT

PYTANIA = {"P001": "Zmiana liczby JDG", "P002": "Nowe rejestracje", "P003": "Ryzyko spadku"}
OPIS = {"P001": "O ile zmieni się stan JDG między końcem 2024 i 2025 r.? Wartość ujemna oznacza spadek.",
        "P002": "Ile nowych rejestracji odnotuje REGON w 2025 r.? Porównuję z liczbą z 2023 r.",
        "P003": "Czy na koniec 2025 będzie mniej JDG niż na koniec 2024? Równość oznacza brak spadku."}


def problem():
    opcje = list(PYTANIA)
    wybor = st.query_params.get("problem", "P002")
    return st.segmented_control("Problem biznesowy", opcje, required=True,
                                default=wybor if wybor in opcje else "P002",
                                format_func=lambda k: f"{k} · {PYTANIA[k]}")


def zapytaj(kod, p, model):
    q = {"teryt": kod, "problem": p, "model": model}
    r = httpx.post(os.environ["API_URL"] + "/predict", json=q, timeout=15, trust_env=False)
    if r.status_code == 429:
        raise BlockingIOError
    r.raise_for_status()
    d = r.json()
    if (d["teryt"], d["problem"], d["wydanie"], d["dane_do"], d["rok"]) != (
            kod, p, "2025-v1", 2023, 2025):
        raise ValueError("Niezgodna odpowiedź")
    oczekiwane = {"P001": {"B_las"}, "P002": {"B_las", "C_las", "B_boosting"},
                  "P003": {"B_las_bez"}}
    if set(d["prognozy"]) != (oczekiwane[p] if model == "wszystkie" else {model}):
        raise ValueError("Inny zestaw modeli")
    if not d["odniesienia"] or "pelna_historia" not in d:
        raise ValueError("Niepełna odpowiedź")
    if p == "P003" and not {"alarm", "prog", "miejsce", "top10"} <= d.keys():
        raise ValueError("Brak decyzji lub pozycji")
    return d


def wyjasnij_cechy(kod, p):
    """Wyjaśniamy wybrane cechy. Właściwy wektor wejściowy nadal przygotowuje API."""
    with st.expander("Z czego model wylicza prognozę?"):
        if p == "P002":
            r = rejestracje_przed_decyzja(csv("historia"), kod)
            liczby(*[(str(rok), pl(v), "nowe rejestracje") for rok, v in r.items()])
            cecha = typowe_rej(r)
            if r.notna().all():
                skladniki = " + ".join(pl(v) for v in r)
                st.write(f"**Średnia z trzech lat** · ({skladniki}) / 3 = **{pl(cecha, 2)}**. "
                         "To jedna z cech modelu. Prosta reguła powtarza tylko wynik z 2023 r.")
            elif pd.notna(cecha):
                st.write(f"Brakuje pełnych trzech lat dla tego kodu. Zamiast średniej do modelu "
                         f"trafia wynik z 2023 r. **{pl(cecha)}**. Taką samą liczbę podaje prosta reguła.")
            else:
                st.write("Brak pomiaru z 2023 r. Nie można pokazać wartości zastępczej tej cechy.")
            st.write("**Wariant B** wykorzystuje 19 cech, m.in. historię rejestracji, gęstość "
                     "zaludnienia i koncentrację branż. Las losowy i gradient boosting "
                     "korzystają z tego samego zestawu. **Wariant C** dodaje trzy odległości "
                     "od centrów skupień branżowych. K-Means dopasowano na danych treningowych.")
            st.caption("B i C oznaczają tutaj zestawy cech modelu. Segmenty A, B i C z widoku "
                       "„Podobne gminy” opisują gminy w 2024 r. i nie wchodzą do prognozy.")
        elif p == "P001":
            st.write("Las losowy szacuje roczną zmianę liczby JDG na podstawie 15 cech, "
                     "m.in. ostatniej znanej zmiany, średniej trzech zmian i salda rejestracji. "
                     "Do prognozy wystarcza historia do 2023 r. Stany na koniec 2024 i 2025 r. "
                     "służą później do obliczenia rzeczywistej zmiany.")
        else:
            st.write("Las klasyfikacyjny korzysta z 17 cech. Do zestawu z P001 dochodzą "
                     "liczba spadków i zmienność trzech ostatnich zmian. Klasa 1 oznacza "
                     "spadek, a 0 obejmuje też brak zmiany. Próg 0,80 służy do alarmowania. "
                     "Ranking porządkuje gminy według wyniku modelu niezależnie od progu.")
        st.caption("W każdym oknie walidacji model i przekształcenia uczą się wyłącznie "
                   "na zbiorze treningowym. Tutaj korzystamy z gotowego modelu.")


def prognozuj(kod, przejdz):
    stan = st.session_state
    nad("Symulacja historyczna  /  modele 2025-v1")
    st.title("Prognoza · " + slownik().loc[kod].gmina)
    st.caption("Dane do 2023 r.　 →　 Decyzja 31.12.2024　 →　 Prognozowany rok 2025")
    p = problem()
    st.write(OPIS[p])
    if kod not in set(csv("populacja").teryt):
        st.warning("W 2023 r. ten kod nie należał do populacji prognoz. Wyszukaj historyczny kod lub inną gminę.")
        stan.pop("predykcja", None)
        stan.odslon = False
        return
    wyjasnij_cechy(kod, p)
    if p == "P002":
        model = st.selectbox("Model", ["wszystkie", "B_las", "C_las", "B_boosting"],
                             format_func=lambda k: MODELE.get(k, "Porównaj trzy modele"))
    else:
        model = "B_las" if p == "P001" else "B_las_bez"
        st.caption("Model · " + MODELE[model])
    klucz = (kod, p, model)
    if stan.get("zadanie") != klucz:
        stan.zadanie = klucz
        stan.pop("predykcja", None)
        stan.odslon = False
    if st.button("Prognozuj", type="primary", icon=":material/bolt:"):
        stan.pop("predykcja", None)
        stan.odslon = False
        if os.getenv("ATLAS_PUBLIC") == "1":
            teraz = perf_counter()
            if teraz - stan.get("ostatnia_proba", -10) < 3:
                st.info("Odczekaj trzy sekundy przed kolejną prognozą.")
                return
            stan.ostatnia_proba = teraz
        try:
            with st.spinner("FastAPI oblicza prognozę…"):
                poczatek = perf_counter()
                stan.predykcja = zapytaj(*klucz)
                stan.czas_ms = (perf_counter() - poczatek) * 1000
        except BlockingIOError:
            st.info("Trwa obliczanie innej prognozy. Spróbuj ponownie za kilka sekund.")
            return
        except (httpx.HTTPError, ValueError, KeyError, TypeError):
            st.error("Nie udało się pobrać prognozy. Sprawdź dostępność usługi API i spróbuj ponownie. "
                     "Profile gmin i utrwalone wyniki pozostają dostępne.")
            return
    if "predykcja" not in stan:
        st.caption("Po obliczeniu możesz odsłonić późniejszy pomiar i sprawdzić błąd.")
        return
    d = stan.predykcja
    y = d["prognozy"]
    ref = d["odniesienia"]
    st.header("Prognoza na 2025 rok")
    plan = None
    st.caption(f"Odpowiedź API · {pl(stan.czas_ms)} ms · łącznie z przesłaniem danych dla wybranego zestawu.")
    if not d["pelna_historia"]:
        st.info("Niepełna historia. Obowiązują reguły zastępcze i imputacja z zamrożonej procedury.")
    if p == "P003":
        liczby(("Ocena ryzyka", pl(100*y["B_las_bez"], 2)+"%", "wynik modelu"),
               ("Alarm", "Tak" if d["alarm"] else "Nie", f"próg ≥ {pl(d['prog'], 2)}"),
               ("Pozycja", pl(d["miejsce"]), "z 2477 gmin"),
               ("TOP 10%", "Tak" if d["top10"] else "Nie", "pierwsze 247 miejsc"))
        st.caption("Wynik modelu służy do porządkowania gmin. Nie jest skalibrowanym prawdopodobieństwem. Miejsce pochodzi z zamrożonej listy krajowej.")
        st.write(f"Częstość w treningu **{pl(100*ref['czestosc'],2)}%**. Decyzje reguł (1 = alarm)")
        tabela(pd.DataFrame([{"Reguła":MODELE[k], "Decyzja":int(v)} for k,v in ref.items() if k != "czestosc"]))
    else:
        jednostka = "zmiana stanu" if p == "P001" else "rejestracji"
        liczby(*[(MODELE[k], ("+" if p == "P001" and v > 0 else "") + pl(v, 2), jednostka)
                 for k, v in y.items()])
        st.write("**Metody odniesienia**　" + "　·　".join(f"{MODELE[k]} — {pl(v,2)}" for k,v in ref.items()))
        if p == "P001":
            kierunek = "wzrost" if y["B_las"] > 0 else "spadek" if y["B_las"] < 0 else "bez zmian"
            st.caption(f"Kierunek według lasu B · {kierunek}. To różnica stanów na koniec dwóch lat. Liczbę nowych rejestracji prognozuje P002.")
        if p == "P002":
            st.caption("Główny model z walidacji to las B. Lasy B i C mają tę samą konfigurację drzew. "
                       "C uwzględnia też odległości od trzech centrów dopasowanych na treningu.")
            # Decyzja korzysta tylko z prognozy. Koszt poznamy po odsłonięciu pomiaru.
            domyslny = "B_las" if "B_las" in y else next(iter(y))
            plan = st.number_input(
                "Ile miejsc na nowych klientów przygotujesz w biurze?",
                min_value=0, step=1, value=miejsca(y[domyslny]),
                key=f"plan_{kod}_{model}",
            )
            st.caption("Przyjmujemy 5% rynku i zaokrąglamy w górę. "
                       f"Liczba miejsc według {MODELE[domyslny]} · {miejsca(y[domyslny])}. "
                       f"Według prostej reguły · {miejsca(ref['baseline'])}. "
                       "Wolne miejsce kosztuje 100 zł, brakujące 400 zł. To założenia symulacji.")
    if st.button("Ukryj pomiar" if stan.get("odslon") else "Pokaż rzeczywisty wynik", icon=":material/visibility:"):
        stan.odslon = not stan.get("odslon", False)
        st.rerun()
    if stan.get("odslon"):
        rzeczywistosc(kod, p, d, plan)
    if p == "P003" and st.button("Zobacz ranking"):
        przejdz("ranking")


def rzeczywistosc(kod, p, d, plan):
    t = csv("rozliczone")
    r = t[t.teryt == kod].iloc[0]
    st.header("Po zakończeniu roku · pomiar GUS")
    if pd.isna(r[p]):
        st.warning(f"Brak porównywalnego pomiaru dla {kod} — {r['brak_'+p]}. Zachowuję prognozę bez oceny.")
        return
    cel = r[p]
    if p != "P002":
        st.write(f"Stan 2024 **{pl(r.N2024)}** → stan 2025 **{pl(r.N2025)}**")
        if abs(r.zmiana_ha_pct) >= 1:
            st.warning("Powierzchnia zmieniła się o co najmniej 1%. Interpretuj zmianę stanu ostrożnie.")
    if p == "P003":
        wynik = "spadek" if cel else "brak spadku"
        trafny = "trafny" if d["alarm"] == bool(cel) else "błędny"
        uwaga(f"Faktyczny wynik — {wynik}. Werdykt przy progu 0,80 był {trafny}.")
        st.caption("Kwadrat błędu oceny ryzyka — " + pl((d["prognozy"]["B_las_bez"]-cel)**2,4))
    else:
        znak = "+" if p == "P001" and cel > 0 else ""
        st.write(f"**{PYTANIA[p]} · {znak}{pl(cel)}**")
        if p == "P002":
            potrzeba = miejsca(cel)
            koszt = koszt_planu(plan, potrzeba)
            uwaga(f"Planowana liczba miejsc · {pl(plan)}. Potrzebna liczba miejsc · {pl(potrzeba)}. "
                  f"Koszt Twojej decyzji · {pl(koszt)} zł.")
        wiersze = []
        for nazwa, v in {**d["prognozy"], **d["odniesienia"]}.items():
            w = {"Metoda": MODELE[nazwa], "Prognoza": v, "Błąd": v-cel, "Moduł błędu":abs(v-cel)}
            if p == "P002":
                w["Miejsca"] = miejsca(v)
                w["Koszt (zł)"] = koszt_planu(w["Miejsca"], potrzeba)
            wiersze.append(w)
        tabela(pd.DataFrame(wiersze))
        st.caption("Błąd = prognoza − pomiar. Dodatnia liczba oznacza przeszacowanie.")
        if p == "P002":
            st.caption("Możesz zmienić plan i porównać koszty. Każda metoda w tabeli zachowuje "
                       "swój pierwotny wynik. Różne prognozy mogą prowadzić do tej samej decyzji.")


def ranking(kod, przejdz):
    nad("P003  /  priorytet ręcznej analizy")
    st.title("Ranking ryzyka spadku")
    st.write("Kolejność z dnia decyzji 31.12.2024. TOP 10% to pierwsze 247 z 2477 gmin. "
             "Filtrowanie zachowuje krajową pozycję. Wynik modelu służy do ustalenia kolejności. Przy progu 0,80 nie było alarmów.")
    t = csv("ranking").join(csv("populacja").set_index("teryt")[["gmina","rodzaj","wojewodztwo"]], on="teryt")
    t.loc[t.teryt == "1465011", "gmina"] = "Warszawa"
    moje = t[t.teryt == kod]
    if len(moje):
        m = moje.iloc[0]
        uwaga(f"{m.gmina} · miejsce {pl(m.miejsce)} · ocena {pl(100*m.B_las_bez,2)}% · "
              + ("w TOP 10%" if m.top10 else "poza TOP 10%"))
    a,b,c = st.columns(3)
    woj = a.selectbox("Województwo", ["Wszystkie", *sorted(t.wojewodztwo.unique())], format_func=str.title)
    grupa = b.selectbox("Wielkość", ["Wszystkie", *GRUPY])
    tekst = c.text_input("Nazwa lub TERYT").strip().lower()
    a,b = st.columns(2)
    if a.toggle("Tylko TOP 10%", value=True):
        t = t[t.top10]
    odslon = b.toggle("Dołącz późniejsze pomiary", value=False)
    if woj != "Wszystkie":
        t = t[t.wojewodztwo == woj]
    if grupa != "Wszystkie":
        t = t[t.wielkosc == grupa]
    if tekst:
        t = t[(t.gmina.str.lower() + " " + t.teryt).str.contains(tekst, regex=False)]
    w = t[["miejsce","gmina","teryt","rodzaj","wielkosc"]].copy()
    w.columns = ["Miejsce","Gmina","TERYT","Rodzaj","Wielkość"]
    w["Ocena (%)"] = 100*t.B_las_bez
    w["TOP 10%"] = t.top10.map({True:"Tak", False:"Nie"})
    if odslon:
        y = csv("rozliczone").set_index("teryt").P003
        w["Spadek"] = t.teryt.map(y).map({0:"Nie", 1:"Tak"}).fillna("Brak oceny")
    st.caption(f"Liczba wyników · {pl(len(w))}. Kliknij nagłówek, aby posortować.")
    if w.empty:
        st.info("Brak pasujących gmin. Poszerz filtry lub wyłącz ograniczenie do TOP 10%.")
    else:
        tabela(w)
        opcje = w.TERYT.tolist()
        wybor = st.selectbox("Wypróbuj model dla pozycji z listy", opcje,
                             index=opcje.index(kod) if kod in opcje else 0,
                             format_func=slownik().opis.to_dict().get)
        if st.button("Przejdź do P003", icon=":material/arrow_forward:"):
            przejdz("prognoza", wybor, problem="P003")
    if odslon:
        lista_top()


def lista_top():
    st.header("Ocena pełnej listy krajowej")
    t = csv("top10").iloc[0]
    liczby(("Rozliczone miejsca", f"{int(t.rozliczone)} / {int(t.k)}", "bez uzupełniania braków"),
           ("Trafienia", pl(t.tp), "potwierdzone spadki"),
           ("Precyzja", pl(t.precision*100,2)+"%", "w ocenionej części listy"),
           ("Czułość", pl(t.recall*100,2)+"%", "wszystkich spadków"))
    slupki(pd.DataFrame({"Sposób doboru":["Losowanie proste","Te same wielkości gmin","Lista lasu B"],
                         "Trafienia":[t.losowo,t.warstwowo,t.tp]}), "Trafienia", "Sposób doboru")
    st.write("Porównuję z oczekiwaną liczbą trafień na 243 ocenione miejsca. Drugie losowanie "
             "zachowuje liczbę miejsc w każdej grupie wielkości. Las trafił **1,55 razy** tyle spadków. "
             "Cztery nieznane wyniki dają zakres od 27,13% do 28,74% trafień w pełnym budżecie. "
             "Lista pominęła 314 spadków. Koszt użycia listy jako alarmów to 1118 jednostek wobec 1143 przy braku alarmów.")


def regresja(p, grupa, nazwa_grupy):
    st.subheader("Walidacja i test · wszystkie ocenione gminy")
    por = csv("porownanie")
    t = por[por.problem == p].copy()
    t["metoda"] = t.metoda.map(MODELE)
    dlugi = t.melt("metoda", ["mae_wal","mae_test"],var_name="Etap",value_name="MAE")
    dlugi["Etap"] = dlugi.Etap.map({"mae_wal":"Walidacja", "mae_test":"Test 2025"})
    dlugi["Wynik"] = dlugi.MAE.map(lambda x: pl(x,3))
    rysuj(alt.Chart(dlugi).mark_bar(cornerRadiusEnd=4).encode(
        y=alt.Y("metoda:N", title=None, axis=alt.Axis(labelLimit=180)), yOffset="Etap:N",
        x=alt.X("MAE:Q", title="MAE · średni moduł błędu"),
        color=alt.Color("Etap:N", scale=alt.Scale(domain=["Walidacja","Test 2025"], range=[GRANAT,ZIELEN]),
                        legend=alt.Legend(orient="bottom", title=None)),
        tooltip=["metoda","Etap","Wynik"]), 218)
    st.caption("MAE to przeciętna wielkość pomyłki. RMSE mocniej uwzględnia duże błędy. "
               "R² porównuje błąd kwadratowy z przewidywaniem średniej. Błąd dodatni oznacza zawyżenie.")
    jakie = {"mae":"MAE", "rmse":"RMSE", "r2":"R²", "bias":"Śr. błąd", "poprawa_pct":"Poprawa (%)"}
    if p == "P001":
        jakie.update(kierunek_pct="Znak (%)", wykryte_spadki="Trafione spadki")
    else:
        jakie.update(blad_sumy_pct="Błąd sumy (%)")
    if p == "P002":
        st.caption("Cele dla całej próby to poprawa MAE o co najmniej 10% i błąd sumy w granicach ±5%. "
                   "Oba lasy spełniły tylko warunek sumy. Boosting nie spełnił żadnego. "
                   "Najniższe MAE dało powtórzenie liczby rejestracji z 2023 r.")
    st.subheader(f"Test 2025 · {nazwa_grupy}")
    tabela(grupa[list(jakie)].rename(columns=jakie),3,True)
    las = grupa.loc[MODELE["B_las"]]
    reg = grupa.loc[MODELE["zero" if p == "P001" else "baseline"]]
    st.caption(f"MAE lasu B · {pl(las.mae, 2)}. Punkt odniesienia · {reg.name} "
               f"(MAE {pl(reg.mae, 2)}). Niższe MAE oznacza mniejszą przeciętną pomyłkę.")
    if p == "P001":
        uwaga("W całej próbie las B zmniejszył MAE względem prognozy zerowej o 57,03% przy wymaganych 10%. "
              "W gminach do 5000 mieszkańców MAE wyniosło jednak 8,80 wobec 6,39 dla prognozy zerowej. Drugi warunek nie został spełniony. "
              "Średnia trzech zmian była w teście najdokładniejsza.")
        st.write("Las B trafił znak w 81,57% ocen i wykrył tylko 2 z 381 spadków.")
    else:
        st.subheader("Scenariusz biura rachunkowego · wybrana grupa")
        tabela(grupa[["nadmiar","niedobor","koszt_zl","oszczednosc_zl"]].astype(int).rename(columns={
            "nadmiar":"Nadmiar","niedobor":"Niedobór","koszt_zl":"Koszt (zł)","oszczednosc_zl":"Oszczędność (zł)"}),0,True)
        st.caption("5% rynku. Zaokrąglam w górę w każdej gminie. 100 zł za wolne miejsce, 400 zł za brakujące. "
                   "Oszczędność to koszt reguły minus koszt modelu.")
        roznica = int(las.oszczednosc_zl)
        bilans = "oszczędność" if roznica > 0 else "dodatkowy koszt"
        wynik = f"{bilans} w wysokości {pl(abs(roznica))} zł" if roznica else "taki sam koszt"
        uwaga(f"{nazwa_grupy.capitalize()} · Las B względem reguły historycznej. Symulacja wskazuje na {wynik}.")
        st.caption("Porównanie eksploracyjne. Granicę 20 tys. mieszkańców wybrano podczas walidacji. "
                   "W porównaniu z regułą historyczną MAE lasu B było o 9,46% niższe w mniejszych gminach "
                   "i o 22,90% wyższe w większych. Główne kryteria dotyczą całej próby. "
                   "Rzeczywisty udział biura w rynku jest nieznany.")


def klasyfikacja(grupa):
    por = csv("porownanie")
    t = por[por.metoda.eq("B_las_bez")].iloc[0]
    liczby(("Average Precision", pl(t.ap_test,4), "walidacja " + pl(t.ap_wal,4)),
           ("ROC-AUC", pl(t.auc_test,4), "walidacja " + pl(t.auc_wal,4)),
           ("Brier", pl(t.brier_test,4), "walidacja " + pl(t.brier_wal,4)))
    st.caption("Wartości powyżej dotyczą całej ocenionej populacji. AP opisuje jakość porządkowania "
               "spadków i zależy od ich częstości. AUC mówi, jak często spadek jest wyżej niż brak "
               "spadku. Brier to średni kwadrat błędu oceny 0–1, mniej znaczy lepiej.")
    pola = {"tn":"TN", "fp":"FP", "fn":"FN", "tp":"TP", "accuracy":"Trafność",
            "precision":"Precyzja", "recall":"Czułość", "f1":"F1", "koszt":"Koszt / gminę"}
    tabela(grupa[list(pola)].astype(dict.fromkeys(["tn","fp","fn","tp"],int)).rename(columns=pola),3,True)
    st.caption("TP i TN to trafienia spadku i braku spadku. FP oznacza fałszywy alarm, FN przeoczenie. "
               "Precyzja to udział celnych alarmów, czułość to część wykrytych spadków. F1 to ich średnia "
               "harmoniczna. Bez alarmów precyzję i F1 zapisuję umownie jako 0.")
    uwaga("Las przy progu 0,80 nie ostrzegł ani razu. Spełnił limit 20% alarmów, ale zabrakło "
          "70% czułości i 10% obniżki kosztu (3 × FN + FP) wobec najtańszej reguły. "
          "Znak P001 i lista to dodatkowe porównania.")
    with st.expander("Kalibracja w teście · cała Polska"):
        k = csv("kalibracja")
        tabela(k[k.metoda=="B_las_bez"][["od","do","n","ocena","czestosc"]].rename(columns={
            "ocena":"Średnia ocena","czestosc":"Udział spadków"}),4)
        st.write("W dwóch najliczniejszych przedziałach obserwowano więcej spadków, niż sugerują oceny.")
    lista_top()


def ocena():
    nad("Walidacja 2020–2023   /   test 2025")
    st.title("Jak wypadły modele?")
    st.write("W walidacji każdy rok ma tę samą wagę. Test obejmuje jeden rok, "
             "2436 ocen na 2477 prognoz. W 41 przypadkach zabrakło ciągłości TERYT.")
    p = problem()
    t = csv("miary")
    t = t[t.problem == p].copy()
    t["metoda"] = t.metoda.map(MODELE)
    grupy = list(t.grupa.unique())
    g = st.selectbox("Zakres tabel testowych · grupy ludności według stanu z 2023 r.", grupy)
    grupa = t[t.grupa == g].set_index("metoda").rename_axis("Metoda")
    st.caption(f"Tabele dla grupy „{g}” · {int(grupa.n.iloc[0])} ocen. Wykresy i wnioski główne dotyczą całego testu.")
    if p == "P003":
        klasyfikacja(grupa)
    else:
        regresja(p, grupa, g)
    with st.expander("Jak wybrano modele przed testem?"):
        st.write("W każdym z czterech okien walidacji dochodził kolejny rok historii. "
                 "Prognozując rok 2023, można było korzystać z danych do 2021 r. "
                 "Takie przesunięcie uwzględnia czas potrzebny na publikację danych.")
        st.write("Dla P001 i P002 porównujemy średni roczny MAE. W P003 żaden model "
                 "nie spełnił warunków alarmowania, więc do porównania rankingów "
                 "użyto Average Precision. Po walidacji do testu zakwalifikowano "
                 "5 z 27 wariantów. Wyniki testu nie zmieniły wyboru głównych modeli.")
    with st.expander("Największe błędy · cały test"):
        x = csv("najwieksze")
        x = x[x.problem == p]
        n = st.selectbox("Metoda lub rodzaj pomyłki", x.metoda.unique().tolist(),
                         format_func=lambda k: MODELE.get(k,k))
        tabela(x[x.metoda.eq(n)][["gmina", "teryt", "y", "prognoza", "modul"]].rename(columns={
            "gmina":"Gmina","teryt":"TERYT","y":"Pomiar","prognoza":"Prognoza","modul":"Moduł błędu"}),4)
        st.caption("Dla P003 porównuję ocenę ryzyka z klasą 0 lub 1. Dla regresji pokazuję błąd w jednostkach celu.")
    with st.expander("Green IT · pięć pakietów"):
        tabela(zasoby(),3)
        st.write("Podaję czas treningu z metadanych i rozmiar pakietu w MB. Nie mierzyłem zużycia energii. "
                 "Do końcowego treningu zakwalifikowałem 5 z 27 wariantów. W aplikacji tylko przewiduję. "
                 "O wyborze głównych lasów B zdecydowała walidacja.")
