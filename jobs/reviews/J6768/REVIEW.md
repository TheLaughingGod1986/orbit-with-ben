# J6768 — Independent review of the post-J6737 P-38 candidate (WW2 019, v02b)

- **Reviewer:** `claudecode` (Claude Code, Mac mini). Not the builder (`codex`, J6717 v02) and not the fixer or earlier reviewer (`gemini`, J6737 review and the post-J6737 fixes).
- **Date:** 2026-12-22
- **Candidate:** `J6717-cut-v02b/p38_cut_captions_v02.mp4`, ww2 `main` at `826476c` (PR 590, head `dc948dc`), `NAS_MANIFEST_v02.json`.
- **Verdict:** **KEEP.** Both J6737 fixes are in the rendered master, nothing else moved, and every applicable FOH gate passes. The cut goes to Ben's watch. It is not a release approval: Ben's watch is the sound-and-motion check, and any swap for scheduled v01d is a separate Chief/upload job.
- **Perception boundary:** I measured files and looked at stills taken from the master. I did not hear the cut or watch it play, and I make no claim about sound or motion.

## 1. Hashes (re-read from the NAS on 22 Dec 22:15Z)

All six files in `J6717-cut-v02b/` match `NAS_MANIFEST_v02.json` byte for byte:

| File | SHA-256 | Match |
|---|---|---|
| `p38_cut_captions_v02.mp4` (267,760,131 B) | `ad736d50a12e2ce3bd2a0e4dcfde990095dafd9063be1d7913da32b2ac7d17a2` | yes (the master the brief names) |
| `p38_vo_v02.wav` | `13e01acd…b27c` | yes |
| `p38_bed_v02.wav` | `5ee90279…2938` | yes |
| `p38_mix_v02.wav` | `0ee8d681…232b` | yes |
| `p38_en-GB_v02.srt` | `86286a33…d60b` | yes |
| `fixed_joins.jpg` | `897dfaea…99fc` | yes |

The earlier `J6717-cut-v02/` folder, which J6737 reviewed (`2cb862b3…`), is still there. The v01d source in the manifest is `53c46ce5…b38f`.

## 2. Join A/B flashes have gone

- **Timeline (`EDIT_TIMELINE_v02.json`):** 132 cuts and 26,721 frames at 25 fps, with no gaps or overlaps. Rows 79, 92, 135 and 145 are gone. Row 80 (`V37_1`) now starts at 564.92 s, right on Join A, and row 93 (`V43_1`) starts at 620.60 s, on Join B. The shortest cut in the film is 4.12 s (row 114). J6737 counted 134 cuts with two 0.44 s and 0.48 s flashes.
- **Rendered master:** I ran an ffmpeg scene-score scan on the master over 563–567 s, 619–623 s, 914–917 s and 946–949 s. Each window has exactly one picture change (score > 0.03), and it falls on the join: A 564.92 s (0.756), B 620.60 s (0.613), C 915.32 s (0.595), D 947.44 s (0.551). There is no change 0.44 or 0.48 s later.
- **Stills** from the master at 564.72, 564.96, 565.20 and 565.60 s show photo → dive-margin chart → chart → chart. At 620.40, 620.64, 620.88 and 621.30 s they show photo → Southwest Pacific map → map → map. Neither join has an archive frame in between.

## 3. Chapter 3 title

- `CHAPTERS_v02.json`, `CHAPTERS_v02.txt`, the timeline's `chapters`, and the MP4's own chapter track (`ffprobe -show_chapters` on the NAS master) all read **"Chapter 3 — Combat Before a Cure"** at 481.16 s (8:01), running to 616.00 s. All seven chapters line up across the four sources, and the last ends at 1068.84 s.
- The SRT text from 8:01 to 10:16 covers North Africa, the Mediterranean record, the Schweinfurt losses, the 55th FG's first mission, high-altitude escort narrowing the dive margin, and the P-51. It includes the line "So the Army kept flying it while engineers sought a cure." None of "cold", "freezing", "frost" or "spark" appears. The title fits what is now said.

## 4. FOH gates, with the raw Orbit failures kept as they are

The raw tool results stand exactly as recorded (`GATE_SUMMARY_v02.json`, `PICTURE_QA_RAW_v02.txt`, `POLISH_GATE_RAW_v02.txt`):

- **Raw `picture_qa`: EXIT 1, 53 of 132 rows fail.** I recounted the raw file: 39 are the Orbit two-use cap ("limit 2") and 14 are the Orbit picture-kind rule (diagram/schematic/chart/map). There are 10 WARN rows: 2 low-detail and 8 map/concept "look at it full size". J6737 counted 55 fails (41 + 14). The two fewer cap rows are the removed archive tails, rows 79 and 92.
- **Raw `polish_gate`: EXIT 0, 0 failed rows, 6 warnings** (down from 7 because the row 92 tail is gone). The warnings are low-detail open-sky archive frames, the same ones J6737 inspected.

How these map to FOH rules (`ww2/studio/RULES.md`; the Orbit rules do not apply to Field Order History, as J6737 also said):

| Raw result | Orbit rule it comes from | FOH rule that applies | Measured on v02b | FOH result |
|---|---|---|---|---|
| 39 cap fails | Orbit: an asset used at most 2 times | FOH Rule 1: the same photo at least 60 s apart, never back to back | min repeat gap 72.32 s (`archive_58`, row 101); 0 adjacent duplicates | PASS |
| 14 kind fails | Orbit: no diagram/schematic/chart as picture | FOH Rule 1 allows code-drawn diagrams and maps; the opening schematic must be ≤ 8 s | only non-archive shot in the first 60 s is `V4_1` at 6.84 s | PASS |
| Hold length | — | Rule 1: ≤ 12 s | max 12.00 s | PASS |
| Archive share | — | Rule 1: ≥ 50% | 62.55% (my recount from the cut list) | PASS |
| 6 polish + 2 picture low-detail warns | — | Visual check (J6737 inspected them: sky and cloud, not soft photos) | unchanged rows, minus row 92 | PASS (warn only) |
| 8 map full-size warns | — | Visual check (J6737: all 8 clean) | the same 8 rows; I re-saw V37_1 and V43_1 in the stills, both clean | PASS (warn only) |

Also as recorded in the measured files: full decode exit 0; video and audio both 1068.84 s; 289 caption cues match the SRT; the mix is −15.47 LUFS / −0.83 dBTP; the music bed runs continuously with a 3 s end fade; the end screen's last 20 s run 1048.84–1068.84 s; the opening is unchanged up to Join A (564.92 s).

## 5. Compared with the earlier independent 8/10 (J6737)

The narration is unchanged, so the film score J6737 measured still holds: **8/10**. That is Opening 2, Question held 2 (answer at 833–947 s, 77.9–88.6%), Someone to follow 1, Planted & paid off 1, and Pictures 2 (longest 12.0 s). The only differences from the v02 that J6737 scored are the two absorbed tails and the chapter title. The longest picture is still 12.0 s. Row 80 is 7.76 s and row 93 is 6.64 s.

J6737 also noted that `cue_text` on rows 84/85/136/147 still describes the replaced picture. That is untidy metadata only (the rendered caption is right) and it does not hold up the watch.

## 6. For Ben's watch (v02b compared with v01d)

| | v01d (scheduled, ccoolnATNbw, 29 Dec 17:00Z) | v02b (this candidate) |
|---|---|---|
| Length | 21:36.08 | 17:48.84 (3:47.24 shorter) |
| Film score | 7/10 (answer just before 75%) | 8/10 (answer at 78–89%) |
| Master SHA-256 | `53c46ce5…b38f` | `ad736d50…7a2` |
| Watch copy | board `ww2-019-v01d-accepted` | `WW2 UAT/019_P38-Lightning-Twin-Booms-Compressibility-Dive/p38_v02b.mp4` (hash checked, same SHA) |

**Four joins to listen at in v02b** (each is a whole-sentence cut inside a measured VO silence):

- **A at 9:24.9.** "Army planners hoped that would be enough." → "High-altitude escort also narrowed the dive margin." (v01d 9:24.9–10:50.7 removed)
- **B at 10:20.6.** "…combat rarely went above twenty thousand feet." → "Range showed on the eighteenth of April, nineteen forty-three." (v01d 11:46.4–12:33.9 removed)
- **C at 15:15.3.** "…a long wait for an airplane." → "Was the dive beaten?" (v01d 17:28.6–18:24.2 removed)
- **D at 15:47.4.** "…a pilot now had a tool to counter the dive." → "Just over 10,000 Lightnings were built…" (v01d 18:56.3–19:34.7 removed)

## 7. What happens next

- **J6717:** this review releases its hold. The cut goes to Ben's watch by 27 Dec.
- If Ben OKs v02b, a separate job uploads it as a new Private video for the 29 Dec slot and leaves v01d Private and unscheduled (J6717 brief).
- If Ben does not OK it, or prefers v01d, v01d airs on 29 Dec as planned.
- Nothing was done on YouTube: no upload, no schedule or privacy change. No credits or money were spent.
