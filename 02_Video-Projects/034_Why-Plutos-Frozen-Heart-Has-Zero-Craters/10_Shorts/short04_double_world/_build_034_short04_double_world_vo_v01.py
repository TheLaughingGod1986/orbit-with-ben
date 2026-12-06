#!/usr/bin/env python3
"""034 Pluto - Short 4 (double world) v01, stage 1: VO stem + word map + E1 timing record (J4931).

J4931 worker selection (not yet Chief-reviewed): four exact windows of the locked
pluto_frozen_heart_vo_v03.wav, 0.06 s lead, 0.18 s silent joins, 0.60 s tail. No new VO, no speed change.
In/out points set on the 10 ms RMS envelope (STT starts run 30-80 ms late).

  S1 152.38-158.74  "Why did a secret 19,000 kilometers away turn Pluto into a double world?"
  S2 161.70-172.14  "At the Naval Observatory in Flagstaff, ... images of Pluto look elongated."
  S3 172.74-178.88  "The bulge cycles back and forth over 6.39 days, Pluto's rotation period."
  S4 179.44-181.06  "They have discovered Charon,"  (clause; ends in the 0.5 s pause before "the largest")

Picture, overlays, SFX/bed, mux and gates are stage 2 (not in this file).
Writes to the NAS short folder only; touches no other Short.
"""
from __future__ import annotations

import hashlib
import json
import wave
from pathlib import Path

import numpy as np

FILM = Path("/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/"
            "034_Why-Plutos-Frozen-Heart-Has-Zero-Craters")
VO_MASTER = FILM / "02_Voiceover" / "pluto_frozen_heart_vo_v03.wav"
VO_STT = FILM / "02_Voiceover" / "stt" / "pluto_frozen_heart_vo_v03" / "stt_raw.json"
STT_SHA = "af85f3b6"  # prefix re-hashed in J4117; re-checked J4931
EXP = FILM / "10_Shorts" / "short04_double_world" / "06_Final-Exports"
STEM = "034_short04_double_world_v01"

SR, FPS = 48000, 30
LEAD, JOIN, TAIL = 0.06, 0.18, 0.60
WINDOWS = [("S1", 152.38, 158.74), ("S2", 161.70, 172.14), ("S3", 172.74, 178.88), ("S4", 179.44, 181.06)]
RAMP_S = 0.005  # click guard at each hard window edge; does not move any word time
SPOKEN_EXPANSION = {"19,000": 2, "6.39": 4}  # nineteen thousand; six point three nine


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def main() -> None:
    stt_sha = sha256(VO_STT)
    assert stt_sha.startswith(STT_SHA), stt_sha
    with wave.open(str(VO_MASTER), "rb") as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2
        nch = w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    a = a.reshape(-1, nch)
    if nch == 1:
        a = np.repeat(a, 2, axis=1)

    words = [w for w in json.loads(VO_STT.read_text())["words"] if w.get("type") == "word"]
    ramp = int(RAMP_S * SR)
    parts = [np.zeros((int(round(LEAD * SR)), 2), np.float32)]
    out_words = []
    t = LEAD
    for k, (lab, s0, s1) in enumerate(WINDOWS):
        if k:
            parts.append(np.zeros((int(round(JOIN * SR)), 2), np.float32))
            t += JOIN
        seg = a[int(round(s0 * SR)):int(round(s1 * SR))].copy()
        seg[:ramp] *= np.linspace(0, 1, ramp, dtype=np.float32)[:, None]
        seg[-ramp:] *= np.linspace(1, 0, ramp, dtype=np.float32)[:, None]
        parts.append(seg)
        for i, w in enumerate(words):
            if w["start"] >= s0 - 0.01 and w["end"] <= s1 + 0.01:
                out_words.append({
                    "word": w["text"], "start": round(t + w["start"] - s0, 3),
                    "end": round(t + w["end"] - s0, 3), "slice": lab, "source_word_index": i,
                    "source_start": w["start"], "source_end": w["end"],
                })
        t += s1 - s0
    vo_end = t
    total_s = vo_end + TAIL
    frames = int(round(total_s * FPS))
    n = frames * (SR // FPS)
    vo = np.concatenate(parts)
    vo = np.vstack([vo, np.zeros((max(0, n - len(vo)), 2), np.float32)])[:n]

    EXP.mkdir(parents=True, exist_ok=True)
    vo_p = EXP / f"{STEM}_stem_vo.wav"
    with wave.open(str(vo_p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(vo, -1, 1) * 32767).astype("<i2").tobytes())

    def at(txt: str) -> dict:
        return next(w for w in out_words if w["word"].strip(",.?").lower() == txt)

    tokens = len(out_words)
    spoken = sum(SPOKEN_EXPANSION.get(w["word"].strip(",."), 1) for w in out_words)
    gaps = [round(b["start"] - a_["end"], 3) for a_, b in zip(out_words, out_words[1:])]
    rec = {
        "short": STEM, "job": "J4931", "ruling": "J4931 worker selection (unreviewed): S1->S2->S3->S4, whole windows",
        "vo_master": VO_MASTER.name, "vo_master_sha256": sha256(VO_MASTER), "stt_sha256": stt_sha,
        "windows": WINDOWS, "lead_s": LEAD, "join_s": JOIN, "tail_s": round(frames / FPS - vo_end, 3),
        "edit_s_unrounded": round(total_s, 3), "frames": frames, "duration_s": round(frames / FPS, 3),
        "first_word_s": out_words[0]["start"], "last_word_end_s": out_words[-1]["end"],
        "planet_named_s": at("pluto")["start"],
        "e1_noun": {"word": "secret", "onset_s": at("secret")["start"]},
        "e1_surprise": {"phrase": "19,000 kilometers away", "onset_s": at("19,000")["start"],
                         "double_world_onset_s": at("double")["start"]},
        "answer_word": "Charon", "answer_start_s": at("charon")["start"],
        "answer_pct": round(100 * at("charon")["start"] / (frames / FPS), 1),
        "teach_number": {"text": "6.39 DAYS", "onset_s": at("6.39")["start"], "end_s": at("days")["end"]},
        "max_gap_s": max(gaps), "max_gap_at_s": out_words[gaps.index(max(gaps))]["end"],
        "token_count": tokens, "spoken_word_count": spoken,
        "word_count_note": "alignment-derived; the Scribe/caption count on the rendered stem is the measurement that counts",
        "stem_vo_sha256": sha256(vo_p), "words": out_words,
    }
    (EXP / f"{STEM}_words.json").write_text(json.dumps(rec, indent=2) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "words"}, indent=2))


if __name__ == "__main__":
    main()
