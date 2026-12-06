# J4942: non-producer QA of OWB 034 Pluto Short 4 "double world" v01

> Chief disposition: see [CHIEF_RULING.md](CHIEF_RULING.md). The earlier opening FIX remains in force. This worker note does not establish that the title is the only defect or authorize a title-only rebuild.

Reviewer: claudecode (Claude Code on the Mac mini). Not a producer of this cut: J4931 run 1 (claudecode) built the VO stem only, and Gemini built the picture, mix and render in run 2. This is a worker QA note. It is not a PASS. The Chief rules.

**Verdict: FIX.** One defect: the promoted-long title card does not match the live long's title. Everything else checked out clean.

## Exact cut

- `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short04_double_world/06_Final-Exports/034_short04_double_world_v01.mp4`
- sha256 `baae5a930e8683cc62df1b22489eefc8954a536953b12d3b607eff2f8387a524`, hashed before and after the gate run (unchanged). 773 frames, 25.767 s, 30/1 CFR. The `meta.json` sha matches.

## 1. Seven gates, re-run unmodified (2026-12-06 ~04:47Z)

These are the builder's own commands and arguments (`run_gates.sh`). Only the output paths were changed, to `~/_desk/J4942/gates`, so the NAS records were not overwritten. Full log: `GATES.log`.

| Gate | rc | Result |
|---|---|---|
| gate_shorts_open.py | 0 | PASS: motion 20.74, f0diff 4.42, cut1 2.4 s, vo_onset 0.12 s, tail_gap 0.71 s, full-bleed 0/26 and 0/52. WARN: duration 25.77 s is outside the 16–19 s band. RULES.md says this band only warns; a hard fail starts at 40 s. |
| picture_qa.py | 0 | PASS, 0 of 11 cuts fail. WARN: R08 low detail, 0.0448 against p5 0.0462 (same as the build). |
| polish_gate.py | 0 | PASS, 0 of 11 rows fail. Same R08 warning. |
| music_gate.py | 0 | PASS: pluto_score_bed_v01, 66.7 BPM against a 64–74 brief. The "couldn't read" reuse warnings are the same unreadable old files as at build time. |
| sfx_kit.py level | 0 | PASS: VO -20.0 LUFS, SFX -42.0 LUFS, 5 hits. |
| thumb_preview.py short | 0 | Preview written. |
| orbit_cfr_delivery.assess_file | 0 | ok: no VFR, 30/1, 1080x1920, video and audio both 25.766667 s, no errors or warnings. |

The results are identical to `GATE_REPORT_v01.md` in PR #1763.

## 2. Frame sheets

Files are on the NAS in `06_Final-Exports/qa_J4942/`: `sheet_cuts.jpg`, `loop_seam.jpg`, `mid.jpg`, `f0_full.png`.

- **0.0 s:** a tight frame inside the PIA19968 Charon disc. It fills the frame. The hook "PLUTO'S SECRET / DOUBLE WORLD?" has SECRET in yellow.
- **Each cut** (frames n-1/n at 72, 120, 198, 282, 348, 417, 519, 636, 702, 753): every cut is hard and clean. No black frame, no overlay blackout at a seam, no gutter or split panel. R07 (the USNO plate at 1.854x) is grainy but shows the elongated blob, and the caption outline keeps the text readable on the speckle.
- **Loop seam** (769–772 → 0–3): the crop, lighting and terminator all continue. The only change is the hook text appearing at frame 0, which is the design.

## 3. Captions against words.json

`caption_chunks.txt` re-derives the builder's caption list from `034_short04_double_world_v01_words.json`. Every chunk is the spoken words, verbatim and in order. Two gaps are by design: the hook covers 0–2.40 s, and the title window covers 9.50–13.50 s ("Lowell Observatory, astronomers refining Pluto's"). Burnt-in captions match at every frame sampled.

**The S4 "Charon," clause:** the last chunk is "discovered Charon", shown 23.88–25.06 s; its trailing comma is stripped, like every other chunk. In the 10 ms RMS envelope of the VO stem, "Charon," decays to digital silence by about 25.15 s, with no onset of the long's next word ("the largest…"). The VO stops cleanly on the payoff, and R11 then carries 0.67 s of silent loop pre-roll. This is a measurement only. I did not listen.

## 4. Credits

Shorts carry no on-screen credit labels (RULES.md, corner credit labels: "Shorts carry none"), and none are burnt in. Nine of the eleven picture sources are public domain (NASA / JHUAPL / SwRI PIA images, the New Horizons webm on Commons, the USNO Charon plate). Two are licensed photos that **must be attributed in the Short's description** when it is listed:

- Rows R05 (9.40–11.60 s): "The Telescope that Discovered Pluto" by James Jones, CC BY 2.0. Source: https://commons.wikimedia.org/wiki/File:The_Telescope_that_Discovered_Pluto.jpg
- Rows R06 (11.60–13.90 s): "Abbot L. Lowell Astrograph" by brewbooks, CC BY-SA 2.0, cropped. Source: https://commons.wikimedia.org/wiki/File:Abbot_L._Lowell_Astrograph_-_Flickr_-_brewbooks.jpg

The authors and licences come from the Commons extmetadata, read 2026-12-06. This belongs to the listing job, not to the cut.

Picture-to-word note (not a defect): R06's astrograph is Lowell's own instrument, while the VO at that point is about USNO astronomers refining Pluto's orbit. It reads as illustrative "telescope hardware", so I am leaving it to the Chief.

## 5. The live Pluto long's exact title: DEFECT

Data API `videos.list` read for `jaAIgi5WuSM` on 2026-12-06 ~04:50Z (`long_title.py`):

```
{"id": "jaAIgi5WuSM", "title": "Why Does Pluto Have a Heart? (And Why It Has Zero Craters)", "privacy": "private", "publishAt": "2026-12-06T18:00:00Z"}
```

This title has been fixed since the 28 Nov upload, per the daily snapshots from 2026-11-28 onward. The film has no title test, only the thumbnail-only test T044.

The Short's promoted-long title card, on screen **9.50–13.50 s**, reads in three rows: **"Why Pluto's / Frozen Heart / Has Zero Craters"**. That is the film's working-folder name, not the live title. The rows come from `s2.TITLE_ROWS` in `short02_water_ice_mountains/_build_034_short02_water_ice_v02.py:111`, and the v01 builder does not override them. `meta.json` also records `long_title` / `promoted_long_title` as the old string. A viewer who searches what the card says will not find the long.

**Exact fix:** build a v02 that overrides `TITLE_ROWS` with the live title, for example "Why Does Pluto / Have a Heart?" (plus the bracketed tail if it fits the 0.88 W rule; the Chief chooses the rows). Also set `LONG_TITLE` in the builder and meta to "Why Does Pluto Have a Heart? (And Why It Has Zero Craters)". Write the outputs as `_v02` names in a `v02/` subfolder (the b04 helper hard-codes `_v01` gate names), re-run the 7 gates, and have a non-producer QA it again. Nothing else in the cut needs to change.

Note for the Chief: 034 Shorts 1, 2 and 3 carry the same old `LONG_TITLE` string in their builders. Whether their cards were built from it is outside this job, and I did not check them here.

£0 spent. Nothing uploaded. The NAS master was not touched: the only new NAS files are in `qa_J4942/`.
