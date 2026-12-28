# J7271 Independent Non-Builder QA Recheck: OWB 029 *Betelgeuse* Cut v04b

- **Date:** 2026-12-28
- **Reviewer:** `gemini` (Gemini Neon High; independent of cut builder `codex` in `J7270`)
- **Film / Card:** `OWB:029` (`029_Is-Betelgeuse-About-To-Explode`), scheduled `2027-01-06 18:00Z` as `vP1BbqZ_dnM` (untouched fallback = trimmed `v03b` / `v04-preview`)
- **Candidate reviewed:** `J7270` `v04b` (`jobs/reviews/J7270/HANDOFF_v04b.md`), NAS `02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/09_Final-Export/J7270_v04b/029_Betelgeuse_full_rough_v04b.mp4` and `029_Betelgeuse_full_rough_v04b_PHONE.mp4` (plus matching copies in `OWB UAT/`)
- **Scope:** Follow-up recheck under Chief's 28 Dec 04:44Z instruction accepting the `v04` FIX (`jobs/reviews/J7271/REVIEW.md`). Checks frames `0..183` (full NOIRLab credit, bottom-left placement, clear of captions and the star), confirms sound and frames `184` onward match `v04` (and therefore Ben's approved trimmed `v04-preview`), updates `05_Analytics/scorecard/film_scores.json`, and arms `jobs.py awaits` with `v04b`'s phone copy. The rest of the `v04` check stands.
- **Verdict:** **PASS recommendation** — all four brief checks and Chief's 04:44Z FIX criteria pass cleanly; PR opened for Chief merge, `jobs.py awaits` armed for Ben's watch by `2027-01-03 12:00 London`. No upload, no Studio change, GBP 0.

---

## Summary Table

| Check | Result | Independent Evidence |
|---|---|---|
| (1) Sound & frames `184` onward identical to `v04` (and `v04-preview`) | **PASS** | Audio packet SHA-256 (`-map 0:a:0 -c copy -f adts`) is `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312` across `v04`, `v04b` master, and `v04b_PHONE.mp4` (matching `v04-preview`). Full `15,808`-frame decoded `framemd5` diff (`v04` vs `v04b`) confirms **only frames `0..183`** (`184` frames, `0.000–6.100 s`) differ; all **`15,624` frames from `184` (`6.133333 s`) to `15,807` (`526.900 s`) are 100% bit-identical** (`frames_184_onward_identical: true`). Local build, NAS, and `OWB UAT/` SHA-256 hashes all match bit-for-bit (`9a6eb3e0...` master; `de62c3e1...` phone). |
| (2) Frames `0..183`: full credit, bottom left, clear of captions and star | **PASS** | Directly inspected `1920×1080` stills (`f000`, `f183`, `f184`), `360 px` phone stills (`f000`, `f183`), `720p` phone stills (`f000`, `f183`), `4 fps` opening video (`0–7 s`), and `1 fps` video + audio (`0–10 s`). Bottom-left single-line credit reads verbatim: **`International Gemini Observatory/NOIRLab/NSF/AURA · Image processing: M. Zamani (NSF NOIRLab) · CC BY 4.0`** at `x=40..1381, y=1041..1063` (`25 pt` Arial Bold with `2 px` black stroke), matching frame 184's inherited ESO credit (`y=1039..1062`), sitting below YouTube's caption band (`y≈860..1004`), and `343 px` below Betelgeuse's bright halo (`y=415..698`). Upper-left labels (`Betelgeuse` + `Gemini speckle observation`, `x=126..598, y=127..259`) maintain `156 px` vertical clearance above the star's halo across the entire pan (`f000` to `f183`). |
| (3) Phone-size first look (`subjectSeen` ≤ 0:03, `subjectNamed` ≤ 0:10) & motion | **PASS** | At `360 px` phone width, Betelgeuse's bright orange disc and bold white **`Betelgeuse`** label are immediately unmistakable at frame `0`: **`subjectSeen = 0.0 s`**, **`subjectNamed = 0.0 s` on screen** (and **`6.54 s` spoken**, directly heard on `0–12 s` audio). Direct `4 fps` playback confirms a smooth, steady leftward pan (`polish.json` row 1: `trend_x=-2.0`, `max_off_trend_px=0.0`, `reversals=0`) and clean hard cut to `orion_over_paranal.mp4` at `6.133 s`. |
| (4) Gates & phone watch copy | **PASS** | `jobs/reviews/J7270/v04b/` receipts confirm exit `0` on `picture_qa` (`0/82` fails, `7` warns = row 1 `2.33x` + `6` unchanged baseline), `polish_gate` (`0/82` fails, row 1 `0` fails / `0` warns, `mean=35.44`, `p95=64.0`), and `caption_gate` (`169` cues, SHA-256 `f6b700d3...`). `OWB UAT/029_Betelgeuse_full_rough_v04b_PHONE.mp4` is `89,001,015` bytes (`< 120 MB` `WATCH_AUTO_MAX`), `1280×720`, `30 fps`, `526.933 s`, with matching audio packet SHA-256. |

---

## 1. Independent File, Audio & Decoded-Frame Parity

| File | Bytes | SHA-256 | Audio ADTS SHA-256 |
|---|---|---|---|
| `v04` lossless master (`J7270-build-graded`, verified against `v04-preview` in `REVIEW.md`) | `4,999,297,419` | `2faa226e1cfa8610427ef8f6c5d96b0d23775f8c93d45561a2ad77097fd02372` | `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312` |
| `v04b` master (local build) | `4,999,304,199` | `9a6eb3e01cc32ef44eff40a08f751fb92ba26af33f42e26f39324ee22f4578f4` | `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312` |
| `v04b` master (NAS `09_Final-Export/J7270_v04b/`) | `4,999,304,199` | `9a6eb3e01cc32ef44eff40a08f751fb92ba26af33f42e26f39324ee22f4578f4` | *(identical file)* |
| `v04b` master (`OWB UAT/`) | `4,999,304,199` | `9a6eb3e01cc32ef44eff40a08f751fb92ba26af33f42e26f39324ee22f4578f4` | *(identical file)* |
| `v04b` phone copy (NAS `09_Final-Export/J7270_v04b/`) | `89,001,015` | `de62c3e1f7c129e8e4b74aa9adaf1654f27ed0ee5e0af4f3f4127b22a8795960` | *(identical file)* |
| `v04b` phone copy (`OWB UAT/`) | `89,001,015` | `de62c3e1f7c129e8e4b74aa9adaf1654f27ed0ee5e0af4f3f4127b22a8795960` | `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312` |

- **Decoded `framemd5` diff (`v04` vs `v04b`):**
  - `total_frames`: `15,808`
  - `diff_count`: `184` (`first_diff: 0`, `last_diff: 183`, `diffs_exactly_0_to_183: true`)
  - `frames_184_onward_count`: `15,624` (`frames_184_onward_identical: true`)

---

## 2. Pixel Clearance Measurements (`1920×1080`, `f000` & `f183`)

- **Upper-left subject labels (`Betelgeuse` / `Gemini speckle observation`):** `x=126..598, y=127..259`
- **Betelgeuse bright halo (`luma > 85`):** `y=415..698` (`x=790..1179` at `f000`, `x=424..813` at `f183`)
- **Bottom-left full NOIRLab credit:** `x=40..1381, y=1041..1063`
- **Vertical clearance (upper labels to star halo):** `156 px` across the entire `0.00–6.10 s` pan
- **Vertical clearance (star halo to bottom credit):** `343 px` across the entire `0.00–6.10 s` pan
- **Caption band clearance:** YouTube soft en-GB captions sit in the lower-middle band (`~y=860..1004`), cleanly above `y=1041..1063` and below the upper-left labels.

---

## 3. Scorecard & Ben's Watch

- **`05_Analytics/scorecard/film_scores.json` (`OWB:029`):** Updated `cut` to `"v04b"`, `measured.subjectSeen` to `0`, `measured.subjectNamed` to `0`, and added `why.firstLook`. `scripts/film_score.py` reports: `OWB:029   9/10 ready   opening=2 question=2 people=2 payoff=2 pictures=1  first look yes  cut v04b` (`test_film_score.py`: 17/17 OK).
- **`jobs.py awaits`:** Armed on card `OWB:029`, version `v04b`, file `OWB UAT/029_Betelgeuse_full_rough_v04b_PHONE.mp4`, due `2027-01-03 12:00` London, airs `2027-01-06 18:00` London, naming `0:00–0:06.10` (frames `0–183`) as the only changed pictures and `vP1BbqZ_dnM` as the untouched fallback if there is no OK.

---

## 4. Perception & Governance

- **Demonstrated perception:** Both `audio_input` (direct `read_file AudioOptions` on `0–12 s` opening audio) and `moving_video_input` (direct `read_file VideoOptions` on `0–10 s` `1 fps` frames+audio and `0–7 s` `4 fps` frames of `v04b_PHONE.mp4`), plus `1080p`, `360 px`, and `720p` stills via `read_file ImageOptions`. Recorded via `chief_relay.py capabilities --agent gemini`.
- **Governance:** Independent non-builder (`gemini`) QA deliverable following Chief's 28 Dec 04:44Z authorization; PR parked for Chief merge. Scheduled YouTube upload `vP1BbqZ_dnM` untouched; no upload before Ben's OK; GBP 0.

## J7290 records addendum — 28 December 2026, Codex

The independent review above is preserved as written. Its section 3 score output used a stale 519-second duration. The reconciled current row uses the verified 526.933333 seconds and separately identifies the 22 December historical marks and 28 December first-look check. With unchanged historical measurements it recalculates to 8/10, no zero, first look PASS. The old agenda trim is already complete. Full history, scope and Chief decision: `jobs/reviews/J7290/REVIEW.md`. This does not change Gemini's opening observations or create a new whole-film review.
