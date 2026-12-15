#!/usr/bin/env python3
"""J5302 v03: run the seven unchanged gates (same commands as v01/v02 builders) on the v03 master.
Read-only on inputs; writes only new v03 gate files inside 06_Final-Exports/v03/."""
import json, subprocess as sp, sys, hashlib
from pathlib import Path

REPO = Path(sys.argv[1])  # checkout (worktree at origin/main)
FILM = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters")
EXP = FILM / "10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03"
STEM = "034_short05_pluto_reclassify_v03"
out = EXP / f"{STEM}.mp4"
meta_p = EXP / f"{STEM}_meta.json"
cuts_p = EXP / "cuts_v03.json"
pool_p = EXP / "pool_v03.json"
VO = EXP / f"{STEM}_stem_vo.wav"
SFX = EXP / f"{STEM}_stem_sfx.wav"
BED = EXP / f"{STEM}_stem_bed.wav"
cover = EXP / f"{STEM}_cover.jpg"
cover_prev = EXP / f"{STEM}_cover_preview.jpg"
REPO_FILM = Path("/Users/benjaminoats/YouTube/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters")  # shared checkout holds the untracked bed (as v01/v02)
BED_MP3 = REPO_FILM / "05_Music/pluto_score_bed_v01.mp3"
if not BED_MP3.exists():
    BED_MP3 = FILM / "05_Music/pluto_score_bed_v01.mp3"
POOL_JSON = FILM / "07_Edit-Project/HARVEST_POOL_v01.json"
AIR_DATE = "2026-12-27"  # same gate-calendar reserve as v01/v02; NOT a schedule
TOTAL_S = 710 / 30
assert all(p.exists() for p in [out, meta_p, cuts_p, pool_p, VO, SFX, BED, cover, POOL_JSON, BED_MP3]), "missing input"

sys.path.insert(0, str(REPO / "scripts")); sys.path.insert(0, str(REPO / "04_Audio/tools"))
import orbit_cfr_delivery as cfr  # noqa: E402

py = sys.executable
(EXP / "picture_qa_v03").mkdir(exist_ok=True)
gates = [
    ("1. gate_shorts_open.py", [py, REPO / "00_Brand/Channel-Setup/tools/gate_shorts_open.py", "check", out,
                                "--air-date", AIR_DATE, "--meta", meta_p, "--vo", VO, "--sheet-dir", EXP]),
    ("2. picture_qa.py", [py, REPO / "scripts/picture_qa.py", out, "--cuts", cuts_p, "--pool", pool_p,
                          "--pool", POOL_JSON, "--terminal-loop", EXP / "terminal_loop_v03.json", "--out-dir", EXP / "picture_qa_v03"]),
    ("3. polish_gate.py", [py, REPO / "scripts/polish_gate.py", out, "--cuts", cuts_p,
                           "--out", EXP / "polish_gate_v03.json"]),
    ("4. music_gate.py", [py, REPO / "scripts/music_gate.py", REPO_FILM, "--bed", BED_MP3, "--video", out,
                          "--out", EXP / "music_gate_v03.json"]),
    ("5. sfx_kit.py level", [py, REPO / "scripts/sfx_kit.py", "level", "--vo", VO, "--sfx", SFX,
                             "--bed", BED, "--minutes", f"{TOTAL_S / 60:.3f}",
                             "--out", EXP / "sfx_level_v03.json"]),
    ("6. thumb_preview.py short", [py, REPO / "00_Brand/Channel-Setup/tools/thumb_preview.py", "short", cover,
                                   "--out", cover_prev]),
]
sha = hashlib.sha256(out.read_bytes()).hexdigest()
rep = [f"# Gate report: `{STEM}.mp4` (J5302, worker claudecode)", "",
       f"- File: `{out}`", f"- sha256 `{sha}`", "- Gate commands as v01/v02 (J4931 helper list), thresholds unmodified; picture_qa adds only the J5301 --terminal-loop declaration (enrolled 034_short05_pluto_reclassify_v03). Run 1 (bed path from a worktree + no loop declaration) kept as GATE_REPORT_v03_run1_invocation_errors.md.", ""]
rcs = []
for name, cmd in gates:
    g = sp.run([str(c) for c in cmd], capture_output=True, text=True, cwd=str(REPO))
    rcs.append(g.returncode)
    rep += [f"## {name} (rc={g.returncode})", "```text", (g.stdout + "\n" + g.stderr).strip()[-2500:], "```", ""]
cfr_health = cfr.assess_file(out)
(EXP / "cfr_health_v03.json").write_text(json.dumps(cfr_health, indent=2) + "\n")
cfr_rc = 0 if cfr_health.get("ok") else 1
rcs.append(cfr_rc)
rep += [f"## 7. orbit_cfr_delivery.assess_file (rc={cfr_rc})", "```json", json.dumps(cfr_health, indent=2), "```", ""]
rep += [f"Overall: {'ALL 7 rc=0' if not any(rcs) else 'FAIL rcs=' + str(rcs)}", ""]
(EXP / "GATE_REPORT_v03.md").write_text("\n".join(rep) + "\n")
print("\n".join(rep))
sys.exit(1 if any(rcs) else 0)
