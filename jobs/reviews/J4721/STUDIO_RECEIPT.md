# J4721 Studio receipt — OWB 064 Short 2 (`EGSkSBCdQX8`) Related video set to `7WOH8YGkPgU`

Gemini covering as Studio specialist worker (`gemini`). No worker PASS or merge granted; PR opened for Chief review/merge.

## Channel, parent, and fresh pre-edit read

- Executed under `07_Content-Ops/scripts/desk-lock.sh studio` using `cdp_tabs.reuse_page(ctx, "studio.youtube.com")` on Orbit Studio CDP `9223` (single Studio tab maintained; HOS browser untouched; no sign-in prompt observed; £0 spend).
- **Channel verified:** `UC_esArsDKd3GJvOkeO0DUog` (Orbit With Ben) on both parent and Short.
- **Parent verified Public:** `7WOH8YGkPgU` — *"Solar System Explained: Every Planet in 12 Minutes"*:
  - Signed-out oEmbed HTTP `200` and watch page `ytInitialPlayerResponse` (`playabilityStatus.status="OK"`, `isPrivate=false`, `isUnlisted=false`, `publishDate="2026-12-16T18:00:05+00:00"`).
  - Studio hard-reload read (`2026-12-16T18:35:01.853197+00:00`): `VIDEO_PRIVACY_PUBLIC`, 3-way thumbnail-only experiment `T045` (`CREATOR_EXPERIMENT_STATE_STARTED`, untouched).
- **Short fresh pre-edit hard-reload read (`2026-12-16T18:34:15.292437+00:00`):** `EGSkSBCdQX8` — *"Why Is Venus 464°C While Uranus Drops to −224°C?"*, `VIDEO_PRIVACY_PRIVATE`, Scheduled `2027-01-02T11:30:00+00:00` (`1798889400`), Not Made for Kids (`VIDEO_TARGETED_AUDIENCE_ALL`), 9 tags, description raw SHA-256 `df453bcd1ce07c15e373a6001ddbbdcfee75436acd2efd2157278f835a0700bc` (1,780 chars / 1,806 UTF-8 bytes — byte-for-byte match with `PACKAGE_MANIFEST.json`), Related video `None` (`videoLinkageShortsAttribution: null`), Save disabled.

## Related-only edit, save, and hard-reload verification

1. Opened `#linked-video-editor-link` (`Related video`) and filtered `ytcp-video-pick-dialog input#search-yours` by `7WOH8YGkPgU`.
2. Verified the single returned `ytcp-entity-card` matched *"Solar System Explained: Every Planet in 12 Minutes"* with `7WOH8YGkPgU` confirmed in `outerHTML`.
3. Selected the card (`2026-12-16T18:34:18.456544+00:00`), verified at `2026-12-16T18:34:19.117893+00:00` that only Related video changed (title and description raw SHA-256 unchanged, Save enabled), and clicked `#save` (`2026-12-16T18:34:19.244633+00:00`). Save returned to disabled (`2026-12-16T18:34:44.693018+00:00`).
4. **Hard-reload read-back verified (`Page.reload(ignoreCache=True)` -> read `2026-12-16T18:35:10.044322+00:00`–`18:35:13.999303+00:00`):**
   - Server response `creator/get_creator_videos` (HTTP `200` at `2026-12-16T18:35:10.044322+00:00`) returned `7WOH8YGkPgU` at `videos[0].videoLinkageShortsAttribution.links[0].targetExternalVideoId`.
   - Studio UI `#linked-video-editor-link` displayed *"Related video / Solar System Explained: Every Planet in 12 Minutes"*, Save disabled.
   - Channel (`UC_esArsDKd3GJvOkeO0DUog`), title, description raw SHA-256 (`df453bcd1ce07c15e373a6001ddbbdcfee75436acd2efd2157278f835a0700bc`), 9 tags, Not Made for Kids, `VIDEO_PRIVACY_PRIVATE`, scheduled publish `2027-01-02T11:30:00+00:00`, and empty `videoCreatorExperiment` all verified 100% unchanged.

## Lesson 8 live-state check & records updated

- No hand edits differed from `PACKAGE_MANIFEST.json` or `UPLOADS.json`. (Short 2's live description line 1 keeps the original parent title wording alongside `https://youtu.be/7WOH8YGkPgU`; preserved untouched per brief.)
- Updated `00_Brand/Channel-Setup/social/UPLOADS.json` for `EGSkSBCdQX8`: `relatedStatus` -> `wired_studio_reload_verified`, `relatedJob` -> `J4721`, `relatedVerifiedAt` & `readbackAt` -> `2026-12-16T18:35:10Z`, `descriptionSha256` -> `df453bcd1ce07c15e373a6001ddbbdcfee75436acd2efd2157278f835a0700bc`.
- Left `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/status.json` and `STATUS.md` untouched to avoid merge conflicts with open PR #2052 (`J5526`).
- Preserved untouched: live title, description, tags, cover/tests, captions, disclosure, privacy, schedule, Buffer, all media, and all immutable manifests and hashes.
