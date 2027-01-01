# J7687 — WW2 024 P-39 `v10` Private Replacement Delivery & Schedule Transfer

- **Worker:** `gemini` (Mac mini specialist worker; Codex is elected acting Chief for Field Order History).
- **Date:** 2027-01-01 UTC · **Spend:** GBP 0.
- **Authority:** Chief Codex `J7681` PASS ruling (`jobs/reviews/J7681/CHIEF_RULING.md`, OWB PR `#2518` merged `03dd9b5182`; independent comparison OWB PR `#2517` merged `e709c35e`; WW2 PR `#849` merged `e835df83`) and delivery job `J7687`. Ben's board watch approval of `v09` (30 Dec 2026 23:24Z, card `WW2:024`, thread `#8237918181`) carries forward under `05_Analytics/scorecard/README.md` (*Small fixes don't start the checks again*).

---

## 1. Pre-Write Inspection (`hOJWYgeuKvY`)

- **Channel identity verified:** Field Order History (`UCu94mInMFosxu3W0H6jlI6Q`, 22 uploads before upload).
- **Never public:** Data API confirmed `privacyStatus: "private"`, `publishAt: "2027-01-16T17:00:00Z"`, `viewCount: "0"`, `likeCount: "0"`, `commentCount: "0"`, `publishedAt: "2026-12-30T23:49:17Z"`.
- **Zero Ben hand edits:** Data API + FOH Studio CDP 9222 fresh hard reload confirmed exact match to `PACKAGE_MANIFEST.json` / `DESCRIPTION_v01.txt` (4,286 chars), exact title (`The Fighter Built Around a 37mm Cannon`), all 10 tags, category `27`, `en-GB`/`en-GB`, single custom thumbnail maxres SHA-256 `b372805f2425b7e1c1a87d0eb3f2e85ead19bee23dae6853bad3dc67cbee2213` (no Test & Compare running), AI disclosure = Yes, Not Made for Kids, 0 copyright claims.
- **Approved master verified on NAS:** `/Volumes/data/studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/04_Edit/J7680_mix_v10/p39_mix_v10.mp4`, `127,227,010` bytes, SHA-256 `06c84fccd0978783621ca930446b2a99c6fe3884a317acc01305d4a2decf7f8a` (exact match to `J7681`).
- **Old `v09` preserved untouched:** `p39_mix_v09.mp4` (`ac4823dc...`, `127,403,533` bytes), `PACKAGE_MANIFEST.json`, and YouTube ID `hOJWYgeuKvY` were neither deleted nor overwritten.

---

## 2. New Private Upload & Verification (`ROEENxIo3ZE`)

- **New Video ID:** `ROEENxIo3ZE` (`https://youtu.be/ROEENxIo3ZE`) — uploaded once via `youtube:package` (`PACKAGE_MANIFEST_v10.json`, `--skip-comment`, Buffer skipped) as Private unscheduled at `2027-01-01T09:24:49Z`.
- **HD processing & file details:** `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`, `duration: "PT13M19S"`, `fileSize: "127227010"`, `1600×900`, `24 fps`, `h264`/`aac`.
- **Captions:** `en-GB` standard caption `AUieDabIj3OHpnXfS0rQZcl-g-_DZj-fa5zVOhYEvZujpXCD` (`status: "serving"`, `ww2_024_en-GB_v09.srt` SHA `2709f370...`, verified byte-identical to `v10` embedded `mov_text`).
- **Thumbnail:** `024_J7057_A_v02.png` (`140f356d...`) set via `thumbnails.set`, single custom thumbnail, no Test & Compare; live `1280×720` maxres JPEG SHA-256 `b372805f2425b7e1c1a87d0eb3f2e85ead19bee23dae6853bad3dc67cbee2213` (byte-identical to `hOJWYgeuKvY`, mean abs RGB diff `[2.13, 1.9, 2.47]`).
- **Playlist:** added to `PLPPi-oWEDYtA` and moved to position `17` (`UExQUGktb1dFRFl0QS45NzUwQkI1M0UxNThBMkU0`).
- **Disclosure & copyright (Studio CDP 9222 fresh hard reload):** Altered content / AI use = **Yes**, Not Made for Kids, Age restriction = None, **0 copyright claims**.
- **End screen (hard-reload verified):** imported from `hOJWYgeuKvY`, `startMs: 778000` (`778–798 s`), `CREATOR_ENTITY_STATUS_OK`, Subscribe + `9YeKm3e2xto` (De Havilland Mosquito) + `YR4Hbvg5-iw` (Dive Bomber) at identical coordinates.
- **Info card (hard-reload verified):** `infoCardId: "1124222581012909730"`, `videoId: "9YeKm3e2xto"`, `teaserStartMs: "596007"` (`09:56`), `customMessage: "Next: the wooden bomber"`, `teaserText: "Next: the wooden bomber"`, `CREATOR_ENTITY_STATUS_OK`.

---

## 3. Privacy & `publishAt` Schedule Transfer

1. **`hOJWYgeuKvY` (v09):** `private` + `publishAt: 2027-01-16T17:00:00Z` → `private` + `publishAt: null` at `2027-01-01T09:40:00.628Z` (HTTP 200; retained Private, never deleted).
2. **Channel-wide slot check (all 23 FOH uploads):** verified `2027-01-16T17:00:00Z` empty (0 clashes).
3. **`ROEENxIo3ZE` (v10):** `private` + `publishAt: null` → `private` + `publishAt: 2027-01-16T17:00:00Z` at `2027-01-01T09:40:01.836Z` (HTTP 200; no Premiere).
4. **Final Data API (`09:40:02.976Z`, 23 uploads) & Studio CDP 9222 fresh hard-reload (`09:40:53Z`) readbacks:**
   - `2027-01-02T17:00:00Z`: `bYbwBevNCek` (Private scheduled)
   - `2027-01-05T17:00:00Z`: `B_5aWvJpdrQ` (Private scheduled)
   - `2027-01-12T17:00:00Z`: `z1QutHczYr0` (Private scheduled)
   - `2027-01-16T17:00:00Z`: **`ROEENxIo3ZE`** (Private scheduled — sole holder of 16 Jan slot; Studio `Visibility: Scheduled`)
   - `2027-01-19T17:00:00Z`: `cqA0q-k5l-k` (Private scheduled)
   - `hOJWYgeuKvY`: Private, `publishAt: null` (Studio `Visibility: Private`)

---

## 4. Records Synced & Remaining Follow-Ups

- **Watch copy:** staged `WW2 UAT/024_P-39-Airacobra-Engine-Behind-The-Pilot/p39_mix_v10.mp4` (`06c84fcc...`, keeping `p39_mix_v09.mp4` untouched) and uploaded 720p faststart phone copy to R2 (`ww2-024-v10-740a4224fee363f47aa0`, registered in `~/.config/studio-kanban/watch_uploads.json`).
- **Scorecard:** `05_Analytics/scorecard/film_scores.json` `WW2:024` cut identity synced `v09 → v10` with zero changes to earned scores (`8/10 ready`, `test_film_score.py` 21/21 PASS).
- **WW2 records PR:** `PACKAGE_MANIFEST_v10.json`, `PACKAGE_UPLOAD_RESULT_2027-01-01T09-24-57-499Z.json`, `J7687_UPLOAD_AND_SWAP_READBACK_v10.json`, `status.json`, and `00_Brand/Channel-Setup/social/UPLOADS.json` (retaining `hOJWYgeuKvY` as Private unscheduled + adding `ROEENxIo3ZE`).
- **Remaining blocker / Chief follow-up:** `jobs.py` has no worker command to edit the `body` of existing date-held jobs (`J7503`, `J7504`, `J7505`, `J7506`, and `J7531` fallback mention) or apply `--type date --release-at-time` holds to newly added open jobs without Chief authority, and existing holds were NOT reopened early. Queued a Chief follow-up job to merge both PRs and update `J7503`/`J7504`/`J7505`/`J7506` (and `J7531`) body references from `hOJWYgeuKvY` to `ROEENxIo3ZE` while preserving their existing date holds (`9 Jan`, `16 Jan`, `18 Jan`).
- **Deferred until Public (unchanged):** pinned comment (`PINNED_COMMENT_v01.txt`), aircraft playlist `PLUShs1wxbI90`, and Facebook link post remain with the launch job (`J7505`).
