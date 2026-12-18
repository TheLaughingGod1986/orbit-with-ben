# J6350: Independent 168 px thumbnail review and Chief pick — FOH 015 Higgins Boat (`FY9D-R2ORPo`)

**Reviewer / Role:** `gemini` — delegated Chief from `claude` for **J6350 ONLY** (J4146), and independent non-producer of `J6349` / PR `#2089` (both built by `claudecode`).  
**Date:** 2026-12-18 UTC  
**Governing ruling:** `jobs/reviews/J6345/CHIEF_RULING.md` (Rule 8 single-variable thumbnail swap, Option 1).  
**Spend / Live edits:** £0, 0 credits. No YouTube or Studio change in this job.

---

## Verdict: **KEEP — Pick D1 (`ww2_015_thumb_D1_wooden_boat_v01.jpg`, `WOODEN BOAT`)**

- **Picked NAS file:** `/Volumes/data/studio-live/ww2/02_Video-Projects/015_Higgins-Boat-LCVP-D-Day-Landing-Craft/10_Thumbnail/ww2_015_thumb_D1_wooden_boat_v01.jpg`
- **SHA-256:** `6b069d36683e06bd27fe33e5a4b7f65252ce5a63bad61515059900b5525daef7` (`166,152` bytes, `1280×720` RGB JPEG)
- **PR `#2089` (`j6349-foh015-thumbs`, exact head `9bded01f54936bf42a69546b88f0aef0919f5454`):** **KEEP, merged locally** under the studio role identity via `safe_merge.py --push` as `7bd0f813caca2f2a2ae2a1977a2176e388542aa3` (0 personal metadata matches, 0 unapproved identities; 13/13 local `test_no_private_network.py` + `test_email_ratchet.py` tests PASS; empty GitHub rollup excepted because all OWB workflows ignore `jobs/**`).

---

## 1. Asset integrity and deterministic reproduction

- Re-hashed all NAS `10_Thumbnail/` files and the archive master directly:
  - Source master `03_Picture/archive_raw/23_LoC-fsa-8b04645.tif`: `124ace1f7382c5de78bc0a41c9f94ac8ab34a54a97464f9d0651bb785eba5b18` (matches `build.py` and `BUILD.md`).
  - **D1** (`ww2_015_thumb_D1_wooden_boat_v01.jpg`): `6b069d36683e06bd27fe33e5a4b7f65252ce5a63bad61515059900b5525daef7` (166,152 B).
  - **D2** (`ww2_015_thumb_D2_nowords_v01.jpg`): `a511f477ebf9214ff1027a57755b59acb725816ea4d96be7c0d018ef61a0fd6a` (151,522 B).
  - Live **C** (`ww2_015_thumb_C_one_ramp_v01.jpg`): `aeb117306635000945cbc81a03c2ac0ccd622ee9e549622b899ede65d0657714` (untouched; matches `SHA256SUMS_J4281.txt`).
  - Reference **B** (`ww2_015_thumb_B_plywood_hull_v01.jpg`): `ee11483b08fd041e373ca7535941793b58ac5e5319ea7c56d8a7a6ed35d0ccdd` (untouched; matches `SHA256SUMS_J4281.txt`).
- Re-ran `jobs/reviews/J6349/build.py` independently against the NAS source TIFF: reproduced both D1 and D2 **bit-for-bit** (exact SHA-256 and byte-size match).
- **Minor record note (non-blocking):** `BUILD.md` mentions two `.jpg` preview sheets, which `.gitignore` (`**/*.jpg`) excluded from PR `#2089` so commit `9bded01f54` tracks only `BUILD.md` and `build.py` (media binaries stay off git). Fresh `thumb_preview.py` sheets and a 168×94 light/dark YouTube duration-badge comparison were generated and inspected directly from the exact NAS JPEGs.

---

## 2. Visual 168×94 inspection and Rule 2 check

Direct visual inspection via image file reads of full-size and 168×94 renders for **D1**, **D2**, live **C (`ONE RAMP`)**, and reference **B (`PLYWOOD HULL`)**, including a 168×94 mockup with a `22:22` duration badge on both YouTube light (`#f5f5f5`) and dark (`#0f0f0f`) feed backgrounds:

| Check | D1 (`WOODEN BOAT`) | D2 (No words) | Live C (`ONE RAMP`) |
|---|---|---|---|
| **168×94 boat read** | **PASS — unmistakable bow-on boat at speed** throwing bright twin white sheets of spray against open sky/riverbanks. | **PASS — unmistakable boat**, but unframed blown-out white sky bleeds into light-mode feed backgrounds. | **Weak** — reads as a dark, cluttered interior with tiny figures and a red arrow on a grey deck (J6344). |
| **Rule 2: one real archive photo** | **PASS** — LoC FSA/OWI `fsa.8b04645` (Howard R. Hollem, US OWI, Jul 1942, US federal public domain), fills 81.1% of frame below the 136 px band. | **PASS** — same photo, full bleed. | Same photo rule, dark interior (`26-G-2343`). |
| **Rule 2: bright, normal grade** | **PASS** — gamma 0.80 lift opens steel ramp plate/bracing detail; photo mean luma ~159/255 below band; `thumb_preview.py --house hos` **PASS (near-black 28% ≤ 30%)**. | **PASS** — photo mean luma 177.1/255; `--house hos` **PASS (near-black 12% ≤ 30%)**. | **FAIL near-black (40% > 30%)**. |
| **Rule 2: 0–3 words on solid dark band, ≤1 arrow** | **PASS** — 2 words (`WOODEN` yellow, `BOAT` white) on solid `(12,12,12)` 136 px band, 0 arrows. Crisp at 168×94. | **PASS** — 0 words, 0 arrows. | 2 words + 1 arrow. |
| **Text accuracy & ramp clearance** | **PASS** — `WOODEN BOAT` matches LoC caption (*"thirty-six-foot wooden ramp boat"*), avoids Arm B's `PLYWOOD HULL` steel-ramp inaccuracy, and does not repeat the title's key hook (*23,000 Plywood Hulls*). Band ends at `y=135`; ramp top begins at `y=192` (**56 px clear white sky gap** at 1280×720, ~7.3 px at 168×94; vs ~8 px on Arm B). | **PASS** (no text). | Accurate (`ONE RAMP`) but low-click dark framing. |
| **Duration badge clearance** | **PASS** — bottom-right badge zone sits over bright white outer bow spray (mean luma 237.6/255), completely clear of hull, ramp, and text. | **PASS** — same white bow spray corner. | Badge sits over dark helmet/gunwale corner. |
| **Rule 13 (ad safety)** | **PASS** — no insignia, no bodies, no graphic content. | **PASS**. | **PASS**. |

*Note on `thumb_preview.py` default saturation score:* Both D1 (`7.8`) and D2 (`0.0`) fail only the OWB colour-saturation floor (`< 100`), which does not apply to a monochrome archive photograph (live C also scores `7.4`). Under `--house hos` (near-black ≤ 30%), both D1 and D2 PASS while Arm B (39%) and live C (40%) FAIL.

---

## 3. Why D1 over D2

1. **Feed framing on both light and dark YouTube themes:** At 168×94 on light mode, D2's blown-out white upper third merges seamlessly into the white page background, erasing the top frame edge and leaving a floating dark shape with heavy dead space above it. On dark mode, D2 reads as a glaring monochrome white block (`0.0` saturation) with no visual hook. D1's solid dark top band cleanly frames the sky on light mode and integrates smoothly on dark mode.
2. **Instant curiosity contrast and channel consistency:** Yellow `WOODEN` + white `BOAT` is sharp and immediately legible at 168×94, supplies the sole warm colour accent on a B&W archive frame, and creates immediate click tension against the heavy, dark, riveted bow ramp directly below it. It also matches Field Order History's established dark-band visual grammar and avoids the lack-of-visual-guide penalty previously recorded on 015's no-text Arm A (`THUMBNAIL_SCORES_v01.md`: Arm A 60 vs Arm B 88).

---

## 4. Next step — `J6351` unlocked

`J6350` is marked **done** (`KEEP — pick D1`), unblocking `J6351` (`after: J6350`):

- **Target file for `J6351`:** `/Volumes/data/studio-live/ww2/02_Video-Projects/015_Higgins-Boat-LCVP-D-Day-Landing-Craft/10_Thumbnail/ww2_015_thumb_D1_wooden_boat_v01.jpg` (sha256 `6b069d36683e06bd27fe33e5a4b7f65252ce5a63bad61515059900b5525daef7`).
- **Scope (`J6345` + `J6351`):** Reload `FY9D-R2ORPo` in the FOH Studio browser first (Lesson 8 check for hand edits; confirm no Test & Compare is running). Upload **D1** as the single custom thumbnail (no Test & Compare). Leave title, description, chapters, captions, end screen, privacy, schedule, and cut untouched. Read back via Studio + Data API, record the exact UTC swap time in `ww2` `02_Video-Projects/015_*/status.json` and `05_Analytics/tests/BREAKOUT_TESTS_2026-12.md`, post one line on the studio thread, and queue the post-swap completed-Pacific-day read (starting `swap_date + 1d`, at 48 h or ~1,000 impressions).
- **Scope boundaries kept:** No other job's hold was touched (`J6354` and all unrelated holds remain intact). £0 spent.
