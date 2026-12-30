# J7141 — Independent Picture, Sound, Caption Check & Film Score: WW2 025 Hawker Typhoon (`v07`)

- **Reviewer:** `macbook-2` (Gemini on MacBook Pro, independent of cut builders `claudecode` and `codex` on Mini, `J7140` / `ww2` PR `#755`, head `7242d27d`).
- **Date:** 2026-12-30 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:025` (`025_Hawker-Typhoon-Tail-Failures`) first cut `v07` on NAS `studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7140-cut-v07/`:
  - `hawker_typhoon_cut_v07.mp4` (`157,299,904` bytes, SHA-256 `99ad6caffa1ad756ae2f83b11595b2895445b634640b10b84795ae161bfbeb8d`, `1920×1080` h264 High progressive 24 fps, `17,969` frames / `748.708 s` (`12:28.71`), AAC 48 kHz stereo `748.693 s`, embedded `mov_text` `eng` 190 cues).
  - `hawker_typhoon_en-GB_v01.srt` (`16,178` bytes, SHA-256 `deb6d1efef2494ec56c265e1203031db99be1299cdc4179aed9125a0633f3c83`), `SHOT_ALLOCATION_v03.json` (`dc26a9db...`), `CH_9251_v07.png` (`2b1c9856...`), `CH_9252_v07.png` (`786f386e...`), and `CL_652_v07.png` (`2884db67...`). All re-hashed independently and matched `CUT_v07.json` byte-for-byte.
- **Independent film score (`scripts/film_score.py`):** **`9 / 10` (`ready: true`, no `0`s)**; **First Look (28 Dec must-pass):** **`PASS` (`subjectSeen: 0`, `subjectNamed: 0`)**; **Packaging (`J7103`):** **`4 / 4`** (First score: topic `5/6` amber near-miss + packaging `4/4` = **`9 / 10`**, ready); **Second opinion cold read (`J7101` on `NARRATION_v04`):** **`8 / 10`**.
- **Answers to Chief's two 30 Dec 14:48Z questions (from watching `open_96s.mp4` in motion):**
  1. **Do the first 90 seconds show two look-alike Typhoons in a row?** **Yes.** Shots 5–8 (`0:46–1:25`, 39 s) run **four consecutive B&W parked ground-airfield Typhoon stills** (`CH 9289` → `CH 11393` → `CH 18274` → `CH 11993`): shots 6–7 share the identical generic label `"Production Typhoon context"`, and **shots 7–8 (`1:10–1:25`, `CH 18274` → `CH 11993`)** are back-to-back dark-matted (`RGB(17,21,26)` border) B&W parked Typhoons on flat grass facing right. Earlier, **shots 4–5 (`0:34–0:58`, `TR 1091` → `CH 9289`)** also pair two starboard-right parked single Typhoons with men standing on the wing root (separated only by colour vs B&W). In addition, **shot 3 (`0:22–0:34`, `CH 18112`)** holds a bright smiling portrait of `R.P. Beamont (cockpit example)` for 12 s directly over Kilpatrick smashing through the Perspex canopy and choking unconscious.
  2. **Do the pictures held 10 to 12 seconds there feel slow?** **Yes.** Every shot in `v07` is a completely motionless still (zero Ken Burns drift, zero archival video clips), and the opening runs **`10.0 s → 12.0 s → 12.0 s → 12.0 s → 12.0 s → 12.0 s`** across the first `70` seconds (`s01–s06`). Watching `00:00–01:36` in motion, those motionless 12-second holds drag noticeably against the urgent opening narration.
- **Recommendation for elected Chief:** **Score clears `>= 8/10` (`9/10 ready`, First Look `PASS`, clean sound/captions/4-edge/recrops), so `v07` meets the numeric bar for Ben's watch — HOWEVER, two real zero-narration issues warrant a Chief decision before Ben's watch (due Fri 15 Jan for planned slot Tue 19 Jan 17:00 London — 16 days in hand):**
  1. **Duplicate music bed across back-to-back films (`WW2:024` Sat 16 Jan and `WW2:025` Tue 19 Jan):** The YouTube Audio Library licence for *Dido's Lament* (Golden Cut Reborn) is already verified `"No attribution is required."` in `00_Brand/MUSIC_LIBRARY.md` (30 Dec, `J7138`), closing the licence readback. **However**, `024` (`J7138`) and `025` (`J7140`) were mixed in parallel on 30 Dec and **both use *Dido's Lament*** (`MUSIC_LIBRARY.md` logs `First used: 024`), breaching J7140's brief rule (*"audible library bed that no other film of ours has used"*). Either Chief waives the shared bed or one film swaps to a fresh unused Audio Library track.
  2. **First-90 s pacing & look-alike Typhoons:** With 16 days before Ben's watch, a fast zero-spend, zero-narration `v08` polish pass (fresh unused music bed + `5–7 s` opening beats / subtle motion breaking up `s05–s08` and replacing or shortening smiling `R.P. Beamont` on `s03`) would materially strengthen early retention before Ben watches. If Chief prefers to hold `v07` as-is (waiving the shared bed), `v07` is otherwise technically clean and ready for Ben's watch with the `Le Mesnil-Tôve` pronunciation note attached.
- **Scope / authority guard:** Worker QA review & scorecard PR only (`orbit-with-ben`); no Chief PASS, no merge, no upload, no schedule/Buffer change, no NAS edits, no spend, no new narration.
- **Direct perception verified (100% coverage):**
  - **Audio:** 100% direct native audio listening of `hawker_typhoon_cut_v07.mp4` across three overlapping windows covering `00:00–12:28.7` (`00:00–04:20`, `04:15–08:35`, `08:30–12:28.7`; zero omitted seconds).
  - **Picture & four edges:** Automated outer-edge scan across all `87/87` midpoint frames, visual inspection of all `87/87` shots across four 5×5 contact sheets extracted directly from `hawker_typhoon_cut_v07.mp4`, phone-size inspection (`168 px` & `360 px`) of frame 0 (`0:00.0`), and full-resolution (`1920×1080`) inspection of `f0` (`s01`), `s02`, `s03`, `s04` (Kilpatrick bar), `s05`, `s43` (`CH 9251 v07`), `s46` (`CH 9252 v07`), `s52` (`CH 18509`), `s80` (`CL 652 v07`), `s85` (`CL 570`), and `s87` (`CL 445`).
  - **Motion:** Direct native video playback of `00:00–01:36` (`open_96s.mp4`, 0.5 fps — full opening 90 s + `D1`), `02:16–02:30` (`bar2_S014.mp4`, 1 fps — full entry/hold/exit of `"non-operational"` bar), and `12:04–12:28.7` (`end_25s.mp4`, 0.5 fps — clean unlabelled archive close + 2 s end hold).

---

## 1. Independent Technical, Caption, Sound & J7419 Listening Check

### A. Container & Integrity — **PASS**
- `hawker_typhoon_cut_v07.mp4` (`99ad6caf...beb8d`), `hawker_typhoon_en-GB_v01.srt` (`deb6d1ef...3c83`), `SHOT_ALLOCATION_v03.json` (`dc26a9db...1f42`), and all three v07 recropped frames (`CH_9251_v07.png`, `CH_9252_v07.png`, `CL_652_v07.png`) match `CUT_v07.json` byte-for-byte.
- `ffprobe`: `1920×1080` h264 High progressive 24 fps (`17,969` frames, `748.708 s`), AAC 48 kHz stereo (`748.693 s`, A/V diff `0.015 s`), `mov_text` `eng` (`190` cues, `746.644 s`). Clean decode (`ffmpeg -v error -f null -` exit 0, empty stderr).

### B. Captions — **PASS**
- Embedded `mov_text` (`eng`) extracted directly from `hawker_typhoon_cut_v07.mp4` and diffed against NAS `hawker_typhoon_en-GB_v01.srt`: **`190` cues, `0` text diffs, `0.00 ms` max timing diff.**
- Hygiene: `0` overlaps, max `2` lines, max `42` chars/line, first cue `00:00.080` (*"The fourth of February, 1943."*), last cue end `12:26.644` (*"Subscribe for more stories on the machines / of the Second World War."*). *(Minor non-blocking note: a few Scribe-split single-word cues run briefly, down to `0.180 s`; normal for word-timed SRT.)*
- Word-for-word parity against locked `01_Script/NARRATION_v06.txt` (`1,699` words): **`100.000%` exact match (`0` word diffs).**

### C. Sound, Music Mix & J7419/J7418 Listening Watch List (100% Direct Ear Listen `00:00–12:28.7`) — **PASS (with 1 bed-duplication flag & 1 carry-over pronunciation note)**
- **Loudness & true peak (independent `ffmpeg loudnorm`):** Integrated **`-14.40 LUFS`**, LRA **`4.40 LU`**, True Peak **`-1.51 dBTP`** (passes brief: about `-14 LUFS`, `<= -1.0 dBTP`).
- **Bed audibility & balance (`Dido's Lament`, Golden Cut Reborn, ~21.6 LU under VO):** Clean voice-only cold open (`00:00–00:03.0`), smooth string fade-in at `00:03.0`, continuous calm legato chamber strings to `12:28.7` fade-out. Clearly audible on laptop/phone speakers throughout without ever masking or crowding a single spoken word (more evenly tucked than `024`'s ch05 violin). Zero clicks, pops, dropouts, distortion, or audible chapter-join glitches (`00:52`, `03:41`, `05:15`, `07:24`, `10:01`).
- **Bed licence & uniqueness check:**
  - **Licence:** Confirmed `"No attribution is required."` in `ww2-channel` `00_Brand/MUSIC_LIBRARY.md` (read in FOH Studio Audio Library on 30 Dec 2026 under `J7138`).
  - **Uniqueness conflict (FLAG FOR CHIEF):** `00_Brand/MUSIC_LIBRARY.md` already assigns `dido` (`First used: 024`) to `WW2:024` P-39 Airacobra (planned Sat 16 Jan 2027), which sits directly ahead of `WW2:025` Hawker Typhoon (planned Tue 19 Jan 2027). Both films currently share the exact same music bed, conflicting with J7140's brief (*"audible library bed that no other film of ours has used"*).
- **J7419 / J7418 mandatory listening watch list (all heard directly):**
  - **ch00 end `"fighter?"` (`00:51.3`):** Complete, clean rising inflection, zero click or truncation across the `0.70 s` join. **PASS.**
  - **ch01 end `"months."` (`03:40.7`) & ch02 start `"Afterwards"` (`03:41.6`):** Both smooth, complete, and unclipped; zero abrupt start on `"Afterwards"`. **PASS.**
  - **Final `"War"` (`12:26.4`) + 2.0 s end hold (`12:26.7–12:28.7`):** Complete, natural, unclipped final `"War"`, followed by a smooth 2-second string decay to silence. **PASS.**
  - **`"test pilots soon"` (`04:44`):** Clear, natural British read; plural `-s` smoothly bridges into `"soon"`. **PASS.**
  - **`"Killy's mods"` 1st (`07:09`) & 2nd (`09:20`):** Both crisp, unmistakable `"Killy's mods"` (zero `"Achilles"` ambiguity). **PASS.**
  - **`"Falaise"` (`10:49`):** Clean, natural `"Fuh-LAYZ"` (*"Falaise pocket"*). **PASS.**
  - **`"Emil Birza"` 1st (`10:55`) & `"Birza"` 2nd (`11:25`):** Clean, consistent `"Beers-ah"` / `"Beer-zah"`. **PASS.**
  - **`"Meavy"` (`00:54`), `"Harrowbeer"` ×3, `"Philip Lucas"` (`04:04`), `"Kenneth Gordon Seth-Smith"` (`04:32`), `"Focke-Wulf 190"` (`05:31`), `"Farnborough"` (`07:42`), `"Mortain"` (`10:22`), `"Sainte-Croix-sur-Mer"` (`10:26`), `"Le Mans"` (`11:29`), `"Flight Lieutenant Alfred William Kilpatrick"` (`11:42`), `"Ju 87 Stuka"` (`12:15`):** All crisp and natural. **PASS.**
  - **`"Le Mesnil-Tôve"` (`10:41`):** **Confirmed by ear** — pronounced with an extra syllable **`"Le Mesnil-Tovay"`** (`"toh-VAY"` rather than single-syllable French `"tohv"`), corroborating the J7418 two-recogniser flag. Flows smoothly in sentence rhythm; carry explicitly to Ben's watch note (no retake without Ben/Chief word).
  - *Minor non-blocking phrasing note:* At `10:06`, `"found its true war low over France"` runs `"war"` and `"low"` briskly together (`"true war-low"`), intelligible in context and captions.
  - **Family-comments close (`12:05–12:12`) & Stuka handoff (`12:13–12:26`):** Warm, clear, unhurried, 100% intelligible. **PASS.**

---

## 2. Independent Picture, Four-Edge, Motion & Opening 90 s Audit

### A. Opening & First Look (28 Dec Must-Pass) — **PASS**
- **Frame 0 (`00:00.0`, `CH 11578`):** Full-bleed close-up of a banking Hawker Typhoon (`JP853`, 486 Sqn) high above bright clouds — spinning prop, four 20 mm cannon, bold underwing recognition stripes, crisp tail unit, large gold **`Hawker Typhoon`** top-left (completely clear of the aircraft) and clean bottom-left `486 Sqn Typhoon example`. Verified directly at `1920×1080`, `360 px`, and `168 px` phone size: both the aircraft and the words **`Hawker Typhoon`** read unmistakably at a glance.
- **`subjectSeen`: `0` s** (`<= 3 s`, **PASS**). **`subjectNamed`: `0` s** (`<= 10 s`, **PASS** — on screen at `0:00.0`, and spoken *"diving a Hawker Typhoon"* at `0:06.8–0:08.1`).

### B. First 90 Seconds Shot-by-Shot Review (`open_96s.mp4`, Chief 28 Dec & 30 Dec 14:48Z Questions)
| Shot | Time | Dur | Asset | What is on screen (watched in `open_96s.mp4`) | Chief checks (look-alike & pace) |
|---:|---|---:|---|---|---|
| 1 | `0:00.0–0:10.0` | `10.0 s` | `CH 11578` | Banking Typhoon high above clouds, gold `Hawker Typhoon` title | Strong close opener; motionless 10 s hold starts to feel still past ~6 s. |
| 2 | `0:10.0–0:22.0` | `12.0 s` | `CH 9822` | B&W parked `DN406 PR-F` on tarmac, starboard-right profile | Distinct from s01 (ground vs air), but **12 s frozen still** over *"At 27,000 feet... the tail snapped off. The nose pitched down."* feels slow. |
| 3 | `0:22.0–0:34.0` | `12.0 s` | `CH 18112` | B&W close-up smiling portrait `R.P. Beamont (cockpit example)` | Distinct framing, **but** holding a smiling portrait of another named pilot motionless for **12 s** over Kilpatrick smashing his head through the Perspex canopy and choking unconscious feels slow and tonally mismatched. |
| 4 | `0:34.0–0:46.0` | `12.0 s` | `TR 1091` | Colour parked `EK... HH-N` starboard-right in blast pen + crew on wing; Kilpatrick source bar `37.7–42.9 s` | Colour + source bar break the visual static nicely; bar is crisp and clear of aircraft and lower-left label. |
| 5 | `0:46.0–0:58.0` | `12.0 s` | `CH 9289` | B&W parked `R8884 HF-L` starboard-right with pilot standing on wing | **Look-alike pose after s04** (same starboard-right parked Typhoon + man on wing root, differing mainly in colour vs B&W); **12 s motionless hold**. |
| 6 | `0:58.0–1:10.0` | `12.0 s` | `CH 11393` | B&W line-up of parked Typhoons on wet tarmac (`Production Typhoon context`) | **2nd consecutive B&W parked airfield Typhoon**; **5th consecutive 12.0 s motionless hold**. |
| 7 | `1:10.0–1:18.0` | `8.0 s` | `CH 18274` | Dark-matted B&W parked `DN... US-A` on grass facing right with crew (`Production Typhoon context`) | **3rd consecutive B&W parked Typhoon**, repeats exact `"Production Typhoon context"` label from s06, and drops abruptly from full-bleed into a dark border matte. |
| 8 | `1:18.0–1:25.2` | `7.2 s` | `CH 11993` | Dark-matted B&W pair of parked Typhoons on grass facing right (`257 Sqn cockpit standby`) | **4th consecutive B&W parked Typhoon (`0:46–1:25`, 39 s)** and **clear look-alike pair with s07** (both dark-matted B&W parked grass-airfield Typhoons facing right). |
| 9 | `1:25.2–1:35.7` | `10.5 s` | `D1` | `Kilpatrick's fall` altitude schematic (30k → 27k → 6k cloud → Dartmoor) | Clean, legible relief after the 4-shot parked-Typhoon run. |

- **Summary answer to Chief (30 Dec 14:48Z):** **Yes on both counts.** The first 90 seconds contain look-alike parked Typhoons in a row (mildly `s04 → s05` in pose, and clearly `s05 → s06 → s07 → s08` — especially `s07 → s08`), and the six opening `10–12 s` motionless holds (`10, 12, 12, 12, 12, 12 s` over the first `70 s`) feel noticeably slow.

### C. Full-Cut Picture, v07 Recrops, Bars & Timeline Verification — **PASS**
- **v07 Chief recrops verified at full `1920×1080`:**
  - `CH 9251` (`s43`, `s57`, `s83`): Uniform `RGB(17,21,26)` matte, zero print border, zero watermark, `"Typhoon, 1943"` wholly inside the photo. **PASS.**
  - `CH 9252` (`s46`, `s61`, `s84`): `[14, 14, 786, 456]` crop eliminates v06's 143 px black pillarbox slabs; uniform `RGB(17,21,26)` matte, zero watermark, `"Typhoons, 1943"` wholly inside the photo. **PASS.**
  - `CL 652` (`s80`): `[20, 78, 780, 505]` 16:9 crop removes v06's 70 px top/bottom bands; `"Normandy salvage recovery"` sits cleanly inside the photo. **PASS.**
- **All 87 shots (`sheet_1`–`sheet_4`) & automated 4-edge scan:** `0` white paper borders, `0` tape/handwriting/watermarks, `0` cut-off heads, `0` mostly blank sky / washed-out frames.
- **Person-and-record bars (`S004` `37.70–42.90 s` & `S014` `139.86–144.46 s`):** Verified in motion (`open_96s.mp4`, `bar2_S014.mp4`): crisp entry/exit, timed accurately to the spoken lines (`34.7–41.9 s` and `137.8–142.7 s`), clear of subjects and lower-left labels.
- **Programmatic timeline rules verified directly:** `87` shots, **`82.84%` archive share** (`14,886/17,969 f`), max hold **`12.000 s`**, min repeat gap **`62.88 s`**, max uses **`4`** (Chief 30 Dec cap), `0` first-30 s returns before `5:00`, `0` repeated ordered pairs, `0` adjacent diagrams, `CH 18509` (`s52`) only on `"It had not."` (`7:24.7–7:26.4`), `0` 1944 rocket/D-Day-band Typhoons on 1942/1943 lines, clean unlabelled full-bleed 1944 archive across the last `23.6 s` (`s85–s87`, verified in `end_25s.mp4`).
- *Minor non-blocking note:* `D2` (`"Called Killy's mods"` inset) appears first on `s42` (`6:13`), ~55 s before narration introduces `"Killy's mods"` at `7:08` (also noted in `J7452`).

---

## 3. Independent Film Score (`v07`, `748.7 s` / `12:28.7`) & Packaging

Added `WW2:025` row to `05_Analytics/scorecard/film_scores.json` and verified with `python3 scripts/film_score.py`:

| Check | Score | Measurement (`v07` Frames & SRT) | Evidence & Timestamps |
|---|---:|---|---|
| **First Look (must-pass)** | **PASS** | `subjectSeen: 0`, `subjectNamed: 0` | Banking Typhoon (`CH 11578`) fills frame 0 (unmistakable at `168 px` & `360 px`); `"Hawker Typhoon"` on screen at `0:00.0` and spoken at `0:06.8–0:08.1`. |
| **Opening** | **2 / 2** | `storyStarts: 0`, `answerGivenAway: false` | Date (`0:00.1`), Kilpatrick diving a Hawker Typhoon (`0:03.0`), tail snapping off (`0:14.8`), survival (`0:29.7`), and central question (`0:48.2–0:51.3`) all land inside `<= 0:40` without giving away the answer. |
| **Question held** | **1 / 2** | `questionAsked: true`, `answeredAt: 558` (`74.5%`) | *"So what had just torn the tail off Britain's new fighter?"* (`0:48`) is directly answered at `9:18` (`558 s`, `74.53%` of `748.7 s`: cracked elevator mass-balance bracket → violent flutter → *"tore the tail clean off the aircraft"* — 3.5 s shy of `75%`, matching `J7103`'s `74%` note; `"Killy's mods"` wrap-up completes at `9:31` / `76.3%`). |
| **Someone to follow** | **2 / 2** | `followed: "all through"` | Pilot Officer Will Kilpatrick anchors the entire arc: Dartmoor break-up & survival (`0:00–3:41`), Langley debrief (`3:41–3:53`), return to 193 Sqn / *"Killy's mods"* / Farnborough family note (`6:54–7:55`), Normandy/Mortain/Falaise/DSO (`10:12–11:48`), and closing family quote (`11:48–12:04`). |
| **Planted & paid off** | **2 / 2** | `payoffs` count = `4` (`>= 2`) | (1) Loose harness (`"Remember that loose harness"`, `2:02` → canopy smash & flat-spin release `2:33–3:25`); (2) riveted alloy ring (`"Keep that ring in mind"`, `6:39` / `"Killy's mods"` `7:08` → *"strengthened the place that broke, not the thing that broke it"* `9:19–9:31`); (3) Seth-Smith's Aug 1942 crash (`4:31` → early bracket suspicion `9:32`); (4) returning to a Typhoon believing the fault was fixed (`7:11` → closing family quote `11:48–12:04`). |
| **Pictures** | **2 / 2** | `longestPicture: 12.0` | Longest hold `12.000 s` (`<= 12 s` rubric cap; `82.84%` archive, `0` 4-edge defects). |
| **Film Score Total** | **9 / 10** | `ready: true` (`0` zeros) | Clears `>= 8/10` with no `0`s and First Look `PASS`. |
| **First Score (Topic + Packaging)** | **9 / 10** | Topic `5/6` (`amber`) + Title `2/2` + Thumb `2/2` | Title: *His Hawker Typhoon Lost Its Tail at 27,000 Feet* (`J7103` `2/2`). Thumbnail: `025_J7075_A_v02.png` (`HE LIVED`, `e992ba09`, `J7103` `2/2`, left-aligned clear of duration badge). |
| **Second Opinion Cold Read** | **8 / 10** | `J7101` (`macbook`, `NARRATION_v04`) | Recorded on row (`within 1 point` of the `9/10` film score). |

---

## 4. Chief Handoff

- **Score verdict:** **`9 / 10` (`ready: true`, no `0`s)** and **First Look `PASS` (`0 s` / `0 s`)**.
- **Two Chief decisions ahead of Ben's watch (due Fri 15 Jan; planned slot Tue 19 Jan 17:00 London):**
  1. **Duplicate music bed (`Dido's Lament`):** Already assigned to `WW2:024` (Sat 16 Jan) in `MUSIC_LIBRARY.md`. Decide whether to waive or swap one film to a fresh unused Audio Library track.
  2. **First 90 s pacing & look-alike Typhoons (`s01–s08`):** Decide whether to accept `v07` as-is for Ben's watch or queue a quick zero-spend, zero-narration `v08` polish pass (fresh unused bed + `5–7 s` opening beats / subtle motion breaking up `s05–s08` and replacing/shortening smiling `R.P. Beamont` on `s03`).
- **Ben's watch pronunciation note (carry forward):** `Le Mesnil-Tôve` (`10:41`) is heard as `"Le Mesnil-Tovay"` (extra `-vay` syllable); all other J7419 watch items (`Falaise`, both `Killy's mods`, both `Birza`s, `test pilots soon`, and final `War`) sounded clean.
- Note: `ww2` PR `#755` (`J7140` v07 assembly records) remains open for Chief review alongside this `orbit-with-ben` PR.
