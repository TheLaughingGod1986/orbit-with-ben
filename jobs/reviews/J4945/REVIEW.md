# J4945 Read-Only Audit — OWB 034 Shorts 1–3 Burned Parent-Title Cards & Commons Attribution

- **Job:** `J4945` (read-only follow-up to `J4942`/`J4943`)
- **Worker:** `macbook-2` (MacBook worker; non-Chief audit report for elected Chief decision)
- **Date / UTC:** `2026-12-06` (`05:06Z–05:11Z` Studio CDP 9223 read-only checks; `05:08Z–05:09Z` NAS SHA-256 & frame checks)
- **Spend & mutations:** **£0**. Zero uploads, replacements, deletions, privacy/schedule changes, Buffer edits, `UPLOADS.json` edits, manifest edits, listing edits, or NAS writes. Rejected Short 4 (`short04_double_world`) untouched. Parent `jaAIgi5WuSM` title untouched.
- **Perception scope:** Still-frame visual inspection of `ffmpeg`-extracted frames from exact SHA-256-verified NAS masters and a still frame captured from YouTube Studio's uploaded preview player for `fpc_Z3RkN_U`. No audio listening or moving-video review claimed.

---

## Executive Summary (Defects Found)

**All three OWB 034 Shorts (Short 3 uploaded as `fpc_Z3RkN_U`, plus unuploaded Shorts 1 and 2) have TWO classes of confirmed defects:**

1. **Burned parent-title card mismatch on ALL THREE Shorts (4 burned cards total):**
   - **Live parent `jaAIgi5WuSM` listing title** (fresh Studio reload `2026-12-06T05:10:39Z`, matching `J4942` Data API `04:50Z`, `status.json`, and `PACKAGE_MANIFEST.json`):
     > **`Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`**
   - **Every audited Short burns the superseded pre-`J3115` title:**
     > **`Why Pluto's / Frozen Heart / Has Zero Craters`**
     - **Short 3 (`fpc_Z3RkN_U`, PRIORITY — uploaded Private, scheduled Mon 7 Dec 2026 11:30Z):** burned title card at `9.50–13.50 s` — **directly observed both in the uploaded YouTube Studio preview stream (`0:11 / 0:24`) AND in the exact NAS master (`sha256 1d742fb0...`)**. No end card. Listing description line 1 (live in Studio & manifest) also carries the old parent title (`J4294` already tracks updating description line 1, but `J4294` still cites stale 13 Dec / 23 Dec dates and cannot fix burned pixels).
     - **Short 1 (`034_short01_testA_opening_v02.mp4`, UNUPLOADED, PLANNED Fri 11 Dec 2026 11:30Z under `J3066`):** **TWO burned cards**, both with the old title — mid-film title card (`9.00–14.00 s`) **AND** end card (`35.10–36.50 s`: `Why Pluto's / Frozen Heart / Has Zero Craters / Full film on the channel`). Unuploaded manifest description line 1 also carries the old title with no parent URL.
     - **Short 2 (`034_short02_water_ice_mountains_v02.mp4`, UNUPLOADED, PLANNED Wed 13 Jan 2027 11:30Z under `J3065`):** burned title card at `9.50–13.50 s` with the old title. No end card. Unuploaded manifest description line 1 also carries the old title with no parent URL.

2. **Missing mandatory CC BY 2.0 Wikimedia Commons attribution on ALL THREE Shorts (including uploaded `fpc_Z3RkN_U` airing Mon 7 Dec 11:30Z):**
   - The two Lowell Observatory Commons photos flagged in `J4942`/`J4943` (`File:The Telescope that Discovered Pluto.jpg` — James Jones / Pretzelpaws, CC BY 2.0; `File:Abbot L. Lowell Astrograph - Flickr - brewbooks.jpg` — J. M. Sexton / brewbooks, CC BY-SA 2.0) are **NOT used** in Shorts 1, 2, or 3.
   - However, **ALL THREE Shorts actually use the Wikimedia Commons CC BY 2.0 video** `File:Video - Nasa’s New Horizons - Pluto Flyby 14 7 2015 (51718116305).webm` (**Andrea Luck** / NASA / JHUAPL / SwRI, **CC BY 2.0**, `https://creativecommons.org/licenses/by/2.0/`): Short 1 (`R01a`, `R03a`), Short 2 (`R05`), Short 3 (`R01`, `R09`).
   - **None of Shorts 1, 2, or 3's descriptions (including live `fpc_Z3RkN_U` in Studio) credit Andrea Luck, CC BY 2.0, the license URL, or modifications** (cropping to 9:16, trimming, colour-grading). The parent long `jaAIgi5WuSM` *does* credit Andrea Luck + CC BY 2.0; Shorts 1–3 dropped it.
   - Secondary public-domain credit hygiene omissions: Short 2 (`R07`) uses Commons Public Domain image `File:Sputnik Planum floating hills - unannotated.jpg` (NASA/JHUAPL/SwRI, omitted from `Image credits:`); Short 3 (`R05`) uses NASA Public Domain Apollo 11 Moon `as11-44-6667` (omitted from `Pictures:` / `Image credits:`).

---

## 1. Fresh Parent Listing Read (`jaAIgi5WuSM`) — Preserve Ben Edits

- **Method:** Authenticated Desktop YouTube Studio reload via CDP port `9223` (reusing the existing Studio tab `394F24A417FA6D5D957714C8C9DD28F9`, 0 tabs opened/closed, 0 edits, no login prompt). Note: `07_Content-Ops/.env` is not present on the MacBook, so this read is authenticated Studio CDP 9223 corroborating `J4942`'s Data API read (`2026-12-06 ~04:50Z`).
- **Read timestamps:** `2026-12-06T05:06:39Z` and `2026-12-06T05:10:39Z`.
- **Channel verified:** `UC_esArsDKd3GJvOkeO0DUog` (`Orbit With Ben`).
- **Live Studio title:** **`Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`** (58 chars) — exact match to `J4942` Data API (`04:50Z`), `status.json`, `11_Upload-Package/PACKAGE_MANIFEST.json`, and `UPLOADS.json`.
- **Live Studio description:** Byte-for-byte match to `11_Upload-Package/Descriptions/pluto_frozen_heart_long_description_v01.txt` (no unrecorded manual Ben Studio edits detected).
- **Other observed Studio fields:** Duration `10:47` (`646.954 s`), Visibility `Scheduled` (records `2026-12-06T18:00:00Z` per `J4749` & `2026-12-05.json` snapshot), `VIDEO_MADE_FOR_KIDS_NOT_MFK`, `VIDEO_HAS_ALTERED_CONTENT_YES`, thumbnail-only Test & Compare `T044` (`Ineligible` until air), no title test.
- **Guard preserved:** Never change `jaAIgi5WuSM`'s title to match old Short cards.

---

## 2. Exact Master Hashes, Manifests, Ben Approvals & Burned Title-Card Inspection

Every NAS file below was hashed independently (`shasum -a 256`) on `2026-12-06T05:08Z`, compared against immutable manifests/meta/upload results, and frame-extracted directly via `ffmpeg` (`read_file` visual verification — not inferred from builder constants).

| Short | YouTube Status | Exact Master File & Verified SHA-256 | Manifest / Meta / Record Hash Match | Existing Ben Approval | Burned Card(s) Visually Observed | Listing Desc Line 1 |
|---|---|---|---|---|---|---|
| **Short 3** (`short03_frozen_fossil` v01) **PRIORITY** | **UPLOADED Private** `fpc_Z3RkN_U` · Scheduled **Mon 7 Dec 2026 11:30Z** (`J4749`, Buffer mirrored 4 Dec) | `034_short03_frozen_fossil_v01.mp4` `1d742fb0c412d12214b199944ab836b4378a82dcb1076c0b40bcbafd5b942754` · Cover `f4192ee39783bbaef92273cafd1ccf3d5008dfbc896ce50768bc54ae648f4e84` | **100% match** across NAS, `PACKAGE_MANIFEST.json`, `*_meta.json`, `PACKAGE_UPLOAD_RESULT_2026-12-01T12-13-13-336Z.json`, `UPLOADS.json`, `J4290`, `J4365` | **Ben OK `2026-12-01T11:46:14.616Z`** (`OWB:ASK:J4113`, `J4290.approved_from`); Chief PASS `J4290`; Chief KEEP `J4365` | **MISMATCH (`9.50–13.50 s`):** `Why Pluto's / Frozen Heart / Has Zero Craters` (NAS `10.5s`, `11.5s`, `13.0s` **AND** YouTube Studio uploaded stream `0:11 / 0:24`). End (`23.0s`): no end card. | **MISMATCH** (live Studio & manifest): `Watch the full film: Why Pluto's Frozen Heart Has Zero Craters https://youtu.be/jaAIgi5WuSM` |
| **Short 1** (`short01_testA_opening` v02, Test A) | **UNUPLOADED** (`PACKAGE_UPLOAD_RESULT` `dryRun: true`) · PLANNED **Fri 11 Dec 2026 11:30Z** (`J3066`/`J4755`) | `034_short01_testA_opening_v02.mp4` `c9a02052ff7a33cba10adc52e440cfe793c6cca1f31e355262acf9fd9c4ba677` · Cover `c6fde267ffe087fc3dc70f4b58f0b203592bf010edcaa8bb541d2f98fb9a9635` | **100% match** across NAS, `PACKAGE_MANIFEST.json`, `*_meta.json`, dry-run upload result, parent `PACKAGE_MANIFEST.json` | **Ben OK `2026-11-18T17:46Z`** (`J2868.2` / `OWB-J2868`, `J3066.approved_from`, 10 days before `J3115` long title lock); Chief KEEP `J2868` | **MISMATCH ×2:** (1) Title card (`9.00–14.00 s`, checked `10.5s`, `11.5s`): `Why Pluto's / Frozen Heart / Has Zero Craters`; (2) **End card** (`35.10–36.50 s`, checked `35.8s`): `Why Pluto's / Frozen Heart / Has Zero Craters / Full film on the channel`. | **MISMATCH** (unuploaded manifest): `Why Pluto's Frozen Heart Has Zero Craters` (old title + no parent URL; stale schedule `2026-12-21`) |
| **Short 2** (`short02_water_ice_mountains` v02) | **UNUPLOADED** (`PACKAGE_UPLOAD_RESULT` `dryRun: true`) · PLANNED **Wed 13 Jan 2027 11:30Z** (`J3065`/`J4755`) | `034_short02_water_ice_mountains_v02.mp4` `f3e3d47d0c86be1d297fbf5fade3383126f9c01d94ab2b78444d60dd6a66be73` · Cover `2c7e98b123e3b8864c5be3d989d1c75510b99590aa647f4abded6c54cbb3d3cd` | **100% match** across NAS, `PACKAGE_MANIFEST.json`, `*_meta.json`, dry-run upload result, parent `PACKAGE_MANIFEST.json` | **Ben OK `2026-11-18T17:45Z`** (`J2868.3` / `OWB-J2868`, `J3065.approved_from`, 10 days before `J3115` long title lock); Chief KEEP `J2868` | **MISMATCH (`9.50–13.50 s`):** `Why Pluto's / Frozen Heart / Has Zero Craters` (checked `10.5s`, `11.5s`). End (`25.2s`): no end card. | **MISMATCH** (unuploaded manifest): `Why Pluto's Frozen Heart Has Zero Craters` (old title + no parent URL; stale schedule `2026-12-26`) |

---

## 3. Distinction: Directly Observed Uploaded Files vs Records

### A. Directly Observed on YouTube (Studio CDP 9223, `2026-12-06T05:06Z–05:10Z`, `UC_esArsDKd3GJvOkeO0DUog`)
- **Parent `jaAIgi5WuSM`:** Title (`Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`), full description (exact match to `pluto_frozen_heart_long_description_v01.txt`), Visibility `Scheduled`, duration `10:47` (`646.954 s`), `Not Made for Kids`, `Altered content = Yes`, thumbnail test `Ineligible` until air.
- **Short 3 `fpc_Z3RkN_U`:**
  - Title (`Was Pluto a Frozen Fossil Where Nothing Changes?`) and full description (exact byte-for-byte match to `PACKAGE_MANIFEST.json`, including old parent title on line 1 and missing Andrea Luck CC BY 2.0 credit).
  - Visibility `Scheduled`, `Related video: None`, `Not Made for Kids`, **`Altered content = Yes`** (already checked in Studio), duration `0:24` (`23.786667 s`).
  - **Direct visual observation of uploaded YouTube stream:** Seeking the Studio edit-page `<video>` preview element (read-only, muted, paused) to `currentTime: 11.5 s` (`0:11 / 0:24`, `360x640`) rendered the `2/3 THE MOON` Moon-vs-Pluto scale graphic with the burned-in three-line white text **`Why Pluto's / Frozen Heart / Has Zero Craters`** — directly confirming that the uploaded YouTube file carries the defective burned title card (matching NAS master `1d742fb0...`). Note: a byte-for-byte SHA-256 of YouTube's server-side re-encoded stream cannot be computed directly; correspondence is established by direct visual frame match + `J4290` upload receipt hash.

### B. From Repo / NAS / Snapshot Records (Not Independently Re-queried via Data API on MacBook)
- Exact `publishAt` timestamps (`jaAIgi5WuSM` = `2026-12-06T18:00:00Z`; `fpc_Z3RkN_U` = `2026-12-07T11:30:00Z`) come from `J4749` read-back, `UPLOADS.json`, `status.json`, `PACKAGE_MANIFEST.json`, `BUFFER_POSTS.json`, and the `2026-12-05.json` analytics snapshot (Studio right panel displayed `Visibility: Scheduled` without expanding the date modal).
- `fpc_Z3RkN_U` caption/language API status (`defaultLanguage: null`, `defaultAudioLanguage: null`, ASR `en` only) comes from `jobs/reviews/J4290/API_READBACK.json` (`2026-12-01T13:26:42Z`; pending `J4294`).
- `fpc_Z3RkN_U` Buffer mirror posts (`6b12d69627b613328e9c408c` Instagram, `meta:1591568429416097` Facebook, `6b12d6a2e4daf1cde2d8c9e3` Threads, all `dueAt: 2026-12-07T11:30:00.000Z`, R2 media `fpc_Z3RkN_U-060f428a4d6a875e.mp4`) come from `00_Brand/Channel-Setup/social/BUFFER_POSTS.json`.
- Shorts 1 and 2 are confirmed **not uploaded** (`dryRun: true`, `platformPostId: null`, absent from `UPLOADS.json`, `BUFFER_POSTS.json`, and `2026-12-05.json`); observations for Shorts 1 and 2 are solely on the verified `studio-live` NAS masters and repo manifests. Note: `/Volumes/data/mac-mini-archive/OWB UAT/` currently has no `*034*` files; authoritative masters sit in `studio-live`.

---

## 4. Wikimedia Commons & Credit Attribution Audit (Shorts 1–3)

Cross-checked every filename referenced in `_build_034_short01_testA_v02.py`, `_build_034_short02_water_ice_v02.py`, `_build_034_short03_frozen_fossil_v01.py`, `cuts_*.json`, and `pool_*.json` against `07_Edit-Project/HARVEST_POOL_v01.json` and `SOURCE_EVIDENCE_v01.json`:

1. **The two J4942/J4943 Lowell Observatory Commons photos — NOT used in Shorts 1–3:**
   - `File:The Telescope that Discovered Pluto.jpg` (James Jones / Pretzelpaws, CC BY 2.0) — **not used** in Short 1, 2, or 3.
   - `File:Abbot L. Lowell Astrograph - Flickr - brewbooks.jpg` (J. M. Sexton / brewbooks, CC BY-SA 2.0) — **not used** in Short 1, 2, or 3.
   - (Likewise `File:Nix e Hidra.jpg` CC BY-SA 4.0, Arrokoth `52829322492` CC BY 2.0, and Charon `51712771431` CC BY 2.0 are not used in Shorts 1–3.)

2. **Two Wikimedia Commons assets ARE actually used in Shorts 1–3:**
   - **`File:Video - Nasa’s New Horizons - Pluto Flyby 14 7 2015 (51718116305).webm`**
     - Canonical URL: `https://commons.wikimedia.org/wiki/File:Video_-_Nasa%E2%80%99s_New_Horizons_-_Pluto_Flyby_14_7_2015_(51718116305).webm`
     - License (`HARVEST_POOL_v01.json` / `SOURCE_EVIDENCE_v01.json`): **`CC BY 2.0 (NASA / JHUAPL / SwRI / Andrea Luck)`**, license URL `https://creativecommons.org/licenses/by/2.0/`.
     - Used in: **Short 1** (`R01a`, `R03a`), **Short 2** (`R05`), **Short 3 / `fpc_Z3RkN_U`** (`R01` `0.00–2.50 s`, `R09` `23.167–23.767 s`).
     - **Attribution requirement (CC BY 2.0 §4(b)):** Must include creator credit (**Andrea Luck**), title (`Video - Nasa’s New Horizons - Pluto Flyby 14 7 2015`), source/URI, license name + URL (`CC BY 2.0`, `https://creativecommons.org/licenses/by/2.0/`), and indication of changes made (cropped to 9:16, trimmed, colour-graded).
     - **Status: MISSING ON ALL THREE SHORTS** (including live `fpc_Z3RkN_U` in Studio). All three omit Andrea Luck, CC BY 2.0, the license URL, and modification notice.
   - **`File:Sputnik Planum floating hills - unannotated.jpg`**
     - Canonical URL: `https://commons.wikimedia.org/wiki/File:Sputnik_Planum_floating_hills_-_unannotated.jpg`
     - License (`HARVEST_POOL_v01.json` / `SOURCE_EVIDENCE_v01.json`): **Public domain** (NASA / JHUAPL / SwRI).
     - Used in: **Short 2** (`R07`) only.
     - **Status:** No legal CC attribution requirement (Public domain), but omitted from Short 2's `Image credits:` line (good-faith agency credit hygiene).

3. **All other visual assets used in Shorts 1–3 (NASA Public Domain):**
   - Short 1: `PIA18033`, `PIA19936`, `PIA19952`, `PIA20007`, `PIA20038`, `PIA20198`, `PIA20291`, `PIA20534`, `PIA20726`, `PIA20732` (all NASA PD; all credited in manifest).
   - Short 2: `PIA18033`, `PIA19842`, `PIA19936`, `PIA19952`, `PIA20198`, `PIA20473`, `PIA20726`, `PIA20732` (all NASA PD; all credited in manifest).
   - Short 3 (`fpc_Z3RkN_U`): `PIA18033`, `PIA19842`, `PIA20291`, `PIA20726` (NASA PD; credited) **plus `as11-44-6667`** (NASA Apollo 11 Moon, Public domain, used in `R05` — **omitted** from `Pictures:` and `Image credits:`).

---

## 5. Proposed Follow-Up for Elected Chief Decision

No action has been executed. Recommended decisions for the elected Chief:

### Priority 1 — Uploaded Short 3 `fpc_Z3RkN_U` (airs Mon 7 Dec 2026 11:30Z, <31 h away)

1. **Mandatory pre-air metadata + CC BY 2.0 fix via updated `J4294` (after `jaAIgi5WuSM` goes Public today 6 Dec 18:00Z, before 7 Dec 11:30Z):**
   - Update `J4294`'s stale brief dates (`13 Dec`/`23 Dec` → `6 Dec 18:00Z` / `7 Dec 11:30Z`, preserving `publishAt = 2026-12-07T11:30:00Z`).
   - Update `fpc_Z3RkN_U` description (on YouTube + manifest) to:
     - Fix line 1 to exact live parent title: `Watch the full film: Why Does Pluto Have a Heart? (And Why It Has Zero Craters) https://youtu.be/jaAIgi5WuSM`;
     - Add mandatory **CC BY 2.0** attribution for `File:Video - Nasa’s New Horizons - Pluto Flyby 14 7 2015 (51718116305).webm` (Andrea Luck / NASA / JHUAPL / SwRI, `CC BY 2.0`, `https://creativecommons.org/licenses/by/2.0/`, with modification disclosure `"cropped, colour-graded and trimmed"`);
     - Add Apollo 11 Moon `as11-44-6667` credit (`NASA / Apollo 11 Crew`).
   - Complete remaining `J4294` finish steps (`Related video = jaAIgi5WuSM`, `en-GB` language + captions SRT, cover verify; note `Altered content = Yes` is already set in Studio).
2. **Chief ruling on `fpc_Z3RkN_U`'s burned title card (`9.50–13.50 s`):**
   - **Option A (Recommended given <31 h to air, Ben UAT approval `OWB:ASK:J4113`, and 3 live Buffer mirrors for 7 Dec):** Record an explicit one-off Chief **KEEP-as-is** disposition on `fpc_Z3RkN_U`'s burned video stream, relying on `J4294`'s corrected description line 1 + `Related video = jaAIgi5WuSM` + mandatory CC BY 2.0 credit before `7 Dec 11:30Z`. Avoids an unschedulable rush through rebuild + non-producer QA + Ben UAT re-watch + Never-list exception + Buffer cancellation + new upload in <31 h.
   - **Option B (Strict burned-title-card enforcement):** Chief authorizes unscheduling `fpc_Z3RkN_U` to Private (no schedule; NEVER delete), cancelling its 3 Buffer posts (`BUFFER_POSTS.json`), queueing a £0 `v02` rebuild (new versioned file beside immutable `v01`, Chief-chosen row breaks for `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`), running non-producer QA, sending `v02` to Ben UAT watch (cannot reuse `v01` approval), and uploading as a new Private video in a later Rule 35 slot.

### Priority 2 — Unuploaded Short 1 v02 (`J3066`, PLANNED Fri 11 Dec 11:30Z) & Short 2 v02 (`J3065`, PLANNED Wed 13 Jan 2027 11:30Z)

Neither cut is uploaded yet; both already require new versioned upload packages before any upload (`J3066`/`J3065`/`J4755`).

1. **Mandatory in both new versioned packages before upload (regardless of video rebuild):**
   - Update description line 1 to `Watch the full film: Why Does Pluto Have a Heart? (And Why It Has Zero Craters) https://youtu.be/jaAIgi5WuSM` (and update tags if appropriate).
   - Add mandatory **CC BY 2.0** attribution + modification disclosure for `File:Video - Nasa’s New Horizons - Pluto Flyby 14 7 2015 (51718116305).webm` (Andrea Luck / NASA / JHUAPL / SwRI, `CC BY 2.0`, `https://creativecommons.org/licenses/by/2.0/`).
   - On Short 2, also add `File:Sputnik Planum floating hills - unannotated.jpg` (NASA/JHUAPL/SwRI, Public domain) to `Image credits:`.
2. **Chief ruling on burned title cards (Short 1 has TWO: `9.00–14.00 s` title card AND `35.10–36.50 s` end card; Short 2 has ONE: `9.50–13.50 s` title card):**
   - **Option 1 (Recommended — fix before upload, especially Short 2 which is 5+ weeks out):** Queue £0 `v03` rebuilds (new versioned files beside immutable `v02`, reusing locked v02 stems, Chief-specified `TITLE_ROWS` for `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)` — covering BOTH title card and end card on Short 1, and title card on Short 2), run full gates + non-producer QA, and route to fresh Ben UAT watch before upload. (If Short 1 `v03` + Ben watch cannot clear before Fri 11 Dec, shift Short 1's planned reservation rather than uploading a stale card.)
   - **Option 2 (Preserve 18 Nov Ben approvals `J2868.2`/`J2868.3` without re-watching Ben):** Chief issues an explicit one-off waiver allowing `v02` video files to upload as-is under the new versioned packages (with corrected descriptions, parent link, Related video, and mandatory CC BY 2.0 credits).
