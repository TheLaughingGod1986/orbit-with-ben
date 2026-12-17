#!/usr/bin/env python3
"""Reproducible Chief audit for OWB PR #2065 (J6240 HOS 137 packaging panel DECISION.md).

Verifies:
1. Exact SHA-256 pins of the panel inputs, PR #2065 DECISION.md, and HOS 137 locked artifacts.
2. Exact Scribe word-timing spans from hos137_part01_v01/stt_raw.json for the locked order vs
   PR #2065 section 3's proposed reorder, testing HOS locked first-minute milestones
   (studio/RULES.md lines 92, 147, 177).
3. Description v01 / section 4 checks (spoiler paragraph 2, Sources format, v04 chapter times).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import subprocess

PR2065_HEAD = "fcaff803cd3d9aceb91a273f355ed35b96ddf338"
DECISION_REL = "05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/DECISION.md"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: pathlib.Path) -> str:
    return sha256_bytes(p.read_bytes())


def extract_sentences(stt_path: pathlib.Path, max_s: float = 85.0) -> list[dict]:
    data = json.loads(stt_path.read_text(encoding="utf-8"))
    words = [w for w in data.get("words", []) if w.get("type") != "spacing"]
    out = []
    cur: list[tuple[float, float, str]] = []
    for w in words:
        s, e = w.get("start"), w.get("end")
        txt = w.get("text") or ""
        if s is None or e is None or s > max_s:
            continue
        cur.append((float(s), float(e), txt))
        if txt.endswith((".", "?", "!")):
            out.append({
                "index": len(out) + 1,
                "start_s": round(cur[0][0], 2),
                "end_s": round(cur[-1][1], 2),
                "dur_s": round(cur[-1][1] - cur[0][0], 2),
                "text": " ".join(x[2] for x in cur),
            })
            cur = []
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--owb", type=pathlib.Path, default=pathlib.Path.home() / "YouTube" / "orbit-with-ben")
    ap.add_argument("--hos", type=pathlib.Path, default=pathlib.Path.home() / "YouTube" / "History Of Science")
    args = ap.parse_args()

    owb = args.owb
    hos = args.hos
    film = hos / "02_Video-Projects" / "137_Accidental-Inventions-That-Changed-The-World"
    panel = owb / "05_Analytics" / "tests" / "panels" / "hos-137-accidental-inventions-j6234-v02"

    subprocess.run(
        ["git", "-C", str(owb), "fetch", "origin", "pull/2065/head"],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    decision_bytes = subprocess.check_output(
        ["git", "-C", str(owb), "show", f"{PR2065_HEAD}:{DECISION_REL}"]
    )
    decision_text = decision_bytes.decode("utf-8")

    files = {
        "codex_md": (panel / "codex.md", "orbit-with-ben/05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/codex.md"),
        "cursor_md": (panel / "cursor.md", "orbit-with-ben/05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/cursor.md"),
        "gemini_md": (panel / "gemini.md", "orbit-with-ben/05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/gemini.md"),
        "script_v02": (film / "01_Script" / "accidental_inventions_script_master_v02.md", "History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/01_Script/accidental_inventions_script_master_v02.md"),
        "part01_stt": (film / "02_Voiceover" / "J3739_v01" / "stt" / "hos137_part01_v01" / "stt_raw.json", "History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_v01/stt/hos137_part01_v01/stt_raw.json"),
        "pick_j6257": (film / "08_Thumbnail" / "PICK_J6257.md", "History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail/PICK_J6257.md"),
        "description_v01": (film / "11_Upload-Package" / "Descriptions" / "accidental_inventions_long_description_v01.txt", "History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/Descriptions/accidental_inventions_long_description_v01.txt"),
        "picture_plan_v04": (film / "07_Edit-Project" / "PICTURE_PLAN_v04.json", "History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/PICTURE_PLAN_v04.json"),
    }
    pins = {k: {"path": label, "sha256": sha256_file(path)} for k, (path, label) in files.items()}
    pins["pr2065_decision_md"] = {
        "pr": 2065,
        "head": PR2065_HEAD,
        "path": DECISION_REL,
        "sha256": sha256_bytes(decision_bytes),
        "bytes": len(decision_bytes),
    }

    sents = extract_sentences(files["part01_stt"][0], max_s=85.0)
    by_idx = {s["index"]: s for s in sents}

    join_s = 0.60
    blocks = [
        ("line1_greatbatch_resistor", by_idx[5]["start_s"], by_idx[6]["end_s"]),
        ("line2_instead_pulsed", by_idx[9]["start_s"], by_idx[9]["end_s"]),
        ("line3_rhythm_of_heart", by_idx[10]["start_s"], by_idx[10]["end_s"]),
        ("line4_title_question", by_idx[1]["start_s"], by_idx[1]["end_s"]),
        ("line5_promise_not_blind_luck", by_idx[2]["start_s"], by_idx[3]["end_s"]),
        ("line6_stakes_starting_in_buffalo", by_idx[4]["start_s"], by_idx[4]["end_s"]),
        ("line7_before_then_pacemakers", by_idx[11]["start_s"], by_idx[11]["end_s"]),
    ]

    cursor = 0.0
    spliced = []
    for i, (label, orig_s, orig_e) in enumerate(blocks):
        if i > 0:
            cursor = round(cursor + join_s, 2)
        dur = round(orig_e - orig_s, 2)
        new_s = round(cursor, 2)
        new_e = round(cursor + dur, 2)
        cursor = new_e
        spliced.append({
            "block": label,
            "orig_in_s": orig_s,
            "orig_out_s": orig_e,
            "dur_s": dur,
            "spliced_in_s": new_s,
            "spliced_out_s": new_e,
        })

    spliced_map = {b["block"]: b for b in spliced}

    milestones = {
        "title_question_max_s": 8.0,
        "locked_v02_title_question_s": [by_idx[1]["start_s"], by_idx[1]["end_s"]],
        "pr2065_spliced_title_question_s": [
            spliced_map["line4_title_question"]["spliced_in_s"],
            spliced_map["line4_title_question"]["spliced_out_s"],
        ],
        "pr2065_title_question_pass": spliced_map["line4_title_question"]["spliced_out_s"] <= 8.0,
        "promise_max_s": 15.0,
        "locked_v02_promise_s": [by_idx[2]["start_s"], by_idx[3]["end_s"]],
        "pr2065_spliced_promise_s": [
            spliced_map["line5_promise_not_blind_luck"]["spliced_in_s"],
            spliced_map["line5_promise_not_blind_luck"]["spliced_out_s"],
        ],
        "pr2065_promise_pass": spliced_map["line5_promise_not_blind_luck"]["spliced_out_s"] <= 15.0,
        "stakes_max_s": 25.0,
        "locked_v02_stakes_s": [by_idx[4]["start_s"], by_idx[4]["end_s"]],
        "pr2065_spliced_stakes_s": [
            spliced_map["line6_stakes_starting_in_buffalo"]["spliced_in_s"],
            spliced_map["line6_stakes_starting_in_buffalo"]["spliced_out_s"],
        ],
        "pr2065_stakes_pass": spliced_map["line6_stakes_starting_in_buffalo"]["spliced_out_s"] <= 25.0,
        "pr2065_claimed_resistor_s": 13.0,
        "actual_spliced_resistor_end_s": spliced_map["line1_greatbatch_resistor"]["spliced_out_s"],
        "pr2065_claimed_heartbeat_s": 25.0,
        "actual_spliced_heartbeat_end_s": spliced_map["line3_rhythm_of_heart"]["spliced_out_s"],
        "pr2065_claimed_continue_beat_s": 55.0,
        "actual_locked_before_then_in_s": by_idx[11]["start_s"],
        "actual_spliced_before_then_in_s": spliced_map["line7_before_then_pacemakers"]["spliced_in_s"],
    }

    desc_lines = files["description_v01"][0].read_text(encoding="utf-8").splitlines()
    para2 = desc_lines[1] if len(desc_lines) > 1 else ""
    sources_idx = next((i for i, l in enumerate(desc_lines) if l.strip() == "Sources"), -1)
    source_lines = []
    if sources_idx != -1:
        for l in desc_lines[sources_idx + 1:]:
            if not l.strip():
                break
            source_lines.append(l)

    report = {
        "job": "J6240",
        "pr": 2065,
        "pr_head": PR2065_HEAD,
        "verdict": "FIX",
        "pins": pins,
        "locked_part01_sentences_1_to_11": sents[:11],
        "pr2065_spliced_part01_at_0_60s_joins": spliced,
        "hos_first_minute_milestones": milestones,
        "splice_transition_defects": [
            {
                "join": "Line 1 -> Line 2",
                "before_tail": by_idx[6]["text"],
                "after_head": by_idx[9]["text"],
                "defect": "Drops expected negative contrast ('What would you expect... Silence, or a dead transistor.') and juxtaposes 'instead of a ten thousand ohm resistor' directly before 'Instead, Greatbatch's circuit...'.",
            },
            {
                "join": "Line 6 -> Line 7",
                "before_tail": by_idx[4]["text"],
                "after_head": by_idx[11]["text"],
                "defect": "'starting in Buffalo.' lands after the 1956 Buffalo resistor/heartbeat story has already been told, and 'Before then, external pacemakers...' loses its 1956 antecedent.",
            },
        ],
        "description_v02_defects": {
            "decision_keeps_para2_unchanged": 'Keep the second paragraph ("Follow five famous lab surprises' in decision_text,
            "para2_contains_pacemaker_spoiler": "pacemaker" in para2.lower(),
            "para2_text": para2,
            "v01_source_lines_count": len(source_lines),
            "v01_source_lines_with_what_it_backs_dash": sum(1 for l in source_lines if " — " in l),
        },
    }

    out_path = pathlib.Path(__file__).resolve().parent / "TIMING_CHECK.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")
    print("Milestones pass:", milestones["pr2065_title_question_pass"], milestones["pr2065_promise_pass"], milestones["pr2065_stakes_pass"])
    print("Para2 pacemaker spoiler:", report["description_v02_defects"]["para2_contains_pacemaker_spoiler"])
    print("v01 sources with ' — ':", report["description_v02_defects"]["v01_source_lines_with_what_it_backs_dash"], "/", len(source_lines))


if __name__ == "__main__":
    main()
