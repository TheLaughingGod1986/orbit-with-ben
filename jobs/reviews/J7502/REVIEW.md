# J7502 — Independent Changed-Sections QA, Parity Proof, Film Score & Watch-Page Staging: WW2 026 Akutan Zero (`v03`)

- **Reviewer:** `macbook-2` (Gemini on MacBook Pro, independent of `v03` builders `codex` / `claudecode` on the Mini in `J7501` / `ww2-channel` PR `#774`).
- **Date:** 2026-12-31 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:026` (`026_Akutan-Zero-Captured-Fighter`) cut `v03` on NAS `studio-live/ww2/02_Video-Projects/026_Akutan-Zero-Captured-Fighter/07_Edit/cut_v03_lossless/`:
  - `026_akutan_zero_cut_v03.mp4` (`3,630,580,092` bytes, SHA-256 `d08b08e62876e25f2b281479b7779949615d38a48d9dba160af35e920e82721e`, `1920×1080` H.264 `High 4:4:4 Predictive` `yuv420p` 24 fps CFR, `19,518` frames / `813.250 s`, AAC 48 kHz stereo `38,123` packets / `813.250 s`, `mov_text` `451` packets / `229` cues).
  - All `12 / 12` files in `cut_v03_lossless/` independently hashed and matched `SHA256SUMS.txt` byte-for-byte.
- **Baseline compared against (`v02`):** `cut_v02/026_akutan_zero_cut_v02.mp4` (`150,479,477` bytes, SHA-256 `c55a2275d2ebb73169ac91b6b9439519ed217b1088808f5186692f20e846e950`, `19,458` frames / `810.750 s`).
- **Film score (`scripts/film_score.py`):** **`10 / 10` (`ready: true`, no `0`s)** — `opening=2 question=2 people=2 payoff=2 pictures=2`; **First Look:** **`PASS` (`subjectSeen: 0`, `subjectNamed: 0`)**; **First score:** **`10 / 10`** (topic `6/6` + `J7103`/`J7171` packaging `4/4`); **Second opinion:** **`8 / 10`**.
- **Plain verdict — is `v03` better than `v02`, and does the opening now read as different pictures making you want the next?**
  - **YES — `v03` is clearly stronger than `v02` and fixes both weak places named in `J7137`.**
  - In `0:00–1:45`, replacing Shot 9's duplicate colour Catalina (`80-G-K-15433`) with the alternate upside-down Zero marsh photograph (`03_NNAM_Akutan_Wreckage.jpg`), splitting every long opening hold (`s01–s05` and `s10`) into `3.90–5.81 s` tighter punch-in crops (so no shot in the first `70 s` exceeds `6.90 s`), and trimming Shot 13 (`80-G-475409`) from `7.72 s` down to `3.44 s` breaks up `v02`'s consecutive nose-left flying-boat stretch. Each picture now advances the story — wreck → close wreck → Catalina blister gun window → snowy Aleutian patrol + `"Bill, back hard left"` → Dutch Harbor wreck + close hinomaru → salvage deck + Navy caption → cockpit instruments → Sakae radial engine → Wildcat carrier launch → alternate inverted Zero wreck → sepia Catalina in water spray + tighter crop → aerial Catalina + Thies quote → Akutan/Dutch Harbor locator map → brief 3.44 s B&W patrol plane → Dutch Harbor harbour (`1:43.44`).
  - At the ending (`13:08–13:33.25`), the `806.0 s` audio crossfade is completely seamless by ear, `"and where they failed."` finishes cleanly at `13:30.71`, and picture + Bach strings carry on cleanly for `2.54 s` (`810.71 -> 813.25 s`) while smoothly fading picture to black and music to silence (fixing `v02`'s abrupt `0.05 s` cutoff).
- **Direct perception record:**
  - **Opening moving video + audio (`0:00–1:45`):** Watched and listened directly to `v03_open_105s.mp4` (`105 s`, `read_file` `VideoOptions`, `frames + audio`, `FPS=0.5`, `medium`).
  - **Ending moving video + audio (`13:08–13:33.25`, last 25 s):** Watched and listened directly to `v03_end_25s.mp4` (`25.25 s`, `read_file` `VideoOptions`, `frames + audio`, `FPS=1.0`, `medium`).
  - **First Look frames:** Visually inspected frame 0 (`0:00.0`) at both full size (`1920×1080`) and phone size (`168×94`).
- **Scope / authority guard:** Worker QA review, scorecard PR (`orbit-with-ben`), and Chief-authorized watch-page staging (`J7502`) only. No merge of `ww2-channel` PR `#774` or this PR, no YouTube upload/schedule/Buffer change, no NAS edits, no spend.

---

## 1. Independent Parity Proof (`v03` vs `v02`)

Computed directly from the NAS MP4 masters (`v02` `c55a2275` vs `v03` `d08b08e6`):

| Check | `v02` (`c55a2275`) | `v03` (`d08b08e6`) | Result |
|---|---|---|---|
| NAS SHA-256 (`cut_v03_lossless/SHA256SUMS.txt`) | `c55a2275...e950` | `12 / 12` files exact match (`d08b08e6...721e`) | **PASS** |
| Full video decode (`ffmpeg -v error`) | `19,458` frames, 0 errors | `19,518` frames, 0 errors | **PASS** |
| Middle video frames (`2400..19182`, `100.000–799.292 s`) | `16,783` frames | `16,783 / 16,783` **BIT-IDENTICAL** (`0` diffs) | **PIXEL-IDENTICAL** |
| Untouched opening stretches (`1114..1442`, `1864..2271`) | `737` frames | `737 / 737` **BIT-IDENTICAL** (`0` diffs) | **PIXEL-IDENTICAL** |
| Differing video frames (all inside edited windows) | — | `0..1113` (`0–46.42 s`), `1443..1863` (`60.13–77.67 s`), `2272..2399` (`94.67–100.00 s`), `19183..19517` (`799.29–813.25 s`) | **EXACT SCOPE** |
| Subtitle packets (`-map 0:s:0 -c copy -f framehash`) | `451` packets | `451 / 451` **BYTE-IDENTICAL** (`0` diffs); extracted SRT identical (`229` cues) | **BYTE-IDENTICAL** |
| Audio packets before `805 s` (`-map 0:a:0 -c copy -f framehash`) | `37,736` packets | `37,736 / 37,736` **BYTE-IDENTICAL** (`0` diffs; identical through `idx 37,780`, first diff at `idx 37,781` = `805.9733 s`) | **BYTE-IDENTICAL** |
| Loudness (`ffmpeg loudnorm` on full `v03` MP4) | `-14.25 LUFS / -1.18 dBTP` | **`-14.25 LUFS`**, **`-1.18 dBTP`**, LRA `4.20 LU` | **PASS** |
| Timeline rules (`SHOT_ALLOCATION_P01-P71_v06.json`, `116` rows) | `max_hold 11.84 s` | First-70 s max hold **`6.90 s`** (`s006 NH 82482`), overall max hold **`11.88 s`** (`s012 CODE_07_AKUTAN_LOCATOR`), archive share `81.17%`, max archive uses **`4`** (`NH 91339`), min repeat gap **`60.26 s`** (`NH 91339` `s39->s47`) | **PASS** |

---

## 2. Direct Watch & Listen Notes (`0:00–1:45` and `13:08–13:33.25`)

- **First Look (`0:00.0`, `NH 82481`):** Full-bleed inverted Japanese Zero in the Akutan marsh with crisp gold-on-navy `Japanese Zero` top-left, clearly readable at both `1920×1080` and `168×94` phone size. `subjectSeen: 0`, `subjectNamed: 0` (on screen `0:00.0`, spoken *"This is a Japanese Zero fighter..."* `0:00.2–0:02.0`). **PASS.**
- **Opening pacing & picture variety (`0:00–1:45`):**
  - `s001->s201` (`0:00–9.94 s`, `4.96 + 4.98 s`), `s002->s202` (`9.94–20.44 s`, `5.27 + 5.23 s`), `s003->s203` (`20.44–30.00 s`, `4.77 + 4.79 s`), `s004->s204` (`30.00–38.56 s`, `4.29 + 4.27 s`), `s005->s205` (`38.56–46.40 s`, `3.94 + 3.90 s`), `s010->s210` (`66.06–77.68 s`, `5.81 + 5.81 s`): clean punch-in crops keep motion purposeful without new effects, distortion, or border defects.
  - `s009` (`60.12–66.06 s`, `03_NNAM_Akutan_Wreckage.jpg`): alternate upside-down Zero marsh photograph cleanly replaces `v02`'s duplicate colour Catalina (`80-G-K-15433`), breaking the 3-in-a-row nose-left Catalina run.
  - `s012` (`88.12–100.00 s`, `CODE_07_AKUTAN_LOCATOR`, `11.88 s`) -> `s013` (`100.00–103.44 s`, `80-G-475409`, `3.44 s`) -> `s014` (`103.44 s`, Dutch Harbor `80-G-386650`): clean locator map with `"Akutan"` clearly heard as `"Ak-yoo-tan"` (`1:29–1:30`), followed by a brief 3.44 s patrol-plane bridge straight into Dutch Harbor.
- **Ending (`13:08–13:33.25`):** Seamless `806.0 s` audio crossfade under *"Subscribe to see how the war's..."* (zero clicks, pops, or level steps); final word `"failed."` ends cleanly at `810.71 s` (`13:30.71`), followed by a `2.54 s` hold/fade (`810.71–813.25 s`) where both `80-G-K-15434` and the Bach strings fade smoothly to black and silence.
- **Codec note carried from `ww2` PR `#774`:** The lossless NAS master uses H.264 `High 4:4:4 Predictive` (`yuv420p`, `35.5 Mbps`) so middle frames remain bit-identical to `v02`; `watch_phone_copy.py` transcodes a standard `1280×720` H.264 `yuv420p` `+faststart` phone copy for Ben's watch player (and YouTube/upload re-encodes or transcodes as needed).

---

## 3. Film Score (`05_Analytics/scorecard/film_scores.json`)

Updated `WW2:026` to `cut: "v03"` (`seconds: 813`, `longestPicture: 11.88`, `subjectSeen: 0`, `subjectNamed: 0`, `fixes: []`) and verified with `python3 scripts/film_score.py` and `python3 -m unittest scripts/test_film_score.py` (`17/17` OK):

```
WW2:026   10/10 ready            opening=2 question=2 people=2 payoff=2 pictures=2  first look yes  cut v03
```

---

## 4. Ben's Watch Page Staging (`jobs.py awaits`)

Per the Chief's explicit word in `J7502` (`10/10` ready, no `0`s, First Look `PASS`, `v03` clearly stronger than `v02`):
- Armed `awaits_ben` via `python3 scripts/jobs.py awaits J7502 --agent macbook-2 --card WW2:026 --type long --version v03 --due "2027-01-08 18:00" --airs "2027-01-12 17:00" --file "/Volumes/data/studio-live/ww2/02_Video-Projects/026_Akutan-Zero-Captured-Fighter/07_Edit/cut_v03_lossless/026_akutan_zero_cut_v03.mp4"` with the required note that `"Akutan"` is pronounced `"Ak-yoo-tan"` throughout.
- Playback status is logged in the job result and studio thread note (the Mini's `board_publish.py` builds the 720p fast-start R2 phone proxy from the shared NAS master and publishes the signed `/api/watch?v=...` link to `board-data`).
- **Next for Chief:** Merge `ww2-channel` PR `#774` and this `orbit-with-ben` PR. Card `WW2:026` awaits Ben's watch by **Friday 8 January 2027, 18:00 London** for the **Tuesday 12 January 2027, 17:00 London** slot. GBP 0.
