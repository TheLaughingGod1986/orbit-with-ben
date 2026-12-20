# J6449: non-producer QA of OWB 031 Short 4 (`global_auroras` v05, PR #2134)

- **QA by:** `claudecode` (worker, not the producer `gemini`). 19 Dec 2026, £0. Nothing merged, uploaded, staged or deleted.
- **Master:** NAS `10_Shorts/global_auroras/06_Final-Exports/v05/031_short_global_auroras_v05.mp4` and the `10_Shorts/031_short_global_auroras_v05.mp4` copy are both sha256 `fa222f0cfa841d1e103bb5638105d0f6ecd953695ea84bce653d59a5c60c66ec`, 50,923,032 bytes, matching the brief.
- **v04 preserved:** `v04/031_short_global_auroras_v04.mp4` is still sha256 `11acc68793db3929582c23889f4de5f4bb3659b233962f736d766daac31ecff9`.

## Result: **KEEP**

The v05 master is ready for the non-producer Chief's Short PASS, the PR #2134 merge, and staging for Ben's watch. Stage it in the next free Mon/Wed/Fri/Sat 11:30 London slot after 031's existing Shorts, and never put two Shorts on one day. This is a worker recommendation. The PASS/FIX ruling, the merge and the staging all stay with the elected non-`gemini` Chief.

## 1. The S08 fix (19.40–22.08 s)
- S08 is now `GSFC_20171208_Archive_e000678.jpg` at **0.47x** (a downscale, so no upscale softness), under the inverted `svs_3822_magfield_left.mp4` field lines. In v04 it was `hdev_earth_views_orig.mp4` at 2.00x.
- I took my own full-res frames at 19.40, 19.44, 20.70 and 22.04 s, plus a 720x720 crop at 20.70 s (crop=720:720:180:600). Cloud texture, coastlines (Central America and the Gulf), the limb glow and the field lines are all sharp. There is no blocking or smear and no purple cast. It is the clear fix for J6382/J6392.
- **Fit:** a whole-Earth disc wrapped in settled field lines plays under "settled and locked the compass south". It shows a field, which the v04 shot did not.
- **Real NASA imagery:** a GSFC archive Earth plus SVS field lines. It is not a code graphic, and S07 (the core cutaway, 16.80–19.36) sits between it and the S06 code graphic (13.40–16.72), so there are no back-to-back code graphics.
- **Cuts:** 19.36 → 19.44 (S07 core cutaway → S08) and 22.04 → 22.12 (S08 → S01_loop end card) are clean, with no black, duplicate or flash frames.

## 2. Nothing else changed
- **Cut list diff v04 → v05:** only S08's source, upscale and offset changed, plus two version-suffix renames: the S06 code graphic `..._v05.mp4` and the frame-0 hold `..._v05.png`.
  - The S06 code graphic is byte-identical to v04's (sha256 prefix `37db8058a29fd641`, the same as v03 and v04).
  - Frames at 13.32, 15.00 and 16.72 s decode pixel-identical in v04 and v05.
- **Audio stems** (`_vo.wav`, `_bed.wav`, `_sfx.wav`) are byte-identical to v04.
- **Captions:** `en-GB.srt` is byte-identical to v04 (23 cues).
- **Frame 0:** ISS night Earth, a green aurora band and the `GLOBAL / AURORAS?` hook (f0diff 6.17). No corner credits are on screen.
- **Live long title** (oEmbed G5uMANXHtNU, 19 Dec): `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`. It matches the 10.1–13.3 s title banner and the 22.1–23.0 s end card exactly.
- **ASR:** faster_whisper small.en on the master mix matches the transcript and SRT word for word.
- **ffprobe:** 1080x1920, 25/1 CFR, 23.000 s. Loudness is −14.1 LUFS integrated with a true peak of −2.1 dBTP.

## 3. Gates re-run on the exact sha `fa222f0c…` (all rc=0, unmodified tools)
| Gate | Result |
|---|---|
| gate_shorts_open (builder args, and again with `--meta` + `--vo`) | PASS: dur 23.0, motion 22.8, f0diff 6.17, cut1 1.8, vo_onset 0.08, tail 1.02. Full-bleed: frames 0/0.25/0.50 fill the frame; 0/23 padded at 1 fps, 2/46 at 2 fps (10–11 s and 12–13 s blur-pad under the title, the same as v04). Warn: 23 s is outside the 16–19 s band (the same as v04) |
| picture_qa | PASS 0/9 (S02 low-detail warn, the same as v04) |
| polish_gate | PASS 0/9 (S02 low-detail warn) |
| music_gate | PASS (own bed). The pace warn of about 109 BPM vs 66–74 is left to Ben's phone watch, as on v04 |
| sfx_kit level | PASS: VO −16.8, SFX −43.2, 6 hits |
| thumb_preview frame 0 | PASS |
| thumb_preview cover | PASS |

## 4. PR #2134
- **Base and head:** base `main`, head `00d48f79307a417cc3d972d30184f0bc5c987e01`, OPEN.
- **Files:** two files, the build report and `_assemble_031_short4_global_auroras_v05.py`. No media is in git.
- **Leaks:** grepping the diff found no personal email, `/Users/` home paths or private-network addresses.
- **Identity:** the single commit `00d48f7930` has the role identity as both author and committer.
- **CI:** the `check` (Rules check) run is SUCCESS. The second `check` run was skipped.
- **UAT:** there is no `global_auroras_v05` file anywhere in iCloud `OWB UAT`, so nothing was staged early.

## 5. Capabilities
I used stills, measurements, ffprobe/ebur128 and local ASR only. I did not hear the audio or watch the motion; Ben's phone watch covers both (AGENTS.md "Ben's final watch").
Scripts and output are on the Mini in `~/_desk/J6449/` (gates.py, frames.py, asr.py, out/).
