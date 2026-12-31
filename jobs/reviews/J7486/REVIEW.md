# J7486 — Independent Audiovisual QA, Parity Check, Film Score & Watch-Page Staging: WW2 025 Hawker Typhoon (`v08`)

- **Reviewer:** `macbook-2` (Gemini on MacBook Pro, independent of `v08` builder `gemini` on Mac mini in `J7485` / `ww2-channel` PR `#770`, merged `7310496c`).
- **Date:** 2026-12-31 UTC · **Spend:** GBP 0.
- **Candidate master:** `studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7485-cut-v08/hawker_typhoon_cut_v08.mp4`:
  - `164,897,433` bytes, SHA-256 `c59a57b5f75ded8efb85afa7e34b7437747f64c8c955b73afd214505aacae462` (independently hashed; matches `CUT_v08.json` and brief `c59a57b5`).
  - `ffprobe`: `1920x1080` H.264 High progressive 24 fps (`17,969` frames / `748.708 s`), AAC 48 kHz stereo (`35,096` packets / `748.693 s`), embedded `mov_text` `eng` (`380` packet hashes / `190` cues / `746.644 s`). Clean decode (`ffmpeg -v error -f null -` exit `0`, `0` stderr bytes).
  - Independent loudness (`ffmpeg loudnorm`): Integrated **`-14.42 LUFS`**, LRA **`4.40 LU`**, True Peak **`-1.42 dBTP`**.
- **Baseline compared against (`v07`):** `J7140-cut-v07/hawker_typhoon_cut_v07.mp4` (`157,299,904` bytes, SHA-256 `99ad6caffa1ad756ae2f83b11595b2895445b634640b10b84795ae161bfbeb8d`, untouched).
- **Verdict:** **`v08` is clearly better than `v07` — PASS.** Resolves both `J7141` flags (replaces duplicate *Dido's Lament* with unique cleared *Thin Places*; replaces six motionless `10–12 s` opening holds, four look-alike parked Typhoons, and smiling `R.P. Beamont` with 13 tighter moving shots and crisp primary-source cards).
- **Film score (`scripts/film_score.py`):** **`9 / 10` (`ready: true`, no `0`s)** (`opening=2 question=1 people=2 payoff=2 pictures=2`, `longestPicture: 11.5 s`); **First Look:** **`PASS` (`subjectSeen: 0`, `subjectNamed: 0`)**; **First score:** **`9 / 10`** (topic `5/6` amber + packaging `4/4`); **Second opinion:** **`8 / 10`**.
- **Direct perception record (what was watched and listened to directly in this session):**
  - **Moving video + audio (`0:00–1:40`):** Directly watched and heard `open_100s_v08.mp4` (`0–100,000 ms`, `1280x720` + stream-copied AAC audio, `1 fps` via `read_file` `VideoOptions`, `ContentLayers=[frames, audio]`).
  - **Full-runtime audio (`0:00–12:28.7`, 100% coverage):** Directly listened to `audio_full_v08.m4a` (stream-copied AAC audio from `hawker_typhoon_cut_v08.mp4`) in two overlapping windows (`0–420,000 ms` and `410,000–748,694 ms` via `read_file` `AudioOptions`), covering the voice-only cold open, bed fade-in at `0:03`, every chapter transition (`0:52`, `3:41`, `5:16`, `7:25`, `10:01`), all J7419 watch items, and the ending (`12:20–12:28.7`).
  - **Full-size & phone-size stills:** Directly inspected `f0_168.png` (`168x94`), `f0_360.png` (`360x202`), `open_14_sheet.jpg` (`S01–S14`), and full-resolution `1920x1080` frames `s03_mid.png` (`CH 12255`), `s04_mid.png` (`Q1_KILPATRICK`), `s05_mid.png` (`CH 9251`), `s06_mid.png` (`Q2_TNA_RECORD`), `s07_mid.png` (`TR 1091` + bar), `s08_mid.png` (`CE 108`), `s10_mid.png` (`CH 12253`), `s12_mid.png` (`CH 9252`), and `s13_mid.png` (`CH 11993`).
- **Scope / authority guard:** Independent worker QA, scorecard PR (`orbit-with-ben`), and Chief-authorized watch-page staging (`J7486`) only. No merge, no YouTube upload/schedule/Buffer change, no NAS edits, GBP 0 spend.

---

## 1. Proof That Pictures After 1:25, Voice, and Captions Match `v07`

| Check | `v07` (`99ad6caf`) | `v08` (`c59a57b5`) | Result |
|---|---|---|---|
| **Pictures after `1:25.17` (`frames 2044..17968`, packet hash)** | `15,925` tail packets | `0` packet diffs after frame `2044` (`2,044` diffs before `2044`) | **BYTE-IDENTICAL** |
| **Pictures after `1:25.17` (`frames 2044..17968`, decoded `framemd5`)** | `15,925` decoded frames | `0` decoded `framemd5` diffs | **BIT-IDENTICAL** |
| **Captions (`-map 0:s:0 -c copy -f framehash`)** | `380` packets | `380` packets, `0` diffs | **BYTE-IDENTICAL** |
| **Extracted `mov_text` SRT SHA-256 (`190` cues)** | `ee7baed4...0691bb1` | `ee7baed4...0691bb1` | **BYTE-IDENTICAL** |
| **NAS SRT (`hawker_typhoon_en-GB_v01.srt`) SHA-256** | `deb6d1ef...0633f3c83` | `deb6d1ef...0633f3c83` | **BYTE-IDENTICAL** |
| **Voice length (8 kHz decoded mono)** | `5,989,547` samples (`748.693 s`) | `5,989,547` samples (`748.693 s`), `0` sample diff | **EXACT MATCH** |
| **Voice cold open (`0.00–2.95 s`, bed silent in both)** | — | Pearson `r = 1.000000` | **IDENTICAL VOICE** |
| **Voice across full film (`74` × `10 s` windows, `0:00–12:20`)** | — | `min r = 0.97774`, `median r = 0.99519`, `max r = 0.99948`; `0` shifted (`+/-1` sample) or `<0.90` windows | **IDENTICAL VOICE & TIMING** |
| **Voice final lines (`736.0–746.7 s`)** | — | Pearson `r = 0.997355` | **IDENTICAL VOICE** |

---

## 2. First 90 Seconds (`0:00–1:40` Watched & Heard Directly): Does Each Picture Make You Want the Next One?

**Yes — `v08` is a major upgrade over `v07`.** Every shot moves smoothly (`1.000->1.044/1.045` push-in with zero jitter; static labels/cards rock-steady), holds stay at `5.25–7.00 s` through `1:10` and `7.50–7.67 s` to `1:25.17`, there are zero consecutive parked look-alikes, and smiling `R.P. Beamont` is gone:

1. **S01 (`0:00–0:06.75`, `CH 11578`):** Full-bleed banking Hawker Typhoon high above bright clouds with crisp gold `Hawker Typhoon` title (`168 px` & `360 px` First Look PASS at `0 s / 0 s`) pushing in smoothly over the voice-only cold open (`0:00–0:03.0`) and `Thin Places` entry (`0:03.0`).
2. **S02 (`0:06.75–0:13.50`, `CH 9822`):** Clean starboard airframe on tarmac (`DN406 PR-F`) as Kilpatrick dives and throttles back at 27,000 feet.
3. **S03 (`0:13.50–0:18.75`, `CH 12255`):** 245 Sqn Typhoon pilots striding straight toward camera in flying gear right as *"the tail snapped off"* — immediately grounds the crisis in real pilots.
4. **S04 (`0:18.75–0:24.25`, `Q1_KILPATRICK`):** Crisp navy-and-gold primary-source quote card (*"The helmet acted like a small parachute, pulling the wires and tube across his throat."* — Tony Knight / Tim Darling, Nov 2007) directly over the canopy-smash/choking line; cleanly removes `v07`'s mismatched smiling Beamont portrait.
5. **S05 (`0:24.25–0:31.25`, `CH 9251`):** Dramatic close-up of a pilot climbing into the cockpit behind the huge prop spinner over *"Lower down, he came round, got clear, and his parachute opened. He lived."* Clean uniform dark matte (`RGB(17,21,26)`, zero scan borders — accounts for `polish_gate`'s seam detection).
6. **S06 (`0:31.25–0:36.50`, `Q2_TNA_RECORD`):** Crisp UK National Archives `AIR 81/21461` record card (`4 February 1943 — Meavy, Devon / Pilot Officer A. W. Kilpatrick: injured · 193 Squadron`) synced directly to *"The date and the place are in the National Archives."*
7. **S07 (`0:36.50–0:43.50`, `TR 1091`):** Wartime colour blast-pen photograph with the `v06` Kilpatrick 2007 source bar entering cleanly (`37.70–42.90 s`) clear of the aircraft and lower-left label.
8. **S08 (`0:43.50–0:49.75`, `CE 108`):** Officer examining ripped-open Typhoon wing battle damage right over *"Very few pilots ever lived... So what had just torn the tail off Britain's new fighter?"* — strong visual hook on the central question.
9. **S09 (`0:49.75–0:56.50`, `CH 9289`):** Pilot standing on wing root (`183 Sqn`) as Kilpatrick lands at Meavy near Harrowbeer.
10. **S10 (`0:56.50–1:03.25`, `CH 12253`):** Close-up armourers servicing the 20 mm cannon barrel — breaks up airfield silhouettes cleanly.
11. **S11 (`1:03.25–1:10.00`, `CH 11393`):** Sweeping wet-tarmac flight line reflecting the sky under *"The only reason he had a story to tell at all was height."*
12. **S12 (`1:10.00–1:17.50`, `CH 9252`):** Ground crew on wing with a second Typhoon banking overhead — breaks up ground shots with airborne action over *"a tail came off without warning."* Clean uniform dark matte (zero scan borders).
13. **S13 (`1:17.50–1:25.17`, `CH 11993`):** Companion pair of Typhoons on grass directly matching *"Another pilot who watched a companion aircraft break up beside him..."*
14. **S14 (`1:25.17–1:35.67`, `D1`) & S15 (`1:35.67–1:40.00`, `CH 9249`):** Seamless cut into the byte-identical `v07` `Kilpatrick's fall` altitude schematic and onward.

---

## 3. Full-Film Music Bed & Both Ends (100% Direct Ear Listen `00:00–12:28.7`)

- **Track & uniqueness:** *Thin Places* — Jesse Gallagher (YouTube Audio Library, `"No attribution is required."` verified `MUSIC_LICENCE_THIN_PLACES_v08.txt`, unique to `WW2:025` across all three channels, closing `v07`'s duplicate *Dido's Lament* conflict with `WW2:024`).
- **Cold open & entry (`0:00–0:03.0`):** Completely clean, dead-silent voice-only cold open behind *"The fourth of February, 1943."*, followed by a gentle, seamless entry of the warm-dark ambient pad at `0:03.0`.
- **Full runtime (`0:03–12:26`):** Calm, solemn, continuous instrumental ambient harmonic pad with zero vocals, zero drums/percussion, and zero distracting swells. Clearly audible on laptop/phone speakers while sitting comfortably underneath Ben's voice (`-14.42 LUFS` integrated, `-1.42 dBTP`, bed `~21.8 LU` under VO) without masking a single word.
- **All five chapter joins (`0:52`, `3:41`, `5:16`, `7:25`, `10:01`):** Seamless 3-second crossfades between non-wrapping offsets; zero abrupt volume steps, clicks, pops, or clipped tails (`"fighter?"` `0:51.3`, `"months."` `3:40.7`, `"Afterwards"` `3:41.6` all clean).
- **Ending (`12:20–12:28.7`):** Final `"War"` (`12:26.4`) completes cleanly, followed by a smooth ~2.0-second ambient fade to silence (`12:26.7–12:28.7`).
- **Carry-forward note for Ben's watch:** `Le Mesnil-Tôve` (`10:41`) remains heard as `"Le Mesnil-Tovay"` (unchanged narration); all other J7419 watch items (`Killy's mods` ×2, `Falaise`, `Emil Birza` ×2, `test pilots soon`, `Ju 87 Stuka`) remain clean.

---

## 4. Film Score (`05_Analytics/scorecard/film_scores.json`)

Updated `WW2:025` to `cut: "v08"`, `longestPicture: 11.5` (`s19 CH 9824`), `fixes: []`, and verified with `python3 scripts/film_score.py` and `test_film_score.py` (`17/17` OK):

```
WW2:025   9/10 ready            opening=2 question=1 people=2 payoff=2 pictures=2  first look yes  cut v08
```

---

## 5. Ben's Watch Page Staging & Playback Check

Per the Chief's word in `J7486` (film score `9/10`, no `0`s, `v08` clearly stronger than `v07`):
1. **iCloud UAT copy:** Copied NAS `hawker_typhoon_cut_v08.mp4` to `WW2 UAT/025_Hawker-Typhoon-Tail-Failures/hawker_typhoon_cut_v08.mp4` and verified identical SHA-256 `c59a57b5f75ded8efb85afa7e34b7437747f64c8c955b73afd214505aacae462`.
2. **Board card armed:** `jobs.py awaits J7486 --agent macbook-2` set `awaits_ben` on card `WW2:025` (`version: v08`, `due: 2027-01-15 18:00` London, `airs: 2027-01-19 17:00` London, with the `Le Mesnil-Tovay` carry-forward note).
3. **Live playback verified on `board.oppti.dev` (`board-data` `publishedAt: 2026-12-31T01:32:32Z`):**
   - Card `WW2:025` is live in Ready for OK / UAT (`lane: ready`, `readyFor: Ben`, `version: v08`, `kind: stream`, watch ID `ww2-j7486-v08-b0c46af5e022334b9171`).
   - Signed `/api/watch?v=ww2-j7486-v08-b0c46af5e022334b9171&e=1798729200&s=<redacted>` returned **`HTTP 302`** → R2 object **`HTTP 206 Partial Content`** (`Content-Type: video/mp4`, `Accept-Ranges: bytes`, `Content-Range: bytes 0-65535/28065147`, `ftyp` and `moov` both inside the first 64 KB for instant browser playback).
   - Direct `ffprobe` against the signed watch URL exited **`0`**: `video h264 1280x720`, `audio aac 48000 Hz stereo`, duration `748.708333 s`.
4. **Next for Chief:** Merge this `orbit-with-ben` PR (`ww2-channel` PR `#770` is already merged). Card `WW2:025` is waiting on Ben's watch by **Friday 15 January 2027, 18:00 London** for the **Tuesday 19 January 2027, 17:00 London** slot. GBP 0.
