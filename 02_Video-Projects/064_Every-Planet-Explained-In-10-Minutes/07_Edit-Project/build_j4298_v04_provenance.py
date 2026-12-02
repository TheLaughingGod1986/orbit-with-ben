#!/usr/bin/env python3
"""J4298 v05: POOL_PROVENANCE_J4298_v04.json for cuts_064_j4298_v04.json (master v05).
Carries every v03 provenance row forward re-indexed to the v04 cut list, drops PIA00252 (Chief rejected:
NASA 'Computer Simulated Global View'), and adds PIA16853, PIA19450 and pvo_uv_790205 (Chief send-back fixes)."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
prov = json.loads((HERE / "POOL_PROVENANCE_J4298_v03.json").read_text())
cuts = json.loads((HERE / "cuts_064_j4298_v04.json").read_text())
pool = {e["file"]: e for e in json.loads((HERE / "pool_064_j4298_v04.json").read_text())["entries"]}
old = {r["file"]: r for r in prov["new_or_changed_cuts"] if "PIA00252" not in r["file"]}
NEW = ("PIA16853.jpg", "PIA19450.jpg", "pvo_uv_790205.jpg")
rows, seen = [], set()
for i, c in enumerate(cuts):
    f = c["source"]
    if f in old or Path(f).name in NEW:
        key = (f, i)
        base = dict(old.get(f) or {})
        if not base:
            e = pool[f]
            base = {"id": e["id"], "title": e.get("title", ""), "credit": e.get("credit", ""),
                    "source_url": e.get("source_url", "")}
            base["sha256"] = hashlib.sha256(Path(f).read_bytes()).hexdigest()
        base.update({"cut_index": i, "row_id": c["row_id"], "timeline_in": c["timeline_in"],
                     "timeline_out": c["timeline_out"], "file": f, "framing": c.get("framing")})
        rows.append(base)
        seen.add(f)
missing = set(old) - seen
assert not missing, missing
out = {
    "job": "J4298", "date": "2026-12-01",
    "based_on": "POOL_PROVENANCE_J4298_v03.json + cuts_064_j4298_v04.json",
    "ruling": "Acting Chief (gemini) send-back on master_v04, jobs/reviews/J4298/CHIEF_RULING.md (PR #1529)",
    "spend": prov["spend"],
    "merged_pairs": prov["merged_pairs"],
    "v05_changes": [
        "cut 18 (89.05-93.80 s) PIA00252 removed -> pvo_uv_790205 (real Pioneer Venus Orbiter UV clouds)",
        "v04 cut 14 (64.30-72.83 s) split at 68.56 s: PIA19420 -> PIA16853",
        "v04 cut 15 (72.83-81.36 s) split at 77.10 s: PIA19422 -> PIA19450 (new)",
    ],
    "new_or_changed_cuts": rows,
}
(HERE / "POOL_PROVENANCE_J4298_v04.json").write_text(json.dumps(out, indent=2) + "\n")
print("rows:", len(rows))
