import hashlib, json, sys
from pathlib import Path
E_DIR = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports")
REPO = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
def ev(p): p = Path(p).resolve(); return {"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
stem = "034_short03_frozen_fossil_v01"
vo = E_DIR / f"{stem}_stem_vo.wav"
wd = json.loads((E_DIR / f"{stem}_words.json").read_text())
lw = E_DIR / f"{stem}_loop_words.json"
vsha = hashlib.sha256(vo.read_bytes()).hexdigest()
lw.write_text(json.dumps({"vo_sha256": vsha, "words": [{"end": round(float(w["end"]), 3)} for w in wd["words"]]}, indent=1))
pool = json.loads(Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/HARVEST_POOL_v01.json").read_text())
fly = [a["local_path"] for a in pool["assets"] if "Pluto_Flyby_14" in a["local_path"]][0]
c = {"version": 1, "format": "short", "cut": 8, "duration": round(713 / 30, 3),
     "last_vo_word": round(float(wd["words"][-1]["end"]), 3),
     "prescription": ev(REPO / "jobs/reviews/J4117/REVIEW.md"), "words": ev(lw), "vo": ev(vo), "source": ev(fly),
     "source_in": 12.4, "source_out": 13.0,
     "framing": {"crop": [560, 0, 608, 1080], "output": [1080, 1920]}}
out = E_DIR / "terminal_loop_contract_v01.json"
out.write_text(json.dumps(c, indent=2) + "\n"); print(out)
