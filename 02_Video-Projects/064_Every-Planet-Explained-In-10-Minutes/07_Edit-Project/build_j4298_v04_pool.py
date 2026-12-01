#!/usr/bin/env python3
"""J4298 v05: pool_064_j4298_v04.json = pool v03 minus PIA00252 (NASA 'Computer Simulated Global View', Chief rejected)
plus PIA19450 (MESSENGER colour elevation, Caloris). PIA16853 and pvo_uv_790205 are already in the pool."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
H = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/03_Reference-Material/harvest_J4298_v01")
MESS = "NASA/Johns Hopkins University Applied Physics Laboratory/Carnegie Institution of Washington"
pool = json.loads((HERE / "pool_064_j4298_v03.json").read_text())
pool["entries"] = [e for e in pool["entries"] if e.get("id") != "PIA00252"]
ids = {e.get("id") for e in pool["entries"]}
assert {"PIA16853", "pvo_uv_790205"} <= ids
if "PIA19450" not in ids:
    d = json.loads((H / "nasa_api_meta" / "PIA19450.json").read_text())["collection"]["items"][0]["data"][0]
    pool["entries"].append({
        "id": "PIA19450", "file": str(H / "PIA19450.jpg"), "title": d["title"], "credit": MESS,
        "license": "Public Domain (NASA)", "upscale_max": 1.95,
        "source_url": "https://images.nasa.gov/details/PIA19450", "added_by": "J4298",
    })
(HERE / "pool_064_j4298_v04.json").write_text(json.dumps(pool, indent=2) + "\n")
print("pool entries:", len(pool["entries"]))
