# J4014 — Moving-video footage review: Geminids dated Short (v03 candidates)

- **Reviewer:** `gemini` (specialist worker on Mac mini; Codex is elected acting Chief — no Chief PASS, no final KEEP ratification, no PR merge claimed here).
- **Date:** 28 November 2026.
- **Inputs inspected:**
  - `jobs/reviews/J4012/REVIEW.md` (Chief Codex ruling, commit `da50b841ea`, published on open PR #1433 `codex/j4012-geminids-rulings`, awaiting Chief merge of `studio/RULES.md`).
  - `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v03.md` (PR #1432 `macbook/J4011`, head `20591a2a9`).
  - Direct web verification of ESO pages `Geminidstimelapse4`, `7`, `8`, `10` (first direct read of `10`), plus backup pages `1–3`, `5–6`, `9`, `11–13`, and NASA Photojournal `PIA22185`.
  - Direct moving-video playback via `read_file` (`moving_video_input` demonstrated and recorded via `chief_relay.py capabilities --agent gemini`): 16:9 and exact 9:16 centre-crop (`1215×2160` from `3840×2160`) MP4s of all four named ESO clips, 4× slow-motion slices of proposed intervals, `PIA22185.gif` (converted to MP4) and `PIA22185.jpg`, plus 9:16 centre-crop moving MP4s of all 9 remaining ESO series clips (`1–3`, `5–6`, `9`, `11–13`).
- **Scratch & repo hygiene:** All downloads and review crops stayed in `/Volumes/MiniWork/scratch/j4014-eso-clips/` (outside git). **£0 spend. No media in git. No YouTube, Buffer or Studio change.**

## 1. J4012 prerequisite check

Checked J4012 before inspecting footage:
- Chief Codex's completed ruling (`jobs/reviews/J4012/REVIEW.md`, PR #1433) permits ESO candidates to be inspected by J4014 under a narrow one-off exception for this Short only: the full unaltered credit **`ESO/Gianluca Lombardi (glphoto.it)`** must remain legible on screen throughout every ESO segment (clear of captions, meteors and Shorts UI), plus full credit, exact ESO clip URLs, CC BY 4.0 link and modification disclosure in the description.
- **Procedural note:** PR #1433 is still `OPEN` awaiting elected-Chief merge into `main` (and J4012's queue record remains blocked pending that merge). Because final KEEP/cut ratification and rule-PR merge belong to Chief Codex, this report supplies the complete moving-video evidence and recommended rulings, and parks J4014 for Chief ratification.

## 2. Executive summary (recommended rulings)

**None of the four named ESO clips — and none of the 13 clips in the entire ESO `Geminidstimelapse` series — clears Shot 1 (frame-0 visible meteor at phone size).** In addition, **both `PIA22185.gif` and `PIA22185.jpg` FAIL house picture rules for Shot 2.**

| Film time | v03 Shot | Candidate asset & proposed interval | Real camera? | Frame-0 / in-crop meteors | Recommended ruling |
|---|---|---|---|---|---|
| 0.0–2.4 s | Shot 1 (Open / Frame 0) | ESO `Geminidstimelapse4`, `src 0.0–2.4 s` | Yes (4K UHD 25 fps) | **FAIL** — no visible meteor at frame 0 (`src 0.00 s`); only a single faint ~1-frame hairline ~1.0–1.5 s | **RECOMMEND CUT** |
| 2.4–6.3 s | Shot 2 (Phaethon radar) | NASA `PIA22185` (GIF vs still) | Real radar data | N/A — GIF is `240×240` (8.0× upscale FAIL + baked-in white labels); JPG is `1440×960` 6×4 split-panel contact sheet + baked-in black text box | **RECOMMEND HARD CUT (BOTH)** |
| 6.3–9.1 s | Shot 3 (Earth crosses trail) | ESO `Geminidstimelapse7`, `src 0.0–2.8 s` | Yes (4K UHD 25 fps) | No prominent meteor in 9:16 crop in `0.0–2.8 s`; cleanest Milky Way + LMC framing | **RECOMMEND KEEP — NIGHT-SKY B-ROLL ONLY** (if Chief accepts non-meteor sky B-roll on Line 3) |
| 9.1–12.65 s | Shot 4 (120/hr perfect skies) | ESO `Geminidstimelapse8`, `src 0.0–3.55 s` | Yes (4K UHD 25 fps) | Bright pale twilight `0.0–1.5 s` + **VLT sodium laser guide star beam** `2.0–5.2 s` (not a meteor!) | **RECOMMEND HARD CUT** |
| 12.65–16.4 s | Shot 5 (Answer: 40–50/hr + overlay) | ESO `Geminidstimelapse10`, `src 0.0–3.75 s` | Yes (4K UHD 25 fps) | Zero visible meteors; heavy motion-blurred dome slew `0.5–0.8 s`; dome fills 45–50% of lower-right; sunrise blowout `5.8–9.04 s` | **RECOMMEND CUT** (cleanest dark-sky ESO backup: `Geminidstimelapse6`, `src 2.0–5.75 s`) |
| 16.4–17.7 s | Shot 6 (Closing loop) | ESO `Geminidstimelapse4`, `src 12.0–13.3 s` | Yes (4K UHD 25 fps) | Zero visible meteors in 9:16 crop; clean dark sky + dome rotation (`14.0 s` after Shot 1) | **RECOMMEND CUT as meteor shot** (dark-sky atmosphere only if Chief waives visible meteors) |

## 3. Verified technical specs & page metadata

All four named ESO UHD masters were probed directly with `ffprobe` (`https://cdn.eso.org/videos/ultra_hd/<ID>.mp4`). Note a minor metadata error to fix in v04: v03 §5 states the ESO 4K clips are `30 fps`; the actual UHD masters are **`25 fps`** (`r_frame_rate=25/1`).

| Asset | Source page (verified 28 Nov 2026) | Credit & licence verified on page | Actual resolution & fps | Actual duration (frames) |
|---|---|---|---|---|
| `Geminidstimelapse4` | `https://www.eso.org/public/videos/Geminidstimelapse4/` | `ESO/Gianluca Lombardi (glphoto.it)`, CC BY 4.0 | `3840×2160`, **25 fps**, H.264 | `17.96 s` (449 f; page says `17 s`) |
| `Geminidstimelapse7` | `https://www.eso.org/public/videos/Geminidstimelapse7/` | `ESO/Gianluca Lombardi (glphoto.it)`, CC BY 4.0 | `3840×2160`, **25 fps**, H.264 | `12.00 s` (300 f; page says `12 s`) |
| `Geminidstimelapse8` | `https://www.eso.org/public/videos/Geminidstimelapse8/` | `ESO/Gianluca Lombardi (glphoto.it)`, CC BY 4.0 | `3840×2160`, **25 fps**, H.264 | `10.16 s` (254 f; page says `10 s`) |
| `Geminidstimelapse10` *(first direct read)* | `https://www.eso.org/public/videos/Geminidstimelapse10/` | `ESO/Gianluca Lombardi (glphoto.it)`, CC BY 4.0 | `3840×2160`, **25 fps**, H.264 | `9.04 s` (226 f; page says `09 s`) |
| `PIA22185.gif` | `https://science.nasa.gov/photojournal/arecibo-observatory-radar-imagery-of-phaethon-asteroid/` | `Arecibo Observatory/NASA/NSF` | **`240×240`**, 5 fps, GIF | `4.20 s` (21 frames) |
| `PIA22185.jpg` | same | `Arecibo Observatory/NASA/NSF` | `1440×960` still (6×4 collage) | still |

A native 9:16 centre-crop of any 4K ESO clip is `1215×2160` (downscaled cleanly to `1080×1920`, `0.89×` — zero upscale risk).

## 4. Detailed per-clip moving-video review

### 4.1 ESO `Geminidstimelapse4` (v03 Shot 1 `src 0.0–2.4 s` and Shot 6 `src 12.0–13.3 s`)
- **Real camera footage & motion:** Confirmed real Paranal Observatory 4K time-lapse (14–16 Dec 2012). Smooth starfield rotation with the Small Magellanic Cloud (SMC) visible at mid-left; two VLT Unit Telescope domes rotate steadily in the foreground.
- **9:16 centre-crop framing & J4012 credit placement:** Bottom ~42% is occupied by two dark VLT domes (large dome bottom-left, smaller dome bottom-right); top ~58% is clean dark starry sky. Legible placement for `ESO/Gianluca Lombardi (glphoto.it)` exists in the clean sky or lower-left dark zone away from captions and Shorts right-side controls.
- **Meteor visibility (`src 0.0–2.4 s`):**
  - **Frame 0 (`src 0.00 s`):** **NO clearly visible meteor in the 9:16 centre-crop.** The frame reads as two observatory domes beneath a starry sky and the SMC (at most a microscopic, phone-invisible hairline near the far right edge).
  - **Moving playback (`0.0–2.4 s`):** Only a single faint ~1-frame diagonal hairline flashes in the upper sky around `~1.0–1.5 s`. For >95% of the shot, no meteor is visible.
  - **Later clip highlights observed:** Another faint low streak appears between the domes around `~7.0 s`; a brighter meteor at `~11.0 s` sits on the far left of 16:9 and is **cropped out** of the 9:16 centre-crop.
- **Proposed Shot 6 (`src 12.0–13.3 s`):** Clean dark sky and steady dome rotation, clearing the 10 s reuse rule (`14.0 s` gap from `2.4 s`), but **zero clearly visible meteors** in the 9:16 centre-crop.
- **Recommended ruling:** **CUT Shot 1 (`src 0.0–2.4 s`)** — fails frame-0 subject/meteor visibility (`studio/RULES.md` Shorts rule + v03 Shot 1 requirement). **CUT Shot 6 (`src 12.0–13.3 s`)** as a meteor shot (usable only as dark-sky closing atmosphere if Chief explicitly waives visible meteors on the tail).

### 4.2 NASA Photojournal `PIA22185` — GIF vs still (v03 Shot 2 `2.4–6.3 s`)
v03 §7 asked J4014 to check `PIA22185` GIF vs still. Both fail house picture rules:
- **`PIA22185.gif` — HARD CUT:**
  1. Actual size is **`240×240 px`** (5 fps, 4.20 s). Filling a `1080×1920` 9:16 frame requires **`8.0×` upscale** (severe FAIL against `studio/RULES.md` `≤2.35×` hard FAIL limit).
  2. Large **baked-in white text labels** span the full width at top (`Arecibo Observatory/NASA/NSF`) and bottom (`3200 Phaethon  17 Dec 2017 UT`) — fails `picture_qa.py`'s labelled-image ban.
- **`PIA22185.jpg` — HARD CUT (as raw 9:16 crop):**
  1. Actual `1440×960` image is a **6×4 (23-tile) split-panel contact sheet** of noisy greyscale radar echoes, with a **baked-in black text box** occupying the bottom-right tile (`3200 Phaethon / 75 m x 0.95 Hz / 17 Dec 2017 / Arecibo/NASA/NSF`).
  2. Even cropping the centre `540×960` to avoid the bottom-right text box yields a **2×4 repeating collage grid** with sliced half-domes along both side edges (fails `picture_qa.py` split-panel / noise checks and reads like a textbook grid).
  3. Cropping a single radar tile (`~240×240 px`) triggers the same **`8.0×` upscale FAIL**.
- **Recommended ruling:** **HARD CUT both `PIA22185.gif` and `PIA22185.jpg`.** Shot 2 requires a different compliant visual for asteroid 3200 Phaethon / rocky debris (note: no close-up spacecraft photograph of Phaethon exists yet).

### 4.3 ESO `Geminidstimelapse7` (v03 Shot 3 `src 0.0–2.8 s`)
- **Real camera footage & motion:** Confirmed real Paranal 4K time-lapse (12.00 s, 25 fps). Rich Milky Way band and Large Magellanic Cloud (LMC) drift smoothly above three VLT Auxiliary Telescopes (ATs).
- **9:16 centre-crop framing & J4012 credit placement:** **Strongest visual composition of the four named clips.** The Milky Way and LMC fill the top ~80% of the 9:16 frame, with the three small AT domes silhouetted cleanly across the bottom ~20%. Ample unobtrusive sky area for readable `ESO/Gianluca Lombardi (glphoto.it)` credit clear of captions and Shorts UI.
- **Meteor visibility (`src 0.0–2.8 s`):** **No clearly visible meteor inside the 9:16 centre-crop during `0.0–2.8 s`** (a faint streak at `0.00 s` sits near the far top-right of 16:9 and is cropped out of 9:16; a faint low streak appears between the middle and right AT domes around `~10.0 s`).
- **Recommended ruling:** **RECOMMEND KEEP (NIGHT-SKY B-ROLL ONLY) for `src 0.0–2.8 s`** under Line 3 (*"Earth ploughs through its trail every year."*), provided Chief accepts real Geminids-night sky B-roll without a prominent meteor streak on this non-open shot and enforces the full on-screen ESO credit throughout `6.3–9.1 s`.

### 4.4 ESO `Geminidstimelapse8` (v03 Shot 4 `src 0.0–3.55 s`)
- **Real camera footage & motion:** Confirmed real Paranal 4K time-lapse (10.16 s, 25 fps).
- **Disqualifying defects in proposed `src 0.0–3.55 s`:**
  1. **`0.0–1.5 s` is bright pale twilight** (washed-out blue-grey sky; even a pink lens flare sits on the left in 16:9), directly contradicting Line 4 (*"Perfect skies give a hundred and twenty an hour"*).
  2. **`2.0–5.2 s` features the bright orange-yellow VLT Adaptive Optics sodium laser guide star beam** slicing diagonally across the upper-right sky. In the 9:16 centre-crop, the emitting VLT dome is cropped off-frame to the right, leaving an unexplained static glowing orange beam cutting across the sky — **not a meteor** and highly misleading on a meteor-shower Short.
  3. **`6.0–9.55 s` (after laser shutoff):** Dark sky with Andromeda low above the left dome, zero prominent meteors in-crop, repeats VLT domes.
- **Recommended ruling:** **RECOMMEND HARD CUT (`src 0.0–3.55 s` and whole clip).**

### 4.5 ESO `Geminidstimelapse10` (v03 Shot 5 `src 0.0–3.75 s` — first direct verification)
- **Page & technical verification:** Confirmed at `https://www.eso.org/public/videos/Geminidstimelapse10/` — 09 s listed (`9.04 s`, 226 frames, `3840×2160`, 25 fps), same 14–16 Dec 2012 Paranal series, Credit `ESO/Gianluca Lombardi (glphoto.it)`, CC BY 4.0.
- **Real camera footage & motion:** Confirmed real camera time-lapse showing Orion, the Milky Way and green airglow behind a large foreground VLT dome on the right.
- **Defects observed in moving playback:**
  1. **`5.8–9.04 s` is sunrise washout**, blowing out to **pure overexposed white** by `7.5–8.5 s` (hard cut after `5.0 s`).
  2. **Inside proposed `src 0.0–3.75 s`:** At **`0.5–0.8 s`**, the massive right-hand VLT dome slews rapidly with heavy motion blur; throughout `0.0–3.75 s` that dome occupies **45–50% of the lower-right 9:16 frame**, crowding the Shorts right-side UI and leaving cramped composition for both the `40–50 AN HOUR · DARK SKY` answer overlay and the mandatory `ESO/Gianluca Lombardi (glphoto.it)` credit.
  3. **Zero clearly visible meteors** in `0.0–3.75 s` during the Short's answer payoff (*"expect forty or fifty"*).
- **Recommended ruling:** **RECOMMEND CUT for Shot 5 (`src 0.0–3.75 s`).** (If Chief only needs dark-sky B-roll without visible meteors for Shot 5, `Geminidstimelapse6` `src 2.0–5.75 s` below is strictly cleaner.)

## 5. Complete survey of the remaining 9 ESO series clips (`1–3, 5–6, 9, 11–13`)

Because v03 §5 explicitly notes fallback to unused clips in the same 13-clip ESO series (`1–3, 5, 6, 9, 11–13`), all 9 remaining 4K UHD clips were verified on ESO's pages (all identical credit `ESO/Gianluca Lombardi (glphoto.it)`, CC BY 4.0, `3840×2160`, 25 fps) and watched in 9:16 centre-crop:

| Clip | Actual dur | Hazards / visual notes (9:16 centre-crop) | Phone-visible meteors? | Backup suitability |
|---|---:|---|---|---|
| `Geminidstimelapse1` | `30.20 s` | Twilight `0–2 s`; bright yellow **VLT sodium laser** `3.0–19.8 s`; dark sky + LMC/SMC only `20.0–30.2 s` (faint streak low `~20.0 s`) | None at f0; none prominent | Avoid `0–20 s`; weak backup `21–29 s` |
| `Geminidstimelapse2` | `19.96 s` | Clean dark sky + stars; AT domes fill bottom ~38% | None prominent | Fair dark-sky B-roll only |
| `Geminidstimelapse3` | `19.40 s` | Clean dark sky, Pleiades + bright Jupiter + Milky Way, low domes (~20% bottom); faint streak low-right `~13.0 s` | None at f0; 1 faint streak `~13.0 s` | **Clean dark-sky B-roll** (`src 6.0–10.0 s` or `11.5–15.0 s`) |
| `Geminidstimelapse5` | `17.72 s` | Clean dark sky, Orion rising; huge right VLT dome fills ~40% bottom-right | None prominent | Cluttered right dome (similar to clip 10) |
| `Geminidstimelapse6` | `14.12 s` | **Best backup:** 85% vertical Milky Way, tiny AT domes bottom ~15%, zero twilight/laser/sunrise; multi-frame top-right streak `11.16–11.24 s` moves smoothly across frames (**satellite/aircraft, not a meteor**) | None prominent (no real bright meteor) | **Best dark-sky B-roll** (`src 2.0–5.75 s` for Shot 5 if non-meteor sky OK) |
| `Geminidstimelapse9` | `9.96 s` | Clean dark sky, bright Jupiter + Milky Way over low domes (~25% bottom) | None prominent | **Clean dark-sky B-roll** (`src 0.0–4.0 s`) |
| `Geminidstimelapse11` | `8.84 s` | Twilight `0–3 s`; bright yellow **VLT sodium laser** `~4.0–4.6 s` (parallel streak `4.44–4.52 s` tracks across consecutive frames = satellite) | None at f0 | **CUT** (twilight + laser) |
| `Geminidstimelapse12` | `8.12 s` | Dark sky only `0.0–2.5 s`; **sunrise blows out to pure white** `4.0–8.12 s` | None | **CUT** (sunrise blowout) |
| `Geminidstimelapse13` | `7.96 s` | Clean dark sky, Pleiades + Jupiter over low VLT domes (~25% bottom) | None prominent | Fair dark-sky B-roll only |

**Why none of the 13 ESO clips shows sustained bright meteors:** Each 25 fps time-lapse frame is a wide-field multi-second exposure, so a genuine ~0.5 s meteor registers on **only one single frame (0.04 s)** as a razor-thin hairline that flashes past almost imperceptibly on a phone screen (while streaks persisting across 2–3 frames, like `clip6` `11.16–11.24 s` and `clip11` `4.44–4.52 s`, translate smoothly across exposures as satellites/aircraft).

## 6. Decisions parked for Chief Codex (before 5 Dec 23:59 UTC lock deadline)

1. **Ratify per-clip rulings above and merge PR #1433 (J4012) and this review PR as appropriate.**
2. **Resolve the two blocking picture gaps before script lock / VO spend:**
   - **Shot 1 (Frame 0, `0.0–2.4 s`):** No clip in the 13-clip ESO `Geminidstimelapse` series puts a clearly visible meteor on frame 0 at phone size. Either source a different cleared, real high-visibility meteor clip (e.g., real-time or bright fireball footage from NASA Meteoroid Environment Office / NASA SVS / ISS meteor-from-orbit, verified for licence, 9:16 resolution and moving video) OR authorize an alternative compliant picture plan (no generation spend authorized here).
   - **Shot 2 (`2.4–6.3 s`, asteroid Phaethon):** Replace `PIA22185` (both GIF and JPG fail house upscale/label/split-panel rules) with a compliant visual.
   - **Shots 4–6 (`Geminidstimelapse8`, `10`, `4` tail):** Confirm whether dark-sky ESO B-roll (`Geminidstimelapse7` `0.0–2.8 s`, `Geminidstimelapse6` `2.0–5.75 s`, `Geminidstimelapse3` `6.0–10.0 s`) is acceptable for non-open shots alongside a real high-visibility meteor clip for the open/payoff, or whether all meteor shots require visible streaks.
3. **v04 script metadata fixes (alongside J4013's fixes A–C):** Correct ESO UHD frame rate from `30 fps` to `25 fps`, update exact clip durations, drop `Geminidstimelapse8`, `Geminidstimelapse10`, and `PIA22185`.
4. **No-go guard:** Per J4012, script lock and cleared footage are required by **5 December 2026, 23:59 UTC**; otherwise close J4005 no-go.
