# Live fix result: OWB magnetic-field Short `5qw8oW5Pwpc` Studio Related video complete (J4746, 8 Dec 2026)

- **Authorization:** Elected acting Chief (`codex`) ruling on `J4744` (4 Dec 2026, PR `#1711` reviewed at `db3d583e349f14409a9a84418a0cbc6d5b0a3b02` and merged), approving only the two link fixes for magnetic-field Short `5qw8oW5Pwpc` in `05_Analytics/live_fixes/2026-12-04_J4744_proposals.json`; reopened by Chief (`claude`, 8 Dec 2026) after `J5173` confirmed Orbit Studio CDP `9223` saves no longer prompt Google reauthentication.
- **Worker:** `gemini` on Mac mini, 8 December 2026.
- **Channel:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`), verified on both Orbit Studio CDP `9223` (`ytcfg.get('CHANNEL_ID')`, reusing the existing `studio.youtube.com` tab via `cdp_tabs.reuse_page`, zero new tabs opened) and authenticated YouTube Data API v3 (`channels.list`). All Studio operations ran under `desk-lock studio`.
- **Outcome summary (both J4744 fixes now complete and reload-verified):**
  - **Fix 1 (`studio_related_video`) — APPLIED AND VERIFIED (`2026-12-08T14:57:47Z`):** Selected `G5uMANXHtNU` (*What Happens When Earth's Magnetic Field Flips? (183 Times So Far)*) in the Studio Related video picker on CDP `9223` and clicked `#save` (`video_manager/metadata_update` HTTP `200`, no reauthentication prompt, `#save` returned to disabled). Fresh hard-reload Studio CDP `9223` readback (`2026-12-08T14:58:48Z`) confirms `videoLinkageShortsAttribution: {"links": [{"targetExternalVideoId": "G5uMANXHtNU"}]}` and DOM label `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`. Updated `relatedStatus` to `"set"` in `UPLOADS.json`.
  - **Fix 2 (`description_watch_next_link`) — ALREADY APPLIED (4 Dec PR `#1712`) AND RE-VERIFIED:** Fresh hard-reload Studio CDP `9223` readback (`2026-12-08T14:58:48Z`) and Data API v3 readback (`2026-12-08T14:58:48.929Z`) confirm `1,876` chars, SHA-256 `d927001fa1a31f2ae9fc6a2fbdb87c3ac0eb385acee3aab7969a72f2c2deea43`, byte-identical across Studio DOM, Creator API, and Data API v3. No hand edit detected.
  - **SVS `5587` read-only recheck (`GbELka8Yu9U`):** Checked `2026-12-08T14:55:22Z` via `curl` with browser UA on default, IPv4 (`-4`), and IPv6 (`-6`). All three returned **HTTP 200** (`169.154.143.10` / `2001:4d0:2418:143::10`, 0 redirects). URL was **not** modified.
- **Scope & policy:** Public video/Short pages were never opened or played. No prose, science claim, title, description, tags, cover/test, disclosure, captions, privacy, schedule, Buffer, uploaded-file manifest, or media hash was changed. Spend: £0. Raw local dumps stay outside git in `~/_desk/J4746/`.

## 1. Pre-edit verification (`2026-12-08T14:56:39Z` Studio CDP 9223 / `2026-12-08T14:55:33.257Z` Data API v3)

- **Channel:** `UC_esArsDKd3GJvOkeO0DUog` (Orbit With Ben)
- **Short `5qw8oW5Pwpc`:**
  - Title: `What Happens When Earth's Magnetic Field Flips?`
  - Observed state: `VIDEO_PRIVACY_PUBLIC` / `VIDEO_STATUS_PROCESSED`, published `2026-12-04T11:30:33Z` (`timePublishedSeconds: 1796383833`), `madeForKids: false`, `videoCreatorExperiment: {}`, 2 serving caption tracks (`en` ASR + `en-GB` standard), `#save` disabled (`true`).
  - Live description precondition: `1,876` chars, SHA-256 `d927001fa1a31f2ae9fc6a2fbdb87c3ac0eb385acee3aab7969a72f2c2deea43` — exact byte-for-byte match to the J4744 approved after state already applied in PR `#1712` across Studio DOM, Creator API, and Data API v3 (no hand edit detected).
  - Live Related precondition: `videoLinkageShortsAttribution: null` (Studio UI `Related video: None`).
- **Parent `G5uMANXHtNU`:**
  - Observed state: `public` (published `2026-12-02T18:00:08Z`).
  - Title: `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)` — exact match to the approved link text.

## 2. Edit applied (`2026-12-08T14:57:47Z`)

- Opened the `Related video` picker on `https://studio.youtube.com/video/5qw8oW5Pwpc/edit` via the reused Studio tab on CDP `9223` (after hard reload).
- Located the single matching card `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)` (`G5uMANXHtNU`) and clicked it; Studio updated the dropdown label and enabled `#save` (`saveDisabled: false`).
- Clicked `#save`; no Google `"Verify that it's you"` prompt appeared. Studio returned HTTP `200` on `https://studio.youtube.com/youtubei/v1/video_manager/metadata_update` (`2026-12-08T14:57:45Z`) and `#save` returned to disabled (`saveDisabledAfter: true`).

## 3. Fresh hard-reload and readback verification (`2026-12-08T14:58:48Z` Studio CDP 9223 / `2026-12-08T14:58:48.929Z` Data API v3)

- **Related video:** `videoLinkageShortsAttribution: {"links": [{"targetExternalVideoId": "G5uMANXHtNU"}]}` and Studio UI `Related video: What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`; `#save` is disabled (`true`).
- **Description:** `1,876` chars, SHA-256 `d927001fa1a31f2ae9fc6a2fbdb87c3ac0eb385acee3aab7969a72f2c2deea43` — exact byte-for-byte match across Studio DOM, Creator API, and YouTube Data API v3.
- **Protected fields verified unchanged:**
  - `title`: `What Happens When Earth's Magnetic Field Flips?`
  - `tags`: identical 7 tags; `categoryId`: `28`; `defaultLanguage` / `defaultAudioLanguage`: `en-GB`
  - All Data API v3 fields (`snippet`, `status`, `contentDetails`): byte-identical before vs. after
  - `captions`: identical 2 serving tracks (`en` ASR + `en-GB` standard `English (United Kingdom)`)
  - `thumbnailVersions` & `videoCreatorExperiment`: identical (`{}`, matches 4 Dec baseline)
  - `privacy`: `VIDEO_PRIVACY_PUBLIC` / `public`, `status`: `VIDEO_STATUS_PROCESSED` / `processed`, `publishedAt`: `2026-12-04T11:30:33Z` (`timePublishedSeconds: 1796383833`)
  - `audienceRestriction`: `VIDEO_TARGETED_AUDIENCE_ALL`, `madeForKids: false`, `alteredContentSettings`: `VIDEO_HAS_ALTERED_CONTENT_YES`
  - `Buffer`: untouched (`00_Brand/Channel-Setup/social/BUFFER_POSTS.json` unchanged)

## 4. SVS `5587` read-only recheck (`GbELka8Yu9U`)

- Checked `https://svs.gsfc.nasa.gov/5587/` at `2026-12-08T14:55:22Z` (`curl -sS -L --max-time 15` with browser User-Agent):
  - Default: exit `0` (`http_code=200 remote_ip=2001:4d0:2418:143::10 time_total=0.754047 num_redirects=0 url_effective=https://svs.gsfc.nasa.gov/5587/`)
  - IPv4 (`-4`): exit `0` (`http_code=200 remote_ip=169.154.143.10 time_total=0.775004 num_redirects=0 url_effective=https://svs.gsfc.nasa.gov/5587/`)
  - IPv6 (`-6`): exit `0` (`http_code=200 remote_ip=2001:4d0:2418:143::10 time_total=0.783889 num_redirects=0 url_effective=https://svs.gsfc.nasa.gov/5587/`)
- Previously transient connection refusal has cleared; SVS `5587` is reachable (HTTP `200`). No URL change made.

## 5. Sanitized receipts & local records updated in this commit

- `05_Analytics/live_fixes/2026-12-08_J4746_5qw8oW5Pwpc_BEFORE.json`
- `05_Analytics/live_fixes/2026-12-08_J4746_5qw8oW5Pwpc_AFTER.json`
- `05_Analytics/live_fixes/2026-12-08_J4746_5qw8oW5Pwpc_RESULT.json`
- `05_Analytics/live_fixes/2026-12-08_J4746_5qw8oW5Pwpc_links_receipt.md`
- `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/testA_opening_flip/07_Upload-Package/LIVE_LISTING_2026-12-08_J4746.json` (original `PACKAGE_MANIFEST.json` SHA-256 `6452293e57e4c2b52cdb1a6b29e42571639bd06edc2d81cf761ca5cef3c784f9`, `PACKAGE_UPLOAD_RESULT_2026-11-15T13-21-12-088Z.json` SHA-256 `a76be31eb055d707184f7bb8ea15b0a122792ad763e2ce69c9532f47d1a3a302`, and `LIVE_LISTING_2026-12-04_J4746.json` SHA-256 `f19574b3823da378e78116e2b135849b118e81363b94fe0557558d4b5af84236` preserved untouched)
- `00_Brand/Channel-Setup/social/UPLOADS.json` (`videos["5qw8oW5Pwpc"]`: media `sha256` and upload fields preserved untouched; updated `relatedStatus: "set"`, `relatedSetAt`, `relatedSetJob: "J4746"`, `readbackAt`, `liveListingRecord`)
- `02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/status.json` (`next` updated to record both J4746 fixes verified and `relatedStatus=set`)
- `STATUS.md` (regenerated from film status files)
