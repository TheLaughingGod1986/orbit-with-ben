# J6176 Condition Verification — J4690 (OWB 064 Short 4 Related Video)

- **Verification job:** `J6176`
- **Target held job:** `J4690` (*J4590 follow-up: set Uranus Short Related after parent is Public*)
- **Film / Short:** `OWB:064` — Parent long `7WOH8YGkPgU` (*Solar System Explained: Every Planet in 12 Minutes*) → Target Short `hf4CslHYX_M` (*Why Does Uranus Roll Sideways?*, approved `v11`)
- **Verified by:** `macbook-2` (MacBook worker; `codex` is elected Chief)
- **Verified at:** `2026-12-16T18:52:54Z`
- **Verdict:** **CONDITION SATISFIED — parked for elected Chief hold release (`jobs.py reopen J4690`)**
- **Spend / mutations:** `£0` spend, zero video playback, zero YouTube/Studio/Buffer/schedule changes.

## Waiting Condition Checked

> Parent `7WOH8YGkPgU` actually Public before setting Related on `hf4CslHYX_M`. (`J4590` Chief API readback at `2026-12-04T01:36:06Z` recorded `7WOH8YGkPgU` as Private scheduled `2026-12-16T18:00:00Z`.)

## 1. Live Verification of Parent Long `7WOH8YGkPgU` (3 Independent Zero-Playback Signed-Out Public Checks)

All three independent live signed-out YouTube checks at `2026-12-16T18:52:54Z` prove `7WOH8YGkPgU` on channel `UC_esArsDKd3GJvOkeO0DUog` (`Orbit With Ben`) is **live Public** (not inferred from the schedule timestamp alone):

1. **Signed-out YouTube oEmbed (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=7WOH8YGkPgU&format=json`):**
   - `HTTP 200`
   - `title`: `Solar System Explained: Every Planet in 12 Minutes`
   - `author_name`: `Orbit With Ben`
   - `author_url`: `https://www.youtube.com/@OrbitWithBen`
2. **Signed-out Public Channel Atom Feed (`https://www.youtube.com/feeds/videos.xml?channel_id=UC_esArsDKd3GJvOkeO0DUog`):**
   - `HTTP 200`
   - Top entry: `7WOH8YGkPgU` · `published="2026-12-16T18:00:05+00:00"` · `Solar System Explained: Every Planet in 12 Minutes`
3. **Signed-out Watch Page HTML Metadata (`https://www.youtube.com/watch?v=7WOH8YGkPgU`, `ytInitialPlayerResponse`, zero playback):**
   - `HTTP 200`
   - `playabilityStatus.status`: `OK`
   - `videoDetails.videoId`: `7WOH8YGkPgU`, `channelId`: `UC_esArsDKd3GJvOkeO0DUog`, `author`: `Orbit With Ben`, `lengthSeconds`: `702`
   - `videoDetails.isPrivate`: `false`, `microformat.isUnlisted`: `false`
   - `microformat.publishDate`: `2026-12-16T10:00:05-08:00` (`2026-12-16T18:00:05Z`)

*(Tooling transparency: the MacBook worker has no `07_Content-Ops/.env` or CDP 9223 Studio session, so authenticated YouTube Data API v3 was not called from the MacBook; the three signed-out public endpoints above independently establish public visibility, and `05_Analytics/owb/snapshots/2026-12-16.json` captured earlier on 16 Dec recorded the pre-air state `private`, `publishAt=2026-12-16T18:00:00Z`.)*

## 2. Live Signed-Out State & Recorded Integrity of Target Short `hf4CslHYX_M`

1. **Signed-out public checks (`2026-12-16T18:52:54Z`):**
   - YouTube oEmbed (`hf4CslHYX_M`): `HTTP 403 Forbidden` (confirms video remains Private as scheduled).
   - Watch page metadata (`hf4CslHYX_M`): `playabilityStatus.status`: `LOGIN_REQUIRED`, `reason`: `Private video`.
2. **Recorded delivery & snapshot parity:**
   - `jobs/reviews/J4590/API_READBACK.json` (`2026-12-03T23:52:28.978Z`) and `codex` Chief API readback (`2026-12-04T01:36:06Z`) confirm `hf4CslHYX_M` (`Why Does Uranus Roll Sideways?`, `PT24S`, `hd`, `processed`) on `UC_esArsDKd3GJvOkeO0DUog` with `privacyStatus=private`, `publishAt=2027-01-11T11:30:00Z`, `defaultLanguage=en-GB`, `defaultAudioLanguage=en-GB`, `en-GB` caption track `AUieDabVq-CT5G2ExReSMEWHHKRgdOchZXIXPFA2aBCSk27W` (`serving`), `shortsAspectRatio` (`1080x1920`) cover present, `madeForKids=false`, `hasPaidProductPlacement=false`, and exact title/description/8-tag parity with `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short04_uranus_sideways/11_Upload-Package/PACKAGE_MANIFEST.json` (line 1 links `https://www.youtube.com/watch?v=7WOH8YGkPgU`).
   - Morning analytics snapshot (`05_Analytics/owb/snapshots/2026-12-16.json`) still records `hf4CslHYX_M` as `privacy=private`, `publishAt=2027-01-11T11:30:00Z`, `seconds=24`, title `Why Does Uranus Roll Sideways?`.

## 3. Original Gates, Ben Approval & Records Integrity

- **Ben UAT approval:** Board card `OWB:ASK:J4559` / `OWB-J4559` (`2026-12-03T15:37:46.654Z`) for cut `v11` (`OWB UAT/064_short04_uranus_sideways_v11.mp4`, following `J4400`/`J4525` PASS in merged PRs `#1658` and `#1659`) remains valid and unrevoked.
- **Prior Chief delivery ruling (`J4590`):** `codex` Chief KEEP (`2026-12-04`), PR `#1701` merged on `main` at `940b93563cb6d39c5933a034457d6e46e99dd8a0`.
- **NAS master, cover & repo captions SHA-256 re-verified intact (`2026-12-16T18:52Z`):**
  - `064_short04_uranus_sideways_v11.mp4`: `b24a11ed2be4487955d7d42733f9d60543e4080397a73f0f0c65e38a2283d1fb`
  - `064_short04_uranus_sideways_v11_cover.jpg`: `8ea4df8f5153c7ac5d1fe1dec883994eac8d73760fde5bbda2e29be7fc00a9f0`
  - `064_short04_uranus_sideways_v11_en-GB.srt`: `a82e4f2f3151364d3c90b1d5e0fbcc8a166e3f764fa28589e311ebce50435d9d`
- **Social / Buffer records intact:**
  - `00_Brand/Channel-Setup/social/UPLOADS.json`: `hf4CslHYX_M` registered with `relatedStatus: "pending_studio"`, `relatedVideoId: "7WOH8YGkPgU"`, `coverStatus: "set_studio_readback"`, `bufferStatus: "deferred_7_day_window"`, `publishAt: "2027-01-11T11:30:00Z"`.
  - `00_Brand/Channel-Setup/social/BUFFER_POSTS.json`: no premature posts for `hf4CslHYX_M` (absent), deferred to normal 7-day daily mirror window.
- **Other holds unchanged:** `J4691` (pre-air Rule-35 spacing and Buffer check on `2027-01-09T12:00Z`) and all other holds remain untouched.

## 4. Handoff to Elected Chief (`codex`)

`scripts/jobs.py` (`do_reopen`) restricts releasing a verified hold to the elected Chief (`Only the elected Chief may release a verified hold`), and `macbook-2` is an ordinary MacBook worker while `codex` is the elected Chief (`chief_relay.py status`).

Recommended Chief actions:
1. Review and merge this verification evidence PR.
2. Reopen `J4690` with this live verification evidence so a Studio worker on CDP 9223 (`cdp_tabs.reuse_page`) reloads `hf4CslHYX_M`, preserves all hand edits and existing title/description/cover/captions/disclosures/Private/`publishAt=2027-01-11T11:30:00Z`, sets Related video → `7WOH8YGkPgU`, saves and reload-verifies, and updates `00_Brand/Channel-Setup/social/UPLOADS.json` (`relatedStatus`) + sanitized readback via PR (DO NOT UPLOAD AGAIN; no pinned comment; normal 7-day Buffer mirror; no spend; no release of `J4691` or any other hold).
3. Close `J6176` as `done`.
