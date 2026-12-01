#!/usr/bin/env python3
"""J4298: pool_064_j4298_v03.json = pool v02 + every new plate used by cuts_064_j4298_v03.json (titles from NASA Images API)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
H = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/03_Reference-Material/harvest_J4298_v01")
META = H / "nasa_api_meta"
MESS = "NASA/Johns Hopkins University Applied Physics Laboratory/Carnegie Institution of Washington"
NH = "NASA/Johns Hopkins University Applied Physics Laboratory/Southwest Research Institute"
NEW = {  # file -> (id, credit)
    "GSFC_20171208_Archive_e001544.png": ("GSFC_20171208_Archive_e001544", MESS),
    "PIA10359.jpg": ("PIA10359", MESS), "PIA19247.jpg": ("PIA19247", MESS), "PIA19412.jpg": ("PIA19412", MESS),
    "GSFC_20171208_Archive_e001870.png": ("GSFC_20171208_Archive_e001870", MESS), "PIA19416.jpg": ("PIA19416", MESS),
    "GSFC_20171208_Archive_e000764.png": ("GSFC_20171208_Archive_e000764", MESS), "PIA19421.jpg": ("PIA19421", MESS),
    "PIA19419.jpg": ("PIA19419", MESS), "PIA19420.jpg": ("PIA19420", MESS), "PIA19422.jpg": ("PIA19422", MESS),
    "PIA00252.jpg": ("PIA00252", "NASA/JPL"), "PIA00259.jpg": ("PIA00259", "NASA/JPL"),
    "PIA00007_nolegend.png": ("PIA00007", "NASA/JPL/USGS"), "PIA00258.jpg": ("PIA00258", "NASA/JPL"),
    "PIA19954.jpg": ("PIA19954", NH), "PIA19957.jpg": ("PIA19957", NH),
}
pool = json.loads((HERE / "pool_064_j3023_v02.json").read_text())
have = {e["file"] for e in pool["entries"]}
for fn, (pid, credit) in NEW.items():
    f = str(H / fn)
    if f in have:
        continue
    d = json.loads((META / f"{pid}.json").read_text())["collection"]["items"][0]["data"][0]
    pool["entries"].append({
        "id": pid, "file": f, "title": d["title"], "credit": credit,
        "license": "Public Domain (NASA)", "upscale_max": 1.95,
        "source_url": f"https://images.nasa.gov/details/{pid}", "added_by": "J4298",
    })
(HERE / "pool_064_j4298_v03.json").write_text(json.dumps(pool, indent=2) + "\n")
print("pool entries:", len(pool["entries"]))
