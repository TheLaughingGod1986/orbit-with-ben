#!/usr/bin/env python3
"""J4298: build cuts_064_j4298_v03.json for master v04 (Acting Chief ruling on J4288 / E2).

Reads the v03 cut list (cuts_064_j3023_v02.json, left untouched) and writes a new versioned list:
  Gate 1+2  every still in 0:00-2:04.40 is a distinct colour NASA/agency source file (zero reuse).
            Opening 0:00-32.85 keeps its <=4.0 s cadence (8 slots, 8 sources). Later same-plate
            wide/tight pairs (idx 11+12, 13+14, 16+17, 18+19) merge into single cuts, one source each.
            R11 PIA00215 -> PIA00258 overhead colour Magellan SAR (Eistla Regio), downscale-only crop + push.
  Gate 3    idx 136/137 -> full-bleed colour New Horizons PIA19954 / PIA19957 (034 shelf).
            idx 135 -> v03 re-render of the r62 graphic without the black inset box (CLOSING_GRAPHIC_V03).
£0: all plates are free NASA images; no generation.
"""
from __future__ import annotations

import json
from pathlib import Path

REPO_EDIT = Path(__file__).resolve().parent
SRC_CUTS = REPO_EDIT / "cuts_064_j3023_v02.json"
OUT_CUTS = REPO_EDIT / "cuts_064_j4298_v03.json"
NAS_FILM = Path(
    "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
    "064_Every-Planet-Explained-In-10-Minutes"
)
H4298 = NAS_FILM / "03_Reference-Material" / "harvest_J4298_v01"
H3022 = NAS_FILM / "03_Reference-Material" / "harvest_J3022_v01"
CLOSING_GRAPHIC_V03 = (
    NAS_FILM / "04_Generated-Clips" / "J4298_code_graphics_v03"
    / "code_graphic_064_r62_solar_comparison_timeline_v03.mp4"
)

# idx -> (source path, framing). crop_xyxy is always applied before the assembler's case logic.
STILLS = {
    # --- opening, <=4.0 s cadence, one source per slot ---
    0: (H4298 / "GSFC_20171208_Archive_e001544.png", {"overlay_strip": "ch01_mercury", "globe": True,
        "note": "J4298 frame 0: MESSENGER enhanced-colour Mercury globe, keyed onto navy"}),
    1: (H4298 / "PIA10359.jpg", {"crop_xyxy": [0, 300, 1012, 869],
        "note": "J4298: Caloris limb enhanced colour, full-bleed 16:9 (1.90x)"}),
    2: (H4298 / "PIA19247.jpg", {"crop_xyxy": [0, 200, 2044, 1350],
        "note": "J4298: north-polar colour perspective (wide polar)"}),
    3: (H4298 / "PIA19412.jpg", {"crop_xyxy": [400, 400, 2400, 1525],
        "note": "J4298: colour crater close (tight polar beat)"}),
    4: (H4298 / "GSFC_20171208_Archive_e001870.png", {"crop_xyxy": [0, 120, 1197, 793],
        "note": "J4298: colour sunlit surface, full-bleed (1.60x)"}),
    6: (H4298 / "PIA19416.jpg", {"crop_xyxy": [330, 0, 1752, 800],
        "note": "J4298: south-polar colour terminator plate"}),
    8: (H4298 / "GSFC_20171208_Archive_e000764.png", {"crop_xyxy": [0, 429, 1992, 1549],
        "note": "J4298: Caloris basin enhanced colour (WHO Colombo)"}),
    9: (H4298 / "PIA19421.jpg", {"note": "J4298: colour crater plate (WHEN 1965)"}),
    # --- merged later pairs: one source per merged cut ---
    11: (H4298 / "PIA19419.jpg", {"crop_xyxy": [0, 0, 1250, 1250], "globe": True,
         "note": "J4298: ONE quadrant (top-left globe) of PIA19419 only; merged idx 11+12"}),
    13: (H3022 / "PIA17386.jpg", None),  # framing copied from v03 idx 4 (its tight limb crop); merged idx 13+14
    16: (H4298 / "PIA19420.jpg", {"globe": True,
         "note": "J4298: colour topography globe ('almost no tilt'); merged idx 16+17"}),
    18: (H4298 / "PIA19422.jpg", {"crop_xyxy": [0, 135, 1664, 1071],
         "note": "J4298: colour crater field (WHEN MESSENGER 2011-15); merged idx 18+19"}),
    # --- Venus ---
    22: (H4298 / "PIA00252.jpg", {"globe": True, "note": "J4298: Magellan SAR mosaic on globe (NASA title: Computer Simulated Global View), keyed onto navy"}),
    24: (H4298 / "PIA00259.jpg", {"crop_xyxy": [0, 1200, 3520, 3180],
         "note": "J4298: overhead false-colour Magellan SAR (downscale only), replaces pvo_uv_790205"}),
    25: (H4298 / "PIA00007_nolegend.png", {"globe": True,
         "note": "J4298: Magellan colour hemisphere; colour-bar legend blacked out (3140,3800)-(4064,4064)"}),
    27: (H4298 / "PIA00258.jpg", {"crop_xyxy": [0, 300, 2943, 1955], "push_xyxy": [150, 385, 2793, 1871],
         "note": "J4298 R11: overhead colour Magellan SAR (Eistla Regio), downscale-only crop + gentle push"}),
    # --- closing ---
    136: (H4298 / "PIA19954.jpg", {"crop_xyxy": [0, 199, 1083, 808],
          "note": "J4298: colour Sputnik Planitia floating hills, full-bleed (1.77x)"}),
    137: (H4298 / "PIA19957.jpg", {"crop_xyxy": [0, 84, 1558, 960],
          "note": "J4298: colour New Horizons Pluto terrain, full-bleed; clean end-screen canvas"}),
}
MERGE_INTO = {12: 11, 14: 13, 17: 16, 19: 18}


def main() -> None:
    cuts = json.loads(SRC_CUTS.read_text(encoding="utf-8"))
    assert len(cuts) == 138
    v03_idx4_framing = dict(cuts[4].get("framing") or {})
    out = []
    for i, c in enumerate(cuts):
        if i in MERGE_INTO:
            tgt = out[-1]
            assert tgt["_src_idx"] == MERGE_INTO[i]
            tgt["timeline_out"] = c["timeline_out"]
            continue
        c = dict(c)
        c["_src_idx"] = i
        if i in STILLS:
            src, framing = STILLS[i]
            assert src.exists(), src
            if framing is None:
                framing = dict(v03_idx4_framing)
                framing["note"] = "J4298: PIA17386 single use in 0:00-2:04 (tight limb crop from v03 idx 4); merged idx 13+14"
            c["source"] = str(src)
            c["framing"] = framing
            c["video"] = False
            c["upscale"] = 1.95
            c.pop("source_in", None)
        if i == 135:
            c["source"] = str(CLOSING_GRAPHIC_V03)
            c["framing"] = {"offset": 0.0, "note": "J4298: r62 graphic re-rendered without black inset box"}
        out.append(c)
    for c in out:
        c.pop("_src_idx", None)

    # Guards: zero reuse of any still in 0:00-2:04.40, zero forbidden plates.
    early = [c for c in out if c["timeline_in"] < 124.40 and not c.get("video")]
    names = [Path(c["source"]).name for c in early]
    assert len(names) == len(set(names)), names
    banned = {"PIA00271", "PIA00233", "PIA15162", "PIA16523", "PIA19411", "PIA11364", "pvo_uv_790205",
              "PIA00215", "PIA16853"}
    for n in names:
        assert not any(b in n for b in banned), n
    for c in out:
        assert "PIA00271" not in c["source"] and "PIA00233" not in c["source"]
    assert abs(out[-1]["timeline_out"] - 701.86) < 0.01
    OUT_CUTS.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT_CUTS.name}: {len(out)} cuts; early stills unique: {len(names)}")


if __name__ == "__main__":
    main()
