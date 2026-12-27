# J7135 — Independent Picture, Sound, Caption Check & Film Score: WW2 028 B-17 Ball Turret (`v01`)

- **Reviewer:** `macbook` (Gemini, independent of cut builder `claudecode` on Mini, `J7134` / `ww2` PR `#680`).
- **Date:** 2026-12-26 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:028` (`028_B-17-Ball-Turret-Gunner`) first cut `v01` on NAS `studio-live/ww2/02_Video-Projects/028_B-17-Ball-Turret-Gunner/07_Edit/J7134-cut-v01/`:
  - `ball_turret_cut_v01.mp4` (`284,194,076` bytes, SHA-256 `50702b36ddf446fab4a5301c2fc81839c3ce54af88e25c3288e6b6a349fd89e7`, `1920×1080` h264 24 fps, `18,842` frames / `785.083 s` (`13:05.08`), AAC 48 kHz stereo `785.067 s`, embedded `mov_text` `eng` 222 cues).
  - All `8/8` NAS files listed in `CUT_v01.json` were independently re-hashed and matched byte-for-byte.
- **Independent film score (`scripts/film_score.py`):** **`10 / 10` (`ready: true`, no `0`s)**; **Packaging (`J7103` + Chief's 26 Dec swap to Option B):** **`4 / 4`** (First score: topic `5/6` + packaging `4/4` = **`9 / 10`**); **Second opinion cold read (`J7100`, `macbook-2`):** **`7 / 10`** (3 points below film score — see §4).
- **Recommendation for elected Chief:** **`FIX` (quick, zero-spend, zero-narration `v02` technical rebuild before Ben's watch by Tue 5 Jan)** — story/structure/captions are ready (`10/10`), **but** independent visual and ear QA caught **4 concrete technical defects** in `v01` (still uses J7160-FAILED `CODE_D3 v02`, 4 NARA archive frames / 7 shots show visible white/grey paper mount borders and handwritten archive text, `N19205` shows wide blank grey mosaic corners on 2 shots, and loudness sits at `-15.54 LUFS` / `-0.90 dBTP` with slightly forward solo violin swells). All four are fast, zero-spend, zero-narration fixes; `D3 v03` is already built and signed off (`ww2` PRs `#676` & `#677`).
- **Scope / authority guard:** Worker review & scorecard PR only (`orbit-with-ben`); no Chief PASS, no merge, no upload, no schedule/Buffer change, no NAS edits, no spend, no new narration.
- **Direct perception verified (100% coverage):**
  - **Audio:** 100% direct native `audio_input` listening of `ball_turret_cut_v01.mp4`'s full rendered audio (`00:00–04:25`, `04:20–08:45`, `08:40–13:06` via extracted MP3, zero omitted segments).
  - **Picture:** Visual inspection of all `99/99` rendered shots across four 5×5 contact sheets extracted directly from `ball_turret_cut_v01.mp4`, plus full-resolution (`1920×1080`) visual inspection of `shot 2` (`8.2 s` title overlay), all 5 diagrams (`CODE_M1`, `CODE_D1`, `CODE_D3`, `CODE_D4`, `CODE_D5`), all 4 low-detail WARN rows (`N06143`, `N20332`, `BINGEN`), `N11981`, `N12770`, `N14139`, `N28932`, `N19205`, `N13706`, `N06291`, `N06153`, `BOMBS`, `PARD`, `N06277`, `NACA`, and NAS `diagrams_v03/CODE_D3_PARACHUTE_PATH.png`.
  - **Motion:** Direct native video playback (`frames + audio`) of `00:00–00:20` (`clip_open_20s.mp4`) and `12:55–13:05` (`clip_end_10s.mp4`).

---

## 1. Independent Technical, Caption, Sound & Picture Check

### A. File Integrity & Container Probe — **PASS (note: 0 embedded MP4 chapters)**
- All 8 NAS files in `07_Edit/J7134-cut-v01/` match `CUT_v01.json` SHA-256 byte-for-byte (`ball_turret_cut_v01.mp4`, `ball_turret_en-GB_v01.srt`, `SHOT_ALLOCATION_v02.json`, `EDIT_TIMELINE_v02.json`, `MUSIC_MIX_CHECK_v02.json`, `PICTURE_GATES_v02.json`, `CAPTION_PROOF_v01.json`, `PREP_FRAMES_v02.json`).
- `ffprobe`: `1920×1080` h264 24 fps (`18,842` frames, `785.083 s`), AAC 48 kHz stereo (`785.067 s`, A/V diff `0.017 s`), `mov_text` `eng` (`222` cues, `784.992 s`), `moov` at byte 32 (faststart).
- *Non-blocking note:* `ffprobe -show_chapters` returns `0` embedded MP4 chapters (`CHAPTERS_v01.json` carries the 8 YouTube description chapters).

### B. Captions — **PASS**
- Extracted embedded `mov_text` stream directly from `ball_turret_cut_v01.mp4` and diffed against NAS `ball_turret_en-GB_v01.srt`: **`222` cues, `0` text diffs, `0.0 ms` max timing diff.**
- Formatting & timing: `0` overlaps, max `2` lines, max `42` chars/line, min cue duration `0.300 s`, first cue `00:00.080`, last cue `13:04.992`.
- Word-for-word parity against locked `01_Script/NARRATION_v05.txt` (`1,883` words): exact match except the 2 spoken `"toward" -> "towards"` instances (`#03` `00:18.72`, `#07` `06:13.09`) documented in `J7117 LISTENING_REVIEW.md` and re-confirmed by ear here. Captions accurately match the voice word for word.

### C. Sound & Music Mix (100% Full-Runtime Native Ear Listen) — **FIX (loudness + bed level)**
- **Passes:**
  - Voice is 100% clean, crisp, and intelligible from `00:00` to `13:05` with zero clicks, pops, glitches, or masked syllables. Both API-chunk joins (`04:45.5`, `08:26.7`) are completely seamless under the bed.
  - Cold open has clean `0:00–0:03.15` music silence under `"The third of January, 1943."`, followed by a smooth fade-in of *Pavane Op 50 (Gabriel Fauré)* (Golden Cut Reborn — zero vocals, zero percussion, YouTube Audio Library no-attribution licence, unused by any other FOH film).
  - Chapter crossfades (`06:24`, `08:27`, `11:50`, `3.0 s` equal-power) are click-free and smooth; ending fades cleanly under `"all from the records."` at `13:05`.
- **Defects to fix in `v02`:**
  1. **Integrated loudness is `-15.54 LUFS` (`LRA 4.50 LU`, `TP -0.90 dBTP`)** (independently confirmed via `ffmpeg loudnorm`). This is `1.54 LU` below the brief's `"about -14 LUFS"` target and true peak sits slightly above `-1.0 dBTP` (also flagged open in `CUT_v01.json`).
  2. **Solo upper-violin swells slightly forward in sentence pauses:** `bed_unducked` is `-26.0 LUFS` (`bed_under_vo_lu 17.0 LU`, slightly hotter than `MUSIC_LIBRARY.md`'s `~18–20 dB` under voice). Because Fauré's *Pavane* carries a bright melodic violin line in the vocal presence band and loops three times across 13 min, the melody swells noticeably forward during brief pauses (`01:05–01:25`, `03:00–03:35`, `05:10–05:45`, `06:40–07:20`, `07:55–08:15`). Lowering `bed_unducked` by `2–3 dB` (`-26` → `-28` to `-29 LUFS`, putting ducked bed `~19–20 LU` under VO) while lifting the overall mix by `+1.5 dB` into a `-1.0 dBTP` true-peak limiter fixes both loudness and bed balance cleanly in one pass.

### D. Picture, Motion & Gate Audit — **FIX (3 blocking picture defects; 0 new narration)**
- **Passes:**
  - `99` shots, **`94.35%` archive share** (`>= 50%`, exceeds 2/3 target), `0` frame continuity gaps, `0` sub-2 s flash cuts (`min 2.542 s`), max hold **`11.667 s`** (`<= 12.0 s`, `shot 93 N292573`), min canonical repeat gap **`65.67 s`** (`>= 60 s`), first 60 s 100% archive, last 20 s 100% clean archive, max upscale `1.567×` (`ENGCHG`), `0` `J7129` `REJECT` / `IWM FRE` / `Ball_Turret.png` / swastika-flagged `Memphis_Belle_crew` files used.
  - **`"B-17 ball turret"` early on-screen title** (Chief 26 Dec 17:58Z): arrives cleanly at **`7.94 s`** (`shot 2`, `N12594`, T/Sgt Borostowski curled inside the ball turret), crisp gold text on dark pill at top-left, clear of gunner and bottom-left identity label.
  - **Motion verified** (`00:00–00:20` & `12:55–13:05`): smooth Ken Burns push-ins, crisp hard cuts on sentence boundaries, zero wobble or jitter.
  - **Raw `picture_qa` / `polish_gate` false positives verified visually:**
    - `shot 11 CODE_M1` (`1:10`, `FAIL split panel: vertical gutter at 0.124`): **CONFIRMED FALSE POSITIVE** — `x ≈ 238 px` is uniform dark Atlantic Ocean west of Ireland on the `J7129`-approved map; zero seam or panel split.
    - `shots 20 & 30 N06143`, `shot 28 N20332`, `shot 58 BINGEN` (`WARN low detail`): **CONFIRMED FALSE POSITIVES** — sharp wartime aerial photos whose low edge density comes solely from open sky/cloud.
  - `CODE_D1` (v02), `CODE_D4`, and `CODE_D5` all render crisp, legible, and accurate.
- **Blocking Picture Defects (must fix in `v02` before Ben's watch):**
  1. **`shot 39` (`04:59.76–05:09.14`) still renders J7160-FAILED `diagrams_v02/CODE_D3_PARACHUTE_PATH.png`** (`frame_sha256 51263a82...`): visual check of the rendered MP4 frame confirms the solid white bulkhead still blocks both amber path arrows from the salmon parachute pack on the forward side and the amber waist door still protrudes 6 px below the belly. **Fix:** swap `shot 39` to `diagrams_v03/CODE_D3_PARACHUTE_PATH.png` (`91667727...`, already on NAS, visually verified clean here, built in `ww2` PR `#676` and signed off KEEP in PR `#677`).
  2. **Four NARA archive prints (7 shots) still show visible paper mount borders and handwritten archive markings** (violates FOH Rule 1 *"archive photos fill 16:9 cleanly (no wide beige borders)"* and `J7129`'s mount-crop mandate; missed by `polish_gate` because the border sits at the outer frame edge):
     - **`N11981`** (`shots 17 & 89`, `01:55.5–02:03.6` & `11:30.4–11:36.0`): wide white right NARA mount border + handwritten `A119...` (`mount_box` right `0.985` → tighten to `~0.90`).
     - **`N12770`** (`shots 36 & 82`, `04:28.8–04:38.3` & `10:33.5–10:40.8`): wide white right NARA mount border + handwritten `A12770` (`mount_box` right `0.986` → tighten to `~0.90`).
     - **`N14139`** (`shot 90`, `11:36.0–11:45.5`): wide white left NARA mount border + handwritten `-Briefing` (`mount_box` left `0.015` → tighten to `~0.10`).
     - **`N28932`** (`shots 41 & 67`, `05:18.3–05:27.5` & `08:41.9–08:45.2`): narrow grey right NARA mount border (`mount_box` right `0.985` → tighten to `~0.94`).
  3. **`N19205` (`shots 80 & 92`, `10:18.5–10:25.8` & `11:49.7–11:59.9`) shows wide blank grey mosaic-board triangles** at lower-left, left edge, and lower-right (`St Nazaire, 1943 reconnaissance`). **Fix:** crop tighter inside the photographic mosaic interior so no angled grey paper backing enters the 16:9 frame, or replace with a clean St Nazaire / 303rd BG archive photo.
- **Optional non-blocking polish (easy while re-rendering `v02`):**
  - `N28581` (`shots 3 & 32`, `00:15.4` & `03:58.4`): shift top crop slightly down so the bottom half of `"Baby"` (`"Sadie's Baby"`) no longer peeks into the top-left edge.
  - `shot 60` (`NACA`, `07:51.4–08:00.7`): Cleveland post-tour publicity photo showing civilians in business suits and 8 small painted swastikas on *Memphis Belle*'s nose during Palmer's casualty-count conclusion (`J7129` flagged weak fit for combat story; swap to a combat-kit B-17 spare).
  - `shot 76` (`N06277`, `09:49.0–09:57.5`): three smiling *Memphis Belle* gunners in Washington dress uniforms playing over the film's climax (`"He had to climb out just to reach it. Magee made that climb."`); consider swapping to a combat/ball-turret archive frame.

---

## 2. Independent Film Score (`v01`, `785.08 s` / `13:05.08`)

Rubric: `05_Analytics/scorecard/README.md` and `scripts/film_score.py` (`passMark: 8`, no `0`s).

| Check | Score | Measurement (`v01` SRT & Timeline) | Evidence & Timestamps |
|---|---:|---|---|
| **Opening** | **2 / 2** | `storyStarts: 8`, `answerGivenAway: false` | Dated moment opens at `0:00` (3 Jan 1943, 20,000 ft over St Nazaire). At **`0:08`** (`7.94 s`, `shot 2 N12594`), the ball turret hangs under *Snap! Crackle! Pop!* with `"B-17 ball turret"` on screen, and at **`0:15`** (`15.40 s`) Alan Magee is curled up inside with knees drawn towards his chest — directly delivering the title's story (`<= 0:40`). Parachute stowed inside plane at `0:20–0:27`; two-part question at `0:39–0:51` (*"why would anyone build a bomber where one man rides outside the plane, shut in a ball, with his parachute out of his reach? And when that bomber is dying, how does he get out?"*). Neither answer nor survival is hinted in the first minute. |
| **Question held** | **2 / 2** | `questionAsked: true`, `answeredAt: 603` (`76.8%`) | `75%` of `785.08 s` = **`588.81 s` (`09:48.81`)**. The 1940 trade is explicitly held back at `05:45` (*"What did it get in return? Hold on to that."*). The answer section opens with `"So that is the answer."` at `09:40` (`580 s`, `73.9%`), gives the remote-gun aiming reason at `09:42–09:48` (`588 s`, `74.9%`), and completes the full two-part answer (*"The price was that he rode outside the plane, with his parachute inside it. He had to climb out just to reach it. Magee made that climb. And the parachute at the end of it was useless."*) at **`10:02.5` (`603 s`, `76.8% >= 75%`)**. |
| **Someone to follow** | **2 / 2** | `followed: "all through"` | Alan Magee anchors every chapter from `0:15` to `12:48`: opening (`0:15`), crew (`1:39`), Wright Field framing & F-model tie (`2:07`, `3:20`), after-takeoff entry & cold-weather layers (`3:45`, `4:29`), clear-sky morning (`6:08`), Palmer bridge (`8:24`), flak hit / climb / 20,000 ft fall / German doctor / Stalag 17B (`8:35–11:44`), and 1995 St Nazaire return (`11:50–12:48`). |
| **Planted & paid off** | **2 / 2** | `payoffs` count = `4` (`>= 2`) | Four early plants paying off late: (1) parachute stowed on radio-room wall (`0:20`, `4:46–5:43`) → climb to holed, useless parachute (`8:45`, `9:50–10:03`); (2) cold-weather layers packed into the ball (`4:29–4:45`) → credited with helping save his life (`10:58–11:05`); (3) crewmates Herrington & Gordon introduced (`1:51–1:59`) → fate resolved (`11:18–11:36`); (4) 1940 trade held (`5:35–5:47`) → resolved (`9:40–10:03`). |
| **Pictures** | **2 / 2** | `longestPicture: 11.7` | Verified across all `99` shots in `EDIT_TIMELINE_v02.json`: longest single cut is **`11.667 s`** (`280` frames, `shot 93 N292573`, `<= 12.0 s`), `94.35%` archive, min repeat gap `65.67 s`, first 60 s & last 20 s all archive. *(Technical defects in §1D do not breach the hold-length metric but still require `v02` before Ben's watch.)* |
| **Total** | **10 / 10** | `ready: true` (`0` zeros) | Meets the `8/10` pass mark with zero `0`s; no script or narration changes needed. |

---

## 3. Packaging Marks (`J7103` + Chief 26 Dec Title Swap)

- Recorded in `05_Analytics/scorecard/film_scores.json` from `jobs/reviews/J7103/REVIEW.md` and Chief's 26 Dec adoption (`ww2` `02_Video-Projects/028_B-17-Ball-Turret-Gunner/11_Upload-Package/TITLE_FORMULA_J6211.md`):
  - **Title (`2 / 2`):** **`The Turret Built to Fold a Gunner Into a Ball`** (45 chars; replaced earlier `The Gun Turret Built to Hang Under a Bomber` which scored `1/2` / `titleHook: no` in `J7103`). `titlePlain: true`, `titleHook: true`.
  - **Thumbnail (`2 / 2`):** **`028_J7040_A_v01.png` (`MAN INSIDE`)**, SHA-256 `6b0fe7ae...`, verified `2/2` in `J7103` (`thumbReads: true`, `thumbSameStory: true`).
  - **First score:** Topic `5/6` (`scores.json`) + Packaging `4/4` = **`9 / 10`** (`ready: true`).

---

## 4. Second-Opinion Cold Read Note (`7 / 10`)

Per `05_Analytics/scorecard/README.md`, `WW2:028`'s blind script-only cold read (`J7100`, `macbook-2`, `CLAIMS_CHECK_v05_final.md`) scored **`7 / 10`** — 3 points below the `10 / 10` film score. The cold reader's two drag notes (the 1940 procurement/teething stretch in `P13–P23` and the brief single-sentence payoff at `P54` to `P30`'s *"Hold on to that"*) live inside the already-passed voiceover `ball_turret_vo_v01`, so no narration rework is requested; the picture pacing (`6–11 s` varied archive cuts + `CODE_D1`) helps carry `P13–P23` cleanly.

---

## 5. Exact Fix List for Cut `v02` (Zero Spend, Zero New Narration) & Chief Handoff

1. **Swap `shot 39` (`04:59.8–05:09.1`)** from `diagrams_v02/CODE_D3_PARACHUTE_PATH.png` (`51263a82`) to `diagrams_v03/CODE_D3_PARACHUTE_PATH.png` (`91667727`, `ww2` PRs `#676` & `#677`).
2. **Tighten NARA mount-border crops** in `prep_frames_v02.py` on 4 frames (7 shots):
   - `N11981` (`shots 17 & 89`): right `0.985` → `~0.90`
   - `N12770` (`shots 36 & 82`): right `0.986` → `~0.90`
   - `N14139` (`shot 90`): left `0.015` → `~0.10`
   - `N28932` (`shots 41 & 67`): right `0.985` → `~0.94`
3. **Eliminate wide blank grey corners on `N19205`** (`shots 80 & 92`, `10:18.5` & `11:49.7`) by cropping tightly inside the mosaic interior or swapping to a clean St Nazaire / 303rd BG archive frame.
4. **Re-level audio mix** to about **`-14.0 LUFS` integrated (`TP <= -1.0 dBTP`)** (currently `-15.54 LUFS` / `-0.90 dBTP`) and lower `bed_unducked` by `2–3 dB` (`-26` → `-28` to `-29 LUFS`, ducked bed `~19–20 LU` under VO).
5. *(Optional while re-rendering `v02`)*: nudge `N28581` top crop slightly down to trim `"Baby"`; swap `shot 60` (`NACA`, civilians + 8 swastikas on nose) and `shot 76` (`N06277`, smiling dress-uniform gunners at climax) to cleaner combat spares.

**Parked for elected Chief:** Film score passes (`10/10`, first score `9/10`), and Ben's watch deadline is Tuesday 5 January (10 days away). Recommend merging `ww2` PRs `#676`, `#677`, and `#680` and queuing one fast zero-spend `v02` rebuild applying items 1–4 above before putting `WW2:028` on Ben's watch.
