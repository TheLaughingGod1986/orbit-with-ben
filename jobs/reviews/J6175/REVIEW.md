# J6175 Condition Verification Review — J4678 (OWB 064 Parent Long `7WOH8YGkPgU` Public Gate)

- **Verification Job:** `J6175` (`Verify condition for J4678`)
- **Target Job (`recheck_of`):** `J4678` (`OWB 064 Mercury Short: Related link and pre-air spacing verification`)
- **Parent Long:** `OWB:064` — *Solar System Explained: Every Planet in 12 Minutes* (`7WOH8YGkPgU`)
- **Target Short:** `LE2AFNPMdGQ` — *Why Does Water Ice Survive 430°C Heat on Mercury?* (v03, Private scheduled `2027-01-15T11:30:00Z`)
- **Reviewer / Agent:** `macbook-2` (worker; read-only verification only)
- **Verified At:** `2026-12-16T18:19:13Z` – `2026-12-16T18:20:47Z`
- **Verdict:** **CONDITION SATISFIED — PARKED FOR ELECTED CHIEF (`codex`) TO REOPEN `J4678`**
- **Spend / Publishing / Mutations:** `£0.00` / `0` credits. Zero playback, zero upload, zero Studio or schedule mutation.

---

## 1. Waiting Condition Checked

- **`J4678` hold (`hold.type = "public"`):**
  > `Verify 7WOH8YGkPgU is actually Public before setting Related on existing LE2AFNPMdGQ. Parent scheduled 2026-12-16T18:00Z. Then retain pre-air spacing and Buffer checks per brief.`
- **`J4678` `remaining_action`:**
  > `J4759: retain Related hold; 13 Jan check Pluto aired + Uranus mature >=32.5%; otherwise 2 real buffers and urgent Chief remedy. See jobs/reviews/J4759/REVIEW.md.`

---

## 2. Live Public Read-Back Evidence (`2026-12-16T18:19Z–18:20Z`)

Public status was verified directly from three independent signed-out YouTube endpoints with **zero video playback** (not inferred from the scheduled date):

1. **YouTube Watch Page `ytInitialPlayerResponse`** (`https://www.youtube.com/watch?v=7WOH8YGkPgU`, fetched `2026-12-16T18:19:13Z`, HTTP 200):
   - `playabilityStatus.status`: `"OK"` (`reason`: `null`)
   - `videoDetails.videoId`: `"7WOH8YGkPgU"`
   - `videoDetails.title`: `"Solar System Explained: Every Planet in 12 Minutes"`
   - `videoDetails.channelId`: `"UC_esArsDKd3GJvOkeO0DUog"` (`Orbit With Ben`)
   - `videoDetails.isPrivate`: `false`
   - `videoDetails.isLiveContent`: `false`
   - `videoDetails.lengthSeconds`: `"702"`
   - `microformat.playerMicroformatRenderer.isUnlisted`: `false`
   - `microformat.playerMicroformatRenderer.publishDate`: `"2026-12-16T10:00:05-08:00"` (`2026-12-16T18:00:05Z`)
   - `microformat.playerMicroformatRenderer.uploadDate`: `"2026-12-16T10:00:05-08:00"`
2. **YouTube Public Channel Atom Feed** (`https://www.youtube.com/feeds/videos.xml?channel_id=UC_esArsDKd3GJvOkeO0DUog`, fetched `2026-12-16T18:20:47Z`, HTTP 200 — public-only feed):
   - Top entry lists `<yt:videoId>7WOH8YGkPgU</yt:videoId>`, `<title>Solar System Explained: Every Planet in 12 Minutes</title>`, `<published>2026-12-16T18:00:05+00:00</published>`, `<updated>2026-12-16T18:00:06+00:00</updated>`.
3. **YouTube Public oEmbed Endpoint** (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=7WOH8YGkPgU&format=json`, fetched `2026-12-16T18:19:13Z`, HTTP 200):
   - `title`: `"Solar System Explained: Every Planet in 12 Minutes"`
   - `author_name`: `"Orbit With Ben"`
   - `author_url`: `"https://www.youtube.com/@OrbitWithBen"`
4. **Target Short Sanity Check (`LE2AFNPMdGQ`):**
   - Signed-out oEmbed (`https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=LE2AFNPMdGQ&format=json`, `2026-12-16T18:19Z`) returned `HTTP 403 Forbidden`, consistent with remaining Private/scheduled for `2027-01-15T11:30:00Z`.

---

## 3. Original Gates, Approvals & Downstream Constraints Checked

- **Ben's Exact-v03 Cut Approval (`J3903` / `OWB-J3964`):** Valid (`2026-11-27T23:52:50.146Z`), recorded in `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short01_testA_opening/07_Upload-Package/PACKAGE_MANIFEST.json` and `jobs/reviews/J3964/CHIEF_RULING.md`:
  - Master SHA-256: `538464b9addf45088affe5e09146cec7324351d2e18552a41d66bb4d89bac402`
  - Cover SHA-256: `0e5b993776582f461091268acec11f8c4a34c8a320428605898ae7b884a3054e`
  - Captions SHA-256 (`en-GB`): `a61a737048188667682e566a9f7ec78e08ca704dd836db231d86c6d2207fa603`
- **Chief KEEP Delivery Ruling (`J3964`):** Codex acting Chief, 3 Dec 2026 (`jobs/reviews/J3964/CHIEF_RULING.md`, PR #1700 merged `0ad942a694`; delivery PR #1698 merged `533d395832`). Existing upload `LE2AFNPMdGQ` is retained Private scheduled `2027-01-15T11:30:00Z` (`DO NOT UPLOAD AGAIN`) and registered in `00_Brand/Channel-Setup/social/UPLOADS.json` (`relatedStatus: "pending_studio"`, `relatedVideoId: "7WOH8YGkPgU"`, `coverStatus: "set_studio_readback"`, `bufferStatus: "deferred_7_day_window"`).
- **Chief Spacing Ruling (`J4759`):** Codex acting Chief, 4 Dec 2026 (`jobs/reviews/J4759/REVIEW.md`, PR #1716 merged `e55ea94fa5`). All original gates remain intact:
  - `J4678` is **NOT** spacing-approved yet. After setting Related video `LE2AFNPMdGQ -> 7WOH8YGkPgU` (reloading Studio CDP 9223 via `cdp_tabs.reuse_page`, preserving any hand edits, title, description, cover, captions, disclosures, privacy, and `publishAt`, updating `UPLOADS.json` via PR, and leaving Buffer on its normal 7-day mirror window), `J4678` **must retain a typed `input` wait to `2027-01-13T12:00:00Z`** to confirm the Pluto Short (`J3065`, done) actually aired and to read `hf4CslHYX_M` mature stayed-to-watch (`>= 48 h`, `>= 100` views, `>= 32.5%`), escalating immediately to the elected Chief if unmet.
  - Independent read-only checkpoint `J4761` (`2027-01-06T12:00:00Z`) remains untouched.
- **Studio Thread Check (`#2029` read to `#7781069405`):** No retraction, cancellation, or change affecting `7WOH8YGkPgU` or `LE2AFNPMdGQ`.

---

## 4. Handoff to Elected Chief

`macbook-2` is a worker and cannot release a verified external hold (`scripts/jobs.py` `do_reopen` restricts hold release to the elected Chief; `chief_relay.py status` shows `codex` as elected Chief). `J6175` is therefore parked for the elected Chief to:

1. Review and merge this verification PR (`jobs/reviews/J6175/REVIEW.md`).
2. Reopen `J4678` with the verified public-parent evidence (`7WOH8YGkPgU` live Public since `2026-12-16T18:00:05Z`) so the Studio worker can set Related video `LE2AFNPMdGQ -> 7WOH8YGkPgU` and then re-hold `J4678` on the `2027-01-13T12:00:00Z` pre-air Rule 35 spacing & Buffer check per `J4759`.
3. Close `J6175` as `done`.
