#!/usr/bin/env python3
"""034 Pluto - Short 5 (Why Did Astronomers Reclassify Pluto?) v01, stage 1: VO stem + word map + E1 timing record (J4936).

Compliant existing-VO selection for J4936 (fixing J4931's rejected 034 Charon opener):
two clean grammatical clauses from locked pluto_frozen_heart_vo_v03.wav, zero new VO,
zero speed change, preserving short04_double_world v01 and all prior assets untouched.

  S1 249.540-251.940  "Why did astronomers reclassify Pluto"
                      (complete grammatical finite question clause from S27; 0.380 s silence before "in")
  S2 283.320-303.900  "After astronomers found similar worlds in the Kuiper Belt, a disk-like zone
                       beyond Neptune from 30 to 50 astronomical units from the Sun, formed 4.5
                       billion years ago, the International Astronomical Union reclassified Pluto
                       as a dwarf planet because other objects might cross its orbital path."
                      (complete self-contained sentence from S30; 0.460 s silence after "2006,")

No audio perception or listening is claimed; all timings and edge envelopes are measured from
the locked Scribe alignment and WAV RMS samples. Eventual watch/listen review remains required.
"""
from __future__ import annotations

import hashlib
import json
import math
import wave
from pathlib import Path

import numpy as np

FILM = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
            "034_Why-Plutos-Frozen-Heart-Has-Zero-Craters")
VO_MASTER = FILM / "02_Voiceover" / "pluto_frozen_heart_vo_v03.wav"
VO_STT = FILM / "02_Voiceover" / "stt" / "pluto_frozen_heart_vo_v03" / "stt_raw.json"
STT_SHA_PREFIX = "af85f3b6"
EXP = FILM / "10_Shorts" / "short05_pluto_reclassify" / "06_Final-Exports"
STEM = "034_short05_pluto_reclassify_v01"

SR, FPS = 48000, 30
LEAD = 0.040   # 40 ms digital lead + 20 ms source room silence -> 60 ms acoustic onset, 120 ms alignment onset
JOIN = 0.020   # 20 ms digital join between clean silence tails -> 0.220 s alignment breath (<0.25 s)
TAIL = 0.620   # -> 23.667 s (710 frames); 0.727 s alignment loop tail (<1.2 s)
WINDOWS = [
    ("S1", 249.540, 251.940),
    ("S2", 283.320, 303.900),
]
RAMP_S = 0.005  # 5 ms linear edge click guard strictly inside silence margins
# Locked script line 54 speaks "4.5" as "four point five" (3 words); "30" -> "thirty" (1), "50" -> "fifty" (1).
SPOKEN_EXPANSION = {"4.5": 3}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def rms_db(samples: np.ndarray) -> float:
    if len(samples) == 0:
        return -120.0
    val = float(np.sqrt(np.mean(samples.astype(np.float64) ** 2)))
    return round(20.0 * math.log10(max(val, 1e-6)), 2)


def measure_edge_envelopes(a_mono: np.ndarray, t_s: float) -> dict:
    """Measure 20 ms RMS dBFS windows immediately before and after a source cut timestamp."""
    idx = int(round(t_s * SR))
    step = int(0.020 * SR)
    return {
        "source_s": t_s,
        "pre_40_to_20ms_dbfs": rms_db(a_mono[max(0, idx - 2 * step):max(0, idx - step)]),
        "pre_20_to_0ms_dbfs": rms_db(a_mono[max(0, idx - step):idx]),
        "post_0_to_20ms_dbfs": rms_db(a_mono[idx:idx + step]),
        "post_20_to_40ms_dbfs": rms_db(a_mono[idx + step:idx + 2 * step]),
    }


def main() -> None:
    stt_sha = sha256(VO_STT)
    assert stt_sha.startswith(STT_SHA_PREFIX), stt_sha
    with wave.open(str(VO_MASTER), "rb") as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2
        nch = w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    a = a.reshape(-1, nch)
    if nch == 1:
        a = np.repeat(a, 2, axis=1)
    a_mono = a[:, 0]

    words = [w for w in json.loads(VO_STT.read_text())["words"] if w.get("type") == "word"]
    ramp = int(RAMP_S * SR)
    parts = [np.zeros((int(round(LEAD * SR)), 2), np.float32)]
    out_words = []
    splice_envelopes = []
    t = LEAD
    for k, (lab, s0, s1) in enumerate(WINDOWS):
        if k:
            parts.append(np.zeros((int(round(JOIN * SR)), 2), np.float32))
            t += JOIN
        seg = a[int(round(s0 * SR)):int(round(s1 * SR))].copy()
        seg[:ramp] *= np.linspace(0, 1, ramp, dtype=np.float32)[:, None]
        seg[-ramp:] *= np.linspace(1, 0, ramp, dtype=np.float32)[:, None]
        parts.append(seg)
        splice_envelopes.append({
            "slice": lab,
            "in_edge": measure_edge_envelopes(a_mono, s0),
            "out_edge": measure_edge_envelopes(a_mono, s1),
            "output_start_s": round(t, 3),
            "output_end_s": round(t + (s1 - s0), 3),
        })
        for i, w in enumerate(words):
            if w["start"] >= s0 - 0.01 and w["end"] <= s1 + 0.01:
                out_words.append({
                    "word": w["text"],
                    "start": round(t + w["start"] - s0, 3),
                    "end": round(t + w["end"] - s0, 3),
                    "slice": lab,
                    "source_word_index": i,
                    "source_start": w["start"],
                    "source_end": w["end"],
                })
        t += s1 - s0

    vo_end = t
    total_s = vo_end + TAIL
    frames = int(round(total_s * FPS))
    n = frames * (SR // FPS)
    vo = np.concatenate(parts)
    vo = np.vstack([vo, np.zeros((max(0, n - len(vo)), 2), np.float32)])[:n]

    # Measure first acoustic onset (> -40 dBFS in 10 ms step) on rendered VO stem
    vo_mono = vo[:, 0]
    step10 = int(0.010 * SR)
    acoustic_onset_s = None
    for i in range(0, len(vo_mono), step10):
        if rms_db(vo_mono[i:i + step10]) > -40.0:
            acoustic_onset_s = round(i / SR, 3)
            break

    EXP.mkdir(parents=True, exist_ok=True)
    vo_p = EXP / f"{STEM}_stem_vo.wav"
    with wave.open(str(vo_p), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(vo, -1, 1) * 32767).astype("<i2").tobytes())

    def at(txt: str, slice_lab: str | None = None) -> dict:
        for w in out_words:
            if slice_lab and w["slice"] != slice_lab:
                continue
            if w["word"].strip(",.?").lower() == txt.lower():
                return w
        raise KeyError(f"{txt} not found in {slice_lab}")

    dur_s = round(frames / FPS, 3)
    s1_words = [w for w in out_words if w["slice"] == "S1"]
    s2_words = [w for w in out_words if w["slice"] == "S2"]
    s1_gaps = [
        {
            "after": a_["word"],
            "before": b["word"],
            "gap_s": round(b["start"] - a_["end"], 3),
            "out_start_s": a_["end"],
            "out_end_s": b["start"],
        }
        for a_, b in zip(s1_words, s1_words[1:])
    ]
    all_gaps = [
        {
            "after": a_["word"],
            "before": b["word"],
            "gap_s": round(b["start"] - a_["end"], 3),
            "out_start_s": a_["end"],
            "out_end_s": b["start"],
        }
        for a_, b in zip(out_words, out_words[1:])
    ]
    gaps_4_to_8 = [g for g in all_gaps if g["out_end_s"] > 4.0 and g["out_start_s"] < 8.0]

    tokens = len(out_words)
    spoken = sum(SPOKEN_EXPANSION.get(w["word"].strip(",."), 1) for w in out_words)
    hyphen_split = spoken + sum(1 for w in out_words if "-" in w["word"])

    reclass_s1 = at("reclassify", "S1")
    pluto_s1 = at("pluto", "S1")
    reclass_s2 = at("reclassified", "S2")
    dwarf_s2 = at("dwarf", "S2")
    because_s2 = at("because", "S2")

    rec = {
        "short": STEM,
        "job": "J4936",
        "parent_job": "J4931",
        "film": "OWB:034",
        "exact_long_title_records": "Why Does Pluto Have a Heart? (And Why It Has Zero Craters)",
        "exact_long_video_id": "jaAIgi5WuSM",
        "proposed_one_question_title": "Why Did Astronomers Reclassify Pluto?",
        "audio_perception_claimed": False,
        "moving_video_perception_claimed": False,
        "vo_master": VO_MASTER.name,
        "vo_master_sha256": sha256(VO_MASTER),
        "stt_sha256": stt_sha,
        "windows": WINDOWS,
        "lead_s": LEAD,
        "join_s": JOIN,
        "tail_pad_s": round(dur_s - vo_end, 3),
        "frames": frames,
        "duration_s": dur_s,
        "first_word_alignment_s": out_words[0]["start"],
        "first_word_acoustic_onset_s": acoustic_onset_s,
        "last_word_end_s": out_words[-1]["end"],
        "loop_tail_from_last_word_s": round(dur_s - out_words[-1]["end"], 3),
        "named_subject": {
            "word": pluto_s1["word"],
            "onset_s": pluto_s1["start"],
            "end_s": pluto_s1["end"],
            "limit_s": 2.5,
            "pass": pluto_s1["start"] <= 2.5,
        },
        "e1_surprise": {
            "word": reclass_s1["word"],
            "onset_s": reclass_s1["start"],
            "end_s": reclass_s1["end"],
            "onset_limit_s": 1.5,
            "onset_pass": reclass_s1["start"] <= 1.5,
            "end_pass": reclass_s1["end"] <= 1.5,
            "note": "Passes at word onset <=1.5 s under J4117 convention; NOT an end-time pass (end 1.780 s > 1.5 s).",
        },
        "sentence_1_gaps": s1_gaps,
        "sentence_1_max_gap_s": max(g["gap_s"] for g in s1_gaps),
        "first_bridge_breath_alignment_s": round(s2_words[0]["start"] - s1_words[-1]["end"], 3),
        "window_4_to_8s_max_gap": max(gaps_4_to_8, key=lambda g: g["gap_s"]) if gaps_4_to_8 else None,
        "payoff_70pct_threshold_s": round(0.70 * dur_s, 3),
        "real_answer_markers": {
            "reclassified_s": reclass_s2["start"],
            "reclassified_pct": round(100.0 * reclass_s2["start"] / dur_s, 1),
            "dwarf_planet_s": dwarf_s2["start"],
            "dwarf_planet_pct": round(100.0 * dwarf_s2["start"] / dur_s, 1),
            "because_clause_s": because_s2["start"],
            "because_clause_pct": round(100.0 * because_s2["start"] / dur_s, 1),
            "pass_after_70pct": reclass_s2["start"] >= 0.70 * dur_s and because_s2["start"] >= 0.70 * dur_s,
        },
        "token_count": tokens,
        "spoken_word_count": spoken,
        "spoken_word_count_hyphen_split": hyphen_split,
        "word_count_note": "Alignment/script derived (53 spoken, 54 hyphen-split, 51 tokens); matches J4936 precedent (do not pad). Final stem Scribe/caption check runs at build.",
        "verbatim_text": "Why did astronomers reclassify Pluto? " + " ".join(w["word"] for w in s2_words),
        "loop_wording": "...because other objects might cross its orbital path. -> Why did astronomers reclassify Pluto?",
        "splice_envelopes": splice_envelopes,
        "stem_vo_path": str(vo_p),
        "stem_vo_sha256": sha256(vo_p),
        "words": out_words,
    }
    (EXP / f"{STEM}_words.json").write_text(json.dumps(rec, indent=2) + "\n")
    summary = {k: v for k, v in rec.items() if k != "words"}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
