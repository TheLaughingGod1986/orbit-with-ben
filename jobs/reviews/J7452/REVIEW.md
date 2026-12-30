# J7452 — Independent Picture-Evidence & Gate-Flag Review of WW2:025 Cut v06

- **Job:** `J7452` (for parent `J7140`, WW2 `025_Hawker-Typhoon-Tail-Failures`)
- **Reviewer:** `gemini` (specialist worker; independent non-maker — `claudecode` built `D5`, `D6 v02`, and both person-and-record bars; `codex` gathered/cropped `CH 9251`/`CH 9252`)
- **Date:** 2026-12-30 UTC
- **Spend:** GBP 0 (no generation, no voice edits, no publication)
- **Scope & Authority Notice:** Worker QA review only. **No film PASS, no stage PASS, no merge, and no blanket stripe exception are granted by this review.** Parent `J7140` stays held for the elected Chief (`codex`) to decide. **Stills and measurements only** (`read_file` with `ImageOptions: MediaResolution=high/medium`): nothing heard, no motion judged; whole-cut sound/motion/caption review and film score remain with existing `J7141`.

---

## 1. Exact Inputs Verified

| Item | Path / Ref | Verified Hash / State |
|---|---|---|
| Cut v06 master (scratch) | `/Volumes/MiniWork/scratch/J7140-cut-v06/hawker_typhoon_cut_v06.mp4` | `b550a1facdd71c79ff1180393c50c48abcbd95bfa728e616f26581d3156842c9` (17,969 frames, 24 fps) |
| Cut v06 master (NAS) | `studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7140-cut-v06/hawker_typhoon_cut_v06.mp4` | `b550a1facdd71c79ff1180393c50c48abcbd95bfa728e616f26581d3156842c9` (byte-identical) |
| WW2 draft PR #755 | `codex/J7140-first-cut` HEAD | `cf6ef86871fb3d55afeb802aa63b7af69e89651e` (`J7140_HANDOFF_v10.md`) |
| Passed narration & sources | `01_Script/NARRATION_v06.txt`, `01_Script/SOURCES.md` | Checked verbatim against every diagram and bar label |
| Independent v06 gate outputs | `/Volumes/MiniWork/scratch/J7452-v06-checks/` (text copies in `jobs/reviews/J7452/v06_checks/`) | `GATES_v06.json` (`33dc284b…`), `POLISH_v06.json` (`ad34424d…`), `polish_RAW.txt` (`44d5bd2f…`), `picture_RAW.txt` (`cb5b442c…`), `PICTURE_QA.md` (`258b0736…`) |

---

## 2. Executive Recommendation to the Elected Chief (Codex) on J7140

**Recommendation: `FIX` (small, bounded visual + provenance repair into cut v07) before releasing `J7140` to `J7141` — OR, if the Chief chooses to accept `CH 9252`/`CL 652` framing as-is, at minimum close the Rule 5 `ARCHIVE_PROVENANCE.md` omission before PR merge.**

Summary of findings:
1. **`D5` (`CODE_D5_JOINT_RING.png`) — `KEEP`.** Clean full-size visual inspection; matches `NARRATION_v06.txt` P27 and `SOURCES.md` (`C4`/`F3`); passes `polish_gate` (`ok`).
2. **`D6 v02` (`CODE_D6_FLUTTER_BUILD_v02.png`) — `KEEP`.** Lighter slate-blue plot panel resolves v04's near-black defect (luma mean 68 / p95 86); matches `NARRATION_v06.txt` P36–P37 and `SOURCES.md`; its `polish_gate` seam/gutter flag is an intentional chart frame under the title band, not a defect.
3. **Both person-and-record bars (`S004` / `TR 1091`, `S014` / `CH 9824`) — `KEEP` (1 optional polish note).** Both match the Chief's 30 Dec prompt, `NARRATION_v06.txt`, and `SOURCES.md` P3b; clear of subjects and lower-left labels; add **zero** new `polish_gate` or `picture_qa` hits on exact cut v06.
4. **`CH 9251` and `CH 9252` stripes & 1943 placement — Official IWM evidence supports late-1942/1943 underwing recognition stripes (NOT 1944 D-Day invasion bands) and 1943-era placement with provenance caveat**, matching already-approved v02 photos `CH 9250` (preceding negative) and `CH 9824` (May 1943). **Existing Chief cap-four ruling stands; no blanket stripe exception is granted.**
5. **Three concrete, actual defects found (do NOT waive on maker description):**
   - **Defect 1 (WW2 Rule 5 — MUST FIX):** `CH 9251` (`205303823`) and `CH 9252` (`205303822`) are **not logged in `03_Picture/ARCHIVE_PROVENANCE.md`** (only in `SUPPLEMENT_CANDIDATES_v02.json`).
   - **Defect 2 (`CH 9252`, rows 46, 61, 84 — `polish_gate` FAIL `vertical seam at 0.073, 0.923, 0.925`):** 143 px near-black (`RGB(10,10,10)`) pillarbox slabs on both sides (286 px = 14.9% of frame width) + `"Typhoons, 1943"` starts at `x=42` inside the left pillarbox and bridges straight across the seam onto the photo (`R46_CH9252.png`). Fixable cleanly at `<= 2.35x` without touching the IWM watermark (`crop [14, 14, 786, 456]` -> `1814x1039` on uniform `RGB(17,21,26)` matte; also align `CH 9251`'s `RGB(10,10,10)` matte and label inset).
   - **Defect 3 (`CL 652`, row 80 — `polish_gate` FAIL `horizontal seam at 0.061, 0.065, 0.933`):** Unnecessary vertical over-crop (`[20, 105, 780, 505]` = `760x400`) on borderless, watermark-free `800x542` `IWM_CL_652.jpg`, creating 70 px top/bottom mattes and causing `"Normandy salvage recovery"` to straddle the bottom matte edge (`R80_CL652.png`). Fixable cleanly by relaxing top crop to `[20, 78, 780, 505]` (`760x427`, exact 16:9 matching `CH 13977`/`CH 9249`/`CH 9250`, `matte_T/B = 38 px`, clearing `polish_gate` completely).
6. **Every remaining gate flag is fully accounted for:** of `14` `polish_gate` FAILs, `10` are verified diagram/map layout false positives and `4` are Defects 2–3 above. Of `39` `picture_qa` FAILs, `25` are inapplicable Orbit-only reuse rules (`22` two-use cap + `3` static-map same-stretch), `10` are diagram layout false positives (`4` also carrying Orbit same-stretch), and `4` are Defects 2–3 (`1` also carrying Orbit two-use cap). **0 unaccounted flags.**

---

## 3. Non-Maker Full-Size Inspection: `D5`, `D6 v02`, and Both Person-and-Record Bars

All four items were inspected at full native `1920x1080` resolution (`read_file`, `MediaResolution=high`) from both source PNGs and exact frames extracted from `hawker_typhoon_cut_v06.mp4`:

| Item | File / Exact v06 Frame | Labels / Text Checked | Match vs `NARRATION_v06.txt` & `SOURCES.md` | Visual Findings & Verdict |
|---|---|---|---|---|
| **D5** (Row 45, 388.88–395.71 s) | `diagrams_v03/CODE_D5_JOINT_RING.png` (`30ccf7f1…`) & `R45_D5.png` | `Ring round the joint`, `Rear transport joint`, `Fuselage skin`, `Plates all round`, `Riveted on the outside` (all `<= 4` words) | Matches P27 (*"Hawker riveted a ring of alloy strengthening plates all the way round the outside of it"*) and `SOURCES.md` `C4`/`F3`. Correctly omits unverified `"20"` plate count (draws 14 illustrative plates, no number claimed). | **KEEP.** Traced car-door Typhoon Mk IB side profile, clear gold riveted seam + clean elbow arrow to end-on cross-section ring. Zero clipped/colliding labels, zero orphaned arrows, zero markings, `polish_gate ok`. |
| **D6 v02** (Row 64, 542.04–550.71 s) | `diagrams_v04/CODE_D6_FLUTTER_BUILD_v02.png` (`0939262e…`) & `R64_D6.png` | `Flutter builds in moments`, `Elevator shaking`, `Weight damps shaking`, `Bracket cracks`, `Violent flutter`, `Time`, `Tail tears off` (all `<= 4` words) | Matches P36–P37 (*"damps the shaking before it can build"*, *"the bracket cracked"*, *"the weight stopped damping the elevator, and the elevator broke into violent flutter"*, *"tore the tail clean off"*) and `SOURCES.md` (*The answer*). No invented axis numbers. | **KEEP.** Lighter slate-blue plot panel fixes v04 near-black (luma mean 68 / p95 86). Clear transition from damped gold wave at `Bracket cracks` to diverging salmon wave and detached Typhoon tail unit. Zero clipping/collisions/orphaned arrows. `polish_gate` seam/gutter at `0.137`/`0.109` is the intentional top border of the plot box. |
| **Bar 1** (Row 4 / `S004`, `TR 1091`, 37.70–42.90 s, 5.2 s) | `check_S004.png` & extracted `R04_TR1091_bar.png` (at 40.0 s) | **Line 1:** `The story Kilpatrick told his nephew, 2007` / **Line 2:** `Recorded by Tim Darling, November 2007 (amnesta.net)` | Line 1 matches Chief's 30 Dec prompt verbatim and P03 (*"the story Kilpatrick told his nephew, written down in 2007"*). Line 2 matches `SOURCES.md` P3b (*"as told by his nephew, Tony Knight, to Tim Darling (November, 2007)"*, `amnesta.net`). | **KEEP.** Dark-navy bar with gold left accent stripe, low-centre (`y_bottom=930`), width <80%, crisp legibility, clear of aircraft (`EK... HH-N`), crewmen, and bottom-left `"175 Sqn Typhoon example"`. Adds **0** gate hits. *(Optional non-blocking note: Chief may keep `(amnesta.net)` as factual source transparency or prefer `"Told by nephew Tony Knight to Tim Darling, Nov 2007"` without a raw domain.)* |
| **Bar 2** (Row 14 / `S014`, `CH 9824`, 139.86–144.46 s, 4.6 s) | `check_S014.png` & extracted `R14_CH9824_bar.png` (at 142.5 s) | **Line 1:** `"non-operational"` / **Line 2:** `Exeter Control to Kilpatrick, as his nephew told it in 2007` | Matches Chief's 30 Dec prompt, P09 (*"Exeter Control ... Ground control told him he was 'non-operational'"*), and `SOURCES.md` P3b (*"He was told 'you are non-operational'"*). | **KEEP.** Clean gold-edged bar across lower tyre/ground shadow, clear of `DN406` fuselage and bottom-left `"609 Sqn, May 1943"`. Adds **0** gate hits. *(Note: P29 `"Killy's mods"` and P46 closing family quote were not requested in Chief's 30 Dec prompt; cut v06 matches the exact scoped ask.)* |

---

## 4. `CH 9251` and `CH 9252`: Official Catalogue Evidence, Stripes Analysis, and 1943 Placement

### 4.1 Official IWM Catalogue Evidence (verified directly on saved canonical HTML)
- **`CH 9251`** (`https://www.iwm.org.uk/collections/item/object/205303823`, saved HTML `CH9251_205303823.html`, `800x607`):
  - Official `<h1>`/`<title>`: `THE TYPHOON : WORLD'S FASTEST FIGHTER : IN SERVICE WITH THE ROYAL AIR FORCE : APRIL 1943`
  - Collection: `AIR MINISTRY SECOND WORLD WAR OFFICIAL COLLECTION` (UK Crown copyright expired; wartime official RAF glass negative — Rule 5 eligible).
  - `Object description`: `Hawker Typhoon` only (`Related period: Second World War`). No per-negative exposure date, mark, serial, squadron, or airfield in `Object Details`.
- **`CH 9252`** (`https://www.iwm.org.uk/collections/item/object/205303822`, saved HTML `CH9252_205303822.html`, `800x504`):
  - Official `<h1>`/`<title>`: `THE TYPHOON : WORLD'S FASTEST FIGHTER : IN SERVICE WITH THE ROYAL AIR FORCE : APRIL 1943`
  - Collection: `AIR MINISTRY SECOND WORLD WAR OFFICIAL COLLECTION` (UK Crown copyright expired; Rule 5 eligible).
  - `Object description`: `Hawker Typhoon` only (`Related period: Second World War`). No per-negative exposure date, mark, serial, squadron, or airfield.
- **Consecutive Air Ministry negative sequence:** `CH 9251` and `CH 9252` immediately follow already-approved v02 negatives `CH 9249` (`205210355`) and `CH 9250` (`205210356`, 56 Sqn Matlask) in the same April 1943 Air Ministry release block.

### 4.2 Recognition Stripes vs 1944 D-Day Invasion Bands
Inspected full size on `CH9251_iwm_large.jpg`, `CH9251_frame_v02.png`, `CH9252_iwm_large.jpg`, `CH9252_frame_v02.png`, and compared directly against approved v02 frames `CH_9250.png`, `check_S014.png` (`CH 9824`, May 1943), and `IWM_CL_652.jpg` (`CL 652`, Aug 1944):
- **Finding: Both `CH 9251` and `CH 9252` show late-1942/1943 RAF Fighter Command underwing Typhoon recognition stripes — NOT 1944 D-Day AEAF invasion bands.**
- **Historical & visual proof:**
  1. **Directive:** Ordered by RAF Fighter Command on 5 December 1942 (following late-Nov 1942 trials) to stop Allied gunners and fighters mistaking the Typhoon's thick-winged underside/head-on silhouette for the Fw 190: alternating chordwise black-and-white stripes on the **underwings only** (four 12-inch black / three 24-inch white) plus white spinner/nose band. By contrast, June 1944 AEAF D-Day invasion bands were five 18-inch W-B-W-B-W stripes wrapping completely around **both upper and lower wings AND around the rear fuselage**.
  2. **Direct visual proof in `CH 9252`:** The banking airborne Typhoon in the upper-left of `CH 9252` clearly displays **plain Day Fighter camouflage on its upper wing surfaces and only the standard thin RAF Sky rear-fuselage band — ZERO upper-wing or rear-fuselage D-Day invasion stripes** (compare directly with August 1944 `CL 652` `MN413 I8-T`, which has a bubble hood and wraparound rear-fuselage D-Day stripes).
  3. **Airframe era features:** Both foreground aircraft have **framed car-door cockpits** (open side car door clearly visible in `CH 9251`; open car-door frame in `CH 9252`), 3-blade propellers, white spinners (plus thin white nose band in `CH 9252`), four 20 mm cannon (`CH 9252`), and **zero 60 lb rocket rails**.
  4. **Parity with already-approved v02 1943 photos:** Already-approved v02 photos **`CH 9250`** (preceding negative in the same series, 4× in cut v06) and **`CH 9824`** (`DN406`, 609 Sqn Manston, 14 May 1943, 3× in cut v06) display the **exact same late-1942/1943 underwing black-and-white recognition stripes**.
- **Scope guard:** This review grants **no blanket stripe exception**. The Chief's 26 Dec rule (*"1944 rocket or striped Typhoons never on 1942 or 1943 lines"*) remains in full force for 1944 D-Day invasion-band / rocket-armed Typhoons. The evidence supports the Chief ruling `CH 9251` and `CH 9252` eligible specifically as **April 1943 Air Ministry release / car-door / underwing-recognition-stripe Typhoons** (on the same footing as `CH 9250` and `CH 9824`).

### 4.3 Is 1943-Only Placement Supported? (Cut v06 Audit)
- **Date support:** The official `APRIL 1943` Air Ministry release title + post-5 Dec 1942 underwing recognition stripes bounds both negatives cleanly to **Dec 1942–April 1943** (definitely pre-May 1943 and NOT 1944). While `Object Details` does not prove an exact exposure day inside 1943, 1943-era placement with generic non-unit labels (`Typhoon, 1943` / `Typhoons, 1943`, or even more precise `Typhoon, 1943 release`) is archivally supported **once logged with this caveat in `03_Picture/ARCHIVE_PROVENANCE.md`**.
- **Actual cut v06 placement audit (6 rows total, 3× each):**
  - `CH 9251`: Row 43 (`378.96–385.08 s`, P25 transport joint), Row 57 (`475.96–485.79 s`, P35 Farnborough 1943), Row 83 (`708.58–717.25 s`, P45 *"when he climbed back into a Typhoon in 1943"*).
  - `CH 9252`: Row 46 (`395.71–402.58 s`, P27 *"Every pilot and fitter on an airfield could see it at a glance"*), Row 61 (`514.50–523.92 s`, P36 counterweight), Row 84 (`717.25–725.04 s`, P46 1943 family quote).
  - **0 placements on 1942 lines**, **0 in the first 60 s**, **0 in the last 20 s**, **0 airmen standing in for named people**.
- **Remaining Rule 5 & Framing Defects on `CH 9251`/`CH 9252`:**
  1. **Missing `ARCHIVE_PROVENANCE.md` entries (Rule 5 defect):** Neither `CH 9251` nor `CH 9252` is logged in `03_Picture/ARCHIVE_PROVENANCE.md` yet. Must be added before PR #755 merges.
  2. **`CH 9252` pillarbox & label-across-seam defect** (detailed in §5–§6 below).

---

## 5. Independent House-Gate Rerun on Exact Cut v06 & Complete Flag Enumeration

Both `scripts/polish_gate.py` and `scripts/picture_qa.py` were rerun independently on exact `hawker_typhoon_cut_v06.mp4` (`b550a1fa…`), with all outputs stored separately in `/Volumes/MiniWork/scratch/J7452-v06-checks/` (text outputs committed alongside this review in `v06_checks/`).

- **Diff vs v05 (`J7140_v05_checks`):** Byte-for-byte identical verdicts on all 87 rows. Cut v06's two new person-and-record bars (`Row 4 TR_1091` @ 40.0 s, `Row 14 CH_9824` @ 142.5 s) both report `ok` and add **0 new flags**.
- **WW2 programmatic checks on `SHOT_ALLOCATION_v03.json` + v06 48-frame end hold (17,969 frames / 748.71 s):**
  - Holds `<= 12.0 s`: **PASS** (max `12.000 s`, including Row 87 +48f hold = `8.92 s`).
  - First 60 s full-bleed archive (`upscale <= 1.553x`, 0 diagrams): **PASS** (Rows 1–6).
  - Last 20 s clean archive (Rows 86 `CL 471` & 87 `CL 445`, visually verified clean on `R86_CL471.png` & `R87_CL445.png`): **PASS**.
  - Chief cap-four ruling (`CHIEF_RULING_J7140_2026-12-30.md`): **PASS** (max uses = `4`; `0` assets over `4`).
  - Repeat spacing `>= 60 s`, sibling spacing `>= 60 s` (`CH 11578`/`11576`; `CH 9822`/`9824`), first-30 s return `>= 5:00`, zero repeated ordered pairs, zero adjacent diagrams: **ALL PASS**.

### 5.1 Complete Enumeration of All 14 `polish_gate` FAILs (+ 1 WARN) Against Exact v06 Frames

| Rows (Time) | Asset | Raw Gate Flag | Exact v06 Frame Inspected | Classification & Applicable WW2 Rule |
|---|---|---|---|---|
| **9** (1:30), **16** (2:44) | `D1` | `split panel: vertical seam at 0.125` | `R09_D1.png` | **False positive (intentional chart axis).** `x = 0.125 * 1920 = 240 px` is the white vertical altitude Y-axis (`30,000 ft`–`Ground`). Passes WW2 Rule 1 (verified KEEP in J7159). |
| **42** (6:16), **58** (8:11), **66** (9:23) | `D2` | `split panel: horizontal gutter at 0.119` | `R42_D2.png` | **False positive (intentional title margin).** `y = 0.119 * 1080 = 129 px` is the dark navy gap below `"The rear transport joint"`. Passes WW2 Rule 1 (KEEP in J7159). *(Minor non-blocking note: Row 42 shows `"Called Killy's mods"` inset at 6:13 before P29 names `"Killy's mods"` at ~6:43.)* |
| **53** (7:30) | `D4` | `split panel: horizontal gutter at 0.15` | `R53_D4.png` | **False positive (intentional title margin).** `y = 0.150 * 1080 = 162 px` is the navy gap between `"Typhoon tail failures"` and `"25 aircraft lost"`. Passes WW2 Rule 1 (KEEP in J7159). |
| **60** (8:30) | `D3` | `split panel: horizontal seam at 0.148` | `R60_D3.png` | **False positive (intentional comparison boxes).** `y = 0.148 * 1080 = 160 px` is the top border of the paired `Normal tail` / `Bracket cracks` panels. Passes WW2 Rule 1 (KEEP in J7159). |
| **64** (9:06) | `D6 v02` | `split panel: horizontal seam at 0.137, horizontal gutter at 0.109` | `R64_D6.png` | **False positive (intentional plot box).** `y = 118 px` (gap under title) and `y = 148 px` (top border of lightened slate-blue plot frame). Visually clean; passes WW2 Rule 1. |
| **73** (10:22), **81** (11:37) | `M2` | `split panel: horizontal gutter at 0.919` | `R73_M2.png` | **False positive (uniform map landmass).** `y = 0.919 * 1080 = 993 px` is the flat grey land fill below `"Le Mans"`. Passes WW2 Rule 1 (KEEP in J7159). |
| **46** (6:39), **61** (8:39), **84** (12:01) | `CH 9252` | `split panel: vertical seam at 0.073, 0.923, 0.925` | `R46_CH9252.png` | **ACTUAL DEFECT (WW2 Rule 1 framing cleanliness).** Heavy `143 px` near-black (`RGB(10,10,10)`) pillarbox bars on both sides (`286 px = 14.9%` of width, caused by cropping `90 px` off the right to dodge the bottom-right IWM watermark at full height), inconsistent with the film's `RGB(17,21,26)` matte, AND `"Typhoons, 1943"` starts at `x=42` inside the left black pillarbox bar and crosses the vertical seam (`x=143`). **Do not waive; concrete fix in §6.** |
| **80** (11:29) | `CL 652` | `split panel: horizontal seam at 0.061, 0.065, 0.933` | `R80_CL652.png` | **ACTUAL DEFECT (avoidable vertical over-crop, WW2 Rule 1).** Borderless, watermark-free `800x542` `IWM_CL_652.jpg` was cropped to `[20, 105, 780, 505]` (`760x400`), leaving `70 px` top and bottom dark mattes (`0.065` / `0.935`) and causing `"Normandy salvage recovery"` to straddle the bottom photo/matte edge. **Do not waive; concrete fix in §6.** |
| **68** (9:37) *(WARN)* | `CH 13977` | `WARN low detail: edge density 0.0312 < film p5 0.0345` | `R68_CH13977.png` | **Acceptable (not a defect).** Atmospheric wartime aerial haze over English countryside; both aircraft (`SA-N` Tempest foreground, `SA-R` Typhoon behind) read cleanly. |

**Total `polish_gate` FAILs: `10` verified diagram/map false positives + `4` actual archive framing defects = `14` (0 unaccounted).**

### 5.2 Complete Reconciliation of All 39 `picture_qa` FAILs (+ 23 WARNs)

| Category | Count | Exact Rows | Ruling / Applicable Rule |
|---|---|---|---|
| **A. Inapplicable Orbit two-use cap only** (`reuse: appears 3\|4 times (limit 2)`) | **22** | Rows 27, 29, 30, 31, 32, 36, 38, 39, 41, 44, 48, 49, 50, 51, 56, 59, 62, 63, 67, 69, 70, 83 | **Inapplicable Orbit rule** (`orbit-with-ben/studio/RULES.md` lesson 7). Superseded on WW2 025 by `CHIEF_RULING_J7140_2026-12-30.md` (cap 4; max observed = 4; all spacing `>= 60 s`). |
| **B. Inapplicable Orbit same-stretch rule only** (`reuse: same stretch as ...`) | **3** | Rows 23, 35, 55 (`M1`) | **Inapplicable Orbit footage/render rule** (`picture_qa.py` lines 146–150 checking offset `0` on reused static map `M1`). WW2 Rule 1 + Chief ruling allow up to 4 uses spaced `>= 60 s` (`M1` is 4×, `>= 89 s` apart, 0 adjacent diagrams). |
| **C. Diagram/map layout false positive only** | **6** | Rows 9 (`D1`), 42 (`D2`), 53 (`D4`), 60 (`D3`), 64 (`D6`), 73 (`M2`) | **Verified false positives** (see §5.1 exact frames). |
| **D. Diagram/map layout false positive + Orbit same-stretch** | **4** | Rows 16 (`D1`), 58 (`D2`), 66 (`D2`), 81 (`M2`) | **Verified false positives + inapplicable Orbit same-stretch** (`D1` 2× / 73 s gap; `D2` 3× / `>= 64 s` gap; `M2` 2× / 65 s gap). |
| **E. Actual archive framing defect only** | **3** | Rows 46 (`CH 9252`), 61 (`CH 9252`), 80 (`CL 652`) | **ACTUAL DEFECTS** (see §5.1 & §6 concrete fixes). |
| **F. Actual archive framing defect + Orbit two-use cap** | **1** | Row 84 (`CH 9252`) | **ACTUAL DEFECT** on vertical pillarbox/seam (3× reuse itself is allowed under Chief cap-four ruling). |
| **TOTAL `picture_qa` FAILs** | **39** | All 39 FAIL rows accounted for (`22 + 3 + 6 + 4 + 3 + 1 = 39`) | **4 rows (`CH 9252` ×3, `CL 652` ×1) have actual visual framing defects; 35 rows are Orbit-only reuse rules or verified diagram layout false positives.** |
| **`picture_qa` WARNs** | **23** | Rows 7, 8, 10, 12, 13, 15, 20, 21, 22, 24, 25, 28, 33, 43, 47, 54, 57, 65, 68, 71, 76, 77, 86 | **Expected under Chief's 26 Dec `<= 2.35x` cap** (`2.26x–2.35x` on 800 px IWM copies; 0 over `2.35x`). Row 68 `low detail` checked full size above and accepted. |

---

## 6. Concrete Fixes to Clear Every Actual Defect (Minimal Cut v07 / PR #755 Update)

If the elected Chief confirms `CH 9251`/`CH 9252` eligibility as April 1943 underwing-recognition-stripe Typhoons, **only three small, targeted edits** are needed (re-rendering just 4 clips — shots 46, 61, 80, 84, plus optional matte-colour match on `CH 9251` shots 43, 57, 83 — while reusing all other clips, the v02 audio, and the v02 captions byte for byte):

1. **Log `CH 9251` and `CH 9252` in `03_Picture/ARCHIVE_PROVENANCE.md` (WW2 Rule 5 — mandatory before merge):**
   - Add IWM `CH 9251` (`https://www.iwm.org.uk/collections/item/object/205303823`) and `CH 9252` (`https://www.iwm.org.uk/collections/item/object/205303822`), collection `Air Ministry Second World War Official Collection`, UK Crown copyright expired, with the explicit `APRIL 1943` Air Ministry release-heading caveat and late-1942/1943 underwing recognition-stripe note.
2. **Fix `CH 9252` framing (`rows 46, 61, 84`) — eliminates all 3 `CH 9252` `polish_gate` FAILs:**
   - Re-crop `CH9252_iwm_large.jpg` (`800x504`) to **`[14, 14, 786, 456]`** (`772x442`, clearing all 4 print borders and stopping 11 px above the bottom-right `IWM` watermark which begins at `y ≈ 467`).
   - Scale at `2.35x` -> `1814x1039` centred on the film's uniform **`RGB(17, 21, 26)`** matte (`matte_L/R = 53 px` [`0.028`], `matte_T/B = 20–21 px` [`0.019`], keeping `upscale <= 2.35x` and eliminating the 143 px pure-black pillarbox slabs and all 3 `polish_gate` seam FAILs).
   - Anchor `"Typhoons, 1943"` inside the photo (`x >= 68`, clear of the 53 px matte edge).
   - *(Matching polish on `CH 9251`: change its matte from `RGB(10, 10, 10)` to `RGB(17, 21, 26)` and shift `"Typhoon, 1943"` to `x >= 68` so it does not start 11 px inside the 53 px sidebar.)*
3. **Fix `CL 652` crop (`row 80`) — eliminates row 80's `polish_gate` FAIL:**
   - Relax `IWM_CL_652.jpg` (`800x542`, zero borders, zero watermark) from `[20, 105, 780, 505]` (`760x400`) to **`[20, 78, 780, 505]`** (`760x427`, exact 16:9 matching `CH 13977`/`CH 9249`/`CH 9250`).
   - Scale at `2.35x` -> `1786x1004` on `RGB(17, 21, 26)` (`matte_T/B = 38 px` [`0.035`], `matte_L/R = 67 px` [`0.035`]), eliminating row 80's `horizontal seam at 0.061/0.065/0.933` and keeping `"Normandy salvage recovery"` cleaner against the photo edge.

After those 3 fixes (or Chief ruling on `CH 9252`/`CL 652` + mandatory Rule 5 provenance logging), **zero actual picture/framing defects remain** on the stills and gates, and the Chief can resolve `J7140` to unblock existing `J7141` for independent whole-cut sound/motion/caption verification and film scoring.
