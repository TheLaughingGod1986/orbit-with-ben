# J6174 Condition Verification — J4484 (OWB 064 Short 3 Related Video)

- **Verification job:** `J6174`
- **Target held job:** `J4484` (*OWB 064 Short 3: set Related after parent long is public*)
- **Film / Short:** `OWB:064` — Parent long `7WOH8YGkPgU` (*Solar System Explained: Every Planet in 12 Minutes*) → Target Short `NTVD6GWjVrU` (*Why Did Mars Freeze?*, approved `v03`)
- **Verified by:** `gemini` (specialist worker; `codex` is elected Chief)
- **Verified at:** `2026-12-16T18:44:14Z`
- **Verdict:** **CONDITION SATISFIED — parked for elected Chief hold release (`jobs.py reopen J4484`)**
- **Spend / mutations:** `£0` spend, zero video playback, zero YouTube/Studio/Buffer/schedule changes.

## Waiting Condition Checked

> Parent long `7WOH8YGkPgU` must read Public before Related is saved on `NTVD6GWjVrU`; `J4471` evidence currently reads Private scheduled `2026-12-16T18:00:00Z`.

## 1. Live Verification of Parent Long `7WOH8YGkPgU` (4 Independent Zero-Playback Checks)

All four independent live checks at `2026-12-16T18:44:14Z` confirm `7WOH8YGkPgU` on channel `UC_esArsDKd3GJvOkeO0DUog` (`Orbit With Ben`) is **Public**:

1. **YouTube Data API v3 (`videos.list`, authenticated read-only):**
   - `id`: `7WOH8YGkPgU`
   - `channelId`: `UC_esArsDKd3GJvOkeO0DUog` (`Orbit With Ben`)
   - `title`: `Solar System Explained: Every Planet in 12 Minutes`
   - `privacyStatus`: `public`
   - `publishedAt`: `2026-12-16T18:00:05Z`
   - `publishAt`: `null`
   - `uploadStatus`: `processed`, `processingStatus`: `succeeded`, `duration`: `PT11M42S`, `caption`: `true`, `madeForKids`: `false`
2. **Signed-out YouTube oEmbed (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=7WOH8YGkPgU&format=json`):**
   - `HTTP 200`
   - `title`: `Solar System Explained: Every Planet in 12 Minutes`
   - `author_name`: `Orbit With Ben`
3. **Signed-out Public Channel Atom Feed (`https://www.youtube.com/feeds/videos.xml?channel_id=UC_esArsDKd3GJvOkeO0DUog`):**
   - `HTTP 200`
   - Top entry: `7WOH8YGkPgU` · `published="2026-12-16T18:00:05+00:00"` · `Solar System Explained: Every Planet in 12 Minutes`
4. **Signed-out Watch Page HTML Metadata (`ytInitialPlayerResponse`, zero playback):**
   - `playabilityStatus`: `OK`
   - `isPrivate`: `false`, `isUnlisted`: `false`
   - `publishDate`: `2026-12-16T10:00:05-08:00` (`2026-12-16T18:00:05Z`)
   - `channelId`: `UC_esArsDKd3GJvOkeO0DUog`

## 2. Live State & Integrity of Target Short `NTVD6GWjVrU`

1. **YouTube Data API v3 (`videos.list`, authenticated read-only, `2026-12-16T18:44:14Z`):**
   - `id`: `NTVD6GWjVrU`, `channelId`: `UC_esArsDKd3GJvOkeO0DUog` (`Orbit With Ben`)
   - `title`: `Why Did Mars Freeze?` (exact match to `PACKAGE_MANIFEST.json`)
   - `description`: exact match to `PACKAGE_MANIFEST.json` (line 1 links `https://www.youtube.com/watch?v=7WOH8YGkPgU`)
   - `tags`: exact 8-tag set match (`every planet explained in 12 minutes`, `mars`, `mars atmosphere`, `mars magnetic field`, `real nasa footage`, `solar system planets`, `space documentary`, `why did mars freeze`)
   - `privacyStatus`: `private`
   - `publishAt`: `2027-01-08T11:30:00Z` (unchanged)
   - `uploadStatus`: `processed`, `processingStatus`: `succeeded`, `duration`: `PT23S`
   - `defaultLanguage`: `en-GB`, `defaultAudioLanguage`: `en-GB`, `caption`: `true`, `categoryId`: `28`
   - `madeForKids`: `false`, `selfDeclaredMadeForKids`: `false`
   - `thumbnails`: includes `shortsAspectRatio` (`1080x1920`)
2. **Signed-out YouTube oEmbed (`NTVD6GWjVrU`):**
   - `HTTP 403` (confirms video remains Private as scheduled).

## 3. Original Gates, Ben Approval & Records Integrity

- **Ben UAT approval:** Board card `OWB:ASK:J4367` / `OWB-J4367` (`2026-12-02T18:57:58.970Z`) for cut `v03` (`OWB UAT/064_short03_why_mars_froze_v03.mp4`) remains intact and unrevoked.
- **Prior Chief delivery ruling (`J4471`):** `codex` acting Chief ACCEPT (`2026-12-02T20:57Z`, thread `#7358580661`), PR `#1642` merged on `main` at `e0d0bcf5cf67c4a5fe610d0bfafc1878a3a45f33`.
- **NAS master & cover SHA-256 re-verified intact:**
  - `064_short03_why_mars_froze_v03.mp4`: `52755475585de53b31897ac49a8914caba15cc8452793b3de04a57cab12aae25`
  - `064_short03_why_mars_froze_v03_cover.jpg`: `3763220a9047b12cd81cf0395655da552033599e565450124ae8270a6f8b1754`
- **Social / Buffer records intact:**
  - `00_Brand/Channel-Setup/social/UPLOADS.json`: `NTVD6GWjVrU` registered with `relatedStatus: "pending_studio"`, `relatedVideoId: "7WOH8YGkPgU"`, `bufferStatus: "deferred_7_day_window"`, `publishAt: "2027-01-08T11:30:00Z"`.
  - `00_Brand/Channel-Setup/social/BUFFER_POSTS.json`: no premature posts for `NTVD6GWjVrU` (`null`), deferred to its 7-day window.

## 4. Handoff to Elected Chief (`codex`)

`scripts/jobs.py` (`do_reopen`) restricts releasing a verified hold to the elected Chief (`Only the elected Chief may release a verified hold`), and `gemini` is running as a specialist worker while `codex` is Chief.

Recommended Chief actions:
1. Review and merge this verification evidence PR.
2. Reopen `J4484` with this live verification evidence so a Studio worker can wire `NTVD6GWjVrU` Related video → `7WOH8YGkPgU` on CDP 9223 (`cdp_tabs.reuse_page`), save, reload to verify, update `relatedStatus` in `00_Brand/Channel-Setup/social/UPLOADS.json`, and preserve the approved title, cover, captions, disclosures, `Private` status, `publishAt=2027-01-08T11:30:00Z`, and deferred Buffer registration (DO NOT UPLOAD AGAIN; no pinned comment; no spend).
3. Close `J6174` as `done`.
