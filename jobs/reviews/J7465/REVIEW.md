# J7465 — P-39 (`WW2:024`) Cut `v08`: Exact Clip-Interval Audit & Minimal `v09` Picture-Only Repair List

- **Reviewer:** `macbook-2` (Gemini on MacBook Pro, independent of `v08` builder `claudecode` in `J7455` / `ww2` PR `#766`).
- **Date:** 2026-12-30 UTC · **Spend:** GBP 0.
- **Trigger:** Chief ruling by Codex (30 Dec 2026, `#8226503518`) holding `J7456` / `v08` (`p39_mix_v08.mp4`, SHA-256 `a5dab2ef5676f64913e6f9c59e65b0e4f60b472d3d66ef254fedc2c009bc9e2f`), OWB PR `#2434`, and WW2 PR `#766` to reconcile `J7456` §3.4's reported source coverage depth (`3` on `C03`/`C04`/`C05`/`C11`/`C14`; `4` on `C12`) against `REPEAT_AUDIT_J7455_v10.json` (`PASS`) under Chief Ruling 1 (*"the same stretch of a clip twice at most"*).
- **Direct visual & data verification:** Audited `SHOTLIST_FULL_J7455_v10.json`, `FULL_BUILD_J7455_v12.json`, `RECUTS_J7138_v02.json`, `tools/build_full_j7455.py`, `tools/shotlist_v10_j7455.py`, and `tools/repeat_audit_j7138.py` from `ww2-channel` PR `#766` (`origin/pr-766`); queried exact frame `pts_time` via `ffprobe` on the NAS recut masters (`04_Edit/J7138_preparation_v01/J7138-recuts-v02/`); and directly inspected extracted frames and outer 6 px 4-edge luma across all proposed shifted/swapped clip stretches (`C04`, `C06`, `C11`, `C12`, `C13`, `C14`). No audio/motion re-listen claimed (scoped follow-up to `J7456`, not a new full-film QA).

---

## 1. Verdict & Reconciliation

1. **NOT a measurement error.** All six flagged clips (`C03`, `C04`, `C05`, `C11`, `C12`, `C14`) genuinely replay positive-duration source spans **3 times** (`C03`, `C04`, `C05`, `C11`, `C14`) or **4 times** (`C12`) in `v08` (`p39_mix_v08.mp4`), totaling **`4.776 s`** of `>2×` coverage in the shotlist and **`4.998 s`** in the actual rendered `FULL_BUILD_J7455_v12.json`.
2. **Why `REPEAT_AUDIT_J7455_v10.json` still said `PASS`:**
   - `tools/repeat_audit_j7138.py` (lines 22–28) defines *"same stretch"* via a **pairwise `>50%` overlap threshold** (`min(a1,b1) - max(a0,b0) > 0.5 * min(len_a, len_b)`). Every triple/quadruple overlap below 50% of the shorter shot (including `C05`'s `2.406 s` triple replay = `46.6%` of `5.167 s`, `C04`'s `0.958 s`, `C14`'s `0.583 s`, `C12`'s `0.488 s` including `0.292 s` at depth 4, `C11`'s `0.449 s`, and `C03`'s `0.114 s`) silently passed.
   - `repeat_audit_j7138.py` also read the unclamped shotlist `off` rather than `build_full_j7455.py`'s actual rendered `source_offset_s` (which clamps non-zero offsets backward by up to `0.081 s` to keep a `2/24 s` tail margin: `room = duration_s - n/24 - 2/24`), slightly widening 5 of the 6 multiply-covered spans in the rendered MP4.
   - `shotlist_v10_j7455.py` computed the exact depth dict `v10_clip_coverage_depth` (`C03:3, C04:3, C05:3, C11:3, C12:4, C14:3`), but asserted `<= 2` only on `('C01', 'C06', 'C10')`.
3. **Rule application (literal twice-at-most, no pairwise waiver):** `v08`, OWB PR `#2434`, and WW2 PR `#766` **remain HELD**. An exact **7-shot** minimal picture-only `v09` repair pass (proven mathematical lower bound = `7` shots) resolves all six clips to **0 source frames at depth `>2`** across all 14 clips while preserving `v07`/`v08` sound, captions, timings, opening frames `0..1283` (`0:00.0–0:53.5`), and every repeat/edge/29-Dec/30-Dec rule.
4. **Scorecard & authority:** `05_Analytics/scorecard/film_scores.json` (`WW2:024`) has been updated to record the remaining `v08` literal repeat-interval fixes rather than clearing `fixes`. No assembly job was launched unilaterally (respecting Chief's bounded decision and active Mini disk relief `J7459`); the exact `v09` assembly spec is ready below for Chief dispatch.

---

## 2. Exact Source Intervals & Multiply-Covered Spans in `v08`

All six clips below come from `SHOTLIST_FULL_J7455_v10.json` (`sl_off`, `dur_s`) and `FULL_BUILD_J7455_v12.json` (`fb_off = source_offset_s`, `frames/24`). Unlisted clips (`C01`, `C06`, `C07`, `C09`, `C10`, `C15`, `C16`) are verified at max depth `<= 2`; `C13` has `0` uses.

### `C03` (`C03_air_to_air_banking_hero.mp4`, `L = 10.302 s`, usable end `L_eff = 10.219 s`, 4 uses, max depth `3`)
| Shot | Film Time (`s`) | Dur (`s`) | Shotlist `src` (`s`) | Rendered `src` (`s`) | Label |
|---|---|---:|---|---|---|
| `s006` | `0:19.21–0:25.54` (`19.21–25.54`) | `6.333` | `[0.000, 6.333]` | `[0.000, 6.333]` | `""` *(locked opening)* |
| `s061` | `6:04.00–6:08.00` (`364.00–368.00`) | `4.000` | `[6.300, 10.300]` | `[6.219, 10.219]` | `"US training film"` |
| `s094` | `9:51.42–9:56.00` (`591.42–596.00`) | `4.583` | `[5.700, 10.283]` | `[5.636, 10.219]` | `"US training film"` |
| `s115` | `12:22.00–12:26.50` (`742.00–746.50`) | `4.500` | `[0.000, 4.500]` | `[0.000, 4.500]` | `"US training film"` |

- **Multiply-covered spans (`>2×`):**
  - Shotlist: **`[6.300, 6.333]` (`0.033 s`, depth `3`)** covered by `s006`, `s061`, `s094`.
  - Rendered: **`[6.219, 6.333]` (`0.114 s`, depth `3`)** covered by `s006`, `s061`, `s094`.
- **Packability proof:** Any depth-`<=2` packing partitions the 4 intervals into 2 disjoint tracks inside `[0, 10.302]`. The track holding `s006` (`6.333 s`) has only `3.969 s` left, which cannot fit `s061` (`4.000 s`), `s094` (`4.583 s`), or `s115` (`4.500 s`); the other 3 sum to `13.083 s > 10.302 s`. **Therefore `>= 1` non-opening shot must be swapped out of `C03`.**

### `C04` (`C04_air_to_air_side_closeup.mp4`, `L = 14.014 s`, `L_eff = 13.931 s`, 4 uses, max depth `3`)
| Shot | Film Time (`s`) | Dur (`s`) | Shotlist `src` (`s`) | Rendered `src` (`s`) | Label |
|---|---|---:|---|---|---|
| `s002` | `0:04.42–0:07.88` (`4.42–7.88`) | `3.458` | `[5.000, 8.458]` | `[5.000, 8.458]` | `""` *(locked opening)* |
| `s052` | `5:00.50–5:06.92` (`300.50–306.92`) | `6.417` | `[7.500, 13.917]` | `[7.500, 13.917]` | `""` |
| `s071` | `7:08.50–7:13.50` (`428.50–433.50`) | `5.000` | `[0.000, 5.000]` | `[0.000, 5.000]` | `""` |
| `s105` | `11:08.00–11:15.00` (`668.00–675.00`) | `7.000` | `[7.000, 14.000]` | `[6.931, 13.931]` | `""` |

- **Multiply-covered spans (`>2×`):**
  - Shotlist & Rendered: **`[7.500, 8.458]` (`0.958 s`, depth `3`)** covered by `s002`, `s052`, `s105`.
- **Packability:** 2-track packable with **zero swaps** (`1` offset shift on `s052`: `7.50 → 0.42`, after `C04`'s frame-9 cut at `0.375 s`).

### `C05` (`C05_air_to_air_closeup_17048.mp4`, `L = 10.261 s`, `L_eff = 10.177 s`, 3 uses, max depth `3`)
| Shot | Film Time (`s`) | Dur (`s`) | Shotlist `src` (`s`) | Rendered `src` (`s`) | Label |
|---|---|---:|---|---|---|
| `s011` | `0:42.04–0:47.29` (`42.04–47.29`) | `5.250` | `[2.000, 7.250]` | `[2.000, 7.250]` | `"US training film"` *(locked opening)* |
| `s046` | `4:25.83–4:31.00` (`265.83–271.00`) | `5.167` | `[2.000, 7.167]` | `[2.000, 7.167]` | `""` |
| `s103` | `10:54.50–10:59.92` (`654.50–659.92`) | `5.417` | `[4.840, 10.257]` | `[4.761, 10.178]` | `""` |

- **Multiply-covered spans (`>2×`):**
  - Shotlist: **`[4.840, 7.167]` (`2.327 s`, depth `3`)** covered by `s011`, `s046`, `s103`.
  - Rendered: **`[4.761, 7.167]` (`2.406 s`, depth `3`)** covered by `s011`, `s046`, `s103`.
- **Packability proof:** All three durations (`5.250 s`, `5.167 s`, `5.417 s`) exceed `L / 2 = 5.130 s`, so every placement of all 3 intervals in `[0, 10.261]` covers the midpoint `5.130 s` at depth 3. **Therefore `>= 1` non-opening shot (`s046` or `s103`) must be swapped out of `C05`.**

### `C11` (`C11_takeoff_gear_retract.mp4`, `L = 9.468 s`, `L_eff = 9.385 s`, 4 uses, max depth `3`)
| Shot | Film Time (`s`) | Dur (`s`) | Shotlist `src` (`s`) | Rendered `src` (`s`) | Label |
|---|---|---:|---|---|---|
| `s012` | `0:47.29–0:50.92` (`47.29–50.92`) | `3.625` | `[1.000, 4.625]` | `[1.000, 4.625]` | `"US training film"` *(locked opening)* |
| `s024` | `1:51.00–1:55.42` (`111.00–115.42`) | `4.417` | `[5.000, 9.417]` | `[4.968, 9.385]` | `""` |
| `s042` | `3:57.58–4:02.00` (`237.58–242.00`) | `4.417` | `[5.000, 9.417]` | `[4.968, 9.385]` | `"US training film"` |
| `s066` | `6:31.21–6:35.62` (`391.21–395.62`) | `4.417` | `[1.000, 5.417]` | `[1.000, 5.417]` | `"US training film"` |

- **Multiply-covered spans (`>2×`):**
  - Shotlist: **`[5.000, 5.417]` (`0.417 s`, depth `3`)** covered by `s024`, `s042`, `s066`.
  - Rendered: **`[4.968, 5.417]` (`0.449 s`, depth `3`)** covered by `s024`, `s042`, `s066`.
- **Packability:** 2-track packable with **zero swaps** (`1` offset shift on `s066`: `1.00 → 0.00`).

### `C12` (`C12_taxi_and_landing_tricycle.mp4`, `L = 10.970 s`, `L_eff = 10.886 s`, 4 uses, max depth `4`)
| Shot | Film Time (`s`) | Dur (`s`) | Shotlist `src` (`s`) | Rendered `src` (`s`) | Label |
|---|---|---:|---|---|---|
| `s019` | `1:24.67–1:29.46` (`84.67–89.46`) | `4.792` | `[1.000, 5.791]` | `[1.000, 5.792]` | `""` |
| `s049` | `4:41.21–4:46.62` (`281.21–286.62`) | `5.417` | `[5.500, 10.917]` | `[5.470, 10.887]` | `""` |
| `s072` | `7:13.50–7:18.83` (`433.50–438.83`) | `5.333` | `[5.500, 10.833]` | `[5.500, 10.833]` | `""` |
| `s113` | `12:07.79–12:13.75` (`727.79–733.75`) | `5.958` | `[0.000, 5.958]` | `[0.000, 5.958]` | `""` |

- **Multiply-covered spans (`>2×`):**
  - Shotlist: **`[5.500, 5.791]` (`0.291 s`, depth `4`, all 4 shots)** + **`[5.791, 5.958]` (`0.167 s`, depth `3`, `s049`/`s072`/`s113`)** = `0.458 s`.
  - Rendered: **`[5.470, 5.500]` (`0.030 s`, depth `3`, `s019`/`s049`/`s113`)** + **`[5.500, 5.792]` (`0.292 s`, depth `4`, all 4 shots)** + **`[5.792, 5.958]` (`0.167 s`, depth `3`, `s049`/`s072`/`s113`)** = `0.488 s`.
- **Minimum shots touched proof:** Because all 4 intervals overlap on `[5.500, 5.792]`, removing or moving any single shot leaves the remaining 3 unchanged at depth `3`. **Therefore `C12` mathematically requires `>= 2` shots changed.** (Pure offset re-packing without swaps would require `3` shots: `s019`, `s072`, `s113`; shifting `s019` to `0.00` + swapping `s072` to cleared 0-use `C13 @ 0.00` achieves the minimum `2` shots and fits the narration's *"If a Zero was on your tail"* / dive beat.)

### `C14` (`C14_formation_pair_flight.mp4`, `L = 11.971 s`, `L_eff = 11.887 s`, 4 uses, max depth `3`)
| Shot | Film Time (`s`) | Dur (`s`) | Shotlist `src` (`s`) | Rendered `src` (`s`) | Label |
|---|---|---:|---|---|---|
| `s018` | `1:20.00–1:24.67` (`80.00–84.67`) | `4.667` | `[1.000, 5.667]` | `[1.000, 5.667]` | `""` |
| `s036` | `3:25.00–3:30.50` (`205.00–210.50`) | `5.500` | `[6.000, 11.500]` | `[6.000, 11.500]` | `""` |
| `s057` | `5:32.50–5:39.08` (`332.50–339.08`) | `6.583` | `[0.000, 6.583]` | `[0.000, 6.583]` | `"US training film"` |
| `s107` | `11:26.00–11:31.00` (`686.00–691.00`) | `5.000` | `[6.000, 11.000]` | `[6.000, 11.000]` | `""` |

- **Multiply-covered spans (`>2×`):**
  - Shotlist & Rendered: **`[6.000, 6.583]` (`0.583 s`, depth `3`)** covered by `s036`, `s057`, `s107`.
- **Packability:** 2-track packable with **zero swaps** (`1` offset shift on `s107`: `6.00 → 6.80`).

---

## 3. Exact Minimal Picture-Only Repair List for `v09` (Mathematical Minimum = 7 Shots)

Across the 6 disjoint violating clips, the mathematical lower bound is **`1 + 1 + 1 + 1 + 2 + 1 = 7` shots**. The exact 7-shot list below attains that minimum, touches **0 opening frames** (`0:00.0–0:53.5` remains 100% bit-identical to `v07`/`v08`), keeps **audio, captions, shot timings, and `798.000 s` duration unchanged**, and passes every repeat, edge, and editorial rule.

| # | Shot | Film Time (`s`) | Dur (`s`) | `v08` Asset / Offset / Label | `v09` Asset / Offset / Label | Spoken Line & Editorial / Visual Fit |
|---:|---|---|---:|---|---|---|
| 1 | **`s019`** | `1:24.67–1:29.46` | `4.792` | `C12 @ 1.00`, `""` | **`C12 @ 0.00`**, `""` *(offset shift only)* | *"and handle better on the ground than the fighters it had."* Crisp P-39 touchdown/nosewheel rollout (`src [0.000, 4.792]`, `0.678 s` clear of `s049 @ 5.470`). 4 edges verified clean. |
| 2 | **`s052`** | `5:00.50–5:06.92` | `6.417` | `C04 @ 7.50`, `""` | **`C04 @ 0.42`**, `""` *(offset shift only)* | *"P-400. And when America went to war in December 1941..."* Starts 1 frame past `C04`'s `0.375 s` hard cut into the unbroken sunlit air-to-air close-up (`src [0.420, 6.837]`, `0.094 s` clear of `s105 @ 6.931`). 4 edges verified clean. |
| 3 | **`s061`** | `6:04.00–6:08.00` | `4.000` | `C03 @ 6.219`, `"US training film"` | **`C06 @ 4.80`**, `"US training film"` *(clip swap)* | *"The bombers came back with Japanese Zero fighters on their tails."* Overhead P-39 cockpit cutting to full-planform flight over sunlit clouds (`src [4.800, 8.800]`, `1.133 s` clear of `s003 [0.000, 3.667]`, `0.084 s` tail room; `C06` uses `3/4`, gaps `352.5 s` / `92.6 s`, after `5:00`). Explicit `"US training film"` label kept (29 Dec condition 2 & 30 Dec Ruling 3). 4 edges verified clean. |
| 4 | **`s066`** | `6:31.21–6:35.62` | `4.417` | `C11 @ 1.00`, `"US training film"` | **`C11 @ 0.00`**, `"US training film"` *(offset shift only)* | *"It was his first fight in the plane..."* Crisp P-39 `Z-6` runway takeoff and climb (`src [0.000, 4.417]`, `0.551 s` clear of `s024`/`s042 @ 4.968`). Explicit `"US training film"` label kept. 4 edges verified clean. |
| 5 | **`s072`** | `7:13.50–7:18.83` | `5.333` | `C12 @ 5.50`, `""` | **`C13 @ 0.00`**, `"US training film"` *(cleared 0-use clip swap)* | *"Suehr said a pilot in a P-39 had one move. If a Zero was on your tail..."* Cleared `KEEP` clip `C13_stall_roll_spin.mp4` (`MU16507`, 0 uses in `v08`, `src [0.000, 5.333]`): sunlit P-39 `Z-6` rolling inverted and diving steeply — direct visual match to the escape-dive beat, with explicit `"US training film"` label. 4 edges verified clean (`0.0–5.3 s` sampled every `0.8 s`). |
| 6 | **`s103`** | `10:54.50–10:59.92` | `5.417` | `C05 @ 4.761`, `""` | **`N12`**, `still`, `""` *(under-cap archive still swap)* | *"In 1936 and 1937, the Army's own history says, the P-39 and the P-40 were designed for coastal defence..."* Crisp cropped P-39 still `N12` (already verified clean on all 4 edges in `EDGE_CHECK_REST_J7138_v01.md` and `J7456`; `N12` uses `2 -> 3/4`, `361.0 s` gap from `s050`, unlabelled). Drops `C05` to `2` uses (`s011`, `s046`). |
| 7 | **`s107`** | `11:26.00–11:31.00` | `5.000` | `C14 @ 6.00`, `""` | **`C14 @ 6.80`**, `""` *(offset shift only)* | *"A plane that lost its power above 12,000 feet was always starting from below."* Crisp pair of P-39s banking over clouds (`src [6.800, 11.800]`, `0.217 s` clear of `s057 [0.000, 6.583]`, `0.087 s` tail room). 4 edges verified clean. |

### Post-Repair Automated Verification (Simulated on `v09` Shotlist & Exact Source Frames)
- **Strict per-second AND per-source-frame coverage depth across all 14 clips:**
  - `C01`: max depth `2` (`3` uses)
  - `C03`: max depth `2`, **`0` source frames `>2`** (`s006 [0..150]`, `s115 [0..106]`, `s094 [135..244]`; `28`-frame gap between `s115` and `s094`)
  - `C04`: max depth `2`, **`0` source frames `>2`** (`s071 [0..118]`, `s002 [119..201]`, `s052 [10..162]`, `s105 [166..332]`)
  - `C05`: max depth `2`, **`0` source frames `>2`** (`2` uses: `s011 [46..171]`, `s046 [46..169]`)
  - `C06`: max depth `2`, **`0` source frames `>2`** (`s003 [0..85]`, `s061 [114..208]`, `s075 [0..212]`; `28`-frame gap between `s003` and `s061`)
  - `C07`, `C09`, `C10`, `C15`, `C16`: unchanged, max depth `2` (`2` uses each)
  - `C11`: max depth `2`, **`0` source frames `>2`** (`s012 [22..108]`, `s066 [0..103]`, `s024`/`s042 [118..223]`)
  - `C12`: max depth `2`, **`0` source frames `>2`** (`s019 [0..112]`, `s049 [130..259]`, `s113 [0..140]`)
  - `C13`: max depth `1`, **`0` source frames `>2`** (`1` use: `s072 [0..125]`)
  - `C14`: max depth `2`, **`0` source frames `>2`** (`s018 [22..133]`, `s036 [142..273]`, `s057 [0..155]`, `s107 [162..280]`)
- **Existing `repeat_audit_j7138.py` verbatim:** `PASS 0 problems` (all keys `<= 4` uses, `N3+3 <= 4`, `10 <= 2`, all gaps `>= 60 s`, no first-30-s asset before `5:00`, zero consecutive repeats, zero repeated ordered pairs).
- **Archive & motion shares:**
  - Moving archive: **`37 / 123` picture changes (`30.1%`, passes 29 Dec `>= 25%` aim)** and **`23.4%`** screen time (down `0.7 pp` from `v08` solely from `s103 -> N12`).
  - Total archive share: **`86.4%`** (unchanged from `v08`, well above 50%/67% Rule 1 target).
- **Opening & First Look:** Frames `0..1283` (`0:00.0–0:53.5`) are 100% untouched (`subjectSeen: 0`, `subjectNamed: 0`).
- **Tooling fix required in `v09` assembly:** Update `shotlist_v11` and `repeat_audit_j7138.py` (or the `v11` repeat audit) to assert **strict coverage depth `<= 2` across ALL clips using rendered `source_offset_s` (after `2/24 s` tail clamp)** — never waiving via pairwise `>50%` overlap.

---

## 4. Chief Handoff & Ready-to-Route `v09` Assembly Spec

- **Status:** `v08` (`p39_mix_v08.mp4`), OWB PR `#2434`, and WW2 PR `#766` remain **HELD** (not merged; Ben watch not armed). Watch target remains **Tuesday 12 January** for **Saturday 16 January, 17:00 London**.
- **Scorecard:** `05_Analytics/scorecard/film_scores.json` (`WW2:024`) updated to `cut: "v08"` with the exact 7-shot `v09` repeat-interval fix items recorded in `fixes` (not cleared); `scripts/film_score.py` verified (`8/10 ready`, `opening=2 question=2 people=1 payoff=2 pictures=1`, `first look yes`).
- **Recommended Chief bounded decision:**
  1. Queue a zero-spend, picture-only **`assembly`** job (after Mini disk relief `J7459` clears, or on `--needs any` / MacBook since `studio-live` has all recuts and `v08`) applying the exact 7-shot repair list in §3 (`s019`, `s052`, `s061`, `s066`, `s072`, `s103`, `s107`) on top of `J7455` `v08` (`SHOTLIST_FULL_J7455_v10.json` → `v11`), reusing all 116 unchanged shots, copying `v07`/`v08` audio and captions byte-for-byte, enforcing strict `depth <= 2` on rendered `source_offset_s` across all clips, and writing `p39_mix_v09.mp4` + `SHA256SUMS` to NAS `04_Edit/J<id>_mix_v09/`.
  2. Queue a short independent 7-shot + byte-parity spot QA on `v09` (non-builder), then clear `fixes` and arm Ben's watch by **Tuesday 12 January**. GBP 0.
