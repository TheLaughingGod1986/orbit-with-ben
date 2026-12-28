# J7271 Independent Non-Builder QA: OWB 029 *Betelgeuse* Cut v04

- **Date:** 2026-12-28
- **Reviewer:** `gemini` (Gemini Neon High; independent of cut builder `codex` in `J7270`)
- **Film / Card:** `OWB:029` (`029_Is-Betelgeuse-About-To-Explode`), scheduled `2027-01-06 18:00Z` as `vP1BbqZ_dnM` (untouched fallback = trimmed `v03b` / `v04-preview`)
- **Candidate reviewed:** `J7270` (`orbit-with-ben` PR `#2361`), NAS `02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/09_Final-Export/J7270_v04/029_Betelgeuse_full_rough_v04.mp4` and `029_Betelgeuse_full_rough_v04_PHONE.mp4` (plus matching copies in `OWB UAT/`)
- **Verdict:** **FIX recommendation (1 item on Row 1, `0.00–6.10 s`: incomplete mandatory NOIRLab credit line omitting `"International"` and `"CC BY 4.0"`, stacked upper-left where line 4 clips Betelgeuse's diffraction halo at `6.10 s`)** — parked for Chief. `film_scores.json` and `jobs.py awaits` are held until the Chief rules.

---

## Summary Table

| Criterion | Result | Evidence |
|---|---|---|
| (1) Sound identical & post-opening frames identical by hash | **PASS** | Audio packet SHA-256 (`32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312`) matches baseline `v04-preview.mp4` across lossless master and `_PHONE.mp4`. Full `15,624`-frame decoded `framemd5` diff from frame `184` (`6.133333 s`) to `15,807` (`526.900 s`) is **100% bit-identical** (`EQUAL=True`). Only frames `0..183` (`0.000–6.100 s`, `184` frames) differ. Both NAS and iCloud UAT master (`2faa226e...`) and phone (`e1135fe1...`) SHA-256 hashes match bit-for-bit. |
| (2) `subjectSeen` ≤ 0:03 & `subjectNamed` ≤ 0:10 at phone size (360 px) | **PASS** | At `0.0 s` (`360 px` phone width), Betelgeuse is a large, bright orange glowing star disc near center frame, unmistakably labelled **"Betelgeuse"** (`88 pt` Arial Bold with black stroke). **`subjectSeen = 0.0 s`** (≤ 3 s), **`subjectNamed = 0.0 s` on screen** (and **`6.54 s` spoken**, cue 3 `"So is Betelgeuse about to explode?"`, verified by listening to `0–15 s` audio). |
| (3) Labels & dates true to sources; picture fits words spoken over it | **MISS on Row 1 credit/layout** | **Subject & narration fit PASS:** Cleared NOIRLab `noirlab2523c` (`companion_speckle.jpg`, `5a9e8137...`, CC BY 4.0) is a genuine Gemini North / `'Alopeke` speckle observation of Betelgeuse (not Orbit, not a drawn disc), fitting `0.08–5.70 s` (*"Look at Orion this winter at the orange star on its shoulder. That star is dying."*) with next use `371.18 s` later at `377.300 s` (3 uses total ≤ 4). `"Betelgeuse"` and `"Gemini speckle observation"` are accurate and make no resolved-surface claim. **Credit & placement MISS:** (a) NOIRLab's source page (`companion_speckle_source.txt`) explicitly makes the full credit line **`International Gemini Observatory/NOIRLab/NSF/AURA`** + **`Image Processing: M. Zamani (NSF NOIRLab)`** **MANDATORY** to use without fee. `build_v04.py` burned **`Gemini Observatory / NOIRLab / NSF / AURA`** — **omitting `"International"`** (and omitting `"CC BY 4.0"`), contradicting both NOIRLab's licence notice and `cuts_v04.json`'s claimed `"Full source credit"`. (b) Stacking both credit lines in upper-left (`x=122..728, y=310..383`) breaks Orbit's Finishing rule (*Corner credit labels sit bottom-left in small type, 2.5–3% frame height*, used on every other plate in 029 including `6.133 s` and `380 s` at `x=38..995, y=1039..1062`) and causes line 4 `(NSF NOIRLab)` (`y=352..383`) to clip the top edge of Betelgeuse's bright diffraction halo (`x=500..818, y=360..713`) at `t=6.10 s`. |
| (4) Gates pass | **PASS (tool level)** | Independent `picture_qa.py` exited `0` (**PASS**, `0/82` fail, `7` warnings: row 1 `2.33x` upscale warning — visually inspected at full size and cleaner/less harsh than the approved `6:17` use of the same photo — plus `6` unchanged baseline warnings). Independent `polish_gate.py` exited `0` (**PASS**, `0/82` fail, `4` unchanged baseline warnings; row 1 itself has `0` fails and `0` warnings, `mean=35.45`, `p95=64.0`, `trend_x=-2.0`, `max_off_trend_px=0.0`, `reversals=0`). Caption gate verified `169` cues, `0` overlaps/out-of-range (`supergiant` cue at `22.443 s`, SHA-256 `f6b700d3...`). |

---

## 1. Exact File & Stream Verification

Independently checked on both NAS (`studio-live` / `mac-mini-archive`) and iCloud (`OWB UAT`):

- **Baseline (`v04-preview.mp4`):**
  - Path: `mac-mini-archive/youtube-staging/029/029_Betelgeuse_full_rough_v04-preview.mp4`
  - Size: `328,154,664` bytes · SHA-256: `3cc8c70d8592a090bdde07fdad9e73e8d40313b2928ee9ee6e867ca2dc130a1a`
  - Streams: `526.933333 s`, `h264/High`, `1920×1080`, `30/1` fps, `15,808` frames, `yuv420p`; `aac`, `48000 Hz`, stereo, `198,013 bps`
- **`v04` lossless master (`029_Betelgeuse_full_rough_v04.mp4`):**
  - NAS (`09_Final-Export/J7270_v04/`) & iCloud (`OWB UAT/`): `4,999,297,419` bytes
  - NAS SHA-256: `2faa226e1cfa8610427ef8f6c5d96b0d23775f8c93d45561a2ad77097fd02372`
  - UAT SHA-256: `2faa226e1cfa8610427ef8f6c5d96b0d23775f8c93d45561a2ad77097fd02372` (**MATCH**)
  - Streams: `526.933333 s`, `h264/High 4:4:4 Predictive` (`-qp 0`), `1920×1080`, `30/1` fps, `15,808` frames, `yuv420p`; `aac`, `48000 Hz`, stereo, `198,013 bps`
- **`v04` phone copy (`029_Betelgeuse_full_rough_v04_PHONE.mp4`):**
  - NAS (`09_Final-Export/J7270_v04/`) & iCloud (`OWB UAT/`): `103,616,381` bytes
  - NAS SHA-256: `e1135fe19b225ee7368f2b242ec255a7619ed2a63b9245b13b71af4bff5bc866`
  - UAT SHA-256: `e1135fe19b225ee7368f2b242ec255a7619ed2a63b9245b13b71af4bff5bc866` (**MATCH**)
  - Streams: `526.933333 s`, `h264/High`, `1280×720`, `30/1` fps, `15,808` frames, `yuv420p`; `aac`, `48000 Hz`, stereo, `198,013 bps`
- **Audio packet parity (`-map 0:a:0 -c copy -f adts`):**
  - Baseline: `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312`
  - Master: `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312` (**MATCH**)
  - Phone copy: `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312` (**MATCH**)
- **Decoded video frame parity (`framemd5`, baseline vs lossless master):**
  - Suffix frames `184..15,807` (`15,624` frames, `6.133333 s .. 526.900 s`): **100% bit-identical (`EQUAL=True`)**.
  - Prefix check (`0..185`): exact differing frame indices are `0..183` (`184` frames, `0.000–6.100 s`); frame `184` and `185` match baseline.
- **Advisory codec note (not a parity fail):** The lossless master (`-qp 0`, `High 4:4:4 Predictive`, `4.999 GB`) preserves bit-exact post-opening frame parity, while `_PHONE.mp4` (`103.6 MB`, `H.264 High`, `1280×720`, under `WATCH_AUTO_MAX` `120 MB`) is the browser/phone watch-page file (`jobs.py awaits --file "OWB UAT/029_Betelgeuse_full_rough_v04_PHONE.mp4"` when ready).

---

## 2. Opening Visual & Audio Inspection (`360 px` Phone Size & Full `1920×1080`)

Extracted and directly visually inspected frames from `029_Betelgeuse_full_rough_v04.mp4` at `0.0`, `1.0`, `2.0`, `3.0`, `5.0`, `6.10`, `6.133`, `8.0`, `10.0`, `14.0`, and `380.0 s` (plus `0.0 s` of `_PHONE.mp4` and the raw source `companion_speckle.jpg`), and directly listened to `0–15 s` audio via `read_file` `AudioOptions`.

- **First look at phone size (`360 px` wide):**
  - `0.0–5.0 s`: Large orange glowing star disc (Betelgeuse) centered-right panning smoothly leftward, with crisp white bold **"Betelgeuse"** (`88 pt`) and **"Gemini speckle observation"** (`36 pt`) in the upper-left. Both star and name are unmistakable from frame 0.
  - **`subjectSeen = 0.0 s`** (PASS ≤ 3.0 s).
  - **`subjectNamed = 0.0 s`** on screen (`6.54 s` spoken in cue 3 *"So is Betelgeuse about to explode?"*, verified by listening to `open_15s.mp3`) (PASS ≤ 10.0 s).
- **Narration fit (`0.00–6.12 s`, directly listened):**
  - `0.08–3.86 s`: *"Look at Orion this winter at the orange star on its shoulder."*
  - `4.58–5.70 s`: *"That star is dying."*
  - `6.133 s` cuts cleanly to unchanged `orion_over_paranal.mp4` (`ESO/B. Tafreshi · CC BY 4.0`) as cue 3 asks *"So is Betelgeuse about to explode?"* (`6.54–8.48 s`).
- **2.333× upscale / speckle texture check (full `1920×1080`):**
  - Background shows the diagonal speckle-reconstruction texture of `noirlab2523c` lifted by `gamma=1.5` (`mean=35.45`, `p95=64.0`), but is noticeably cleaner and more natural-toned than the already-approved `6:17` (`t=380 s`) appearance of the exact same photo in `v03b`/`v04-preview`. Not a reject.
- **Defects found on Row 1 (`0.00–6.10 s`):**
  1. **Missing mandatory word in NOIRLab attribution (`companion_speckle_source.txt` lines 440–442 & 474):**
     - Required credit: `International Gemini Observatory/NOIRLab/NSF/AURA` and `Image Processing: M. Zamani (NSF NOIRLab)` — NOIRLab's page explicitly states: *"Crediting this image with the full credit line, in a visible way is MANDATORY, if you want to use it without paying a fee."*
     - Rendered on screen (`build_v04.py` line 44): `Gemini Observatory / NOIRLab / NSF / AURA` and `Image processing - M. Zamani (NSF NOIRLab)` — drops **`International`** and omits **`CC BY 4.0`**, disagreeing with `cuts_v04.json`, `SOURCE_POOL_v03.json`, and the film's own approved `t=380 s` credit (`International Gemini Observatory/NOIRLab/NSF/AURA; M. Zamani · CC BY 4.0`).
  2. **Upper-left credit placement violates Orbit Finishing rule & clips star halo at `t=6.10 s`:**
     - Orbit `studio/RULES.md` (*Polish pass → 5. Finishing → Corner credit labels*): *"They sit bottom-left in small type (about 2.5–3% of frame height), off the subject and clear of the subscribe cue."* Every other plate in film 029 follows this (`6.133 s` ESO at bottom-left; `14.0 s` `CGI` at bottom-left; `380 s` NOIRLab at `x=38..995, y=1039..1062`).
     - In `v04`, stacking the credit at `x=122..728, y=310..383` leaves line 4 `(NSF NOIRLab)` (`y=352..383`) colliding with the upper edge of Betelgeuse's bright diffraction halo (`x=500..818, y=360..713`; orange core `y=432..645`) at `t=6.10 s`.

---

## 3. Independent Gate Runs & Baseline Unchanged Stretches

- **`scripts/picture_qa.py`** (run independently on UAT master against `J7270/cuts_v04.json`, `gate_pool.json`, `gate_rulings.json`):
  - Exit `0` (**PASS**): `0` fails of `82` cuts, `7` warnings (`0:03` row 1 `2.33x` upscale; `0:12` & `0:43` `sphere_jan.jpg` low detail; `2:05` & `2:10` `dust_impression.jpg` artist impression; `2:52` & `6:07` `sphere_dec.jpg` low detail).
- **`scripts/polish_gate.py`** (run independently on UAT master):
  - Exit `0` (**PASS**): `0` fails of `82` rows, `4` unchanged baseline warnings (`sphere_jan.jpg` / `sphere_dec.jpg` low detail). Row 1 has `0` fails and `0` warnings (`mean=35.45`, `p95=64.0`, `std=32.05`, `edge=0.0209`, `trend_x=-2.0`, `max_off_trend_px=0.0`, `reversals=0`).
- **Captions (`jobs/reviews/J7270/captions_v04_en-GB.srt`):**
  - `169` cues, `0` overlaps, `0` out-of-range (`supergiant` cue at `22.443 s`, matching J7073's recorded Studio trim); SHA-256 `f6b700d3dffb50710529756898b5d662f21aba6fa1e9306cc0b448e9959af36a`.
- **Unchanged later stretches (baseline only, per Chief 28 Dec 00:50Z):**
  - Two holds >12 s (`r09_finder` `12.56 s`, `r10_r11_dip` `13.66 s`) and six repeat gaps <60 s (`sphere_jan` ×2, `crab`, `dscovr_epic`, `companion_speckle` at `377.3–398.0 s`, `blue_marble`) are unchanged from Ben-approved `v04-preview` and not faults of `J7270`.

---

## 4. Exact Fix for `J7270` (`v04b`, GBP 0)

With 6 days before Ben's `3 January 12:00 London` watch deadline and 9 days before the `6 January 18:00Z` air slot, this is a zero-spend, ~5-minute rebuild of `build_v04.py`:

1. Keep ONLY the clean two-line subject label in upper-left (`y ≤ 260`, giving `>100 px` clearance above Betelgeuse's bright halo across the entire `0.00–6.10 s` pan):
   - `Betelgeuse` (`88 pt` at `(120, 110)`)
   - `Gemini speckle observation` (`36 pt` at `(124, 220)`)
2. Place the **full mandatory NOIRLab credit** in Orbit's bottom-left corner credit slot (matching `t=6.133 s` and `t=380 s` at `x=38, y=1036`, `24–26 pt` white with 2 px black stroke):
   - `International Gemini Observatory/NOIRLab/NSF/AURA · Image processing: M. Zamani (NSF NOIRLab) · CC BY 4.0`
3. Re-render `v04b` (lossless master + `720p` `_PHONE.mp4` < 120 MB), re-verify `framemd5` parity on frames `184..15,807` and audio SHA-256, copy to NAS + `OWB UAT/`, and return to `J7271` for quick re-check of frames `0..183` before updating `film_scores.json` and arming `jobs.py awaits` (pointing Ben's watch card at `OWB UAT/029_Betelgeuse_full_rough_v04b_PHONE.mp4`).

---

## 5. Perception & Governance Boundary

- **Demonstrated perception:** `audio_input` verified via `read_file AudioOptions` (listened directly to `0–15 s` narration); still images inspected at full `1920×1080` and `360 px` phone width via `read_file ImageOptions`. `moving_video_input` was unavailable (`read_file VideoOptions` returned `omitted: unavailable`); smooth pan motion is checked via `polish_gate.py` phase correlation (`trend_x=-2.0`, `max_off_trend_px=0.0`, `reversals=0`) and multi-timestamp stills (`0, 1, 2, 3, 5, 6.10 s`), not watched as moving video.
- **Governance:** Worker (`gemini`) QA deliverable; no final PASS, merge, `film_scores.json` edit, `jobs.py awaits`, YouTube upload, or Studio change made. Parked for Chief ruling (note: `codex` built `J7270`; `gemini` is the independent non-builder reviewer).
