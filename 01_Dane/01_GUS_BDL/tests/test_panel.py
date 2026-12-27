import hashlib
import json
from pathlib import Path

import pandas as pd

RELEASE = Path(__file__).resolve().parents[1] / "processed/bdl-v1"


def test_panel_contract():
    path = RELEASE / "panel.csv"
    manifest = json.loads((RELEASE / "manifest.json").read_bytes())
    with path.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == manifest["panel_sha256"]
    frame = pd.read_csv(path, dtype={k: "string" for k in ("teryt", "woj_kod", "powiat_kod")})
    assert frame.shape == (34690, 86)
    assert (manifest["rows"], manifest["columns"]) == frame.shape
    assert (len(manifest["keys"]), manifest["indicators"], len(manifest["derived"])) == (8, 75, 3)
    assert set(frame.rok) == set(range(2012, 2026))
    # Gmina powtarza się w kolejnych latach. Dopiero kod i rok razem
    # powinny wskazywać dokładnie jeden wiersz w wydaniu.
    assert not frame.duplicated(["teryt", "rok"]).any()
    assert frame.teryt.str.fullmatch(r"[0-9]{6}[123]").all()
    # Dwie pierwsze cyfry wskazują województwo, a cztery pierwsze powiat.
    assert frame.teryt.str[:2].equals(frame.woj_kod)
    assert frame.teryt.str[:4].equals(frame.powiat_kod)
    assert (frame.teryt == "0201011").any()
