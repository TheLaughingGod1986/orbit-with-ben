# J6382: independent review of J6381, OWB 031 Short 4 (`global_auroras` v04, PR #2110)

- **Reviewer:** `claudecode` (worker; not the producer). Producer: `gemini`.
- **Reviewed:** PR #2110 at head `e6ddbbe0837afc22d8f415b7483f0d9dcc9f2a59`; NAS master `031_short_global_auroras_v04.mp4`.
- **Date (UTC):** 2026-12-18. £0 spend. Nothing merged, uploaded, staged or deleted.

## Recommendation: **FIX** (one picture row, S08; everything else KEEP)

This is a recommendation only. The final Short PASS/FIX ruling and the merge belong to the non-`gemini` elected Chief.

### Defect to fix

1. **S08 (19.40–22.08 s, `hdev_earth_views_orig.mp4`, 2.00× upscale) is soft and blocky at full resolution.** A 720×720 crop of the 1080×1920 frame at 20.7 s shows compression blocks and smeared, purple-tinted cloud texture. The build report calls this shot "crisp sunlit ocean & cloud deck", which the full-res frame does not support. It is also the last real shot before the loop card, and it sits under "and locked the compass south" with nothing on screen about a compass or field. `polish_gate` and `picture_qa` passed the row, so this is a visual judgement, not a gate failure.
   **Fix:** replace S08 with a sharper shot (≤1.5× upscale) that fits "settled and locked the compass south". For example, a 4K SVS dipole or field-line shot that settles, or the field-line Earth from S04/S06 holding steady. Then re-run the 7 gates.

### Notes for the Chief (not blocking in my view)

- **Burned captions are off while the title banner is up (10.08–13.36 s).** The SRT sidecar covers this stretch ("For forty to four hundred human generations"), but the burned-in caption does not appear on screen during the banner. A viewer with the sound off first sees the "40–400 GENERATIONS" number on the S06 Teach graphic at 13.36 s, about 0.2 s after the line ends. I read that as acceptable, because the graphic works as a slightly late caption, but it is the Chief's call.
- **The S06 Teach graphic comes one sentence after its words.** The generations line is spoken over S05 (the aurora and the title), and the graphic plays under "the northern lights would become the lights of the whole world". Its "GLOBAL AURORAS" heading matches that line, so I don't count it as a picture/words mismatch. The `1 GENERATION` label is not in the VO (it is scale context, ≤4 words).
- **S02 opens on the Sun under "Earth would not…"** and reaches Earth's dipole by "poles". That is acceptable.
- **The aurora in S01 is a thin band at the top of the frame, partly behind the `GLOBAL / AURORAS?` hook.** The hook reads clearly and night cities fill the frame. That is acceptable.
- **S05 at 2 fps (10–11 s, 12–13 s):** `gate_shorts_open` marks these frames blur-pad. The full-res frames at 10.6 s and 12.6 s show a flat dark navy lower half under night-city lights. It reads as dark night ground or ocean, not a visible pad edge. That is acceptable, but the lower half is empty.
- **`music_gate` WARN:** the bed measures about 109 BPM against a 66–74 BPM brief, and the gate notes "Claude listens". I have not listened (see capabilities below). This needs a listener with audio input before the PASS.
- **Stream tags:** the video is tagged `color_space=bt709`, but `color_primaries` and `color_transfer` are untagged. This is minor.

## What was checked

| Check | Result |
|---|---|
| Selection | Before J6381, 031 had 3 built Shorts with an MP4 (`testA_opening_flip`, `sat12_solar_wind_air`, `rock_compass_J4113` v05). `hubble_saa` has VO only and no MP4 on the NAS, so the report's list names `hubble_saa` instead of `rock_compass`. The count of 3 still holds. I did not recount the other longs. |
| VO stretch unused | The transcripts of testA, sat12 v03 and rock_compass v05 do not use the s78/s80/s84 lines. rock_compass meta records the same locked source SHA `3444635a…b3c6`. |
| Title banner | Reads verbatim "What Happens When Earth's Magnetic Field Flips? (183 Times So Far)" on full-res frames at 10.6, 11.7 and 12.6 s (inside 9–14 s). The end card repeats it with "Full film on the channel". |
| PR #2110 | Two files: the build report (.md) and the builder (.py). No media. No personal email, `/Users/` path or private-network address in the diff. The commit author is a role identity (`acct-…@example.invalid`). `Rules check` SUCCESS; `Studio core check` SKIPPED. No iCloud UAT staging claimed or found in the diff. |
| NAS SHA-256 | Both copies `11acc687…ecff9`, 50,929,351 bytes, identical. |
| ffprobe | H.264 1080×1920, 25/1 CFR (575 frames, 23.00 s); AAC 48 kHz stereo. |
| Loudness (ebur128) | I −14.1 LUFS, true peak −2.1 dBFS, LRA 2.8 LU. |
| en-GB.srt | 23 cues, 0.080–21.980 s, no gaps beyond the 0.18 s breath at 13.36–13.54 s. Text matches the 62-word transcript. Longest cue 1.90 s. UK spelling. No word split across cues. |
| Gate outputs (NAS files) | `gate_shorts_open` PASS (warns: 23.0 s outside the 16–19 s band; 2/45 blur-pad at 2 fps). `thumb_preview` frame0 PASS (sat 88.3, near-black 2%) and cover PASS (sat 101.8, 2%). `sfx_kit level` PASS (VO −16.8, SFX −43.2, 6 hits; the report table says 5 hits in one place and 6 in another). `music_gate` PASS (pace WARN above). `polish_gate` PASS 0/9 (S02 low-detail warn). `picture_qa` PASS 0/9 (same S02 warn). |
| S02 low-detail warn | Full-res frames show a soft purple solar-wind field with visible streamlines, ending on the dipole Earth. It is low detail by design (an SVS render), not damage. Acceptable. |
| Full-res stills | Start, mid and end frames of all 9 rows (27 frames) extracted from the master and viewed, plus the S05 frames above and the S08 crop. S03 Africa matches "a South Pole over Africa"; S04 EPIC turns to the Pacific by "over Tahiti"; S06 Teach labels build across start→mid→end and are readable without sound, with real footage either side; S07 core cutaway matches "the liquid iron deep underfoot"; the loop card returns to the S01 picture. |

## Capabilities (honest)

I inspected the PR diff, the NAS gate text and JSON outputs, ffprobe/ebur128 measurements, the SRT, and still frames I extracted from the master and viewed as images. **I did not listen to any audio or play the moving video.** Nothing here is a judgement of the VO, the music, the SFX mix, motion or the loop seam in playback. Recorded with `chief_relay.py capabilities --agent claudecode --available ''`.

I did not view the producer's contact sheets (`review_9shots.jpg`, `open_sheet.jpg`, `picture_qa_review.jpg`, `frame0.jpg`, `cover.jpg`). Instead I took my own full-res frames from the master, because I wanted a read that was not anchored on the producer's selections. My S01 start frame is the picture frame 0 carries.
