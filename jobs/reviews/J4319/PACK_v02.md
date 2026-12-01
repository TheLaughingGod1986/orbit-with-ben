# J4337: OWB 025 E1 Short C "Mars kills robots slowly" v02 (Fri 8 Jan 2027)

Worker pack (claudecode). Not a PASS. £0, no YouTube writes. This is the Chief FIX on J4319 v01 (sha 7ff5c203): caption 2 is the only change.
Parked for Chief review. Then the listen + watch job runs, and Ben watches the cut.

## Cut
- NAS: `025_Could-A-Robot-Survive-On-Mars/10_Shorts/e1_fri08_mars_kills_robots/06_Final-Exports/025_e1_mars_kills_robots_v02.mp4`
  sha256 08544a78177b11cb0577128b2a3c10bbf3485f5947fb300fa105e6fadbf0f411. Also copied to `10_Shorts/` (SHA-256 verified). v01 is left where it was.
- 17.30 s, 1080x1920, 30 fps. AAC -14.1 LUFS, TP -2.2 dBTP (same as v01).

## The change
v01 caption 2 read "slowly It does": the pickup's "slowly" has no full stop in words.json, so the 3-word chunker ran on into the next sentence.
v02 splits that one chunk at the sentence end. The other chunks are unchanged, so the captions downstream don't shift:

| # | v01 | v02 |
|---|---|---|
| 1 | Mars kills robots 0.04-1.16 | same |
| 2 | slowly It does 1.16-2.12 | **slowly 1.16-1.86** |
| 3 | | **It does 1.86-2.12** |
| next | not melt them 2.12-3.14 … Could Orbit? | same, unchanged |

Assembler diff (`_assemble_025_e1_mars_v02.py` vs v01): STEM/WORK renamed to v02; words keep their `src` field; `caption_chunks` splits a chunk after the pickup's "slowly". Nothing else.

## Proof that nothing else moved
- VO, bed and SFX stems and `cuts.json`: byte-identical to v01 (same sha256: vo 3b03c48e…, bed b4b8f001…, sfx a69b754b…, cuts 147cacd6…).
- Picture vs v01 (ffmpeg PSNR per frame): from 4.0 s to the end every frame is bit-identical. The real change is 1.16-2.12 s (caption area, 27 dB).
  0-1 s and 3-4 s show ≥44 dB re-encode ripple from x264 sharing a GOP with the changed frames. You can't see it.
- Accepted as in v01 (Chief): Orbit not on screen for "Could Orbit?"; S05 low-detail WARN.

## Gates (all rc 0)
gate_shorts_open PASS (also `--last 10`: PASS, no near opens, `gate_last10_v02.txt`); thumb_preview frame0 and cover PASS; sfx level PASS (VO -16.2, SFX -38.2 LUFS);
music_gate PASS; polish_gate PASS (the same one WARN: S05 low detail, 2.30x); picture_qa PASS (0 of 9 cuts fail).
