"""Testy przygotowania cech, podziału gmin i interpretacji błędów.

Na prostych przykładach sprawdzamy mianownik udziałów i ciągłość historii.
Na danych panelu kontrolujemy m.in. skalowanie, przypisanie do najbliższego
centroidu, wyszukiwanie sąsiadów oraz zgodność z wynikami regresji.

Część testów dopasowuje modele opisowe. Do kontroli samego wydania bez
treningu służy osobny plik test_wydanie_segmentow.py.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from scipy.spatial.distance import cdist

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import badanie
from badanie import dopasuj_rok, przekroj_2024, wczytaj
from opis_segmentow import regresja_06
from segmentacja import POLA, cechy, dopasuj, podobne, przeksztalc, przyklady


@pytest.fixture(scope="module")
def panel():
    return wczytaj()


@pytest.fixture(scope="module")
def wynik():
    return przekroj_2024()


def test_udzialy_zachowuja_luke_i_kod(panel):
    # W sekcjach jest 9 z 10 osób. Udział budownictwa powinien wynieść 90%, a nie 100%.
    przyklad = panel.tail(1).copy()
    przyklad["teryt"] = "0201011"
    przyklad["przedsiebiorcy"] = 10
    for kod in POLA["A"]:
        przyklad["stan_" + kod] = 9 if kod == "F" else 0
    x = cechy(przyklad, 2024, "A")
    assert x.loc["0201011", "F"] == 90
    assert x.to_numpy().sum() == 90
    assert cechy(przyklad.assign(przedsiebiorcy=0), 2024, "A").empty


def test_piec_zmian_wymaga_szesciu_stanow():
    dane = pd.DataFrame({
        "teryt": "0201011", "rok": range(2019, 2025),
        "przedsiebiorcy": [100, 110, 110, 110, 110, 110],
        "rejestracje": 8, "wyrejestrowania": 2,
    })
    # Tempa 10%, 0%, 0%, 0%, 0% dają średnią 2% i odchylenie 4 p.p. Odwracamy kolejność wierszy.
    x = cechy(dane.iloc[::-1], 2024, "B").iloc[0]
    assert x.tempo == 2 and x.zmiennosc == pytest.approx(4, abs=1e-12)
    assert x.rotacja == pytest.approx((10 + 4 * 1000 / 110) / 5)
    for i in [0, 3]:
        assert cechy(dane.drop(i), 2024, "B").empty
    assert cechy(dane.assign(przedsiebiorcy=0), 2024, "B").empty


def test_c_bez_kolumn_przedsiebiorczosci(panel):
    # Usunięcie danych o JDG nie powinno wpłynąć na żaden z pięciu wskaźników C.
    tylko_spoleczne = panel[[
        "teryt", "rok", "ludnosc", "powierzchnia_ha", "wiek_przed", "wiek_prod", "wiek_po",
        "bezrobotni", "pracujacy_grudzien", "saldo_migracji", "przyrost_naturalny",
        "dochody_zl", "dochody_wlasne_zl", "wydatki_inwest_zl",
    ]]
    pd.testing.assert_frame_equal(cechy(panel, 2024, "C"), cechy(tylko_spoleczne, 2024, "C"))


def test_odrzucam_bledny_klucz_i_zamkniety_rok(panel):
    with pytest.raises(ValueError):
        cechy(pd.concat([panel, panel]), 2024, "A")
    with pytest.raises(ValueError):
        cechy(panel.assign(teryt="123"), 2024, "B")
    with pytest.raises(ValueError):
        wczytaj(2025)


@pytest.mark.parametrize("wariant,n", [("A", 2477), ("B", 2428), ("C", 2477)])
def test_przyszlosc_i_kolejnosc_nie_zmieniaja_roku(panel, wariant, n):
    # Sprawdzamy, czy obecność 2024 r. w panelu nie zmieni wyniku dla 2023 r.
    pelne = dopasuj_rok(panel, 2023, wariant)
    skrocone = dopasuj_rok(panel.loc[panel.rok <= 2023].iloc[::-1], 2023, wariant)
    assert len(pelne.grupa) == n
    pd.testing.assert_frame_equal(pelne.X, skrocone.X)
    pd.testing.assert_series_equal(pelne.grupa, skrocone.grupa)


def test_skala_tylko_z_treningu(panel):
    x = cechy(panel, 2023, "C")
    # Po przypisaniu pozostałych gmin średnie użyte do skalowania muszą pozostać bez zmian.
    trening, nowe = x.iloc[:500], x.iloc[500:]
    model = dopasuj_rok(panel, 2023, "C", trening.index)
    oczekiwane = przeksztalc(trening, "C").mean()
    np.testing.assert_allclose(model.skala.mean_, oczekiwane)
    assert len(model.przypisz(nowe)) == len(nowe)
    np.testing.assert_allclose(model.skala.mean_, oczekiwane)
    pd.testing.assert_series_equal(model.przypisz(trening), model.grupa)
    with pytest.raises(ValueError):
        dopasuj(x.assign(teryt=x.index), "C")


@pytest.mark.parametrize("wariant", ["A", "B", "C"])
def test_przydzial_i_sasiedzi(wynik, wariant):
    modele, tabela, wskazniki = wynik
    p = modele[wariant]
    # Niezależnie liczymy odległości do wszystkich centroidów i wybieramy najmniejszą.
    dystans = cdist(p.X, p.model.cluster_centers_)
    np.testing.assert_array_equal(dystans.argmin(axis=1), p.model.labels_)
    przyklad = przyklady(p, tabela)
    assert len(przyklad) == 2 * p.model.n_clusters
    assert przyklad["do_granicy"].min() >= 0
    kod = "0206011"
    bliskie = podobne(kod, wariant, modele, tabela.join(wskazniki))
    # Pierwszy z sześciu wierszy powinien zawierać Karpacz z odległością zero.
    odleglosci = cdist(p.X.loc[[kod]], p.X)[0]
    oczekiwane = p.X.index[np.argsort(odleglosci, kind="stable")[:6]]
    assert list(bliskie.index) == list(oczekiwane)
    assert bliskie.index.is_unique and bliskie.index[0] == kod
    np.testing.assert_allclose(bliskie.odleglosc, np.sort(odleglosci)[:6])


def test_brak_historii_i_bledny_kod(wynik):
    modele, tabela, _ = wynik
    brak = tabela.loc[~tabela.dostepny_B]
    assert len(brak) == 73 and brak[["B", "profil_B"]].isna().all().all()
    for kod in [brak.index[0], "201011", "nieznany"]:
        with pytest.raises(ValueError):
            podobne(kod, "B", modele, tabela)


def test_plik_i_nienadpisywanie(wynik, tmp_path, monkeypatch):
    _, tabela, _ = wynik
    assert len(tabela) == 2477 and tabela.index.is_unique
    assert tabela.A.value_counts().to_dict() == {"A1": 1081, "A2": 1355, "A3": 41}
    zapis = pd.read_csv(badanie.WYNIK, dtype={"teryt": "string"}).set_index("teryt")
    pd.testing.assert_frame_equal(tabela, zapis)
    # Próbę zapisu i celową zmianę pliku wykonujemy wyłącznie w katalogu tymczasowym.
    cel = tmp_path / "wynik.csv"
    monkeypatch.setattr(badanie, "WYNIK", cel)
    badanie.zapisz_lub_sprawdz(tabela)
    assert cel.read_bytes() == tabela.to_csv(index_label="teryt", lineterminator="\n").encode()
    cel.write_text("inna wersja")
    with pytest.raises(ValueError):
        badanie.zapisz_lub_sprawdz(tabela)
    assert cel.read_text() == "inna wersja"


def test_bledy_z_pominieciem_powiatu(panel, wynik):
    g = panel.loc[panel.rok == 2024].set_index("teryt")
    r = regresja_06(g)
    assert r.groupby(g.powiat_kod).czesc.nunique().eq(1).all()
    assert r.czesc.nunique() == 5 and r.notna().all().all()
    np.testing.assert_allclose(r.groupby("czesc").blad_bezwzgledny.mean(),
                               [13.257, 12.431, 12.264, 13.469, 13.545], atol=0.001)
    # Dodatnia reszta w każdym wierszu A3 oznacza, że model zaniżył wszystkie oszacowania w tej grupie.
    a3 = wynik[1].A.eq("A3")
    assert r.loc[a3, "reszta"].gt(0).all()
    assert r.loc[a3, "blad_bezwzgledny"].mean() == pytest.approx(78.06, abs=0.01)
