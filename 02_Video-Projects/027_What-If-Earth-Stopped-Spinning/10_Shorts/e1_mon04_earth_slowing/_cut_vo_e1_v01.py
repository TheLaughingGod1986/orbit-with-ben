#!/usr/bin/env python3
"""J4316: cut the 027 E1 Short A VO from earth_spin_vo_v01.wav (J4310 cut plan, J4293 ruling 1).

Four sentences, in-point from the RMS envelope (onset - 0.04 s), out = last word end + 0.06 s, sentence gaps closed so the
silence between sentences is 0.28 s. 8 ms fades at every edge. Writes the VO wav, a words.json in Short time and a
join report (RMS of the 20 ms either side of each cut, to flag clipped words). £0, local only.
"""
import json, sys
from pathlib import Path
import subprocess
import numpy as np

HERE = Path(__file__).resolve().parent
FILM = HERE.parents[1]
SRC = FILM / "02_Voiceover/earth_spin_vo_v01.wav"
WORDS = FILM / "02_Voiceover/words.json"
SEGS = [(267.62, 270.16), (271.00, 274.52), (275.10, 283.16), (284.12, 287.20)]  # first word start, last word end
# Source in-points from the 20 ms RMS envelope (onset rises above -50 dB at 267.54 (10 ms bins; seg 1 cut tight at 267.535 to keep gate 2 as low as a clean cut allows), 270.98, 275.04, 284.04 s);
# words.json starts are 30-80 ms late, so first word start - 0.04 clipped three onsets.
SRC_IN = [267.535, 270.94, 275.00, 284.00]
PRE, POST, GAP, FADE = 0.04, 0.06, 0.28, 0.008

sr = 48000
_pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
x = np.frombuffer(_pcm, dtype=np.float32).reshape(-1, 2).astype(np.float64)
raw = json.loads(WORDS.read_text()); words = raw.get("words", raw) if isinstance(raw, dict) else raw
out, new_words, joins, t = [], [], [], 0.0
for i, (a, b) in enumerate(SEGS):
    s0, s1 = SRC_IN[i], b + POST
    seg = x[int(round(s0 * sr)):int(round(s1 * sr))].copy()
    n = int(FADE * sr); ramp = np.linspace(0, 1, n)[:, None]
    seg[:n] *= ramp; seg[-n:] *= ramp[::-1]
    def rms(lo, hi):
        z = x[int(lo * sr):int(hi * sr)]; return float(20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9))
    joins.append({"seg": i + 1, "src_in": round(s0, 3), "src_out": round(s1, 3), "short_in": round(t, 3),
                  "rms_db_20ms_before_in": round(rms(s0 - 0.02, s0), 1), "rms_db_20ms_after_out": round(rms(s1, s1 + 0.02), 1)})
    for w in words:
        if a - 1e-6 <= w["start"] <= b + 1e-6:
            new_words.append({"word": (w.get("word") or w.get("text")).strip(),
                              "start": round(w["start"] - s0 + t, 3), "end": round(w["end"] - s0 + t, 3)})
    out.append(seg); t += len(seg) / sr
    if i + 1 < len(SEGS):
        g = GAP - POST - (SEGS[i + 1][0] - SRC_IN[i + 1])  # word-to-word gap (words.json) = GAP
        out.append(np.zeros((int(round(g * sr)), x.shape[1]))); t += int(round(g * sr)) / sr
y = np.concatenate(out)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "2", "-ar", str(sr), "-i", "-", "-c:a", "pcm_s24le", str(HERE / "e1_earth_vo_v01.wav")], input=y.astype(np.float32).tobytes(), check=True)
(HERE / "words.json").write_text(json.dumps({"source": SRC.name, "segments_src": SEGS, "words": new_words}, indent=1) + "\n")
rep = {"duration_s": round(len(y) / sr, 3), "sr": sr, "joins": joins,
       "sentence_gaps_s": [round(new_words[j]["start"] - new_words[j - 1]["end"], 3) for j in range(1, len(new_words)) if new_words[j - 1]["word"][-1] in ".?!"]}
(HERE / "vo_cut_report_v01.json").write_text(json.dumps(rep, indent=1) + "\n")
print(json.dumps(rep, indent=1))
