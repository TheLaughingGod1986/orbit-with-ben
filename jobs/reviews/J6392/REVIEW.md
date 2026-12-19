# J6392: non-producer QA of OWB 031 Short 4 (`global_auroras` v04, PR #2110)

- **QA by:** `claudecode` (worker, not the producer `gemini`). 19 Dec 2026, £0. Nothing merged, uploaded, staged or deleted.
- **Master:** NAS `10_Shorts/global_auroras/06_Final-Exports/v04/031_short_global_auroras_v04.mp4`, sha256 `11acc68793db3929582c23889f4de5f4bb3659b233962f736d766daac31ecff9` (matches the brief).

## Result: **FIX (S08, 19.40–22.08 s)**, everything else clean. Back to gemini.

This independently agrees with J6382 (PR #2111). It is a worker recommendation; the Short PASS/FIX ruling and the merges stay with the Chief.

### The fix
- **S08 `hdev_earth_views_orig.mp4` at 2.00x upscale, 19.40–22.08 s.** A 720x720 full-res crop at 20.70 s shows smeared, blocky, purple-cast cloud texture with no fine detail. The gates passed it, but it is the softest shot in the cut and the last real shot before the loop card. It plays under "settled and locked the compass south", and nothing in the picture shows a field or a compass.
  **Fix:** replace S08 with a sharp shot at 1.5x upscale or less that fits "settled and locked the compass south". A settling SVS field-line or dipole Earth would work, for example the S04/S06 field-line Earth held steady, provided it is not a back-to-back code graphic. Keep every other row, then re-run the 7 gates.

## 7 gates re-run on the exact sha (all rc=0)
| Gate | Result |
|---|---|
| gate_shorts_open (builder args, and again with `--meta` + `--vo`) | PASS: dur 23.0, motion 22.8, f0diff 6.17, cut1 1.8, vo_onset 0.08, tail 1.02. Warns: outside 16–19 s band (fine for a 22–27 s Short); blur-pad on 2/45 frames at 10–11 and 12–13 s (S05 dark lower half) |
| picture_qa | PASS 0/9 (S02 low-detail warn) |
| polish_gate | PASS 0/9 (S02 low-detail warn) |
| music_gate | PASS (own bed; pace WARN about 109 BPM vs the 66–74 brief, "Claude listens", which Ben's phone watch covers) |
| sfx_kit level | PASS: VO −16.8, SFX −43.2, 6 hits |
| thumb_preview frame 0 | PASS: sat 88.3, near-black 2% |
| thumb_preview cover | PASS: sat 101.8, near-black 2% |

## Frame sheets (my own grabs from the master)
I grabbed frames at 0.00/0.04, both sides of every cut (1.80, 4.12, 6.40, 10.08, 13.36, 16.76, 19.40, 22.08), the title window 10.3–13.8 s every ~0.5 s, and the seam at 22.96.
- **Frame 0:** ISS night Earth with a green aurora band at the top and the `GLOBAL / AURORAS?` hook. The named subject and the hook are both present at frame 0. Pass.
- **Cuts:** All clean, with no black or duplicate frames. S03 Africa sits under "over Africa"; S04 EPIC turns to the Pacific by "the Pacific"; S07 core cutaway sits under "liquid iron deep underfoot".
- **Loop seam:** 22.08–23.00 holds the S01 picture with the long title and "Full film on the channel"; 0.00 is the same picture with the hook (f0diff 6.17). Pass.
- **S06 Teach overlay:** fades in from 13.36 s, after the title fades out at 13.32 s, so it is never over the title. It does sit inside the 9–14 s clock window from 13.36 to 14.0. I read that as within the rule ("not over the title"). Chief's call if the rule means the whole window.

## Words, credits, title
- **ASR** (faster_whisper small.en on the master mix) matches the 62-word transcript and the 23-cue en-GB.srt word for word ("40 to 400" = "forty to four hundred").
- **Burned captions** are off during the title banner (10.08–13.36 s). That is the same house practice as the passed 033 Short 4 (frame 11.5 s carries only the title), so it is not a fault.
- **Credits:** Shorts carry no corner credits, and none are on screen. Pass.
- **Live title** (oEmbed, 19 Dec 00:53 UTC): `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`. This matches the title banner at 10.1–13.3 s and the end card exactly.

## Capabilities
I used stills, measurements and ASR only. I did not hear the audio or watch the motion; Ben's phone watch covers both (AGENTS.md "Ben's final watch").
Scripts and output: Mini `~/_desk/J6392/` (gates.py, frames.py, asr.py, out/).
