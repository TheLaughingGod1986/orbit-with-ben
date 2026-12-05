# J4488 OWB 031 Magnetic Field Flip Series Listing Fixes Receipt (2 Dec 2026)

- **Job:** `J4488` (Acting Chief `codex` authorisation from `J4485` ruling in `jobs/reviews/J4485/REVIEW.md` and the evening `J4485` section of `05_Analytics/live_fixes/2026-12-02.md`, under `05_Analytics/LEARNINGS.md` rule 20)
- **Film / Video:** `OWB:031` — `G5uMANXHtNU` (*What Happens When Earth's Magnetic Field Flips? (183 Times So Far)*)
- **Channel:** `UC_esArsDKd3GJvOkeO0DUog` (*Orbit With Ben*)
- **Worker:** `gemini` (Mac mini Studio specialist lane, CDP `9223` reusing existing `studio.youtube.com` tab `0686D0808436B4786CC8C3E708B4E8C5` under `07_Content-Ops/scripts/desk-lock.sh studio`, plus authenticated YouTube Data API v3)
- **Local raw receipts & stills (Mini, not committed):** `~/_desk/J4488/` (`before_api.json`, `before_studio.json`, `before_master_layout_sheet.png`, `fix1_playlist_receipt.json`, `fix2_endscreen_receipt.json`, `fix3_desc_receipt.json`, `after_api.json`, `after_studio.json`, `verify_summary.json`, `after_layout_contact_sheet.png`, `stills_after/*.png`, `master_end_frames/*.png`)
- **Spend / policy:** £0 spend, no upload, no public watch/Shorts page opened or played, no title/thumbnail/Test & Compare edit or reset, no optional third end-screen element, no privacy/schedule/media/Buffer change, no separate pinned-comment or upcoming-Short work, no audio or motion perception claimed, no new film-stage PASS granted.

## 1. Fresh Pre-Edit Preflight Baseline (`21:53:42Z` – `21:54:04Z`)

### Authenticated YouTube Data API v3 (`2026-12-02T21:53:42Z`)

- **Channel:** `UC_esArsDKd3GJvOkeO0DUog` (*Orbit With Ben*)
- **Video `G5uMANXHtNU`:** `privacyStatus: public`, `uploadStatus: processed`, `publishAt: null`, `publishedAt: 2026-12-02T18:00:08Z`, `madeForKids: false`, `duration: PT9M31S`, `caption: true`, `categoryId: 28`, `tags: 14`
- **Title:** `What Happens When Earth's Magnetic Field Flips? (183 Times So Far)`
- **Description:** `4486` chars (`sha256: 2357e624e2127726c07c519f066a868b537ceb4f0b78b45a3b07e4f787660c1a`), exact byte-for-byte match to the approved `J4485` rollback text; series playlist and Titan links absent; `Sources:` directly beneath `8:00 Poles All Over the Sky`.
- **Titan target `T3cBBss1F60`:** `privacyStatus: public`, exact live title `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)`, member of `PLOw2VKzGCOWU` at position `10`.
- **Playlist `PLOw2VKzGCOWU`:** exact title `What Would Happen If…: Black Holes, Neutron Stars and Extreme Space`, `privacyStatus: public`, `13` items; `G5uMANXHtNU` absent (`[]`).
- **Captions:** `en` (`asr`, `serving`, `AUieDaaQomHXPzOAWPbV0QWskL3u_Pze6kps8HaXO_ZPEZEwqzc`) and `en-GB` (`standard`, `serving`, `AUieDaYnyR-dB-0fNEg5cAOWoPdHLUfMy6wL6UyeD6cMZruz`).
- **Top comments:** `[]` (separate pinned-comment job out of scope).

### Signed-In Studio CDP `9223` Baseline (`/edit` `21:53:53Z`, `/editor` `21:54:04Z`)

- **Channel & video state:** `UC_esArsDKd3GJvOkeO0DUog`, `VIDEO_PRIVACY_PUBLIC`, `VIDEO_STATUS_PROCESSED`, `VIDEO_HAS_ALTERED_CONTENT_YES`, title and `4486`-char description byte-identical to Data API v3; `ytcp-video-metadata-playlists` dropdown read `Select`.
- **Running Thumbnail Test & Compare `T021` (`videoCreatorExperiment`):**
  - `experimentId: 1`, `state: CREATOR_EXPERIMENT_STATE_STARTED`
  - `experimentStartTime: 1796234413 s, 655633469 ns`
  - `armCount: CREATOR_EXPERIMENT_ARM_COUNT_3` (`hasThumbnails: true`, `hasTitles: false`), 3 custom thumbnail arms (`custom_1`, `custom_2`, `custom_3`, version `v=6af0fa17`).
- **End screen (`get_creator_endscreens[0]`, `startMs: 550720`, `550.720–570.720 s`):**
  - Element 1: `id: 9517340986621208356` — `Subscribe` (`isSubscribe: true`, `left: 0.822807`, `top: 0.5490654`, `width: 0.15438597`, `offsetMs: 0`, `durationMs: 20000`).
  - Element 2: `id: 9517340986621210047` — `Video: Best for viewer` (`VIDEO_TYPE_BEST_FOR_VIEWER`, `left: 0.022807017`, `top: 0.52492213`, `width: 0.322807`, `offsetMs: 0`, `durationMs: 20000`).

## 2. Private-Master End-Screen Frame Inspection (`550.720–570.720 s`)

Because the MacBook `J4485` frame directory was local to that machine, 9 frames spanning all 4 shots in `cuts_v02.json` across `550.720–570.720 s` were extracted directly from the private NAS master (`031_what_happens_when_earths_magnetic_field_flips_master_v02.mp4`) and visually inspected with the exact proposed playlist rectangle (`left: 0.022807017`, `top: 0.13084112`, `width: 0.322807`) and existing Subscribe circle (`left: 0.822807`, `top: 0.5490654`, `width: 0.15438597`) overlaid (`~/_desk/J4488/before_master_layout_sheet.png`):

| Cut (`cuts_v02.json`) | Interval | Sampled timestamps | Layout & credit clearance check |
|---|---|---|---|
| `R53` (`nasa_svs_3822_magfield_left.mp4`) | `547.72–553.12 s` | `550.8 s`, `552.5 s` | Upper-left playlist box sits over dark background/outer field lines; bottom-left `NASA` credit and Subscribe completely clear. |
| `R53` (`iss030e078095_aurora_timelapse.mp4`) | `553.12–558.56 s` | `554.0 s`, `557.5 s` | Upper-left playlist box sits over upper limb/space; bottom-left `NASA` credit and Subscribe completely clear. |
| `R54` (`PIA14909.jpg`) | `558.56–563.44 s` | `559.5 s`, `562.5 s` | Upper-left playlist box sits over dark space above ring plane, clear of Titan, Saturn's rings, bottom-left `NASA/JPL-Caltech/Space Science Institute` credit, and Subscribe. |
| `R54` (`PIA20016.jpg`) | `563.44–570.80 s` | `564.5 s`, `568.0 s`, `570.0 s` | Upper-left playlist box sits over upper-left haze clear of centre subject, bottom-left `NASA/JPL-Caltech/Univ. of Idaho` credit, and Subscribe. |

## 3. Approved Fixes Applied (`G5uMANXHtNU` Only)

1. **Fix 1 — Playlist membership (`2026-12-02T21:56:02Z`):** Added `G5uMANXHtNU` to `PLOw2VKzGCOWU` via authenticated YouTube Data API v3 `playlistItems.insert` (`id: UExPdzJWS3pHQ09XVS4zMDg5MkQ5MEVDMEM1NTg2`, position `13`, `public`; playlist count `13 -> 14`).
2. **Fix 2 — End screen (`2026-12-02T21:57:34Z`):** In signed-in Studio CDP `9223` End Screens modal, deleted only `Video: Best for viewer` (`9517340986621210047`), kept `Subscribe: Orbit With Ben` (`9517340986621208356`) and `550.720–570.720 s` (`9:10:18 – 9:30:18`) timing unchanged, added Playlist `PLOw2VKzGCOWU` (*What Would Happen If…: Black Holes, Neutron Stars and Extreme Space*, showing `14 videos`) at the audited upper-left snap slot, kept exactly 2 elements (no optional third Titan element), and saved cleanly.
3. **Fix 3 — Description (`2026-12-02T22:00Z`, 0 dialogs):** Verified live Studio textbox matched the approved rollback SHA-256 (`2357e624e2127726c07c519f066a868b537ceb4f0b78b45a3b07e4f787660c1a`, `4486` chars), inserted the exact two approved lines once directly between `8:00 Poles All Over the Sky` and `Sources:`, verified exact target length (`4711` chars) and SHA-256 (`fe33f611bacbc84f788ceb4cdd7c924607c2076a96539ae2a8ed19568259c61e`) before clicking Save, and saved with zero dialogs.

```text
More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU
Next in the series, What Would Happen If You Landed on Titan? (Seas of Liquid Gas): https://www.youtube.com/watch?v=T3cBBss1F60
```

## 4. Full Reload & Read-Back Verification (`22:01:55Z` – `22:02:16Z`)

### Authenticated YouTube Data API v3 (`2026-12-02T22:01:55Z`)

- **Fix 1 confirmed:** `PLOw2VKzGCOWU` has `14` items (`13 -> 14`); `G5uMANXHtNU` appears once at position `13` (`UExPdzJWS3pHQ09XVS4zMDg5MkQ5MEVDMEM1NTg2`, `public`); `T3cBBss1F60` remains at position `10`.
- **Fix 3 confirmed:** `G5uMANXHtNU` description reads `4711` chars, `sha256: fe33f611bacbc84f788ceb4cdd7c924607c2076a96539ae2a8ed19568259c61e` — exact byte-for-byte match to the approved proposed text.
- **Protected fields byte-identical:** `title`, `tags` (14), `categoryId` (`28`), `status` (`public`, `processed`, `publishAt: null`, `madeForKids: false`), `contentDetails` (`PT9M31S`, `caption: true`), `captions` (2 tracks), `commentThreads` (`[]`), and sibling longs (`T3cBBss1F60`, `F-jImX5h7ws`, `6bbbvfCx6zY`).

### Fresh Studio CDP `9223` Reload (`/editor` `22:02:07Z`, `/edit` `22:02:16Z`)

- **Fix 1 confirmed in Studio:** `ytcp-video-metadata-playlists` dropdown reads `What Would Happen If…: Black Holes, Neutron Stars and Extreme Space`.
- **Fix 2 confirmed in Studio (`get_creator_endscreens[0]`, `startMs: 550720`):** Exactly `2` elements:
  1. `id: 9517340986621208356` — `Subscribe` (`isSubscribe: true`, `left: 0.822807`, `top: 0.5490654`, `width: 0.15438597`, `offsetMs: 0`, `durationMs: 20000`) — **unchanged**.
  2. `id: 1599059444606919937` — `Playlist` (`playlistId: PLOw2VKzGCOWU`, `left: 0.022807017`, `top: 0.13084112`, `width: 0.322807`, `offsetMs: 0`, `durationMs: 20000`) — **exact audited target**.
- **Fix 3 confirmed in Studio:** `get_creator_videos` description matches `4711` chars, `sha256: fe33f611bacbc84f788ceb4cdd7c924607c2076a96539ae2a8ed19568259c61e`.
- **Running `T021` Test & Compare preserved to the nanosecond:** `experimentId: 1`, `CREATOR_EXPERIMENT_STATE_STARTED`, `CREATOR_EXPERIMENT_ARM_COUNT_3`, `experimentStartTime: 1796234413 s / 655633469 ns`, `hasThumbnails: true`, `hasTitles: false`, all 3 custom thumbnail arms `v=6af0fa17` intact.
- **Post-save paused layout verification:** 4 paused Studio End Screen stills (`551.5 s`, `555.5 s`, `560.5 s`, `567.0 s` in `~/_desk/J4488/after_layout_contact_sheet.png`) visually verified clean with `Save` disabled and zero overlap with subjects or bottom-left credits.

## 5. Rollback & Final Description Record (`G5uMANXHtNU`)

- **Rollback description (`4486` chars, `sha256: 2357e624e2127726c07c519f066a868b537ceb4f0b78b45a3b07e4f787660c1a`):** exact pre-edit text archived in `05_Analytics/live_fixes/2026-12-02.md` (lines 173–194) and `~/_desk/J4488/before_api.json`.
- **Verified live description (`4711` chars, `sha256: fe33f611bacbc84f788ceb4cdd7c924607c2076a96539ae2a8ed19568259c61e`):** exact proposed text from `05_Analytics/live_fixes/2026-12-02.md` (lines 145–169), confirmed byte-for-byte in `~/_desk/J4488/after_api.json` and `~/_desk/J4488/after_studio.json`.
- **Rollback playlist item ID:** `UExPdzJWS3pHQ09XVS4zMDg5MkQ5MEVDMEM1NTg2` (position `13` in `PLOw2VKzGCOWU`).
- **Rollback end-screen elements:** previous `Video: Best for viewer` (`9517340986621210047`, `left: 0.022807017`, `top: 0.52492213`, `width: 0.322807`, `offsetMs: 0`, `durationMs: 20000`) replaced by Playlist `PLOw2VKzGCOWU` (`1599059444606919937`, `left: 0.022807017`, `top: 0.13084112`, `width: 0.322807`, `offsetMs: 0`, `durationMs: 20000`); Subscribe `9517340986621208356` untouched.
