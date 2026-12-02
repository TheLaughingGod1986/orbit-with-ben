#!/usr/bin/env python3
"""J4298 run 4: build cuts_064_j4298_v04.json for master v05 (Acting Chief send-back, jobs/reviews/J4298/CHIEF_RULING.md).

Reads cuts_064_j4298_v03.json (master v04, left untouched) and writes a new versioned list:
  Fix 1  cut 18 (89.05-93.80 s, R09) PIA00252 ("Computer Simulated Global View") -> pvo_uv_790205
         (real Pioneer Venus Orbiter UV clouds, keyed globe on navy, v03 framing; single use in 0:00-2:00).
  Fix 2  cut 14 (64.30-72.83 s) splits at 68.56 s: PIA19420 (ALMOST NO TILT card) -> PIA16853 (keyed colour globe).
         cut 15 (72.83-81.36 s) splits at 77.10 s: PIA19422 (MAR 2011 - APR 2015 card) -> PIA19450
         (new: MESSENGER MDIS + MLA colour elevation over Caloris / Pantheon Fossae, downscale-only crop
         that drops the "MESSENGER 2004-2015" caption).
£0: all plates are free NASA images; no generation.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

REPO_EDIT = Path(__file__).resolve().parent
SRC_CUTS = REPO_EDIT / "cuts_064_j4298_v03.json"
OUT_CUTS = REPO_EDIT / "cuts_064_j4298_v04.json"
NAS_FILM = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
    "064_Every-Planet-Explained-In-10-Minutes"
)
H4298 = NAS_FILM / "03_Reference-Material" / "harvest_J4298_v01"
H3022 = NAS_FILM / "03_Reference-Material" / "harvest_J3022_v01"
PVO = Path(
    "/Volumes/data/mac-mini-archive/2026-10-24/YouTube/orbit-with-ben/02_Video-Projects/"
    "023_What-Happened-To-Venus/07_Edit-Project/nasa_pool_v01/pioneer/pvo_uv_790205.jpg"
)


def main() -> None:
    cuts = json.loads(SRC_CUTS.read_text(encoding="utf-8"))
    assert len(cuts) == 134, len(cuts)
    assert "PIA19420" in cuts[14]["source"] and abs(cuts[14]["timeline_in"] - 64.30) < 0.01
    assert "PIA19422" in cuts[15]["source"] and abs(cuts[15]["timeline_out"] - 81.36) < 0.01
    assert "PIA00252" in cuts[18]["source"] and abs(cuts[18]["timeline_in"] - 89.05) < 0.01

    out = []
    for i, c in enumerate(cuts):
        c = copy.deepcopy(c)
        if i == 14:
            a, b = c, copy.deepcopy(c)
            a["timeline_out"] = 68.56
            a["framing"]["note"] = "J4298 v05: colour topography globe ('almost no tilt'), 4.26 s"
            b["timeline_in"] = 68.56
            b["source"] = str(H3022 / "PIA16853.jpg")
            b["upscale"] = 1.0
            b["framing"] = {"crop": "full 16:9 or framed inset <=1.95x",
                            "note": "J4298 v05: PIA16853 keyed colour Mercury globe, single use in 0:00-2:00"}
            out += [a, b]
            continue
        if i == 15:
            a, b = c, copy.deepcopy(c)
            a["timeline_out"] = 77.10
            a["framing"]["note"] = "J4298 v05: colour crater field (WHEN MESSENGER 2011-15), 4.27 s"
            b["timeline_in"] = 77.10
            b["source"] = str(H4298 / "PIA19450.jpg")
            b["upscale"] = 1.95
            b["framing"] = {"crop_xyxy": [1500, 1150, 5057, 3151],
                            "note": "J4298 v05: MESSENGER colour elevation over Caloris (Pantheon Fossae), "
                                    "downscale-only crop drops caption text"}
            out += [a, b]
            continue
        if i == 18:
            c["source"] = str(PVO)
            c["upscale"] = 1.15
            c["framing"] = {"crop": "full 16:9 or framed inset <=1.95x",
                            "note": "J4298 v05: real Pioneer Venus Orbiter UV clouds (replaces simulated PIA00252)"}
        out.append(c)

    early = [c for c in out if c["timeline_in"] < 124.40 and not c.get("video")]
    names = [Path(c["source"]).name for c in early]
    assert len(names) == len(set(names)), names
    banned = {"PIA00271", "PIA00233", "PIA00252", "PIA15162", "PIA16523", "PIA19411", "PIA11364", "PIA00215"}
    for n in names:
        assert not any(b in n for b in banned), n
    for c in out:
        assert not any(b in c["source"] for b in ("PIA00271", "PIA00233", "PIA00252")), c["source"]
        assert Path(c["source"]).exists(), c["source"]
    for x, y in zip(out, out[1:]):
        assert y["timeline_in"] >= x["timeline_out"] - 1e-6
    assert abs(out[-1]["timeline_out"] - 701.86) < 0.01
    OUT_CUTS.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT_CUTS.name}: {len(out)} cuts; early stills unique: {len(names)}")


if __name__ == "__main__":
    main()
