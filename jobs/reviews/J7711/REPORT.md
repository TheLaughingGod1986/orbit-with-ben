# J7711 — WW2 025 Hawker Typhoon `v09` Private Replacement Delivery & Schedule Transfer

- **Worker:** `gemini` (Mac mini specialist worker; Codex is elected acting Chief for Field Order History).
- **Date:** 2027-01-01 UTC · **Spend:** GBP 0.
- **Authority:** Ben OK'd cut `v09` on the board (`WW2-025`, 1 January 2027 12:18Z; watch job `J7683`), relayed by Claude in `J7711`. Prior package PASS: `jobs/reviews/J7559/CHIEF_RULING.md` (WW2 PR `#795` merged `abd38aa7`).

---

## 1. Pre-Write Inspection (`cqA0q-k5l-k`)

- **Channel identity verified:** Field Order History (`UCu94mInMFosxu3W0H6jlI6Q`, 22 uploads before upload).
- **Never public:** Data API confirmed `privacyStatus: "private"`, `publishAt: "2027-01-19T17:00:00Z"`, `viewCount: "0"`, `likeCount: "0"`, `commentCount: "0"`, `publishedAt: "2026-12-31T15:39:03Z"`.
- **Zero Ben hand edits:** Data API + FOH Studio CDP 9222 fresh hard reload confirmed exact match to `PACKAGE_MANIFEST.json` / `DESCRIPTION_v01.txt` (4,739 chars), exact title (`His Hawker Typhoon Lost Its Tail at 27,000 Feet`), all 10 tags, category `27`, `en-GB`/`en-GB`, single custom thumbnail maxres SHA-256 `4ea5907f1a4cbc2723504b0670f688ef166133c91ddc483cd6e6f0579c7711e9` (no Test & Compare running), AI disclosure = Yes, Not Made for Kids, Age restriction = None, 0 copyright claims.
- **Approved master verified on NAS:** `/Volumes/data/studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7682-cut-v09/hawker_typhoon_cut_v09.mp4`, `164,693,971` bytes, SHA-256 `ec1fef19e9cc550b8357aa61c58142337f34060e49f87196dcc93f7ccf2adf57` (exact match to `CUT_v09.json` and `J7711`).
- **Captions verified:** `ww2_025_en-GB_v08.srt` (`deb6d1ef...`, 190 cues) verified 100% normalized text and timing parity with `hawker_typhoon_cut_v09.mp4`'s embedded `mov_text` stream.
- **Old `v08` preserved untouched:** `hawker_typhoon_cut_v08.mp4` (`c59a57b5...`, `164,897,433` bytes), `PACKAGE_MANIFEST.json`, and YouTube ID `cqA0q-k5l-k` were neither deleted nor overwritten.

---

## 2. New Private Upload & Verification (`Vle6m5-qpjw`)

- **New Video ID:** `Vle6m5-qpjw` (`https://youtu.be/Vle6m5-qpjw`) — uploaded once via `youtube:package` (`PACKAGE_MANIFEST_v09.json`, `--skip-comment`, Buffer skipped) as Private unscheduled at `2027-01-01T12:44:24Z`.
- **HD processing & file details:** `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`, `duration: "PT12M29S"`, `fileSize: "164693971"`, `1920×1080`, `24 fps`, `h264`/`aac`; Studio `statusSd: RESOLUTION_STATUS_DONE`, `statusHd: RESOLUTION_STATUS_DONE`.
- **Captions:** `en-GB` standard caption `AUieDaZHQXhUqQniYyMW2ZknvXQVPEOpiFCQhD-KFDUpHhZ2` (`status: "serving"`, `caption: "true"`).
- **Thumbnail:** `025_J7075_A_v02.png` (`e992ba09...`) set via `thumbnails.set`, single custom thumbnail, no Test & Compare; live `1280×720` maxres JPEG SHA-256 `4ea5907f1a4cbc2723504b0670f688ef166133c91ddc483cd6e6f0579c7711e9` (byte-identical to `cqA0q-k5l-k`, mean abs RGB diff `[1.27, 1.12, 1.56]`).
- **Playlist:** added to `PLPPi-oWEDYtA` and moved to position `20` of `23` (`UExQUGktb1dFRFl0QS43MTI1NDIwOTMwQjIxMzNG`).
- **Disclosure & copyright (Studio CDP 9222 fresh hard reload):** Altered content / AI use = **Yes**, Not Made for Kids, Age restriction = None, **0 copyright claims** ("No claims were found in this video. No copyrighted content was found in your video.").
- **End screen (hard-reload verified):** imported from `cqA0q-k5l-k`, `startMs: 728708` (`728.708–748.708 s`), `CREATOR_ENTITY_STATUS_OK`, Subscribe + `9YeKm3e2xto` (De Havilland Mosquito) + `YR4Hbvg5-iw` (Dive Bomber) at identical coordinates.
- **Info card (hard-reload verified):** `infoCardId: "815631605411713309"`, `videoId: "YR4Hbvg5-iw"`, `teaserStartMs: "601006"` (`10:01`), `customMessage: "Next: the dive bomber"`, `teaserText: "Next: the dive bomber"`, `CREATOR_ENTITY_STATUS_OK`.

---

## 3. Privacy & `publishAt` Schedule Transfer

1. **`cqA0q-k5l-k` (v08):** `private` + `publishAt: 2027-01-19T17:00:00Z` → `private` + `publishAt: null` at `2027-01-01T12:49:19.558Z` (HTTP 200; retained Private, never deleted).
2. **Channel-wide slot check (all 23 FOH uploads):** verified `2027-01-19T17:00:00Z` empty (0 clashes).
3. **`Vle6m5-qpjw` (v09):** `private` + `publishAt: null` → `private` + `publishAt: 2027-01-19T17:00:00Z` at `2027-01-01T12:49:21.192Z` (HTTP 200; no Premiere).
4. **Final Data API (`12:49:21.661Z`, 23 uploads) & Studio CDP 9222 fresh hard-reload (`12:49:50Z`) readbacks:**
   - `2027-01-02T17:00:00Z`: `bYbwBevNCek` (Private scheduled)
   - `2027-01-05T17:00:00Z`: `B_5aWvJpdrQ` (Private scheduled)
   - `2027-01-12T17:00:00Z`: `z1QutHczYr0` (Private scheduled)
   - `2027-01-16T17:00:00Z`: `ROEENxIo3ZE` (Private scheduled)
   - `2027-01-19T17:00:00Z`: **`Vle6m5-qpjw`** (Private scheduled — sole holder of 19 Jan slot; Studio `Visibility: Scheduled`)
   - `2027-01-23T17:00:00Z`: `L5duoqXluJo` (Private scheduled)
   - `cqA0q-k5l-k`: Private, `publishAt: null` (Studio `Visibility: Private`, never deleted)

---

## 4. Records Synced & Follow-Ups

- **Watch copy:** already staged from `J7683` at `WW2 UAT/025_Hawker-Typhoon-Tail-Failures/hawker_typhoon_cut_v09.mp4` (`164,693,971` B, R2 watch ID `ww2-j7683-v09-a20c3e182aad1c932567`; prior `v08` untouched).
- **Scorecard:** `05_Analytics/scorecard/film_scores.json` `WW2:025` already records `"cut": "v09"` with marks unchanged (`9/10 ready`) and zero references to `cqA0q-k5l-k`.
- **Open jobs check:** scanned `jobs/queue.json` across all non-done/non-cancelled jobs — zero other open or blocked jobs reference `cqA0q-k5l-k`.
- **WW2 records PR (`gemini/J7711-025-v09`):** `PACKAGE_MANIFEST_v09.json`, `PACKAGE_UPLOAD_RESULT_2027-01-01T12-44-33-808Z.json`, `J7711_UPLOAD_AND_SWAP_READBACK_v09.json`, `status.json`, and `00_Brand/Channel-Setup/social/UPLOADS.json` (retaining `cqA0q-k5l-k` as Private unscheduled + adding `Vle6m5-qpjw`).
- **Chief follow-up:** queued a Chief job to merge both `J7711` PRs (worker cannot merge).
- **Deferred until Public (unchanged):** pinned comment (`PINNED_COMMENT_v01.txt`), aircraft playlist `PLUShs1wxbI90`, and Facebook link post wait until Public; 7-day / 48-hour / launch-morning rival checks due 12 Jan / 17 Jan / 19 Jan 2027.
