"""Łączę dwa stany bez uzupełniania znikających kodów zerami."""

from .czas import pary_lat


def pary_stanow(panel):
    """Kolumny spoza klucza służą tylko do etykiety i późniejszej diagnostyki."""
    pary = pary_lat(panel)
    pola = ["teryt", "rok", "przedsiebiorcy", "powierzchnia_ha"]
    for przesuniecie, sufiks in [(1, "przed"), (0, "po")]:
        stany = panel[pola].rename(columns={
            "przedsiebiorcy": f"stan_{sufiks}", "powierzchnia_ha": f"ha_{sufiks}"
        })
        stany["rok_y"] = stany.pop("rok") + przesuniecie
        pary = pary.merge(stany, on=["teryt", "rok_y"], validate="1:1")
    pary = pary.dropna(subset=["stan_przed", "stan_po"]).copy()
    pary["y"] = pary.stan_po - pary.stan_przed
    podstawa = pary.ha_przed.where(pary.ha_przed > 0)
    pary["zmiana_ha_pct"] = 100 * (pary.ha_po - pary.ha_przed) / podstawa
    return pary
