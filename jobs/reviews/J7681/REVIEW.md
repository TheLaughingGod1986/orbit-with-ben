# J7681 — Independent Comparison of WW2 024 P-39 Cut `v10` vs `v09`

- **Reviewer:** `gemini` (Mac mini worker; independent of `v10` builder `claudecode` in `J7680` / `ww2-channel` PR `#849`).
- **Date:** 2027-01-01 UTC · **Spend:** GBP 0.
- **Method & perception honesty:** Tools and still frames only (`ffmpeg`, `ffprobe`, `scripts/sfx_kit.py`, `ww2/scripts/label_check.py`, and direct visual inspection of extracted full-size `1600×900` and phone-size `360 px` / `168 px` still frames). No listening or moving-video review claimed. Under `05_Analytics/scorecard/README.md` (*Small fixes don't start the checks again*), a label-only fix does not restart the earlier checks.
- **Recommendation (parked for Chief):** **All requested `J7681` tool and still-frame checks pass.** Ready for Chief ruling, merge of `ww2-channel` PR `#849` and this review PR, and swapping the private YouTube upload (`hOJWYgeuKvY`) before **Saturday 16 January 2027**. No merge, final PASS, YouTube upload/swap, schedule change, or NAS edit made by this worker.

---

## 1. Masters & Hashes Verified on NAS

| Cut | NAS Path (under `studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/04_Edit/`) | Bytes | SHA-256 | Status |
|---|---|---:|---|---|
| Baseline `v09` | `J7483_mix_v09_verified_g/p39_mix_v09.mp4` | `127,403,533` | `ac4823dcd324f82e983f0ce4640f408822c5f16e5f24cdc8d3f0ebd1204ab1f7` | Untouched |
| Candidate `v10` | `J7680_mix_v10/p39_mix_v10.mp4` | `127,227,010` | `06c84fccd0978783621ca930446b2a99c6fe3884a317acc01305d4a2decf7f8a` | Matches `p39_mix_v10.mp4.sha256`, `NAS_MIX_J7680_v10.json`, and `FINAL_TECH_J7680_v10.json` |

---

## 2. Audio, Captions, Length & Loudness Parity (`v10` vs `v09`)

| Check | `v09` (`ac4823dc`) | `v10` (`06c84fcc`) | Result |
|---|---|---|---|
| Container duration & video stream (`ffprobe`) | `798.000000 s`, `1600×900`, `h264`, `24/1 fps`, `19,152` frames | `798.000000 s`, `1600×900`, `h264`, `24/1 fps`, `19,152` frames | **IDENTICAL** |
| Full video decode (`ffmpeg -f framemd5`) | Exit `0`, `19,152` frames | Exit `0`, `19,152` frames | **PASS** |
| Audio stream (`ffprobe`) | `aac`, `48000 Hz`, stereo, `797.994667 s`, `37,407` packets | `aac`, `48000 Hz`, stereo, `797.994667 s`, `37,407` packets | **IDENTICAL** |
| Audio packet hashes (`-map 0:a:0 -c copy -f framehash`) | `37,407` packets | `37,407` packets, `0` diffs (`diff` exit `0`) | **BYTE-IDENTICAL** |
| Audio elementary ADTS SHA-256 (`-c:a copy -f adts`) | `d8ab22c95c48957dd5ef427b422320a01124fc1a365d8d543fc8cd7eb674ec4a` | `d8ab22c95c48957dd5ef427b422320a01124fc1a365d8d543fc8cd7eb674ec4a` | **BYTE-IDENTICAL** |
| Audio decoded PCM MD5 (`-map 0:a:0 -f md5`) | `c2be5bc4e284ffee1d80e85cc1f65f70` | `c2be5bc4e284ffee1d80e85cc1f65f70` | **BYTE-IDENTICAL** |
| Loudness (`scripts/sfx_kit.py mix`) | `-14.5 LUFS`, true peak `-1.8 dBTP` (exit `0`) | `-14.5 LUFS`, true peak `-1.8 dBTP` (exit `0`) | **PASS** (`-16` to `-13` LUFS, `<= -1 dBTP`) |
| Subtitle stream packets (`mov_text`, `295` packets, `793.960000 s`) | `295` packets | All `295` packet hashes and timestamps identical (only remuxed `mov_text` extradata header differs `148 → 168` B) | **IDENTICAL PACKETS** |
| Extracted caption SRT SHA-256 (`-map 0:s:0 -f srt`) | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | **BYTE-IDENTICAL** |

---

## 3. Full-Film Frame Comparison (`19,152` Decoded Frames)

Full sequential `ffmpeg -map 0:v:0 -f framemd5` comparison of `v09` vs `v10`:

- **Bit-identical frames:** `18,542 / 19,152` (`96.81%`), including the entire opening `0..1655` (`0:00.00–1:09.00`).
- **Differing decoded frames:** `610` frames total, all inside **4 contiguous closed-GOP windows** covering strictly the 5 named shots plus 3 GOP-tail fringe frames on shot `18`:
  1. `1656..1922` (`267` frames, `69.00–80.12 s`): **shot 16** (`1656..1785`, `130`f), **shot 17** (`1786..1919`, `134`f), and **3 GOP-tail fringe frames of shot 18** (`1920..1922`).
     - Exact sequential frame diffs on shot 18 fringe: `f1920` full-frame `MAD 0.0990 / 255` (`max 7`), `f1921` `MAD 0.1413` (`max 10`), `f1922` `MAD 0.1705` (`max 11`), `f1923` onward `MAD 0.0000` (`max 0`). Strictly H.264 re-encode quantization inside the closed GOP boundary (`1656..1922`); zero visual or editorial change.
  2. `3047..3119` (`73` frames, `126.96–130.00 s`): exact **shot 27** (`0` fringe).
  3. `12900..13053` (`154` frames, `537.50–543.92 s`): exact **shot 86** (`0` fringe).
  4. `14596..14711` (`116` frames, `608.17–613.00 s`): exact **shot 97** (`0` fringe).
- **Unexpected differing frames outside those 4 windows:** **`0`**.
- **Underlying picture parity on the 5 changed shots:** Comparing `v09` vs `v10` outside the top and bottom label regions (`y=140..670` on start/middle/end frames, and bottom-right `x=900..1600, y=670..900` on middle frames) yields `MAD 0.106–1.059 / 255` (`max 4–15`), confirming zero crop, framing, offset, or source-picture changes — only the text labels and CRF 18 re-encode.

---

## 4. `label_check.py` & Build JSON Verification

- `python3 scripts/label_check.py FULL_BUILD_J7680_v10.json` → **`PASS FULL_BUILD_J7680_v10.json: 48 labels`** (exit `0`; baseline `FULL_BUILD_J7483_v09.json` failed with 4 problems on shots 27, 50/17, 96/86, and 97/84).
- Row-by-row diff of `FULL_BUILD_J7483_v09.json` vs `FULL_BUILD_J7680_v10.json` (`123` rows each): only rows `16`, `17`, `27`, `86`, and `97` changed; all `118` other rows are identical.
- `SHOTLIST_FULL_J7680_v12.json`: active `rows` pass `label_check.check(data["rows"])` with `0` problems. *(Note: running `label_check.py` directly on the full `SHOTLIST_FULL_J7680_v12.json` recurses into historical audit keys `.changes`, `.v09_changes`, and `.v10_changes` carried over from earlier revisions; the active `rows` and `FULL_BUILD_J7680_v10.json` are completely clean.)*

---

## 5. Still-Frame Visual Inspection of All Changed Shots (Full Size `1600×900`, `360 px` & `168 px`)

Inspected full-size (`1600×900`) `v09` vs `v10` middle frames, `v10` start/end contact sheets, `360 px` and `168 px` phone contact sheets, plus unchanged reference shots `1` (0:00 gold title), `84`, `89`, and `96`:

| Shot & Time | Key | `v09` Label | `v10` Rendered Frame Check | Result |
|---|---|---|---|---|
| **16** (`1:09.00–1:14.42`) | `C09` | `Robert J. Woods` | **`Designed by Robert J. Woods`** in crisp white-on-dark bottom-left box; readable at `1600×900`, `360 px`, and `168 px`; clean start/mid/end. | **PASS** |
| **17** (`1:14.42–1:20.00`) | `N12` | `March 1937` | **No label**; clean Feb 1942 Iceland hangar P-39 still with zero box remnant across start/mid/end. | **PASS** |
| **27** (`2:06.96–2:10.00`) | `C15` | `Production P-39` | **`US training film`** in crisp white-on-dark bottom-left box matching the other training-film clips; clean start/mid/end. | **PASS** |
| **86** (`8:57.50–9:03.92`) | `N2` | `Ladd Field, July 1943` | **`Ladd Field, Alaska, July 1943`** in white-on-dark bottom-left box, matching shots `84`, `96`, and `97` verbatim (`s084` and `s096` verified bit-identical to `v09`; `s089` uses `LoC 2017874741` dated `1943` without month, so `"Ladd Field, Alaska, 1943"` matches provenance). | **PASS** |
| **97** (`10:08.17–10:13.00`) | `N1` | `Alexander Pokryshkin` (bottom) | **`Alexander Pokryshkin`** in gold top-left title box matching `s001` (`0:00` `"P-39 AIRACOBRA"`) style, plus **`Ladd Field, Alaska, July 1943`** in white bottom-left box. Crisp and well-separated at `1600×900`, `360 px`, and `168 px`, clean start/mid/end. | **PASS** |

---

## 6. Next for Chief

1. Review and merge `ww2-channel` PR `#849` (`claudecode/J7680-p39-v10`) and this `orbit-with-ben` review PR (`jobs/reviews/J7681/REVIEW.md`).
2. Issue Chief approval for `p39_mix_v10.mp4` (`06c84fccd0978783621ca930446b2a99c6fe3884a317acc01305d4a2decf7f8a`) and swap the private scheduled YouTube upload (`hOJWYgeuKvY`, airs Saturday 16 January 2027 17:00 London) before 16 January (and update `film_scores.json` `cut: v09 → v10` / watch copy if required by Chief).
