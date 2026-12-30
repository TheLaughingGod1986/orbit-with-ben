# J7139 — Independent Picture, Sound, Caption Check & Film Score: WW2 024 P-39 Airacobra (`v07`)

- **Reviewer:** `macbook-2` (Gemini on MacBook Pro, independent of cut builder `claudecode` on Mini, `J7138` / `ww2` PR `#765`, head `8319b8d5`).
- **Date:** 2026-12-30 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:024` (`024_P-39-Airacobra-Engine-Behind-The-Pilot`) first cut `v07` on NAS `studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/04_Edit/J7138_mix_v07/`:
  - `p39_mix_v07.mp4` (`131,426,243` bytes, SHA-256 `98e9e6e2ff7d64b237c6e5dee3b959a11a946fae93e41b360ecf949516525cbd`, `1600×900` h264 24 fps, `19,152` frames / `798.000 s` (`13:18.00`), AAC 48 kHz stereo `797.995 s`, embedded `mov_text` `eng` 147 cues).
  - `new.srt` (`15,893` bytes, SHA-256 `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381`). Both files re-hashed independently and matched `SHA256SUMS` byte-for-byte.
- **Independent film score (`scripts/film_score.py`):** **`8 / 10` (`ready: true`, no `0`s)**; **First Look (28 Dec must-pass):** **`PASS` (`subjectSeen: 0`, `subjectNamed: 0`)**; **Packaging (`J7103` + `J7170` v02 top-band thumb):** **`4 / 4`** (First score: topic `6/6` + packaging `4/4` = **`10 / 10`**); **Second opinion cold read (`J7101` on `NARRATION_v06`):** **`7 / 10`**.
- **Recommendation for elected Chief:** **`FIX` (small, zero-spend, zero-narration `v08` picture-only pass — ~7 shots touched, identical audio and captions — well ahead of Ben's watch due Tue 12 Jan for Sat 16 Jan 17:00 London).**
  - Story, First Look, audio, J7417 listening checklist, and captions all **PASS** cleanly (`8/10 ready`, zero `0`s).
  - However, independent visual and timeline QA caught **4 concrete picture/ruling defects** in `v07`:
    1. Visible ~19 px **white paper print border** on the right edge of `N3` (`shots 14` & `119`) — breaches Chief's 27 Dec 4-edge rule and 30 Dec Ruling 8 (*"Paper edges and gutters are not"*).
    2. **Chief Ruling 1** (*"the same stretch of a clip twice at most"*) breached on **`C01`** (`s053`/`s063`/`s078` all replay `src [2.00, 4.00]`) and **`C06`** (`s003`/`s075`/`s090` all replay `src [2.00, 3.67]`); additionally, `s053` (`05:06.9`) and `s063` (`06:15.0`) start on blurry blank fuselage flank (`C01 @ 0.0 s`) and wrongly carry the opening-only **top-left gold** label box instead of bottom-left white house labels.
    3. **Context mismatch on `s100` (`10:26.8–10:36.0`)**: unlabelled Guadalcanal US-star shark-mouth P-400s (`1`, shown twice earlier labelled `"Guadalcanal, 1942"`) over *"Nine other Soviet aces, it said, had each shot down between 20 and 44 in Lend-Lease Airacobras."*
    4. **`s017` (`01:14.4–01:20.0`, `C10 @ 0.2 s`, `"March 1937"`)**: blurry unidentified wartime pilot climbing onto a P-39 wing 5 s after the `"Robert J. Woods"` card, with a ~10 px dark vertical film-edge rolloff along the right edge of `C10` (`s017` & `s040`).
- **Scope / authority guard:** Worker review & scorecard PR only (`orbit-with-ben`); no Chief PASS, no merge, no upload, no schedule/Buffer change, no NAS edits, no spend, no new narration.
- **Direct perception verified (100% coverage):**
  - **Audio:** 100% direct native audio listening of `p39_mix_v07.mp4` across five overlapping windows covering `00:00–13:18` (`00:00–02:35`, `02:30–05:00`, `04:55–07:45`, `07:43–10:35`, `10:33–13:18`; zero omitted segments).
  - **Picture & four edges:** Automated outer-edge scan across all `123/123` midpoint frames, visual inspection of all `123/123` shots across five 5×5 contact sheets extracted directly from `p39_mix_v07.mp4`, phone-size inspection (`168 px` & `360 px`) of frame 0 (`0:00.0`), and full-resolution (`1600×900`) inspection of `s014` (`N3` right-edge crop), `s016` (`C09` Woods), `s017` (`C10` March 1937), `s037` (`LANGLEY`), `s053` (`C01`), `s056` (`1` Guadalcanal), `s062` (`ZERO`), `s064` (`10` night gun-firing), `s070` (`D4`), `s085` (`M1`), `s093` (`34`), `s097` (`N1` Pokryshkin), `s100` (`1` Pokryshkin para), and `s108` (`D5`).
  - **Motion:** Direct native video playback of `00:00–00:15` (`open_15s.mp4`, 2 fps), `02:09–02:31` (`cw_22s.mp4`, 1 fps — full 19 s cutaway), and `12:55–13:18` (`end_23s.mp4`, 1 fps).

---

## 1. Independent Technical, Caption, Sound & J7417 Listening Check

### A. Container & Integrity — **PASS**
- `p39_mix_v07.mp4` (`98e9e6e2...525cbd`) and `new.srt` (`2709f370...8381`) match NAS `SHA256SUMS` byte-for-byte.
- `ffprobe`: `1600×900` h264 High progressive 24 fps (`19,152` frames, `798.000 s`), AAC 48 kHz stereo (`797.995 s`, A/V diff `0.005 s`), `mov_text` `eng` (`147` cues, `793.960 s`). Clean decode.

### B. Captions — **PASS**
- Embedded `mov_text` (`eng`) extracted directly from `p39_mix_v07.mp4` and diffed against NAS `new.srt`: **`147` cues, `0` text diffs, `0.00 ms` max timing diff.**
- Hygiene: `0` overlaps, max `2` lines, max `42` chars/line, min cue duration `2.880 s`, first cue `00:00.120` (*"Look at the nose of this fighter, the P-39 Airacobra..."*), last cue end `13:13.960` (*"...Subscribe, so you don't miss the next one."*).
- Word-for-word parity against locked `01_Script/NARRATION_v09.txt` (`2,073` words): **`100.000%` match (`0` word diffs).**

### C. Sound, Music Mix & J7417 Listening Checklist (100% Direct Ear Listen `00:00–13:18`) — **PASS**
- **Loudness & true peak (independent `ffmpeg loudnorm`):** Integrated **`-14.49 LUFS`**, LRA **`3.90 LU`**, True Peak **`-1.82 dBTP`** (passes brief: about `-14 LUFS`, `<= -1.0 dBTP`).
- **Music bed (`Dido's Lament`, Golden Cut Reborn):** Clean silence `00:00–00:03.15`, smooth fade-in and continuous playback to `13:18` fade-out. Audible on phone speakers throughout, zero masking of any spoken word, zero clicks, pops, dropouts, distortion, or audible chapter-join glitches (`01:06`, `02:50`, `05:10`, `08:11`, `09:55`).
  - *Non-blocking listening note (matching `MIX_LISTEN_J7138_v02_gemini.md`):* the upper violin line sits slightly forward in Chapter 5 (`11:15–12:30`, during *"Over New Guinea"* / *"Guadalcanal"* / *"General George Kenney"*), though every spoken word remains crisp and intelligible. Flagged for Chief/Ben; optional `-1.5 to -2 dB` trim on ch05 only if audio is ever re-mixed.
- **J7417 mandatory listening checklist (all heard directly):**
  - **ch03 end `"left"` (`08:09–08:11`):** *"By August 1944, it had no P-39 groups left."* — Clean, complete `"left"` with crisp final `-t`, smooth fade, zero click across the `0.70 s` join. **PASS.**
  - **ch04 end `"west"` (`09:53–09:55`):** *"The plane America had given up on was still flying west."* — Clean, complete `"west"` with clear `-st`, smooth fade, zero click. **PASS.**
  - **Final `"one"` (`13:12–13:14`):** *"Subscribe, so you don't miss the next one."* — Clean, complete `"one"`, held over `~4 s` of music bed before smooth fade-out at `13:18`. **PASS.**
  - **All 8 `"Suehr"` mentions** (`05:14`, `05:57`, `06:28`, `07:14`, `07:42`, `12:15`, `12:21`, `12:44`): **100% consistent across all 8 occurrences**, cleanly pronounced `"Soo-er"` (`/ˈsuː.ər/`), never `"Sewall"`. **PASS.**
  - **Family-comments close (`12:53–13:01`):** Warm, clear, natural, 100% intelligible. **PASS.**
  - *Minor non-blocking VO note (locked narration):* `"Lae"` (`05:49`) is pronounced `"Lay"`; `"Sakyo Kikuchi"` (`06:55`) and `"Pokryshkin"` (`10:12`) are crisp and clean.

---

## 2. Independent Picture, Four-Edge, Motion & Chief Ruling Audit

### A. Opening & First Look (28 Dec Must-Pass) — **PASS**
- **Frame 0 (`00:00.0`, `C01`):** Close-up moving wartime film of the P-39 nose, spinning propeller blades, and the thick 37 mm cannon barrel protruding straight through the hub, with crisp gold-on-black **`P-39 AIRACOBRA`** top-left from `00:00.0`. Verified directly at native `1600×900`, `360 px`, and `168 px` phone size: unmistakable at a glance.
- **`subjectSeen`: `0` s** (`<= 3 s`, PASS). **`subjectNamed`: `0` s** (`<= 10 s`, PASS — written on screen at `0:00.0`, spoken *"this fighter, the P-39 Airacobra"* at `0:00.1–0:03.6`, *"37 millimetre cannon"* by `0:10.8`).
- **First 60 s cadence & motion (`open_15s.mp4`, shots 1–14):** `100%` archive (`C01 → C04 → C06 → N6 → N5 → C03 → 14 → N8 → N11 → 2 → C05 → C11 → C15 → N3`), every shot `3.13–6.33 s` (inside the 29 Dec `3–7 s` target), smooth deinterlaced wartime clip motion (zero stutter).

### B. Timeline Metrics & Verified Ruling Passes
- `123` shots, `798.000 s`, **`87.56%` archive share** (`698.72 s`, well above 50% / two-thirds target), **`32.52%` moving-clip picture changes** (`40/123` shots, `25.26%` of screen time — passes the 29 Dec `>=25%` test target).
- `0` banned `C02`/`C08` clips, `0` non-archive frames in first 60 s or last 20 s, `0` consecutive same-key shots, `0` first-30-s keys returning before `5:00`, `0` repeated ordered pairs, `0` repeat gaps `< 60 s`, `0` keys exceeding 4 uses (`10` used twice, Ruling 6 met).
- **Ruling 2 (`s037 LANGLEY`, `03:30.5`):** NASA L-4933 full-scale tunnel building, clean on all 4 edges, crisp `"Langley full-scale tunnel"` label, no aircraft. **PASS.**
- **Ruling 3 (`s062 ZERO`, `06:08.0`):** NH 91339 captured Akutan Zero, lifted cleanly, crisp `"A captured Zero, 1942"` label, zero white border, zero cut heads. **PASS.**
- **Ruling 4 (`s097 N1`, `10:08.2`):** Ladd Field Lend-Lease line-up with `"Alexander Pokryshkin"` name card, no stand-in airman. **PASS.**
- **Ruling 8 (`D4`, `D5`, `M1` & picture `1` split-panel gate flags):** Verified at full `1600×900` — all diagram seams are each graphic's own frame border / horizon line / title band (zero label collisions or clipped text), and `1`'s seam (`0.852`) is the bottom edge of the `"Guadalcanal, 1942"` label band. **Accepted.**
- **See-through view (`s028 CW`, `02:10–02:29`, `19.0 s`):** Watched end-to-end (`cw_22s.mp4`). Crisp at full and phone size; lower labels (*"Cannon through hub"*, *"Nose gearbox"*) clear the cockpit glass per 30 Dec night-1 ruling; five animated build beats change every `2–5 s`. Strictly recorded as `longestPicture: 19.0` (`pictures: 1/2`, still `8/10 ready`). **Accepted — no fix needed.**
- **Picture `1` left-edge tiny colour fringe (`x=10..30, y=460..490`):** Microscopic vintage colour-separation scan artifact on a distant mechanic's legs; invisible at phone size. **Non-blocking.**

### C. Blocking Picture & Ruling Defects (for Zero-Narration `v08` Fix Pass)
1. **White paper print border on right edge of `N3` (`shots 14` at `00:54.58–01:00.33` and `119` at `12:43.00–12:48.50`):** Direct full-size inspection (`s014_N3_right_edge.png`) and column-luma scan confirm a ~19 px vertical white paper margin (`x = 1581..1599`, luma rising smoothly to `206` against olive skin `~93`) running top-to-bottom on the right edge. Breaches Chief's 27 Dec 4-edge rule and 30 Dec Ruling 8.
   - **Exact fix:** Tighten `N3`'s crop by ~24–30 px on the right edge (maintaining 16:9 inside the aircraft body) and verify all 4 outer 6 px strips at full size.
2. **Ruling 1 clip-stretch limit (`<= 2` uses of the same stretch) breached on `C01` and `C06`, plus `s053`/`s063` blurry blank-fuselage + wrong top-left gold label style:**
   - **`C01`:** `s053` (`src [0.00, 4.00]`), `s063` (`src [0.00, 6.00]`) and `s078` (`src [2.00, 9.42]`) replay `src [2.00, 4.00]` **3 times** (`s078` overlaps `s063` by `66.7%` and `s053` by `50.0%`; missed by `REPEAT_AUDIT` pairwise `>0.5` threshold). Visually, both `s053` (`05:06.9`) and `s063` (`06:15.0`) open on `C01 @ 0.0 s` — a soft, unrecognisable grey fuselage close-up — and wrongly carry the opening-only **top-left gold** label box (`"Production P-39"`, `"US training film"`) instead of bottom-left white house labels.
   - **`C06`:** `s003` (`src [0.00, 3.67]`), `s075` (`src [0.00, 8.96]`) and `s090` (`src [2.00, 6.96]`) replay `src [2.00, 3.67]` **3 times** (`s003` and `s090` are both 100% contained inside `s075`).
   - **Exact fix:** Replace `s053` and `s063` (or swap one to a clear under-cap P-39 still and move the other to a non-overlapping readable clip stretch with standard bottom-left white label), and trim/shift `s075` or swap `s090` so no `C01` or `C06` source stretch runs more than twice.
3. **Context mismatch on `s100` (`10:26.8–10:36.0`):** Shows `1` (shark-mouth Guadalcanal P-400s with big US star roundels, unlabelled — previously labelled `"Guadalcanal, 1942"` at `s056` and `s067`) directly over *"Nine other Soviet aces, it said, had each shot down between 20 and 44 in Lend-Lease Airacobras."*
   - **Exact fix:** Swap `s100` to an under-cap Lend-Lease / Alaska handover or neutral air-to-air P-39 shot (keeping `<= 4` uses and `>= 60 s` gap).
4. **`s017` (`01:14.4–01:20.0`, `C10 @ 0.2 s`, `"March 1937"`) + `C10` dark right edge (`s017`, `s040`):** `C10` is a very soft/blurry shot of an unidentified wartime pilot climbing onto a P-39 wing 5 s after `"Robert J. Woods"` (which itself sits over a pilot in cockpit `Z-6`), and carries a ~10 px dark vertical film-edge rolloff at `x = 1590..1599` (luma `132 -> 91`).
   - **Exact fix:** Crop ~14 px off `C10`'s right edge (for `s040`), and move `"March 1937"` on `s017` onto a clean aircraft/air-to-air clip without an unidentified pilot standing in immediately after Robert J. Woods.
- *Optional non-blocking polish while re-rendering `v08`:* `s093` (`09:47.0–09:51.9`) shows the Cleveland Allison engine test stand (`34`, unlabelled) over *"The last P-39s went through in September 1944..."*; easy swap to an Alaska/P-39 shot if desired.

---

## 3. Independent Film Score (`v07`, `798.0 s` / `13:18.0`) & Packaging

Added `WW2:024` row to `05_Analytics/scorecard/film_scores.json` and verified with `python3 scripts/film_score.py`:

| Check | Score | Measurement (`v07` Frames & SRT) | Evidence & Timestamps |
|---|---:|---|---|
| **First Look (must-pass)** | **PASS** | `subjectSeen: 0`, `subjectNamed: 0` | P-39 nose + 37 mm cannon hub moving on frame 0 (`168 px` & `360 px` readable); `"P-39 AIRACOBRA"` on screen at `0:00.0` and spoken in sentence 1 (`0:00.1–0:03.6`). |
| **Opening** | **2 / 2** | `storyStarts: 0`, `answerGivenAway: false` | Nose, 37 mm cannon, and mid-engine layout start at `0:00` (`<= 0:40`); summer 1944 paradox & central question land at `0:19–0:41` without giving away the answer. |
| **Question held** | **2 / 2** | `questionAsked: true`, `answeredAt: 643` (`80.6%`) | Central question (*"So why did America give up on the plane that summer's top Allied ace flew?"*, `0:37–0:41`) is answered at `10:43` (`643 s`, `80.6% >= 75%`: *"The P-39 was built for a low war, and America sent it to a high one."*, elaborated through `12:52`). |
| **Someone to follow** | **1 / 2** | `followed: "partly"` | Woods (`1:07–3:10`), Suehr (`5:10–7:48`, returning `12:14–12:46`), and Pokryshkin (`10:08–10:36`) anchor separate acts around the P-39, while the Langley (`3:25–5:09`) and Alaska ferry (`8:38–9:55`) stretches carry no named person — consistent with `WW2:012` / `WW2:018`. |
| **Planted & paid off** | **2 / 2** | `payoffs` count = `4` (`>= 2`) | (1) 1937 brief (`2:42` → `10:47`); (2) summer 1944 top Allied ace (`0:19` → `10:08`); (3) *"the only time they were down below us"* (`6:27`/`6:57` → `12:14`); (4) lost turbo above 12,000 ft (`4:25` → `11:24`/`12:37`). |
| **Pictures** | **1 / 2** | `longestPicture: 19.0` | Conservative measurement counting `s028 CW` (`19.0 s` animated cutaway, `<= 19 s` -> `1/2`, no `0`; all 122 other shots `<= 11.67 s`, `87.6%` archive, `32.5%` moving clips). |
| **Film Score Total** | **8 / 10** | `ready: true` (`0` zeros) | Clears `>= 8/10` with no `0`s and First Look PASS. |
| **First Score (Topic + Packaging)** | **10 / 10** | Topic `6/6` + Title `2/2` + Thumb `2/2` | Title: *The Fighter Built Around a 37mm Cannon* (`J7103` `2/2`). Thumbnail: `024_J7057_A_v02.png` (`37MM CANNON`, `140f356d`, `J7103` `2/2` + `J7170` top band clear of duration badge; wordless spare `J7391` retired in `J7392`). |
| **Second Opinion Cold Read** | **7 / 10** | `J7101` (`macbook`, `NARRATION_v06`) | Recorded on row (`within 1 point` of the `8/10` film score). |

---

## 4. Chief Handoff

- **Verdict recommendation:** **`FIX`** — queue a quick zero-spend, zero-narration `v08` picture pass for the 4 concrete defects in §2C (`N3` right white border crop, `C01`/`C06` 3-way stretch & `s053`/`s063` blank-fuselage/gold-label fix, `s100` Soviet-aces context swap, `s017`/`C10` right-edge crop + `"March 1937"` swap), keeping `p39_mix_v07.mp4`'s passed audio and captions unchanged, then spot-check `v08` and place on **Ben's watch by Tuesday 12 January** (planned slot **Saturday 16 January, 17:00 London**).
- Note: `ww2` PR `#765` (`J7138` v09 shotlist/v11 gate records) remains open for Chief review alongside this `orbit-with-ben` PR.
