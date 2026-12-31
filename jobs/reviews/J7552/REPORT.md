# J7552: WW2 033 P-40 — 168 px Packaging Composition Check

Gemini (`gemini`, specialist worker; Codex is Chief), 31 December 2026. Worker build and visual review only — **no title or thumbnail lock, no script start, no high-resolution harvest, no narration, no upload, GBP 0**. Parked for Chief ruling.

## Inputs Checked

- `orbit-with-ben` `jobs/reviews/J7538/CHIEF_RULING_REPAIR.md` (OWB PR #2476, commit `5185446d8e`)
- `orbit-with-ben` `jobs/reviews/J7538/CHIEF_RULING_FINAL.md` (`main`)
- `ww2` PR #781 at exact head `143d99ae45bed7e737e8c6ead2bb551978b4d38f` (`TOPIC.md`, `03_Picture/ARCHIVE_PROVENANCE.md`, `01_Script/SOURCES.md`, `status.json`)
- Packaging direction under test (unlocked):
  - **Title:** `P-40 Warhawk: How One Squadron Kept Its Fighters` (`len() == 48` characters)
  - **Band:** `KEPT THEIR FIGHTERS` (`3` words, `19` characters)
- **Zero high-resolution harvest:** Strictly Wikimedia Commons low-resolution `500 px`-wide previews (returned by MediaWiki `iiurlwidth=480`; 36–58 KB each) were fetched solely for this 168 px composition check (metadata recorded in `previews_meta.json`).

## Direct Answers to the J7552 Questions

### 1. Does the band (`KEPT THEIR FIGHTERS`) read at 168 px?

- **YES — in condensed `Impact` (`145 px` in a `148 px` `#12171c` solid top band; `15.62 px` cap height at `168 × 94 px`, spanning `157 / 168 px` width; `KEPT` `#FFD600` yellow + `THEIR FIGHTERS` `#FFFFFF` white).**
  - Direct eyes-on inspection of the native `168 × 94` PNGs (`A1`, `A3`), the light comparison sheet (`PHONE_SHEET_J7552_168px_comparison.png`), and the simulated YouTube dark mobile feed (`MOBILE_FEED_J7552_168px_dark.png`) confirms all three words read immediately and cleanly at thumbnail size.
- **NO / WEAK — in wide `Arial Black` (`A2`, forced down to `93 px` by the 19-character width; `9.06 px` cap height at `168 × 94 px`).**
  - Because `KEPT THEIR FIGHTERS` is 19 characters long (vs 9 for `FOUR DAYS` or 11 for `LOCKED DIVE`), wide `Arial Black` shrinks to ~58% of `Impact`'s height, leaving excess dead dark strip above and below the text and weak mobile punch.
  - **Typography constraint if locked:** Condensed `Impact` (or equivalent bold condensed face, ~138–145 px in a 148–152 px band) is required for `"KEPT THEIR FIGHTERS"` to pass at 168 px.
- **Packaging-pair note for Chief (not altered or locked here):** On the dark mobile feed mockup, the 48-character title (`P-40 Warhawk: How One Squadron Kept Its Fighters`) sits immediately beside `KEPT THEIR FIGHTERS`, repeating two of the three title-tail words (`Kept` / `Fighters`). The band is legible at 168 px as specified; Chief may decide at lock time whether to keep `KEPT THEIR FIGHTERS` as directed or test a non-repeating 2–3 word band on the same Row #2 photo.

### 2. Is the picture a verified P-40 / 99th Fighter Squadron subject?

- **YES.** Auditing the 43-photo verified pool in `ww2` PR #781 (`143d99ae45`) shows **exactly three** non-context-only, non-Rule-13 rows that depict **both** the **99th Fighter Squadron** and a **Curtiss P-40**:
  1. **Row #2 — `NMUSAF 141208-F-DW547-012`** (`https://www.nationalmuseum.af.mil/Upcoming/Photos/igphoto/2000982130/`, Commons `File:Curtiss P-40L of 99th FS (USAAF) in North Africa 1943.jpg`, orig `1800×1254`, US Federal PD): **1st Lt. Charles B. Hall's 99th FS Curtiss P-40L Warhawk (`3★0`, tail `...95`) with two wing-root airmen in North Africa, 1943.** Proposal 1's named candidate.
  2. **Row #4 — `NARA 535763`** (`https://catalog.archives.gov/id/535763`, orig `3000×2067`, US Federal PD): 99th FS pilots in front of a P-40 fuselage after the 27 Jan 1944 Anzio engagements, Feb 1944.
  3. **Row #6 — `NARA 535548`** (`https://catalog.archives.gov/id/535548`, orig `3000×2378`, US Federal PD): 99th FS mechanics George Johnson and James C. Howard servicing an exposed P-40 inline engine, ca. Feb 1944.
- **168 × 94 visual comparison across all three verified P-40 / 99th rows:**
  - **`A1` (Row #2 `NMUSAF 141208-F-DW547-012`, full profile, `Impact 145 px`) — RECOMMENDED PRIMARY:**
    - Immediately recognizable at `168 × 94 px` as a WW2 Curtiss P-40 fighter (distinctive long nose, chin radiator, exhaust stubs, three-blade prop, canopy, large `3★0` fuselage insignia, plus two wing-root airmen) against bright desert sky and light sand (`mean luma 165.7`, `near-black 14.3%` — bright/normal archive grade, ≥60% single-subject fill).
    - **Oversized duration badge (`24:30`, `25% W × 21% H`, bottom-right):** Covers only the right landing-gear tire and pale desert ground; propeller, nose, chin intake, exhausts, cockpit, airmen, and `3★0` remain 100% unobstructed.
    - **Native headroom for future full-res build:** Uses full `1,800 px` original width (`1.41×` over `1,280 px` output; projected crop `0, 276, 1800, 1081`, `1800×805` -> `1280×572`, zero upscaling).
  - **`A3` (Row #2 tight close-crop, `Impact 145 px`) — VIABLE CLOSER ALTERNATIVE:**
    - Enlarges fuselage, `3★0`, and wing-root airmen by ~14% and trims the original print's half-clipped tail edge (`...95`) on the left while keeping identical badge clearance. Projected original crop width is `1,584 px` (`1.24×` over `1,280 px` output, still zero upscaling, though slightly narrower than `A1`'s full `1,800 px` silhouette).
  - **`B` (Row #4 `NARA 535763` Anzio pilots + P-40 fuselage) — WEAK AT 168 px:**
    - Seven foreground figures break into small low-contrast shapes at `168 px`, occluding the P-40 behind them so the frame reads as "group of airmen", not unmistakably "P-40 Warhawk". The bottom-right sitting pilot is heavily clipped by the `24:30` badge.
  - **`C` (Row #6 `NARA 535548` mechanics on P-40 engine) — WEAK AS PRIMARY AT 168 px:**
    - Strong human-and-machine contrast, but at `168 px` the open cowling is not unmistakably a P-40 Warhawk, the `2.24:1` strip under the top band clips the propeller spinner top and lower mechanic, and the `24:30` badge overlaps the right mechanic's lower torso. Suitable as mid-film hero still or future Test & Compare spare only, not the single launch cover.

### 3. Is any context-only or Rule 13 frame used?

- **NO.**
  - **Context-only frames used:** `0`. Every tested composition (`A1`, `A2`, `A3`, `B`, `C`) uses a confirmed 99th FS + P-40 row (`#2`, `#4`, or `#6`). None of the `CONTEXT ONLY` rows in `ARCHIVE_PROVENANCE.md` (`#3 NARA 535964`, `#7 NARA 535836` AT-6A, `#8 USAF 020903-O-9999B-098` Class 42-I, `#14 NARA 204945820`, `#17–#29`, `#31–#32`, `#35–#42`) were used.
  - **Rule 13 frames or elements used:** `0`. Row `#14` (`NARA 204945820`, captured Bf 109G with visible tail swastika) is strictly excluded. Direct visual inspection of all three 500 px previews and all rendered 168 px / 1280 px proofs confirms zero Nazi/Axis insignia, zero bodies/gore, and zero shock words in title or band.

## Evidence & Artifacts (Media Kept Outside Git)

- **NAS review directory (SHA-256 verified):** `/Volumes/data/studio-live/ww2/02_Video-Projects/033_P-40-Desert-Fighter/08_Thumbs/J7552_preview_check/`
  - `previews_480px/`: 3 Wikimedia Commons `500 px` low-res previews (`row02_nmusaf_hall_p40l_preview.jpg`, `row04_nara_535763_anzio_pilots_preview.jpg`, `row06_nara_535548_mechanics_p40_preview.jpg`) + `previews_meta.json`. Zero full-resolution files harvested.
  - `compositions/`: 5 preview-sourced `1280×720` proofs, 10 native `168×94` PNGs (clean + `24:30` badge), `PHONE_SHEET_J7552_168px_comparison.png`, `MOBILE_FEED_J7552_168px_dark.png`, `MANIFEST_J7552_preview_check.json`, and `SHA256SUMS.txt` (`shasum -a 256 -c` PASS).
- **Tracked git records (text/JSON only):** `jobs/reviews/J7552/REPORT.md`, `jobs/reviews/J7552/MANIFEST_J7552_preview_check.json`, `jobs/reviews/J7552/previews_meta.json`.

## Recommendation to Chief (Parked — Not Locked)

- **Composition check verdict: VIABLE FOR LOCK on `A1` (Row #2 `NMUSAF 141208-F-DW547-012` full P-40L profile + condensed `Impact` `KEPT THEIR FIGHTERS` band), with `A3` (tighter Row #2 crop) as close-crop variant.**
- **Do not use wide `Arial Black`** for the 19-character band (drops to `9.06 px` cap height at `168 px`).
- **Remaining Chief decisions:** (1) whether to lock Proposal 1 (`P-40 Warhawk: How One Squadron Kept Its Fighters`, 48 chars) and `KEPT THEIR FIGHTERS` in condensed `Impact` on Row #2 (`A1` vs `A3`) or adjust the band to avoid repeating `Kept`/`Fighters` from the title; (2) merge/accept `ww2` PR #781 (`143d99ae45`) and authorise full-resolution harvest + script start only after Chief lock.
- Nothing locked, merged, harvested at full resolution, scripted, voiced, or uploaded. GBP 0.
