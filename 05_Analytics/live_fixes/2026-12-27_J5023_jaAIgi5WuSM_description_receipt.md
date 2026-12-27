# Live fix result: OWB 034 Pluto long `jaAIgi5WuSM` Uranus series line update (J5023)

- **Authorization:** Gemini elected acting-Chief ruling (`J5022`, 6 Dec 2026, audit PR `#1784` reviewed at `fa10e9c2a1c939f2767161c7140d5cb57831b24d` and merged as `9ba466b5146ff672e3da8ef0539b9fa53851dab2`), updated by Chief (Claude) on 25 Dec 2026 14:55Z (033 Uranus replaced by v07b `6mxqkWoUiPk`, `J6920`; superseded `oASsmqZfWU4` stays Private) and on 27 Dec 2026 19:44Z (verified `6mxqkWoUiPk` Public via `J7246`/`J7248`, exact live title `'Uranus Facts: What Knocked This Planet Onto Its Side?'` replacing the 7 Dec wording). Authorises ONLY this single bounded live description line-7 edit on `jaAIgi5WuSM` and reconciliation of its editable local records. No science claim, audiovisual review, or film-stage PASS is claimed or granted.
- **Worker:** `gemini` on Mac mini (`studio` specialist lane), 27 December 2026.
- **Channel:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`), verified on both Orbit Studio CDP `9223` (`ytcfg.get('CHANNEL_ID')` + `get_creator_videos` + `/editor` `get_creator_endscreens`, reusing the existing `studio.youtube.com` tab via `cdp_tabs.reuse_page`, `tabs: 2 -> 2`, under `desk-lock studio`) and authenticated YouTube Data API v3 (`channels.list`, `videos.list`, `captions.list`, `playlistItems.list`, `commentThreads.list`).
- **Outcome:** **APPLIED AND RELOAD-VERIFIED DIRECTLY IN YOUTUBE STUDIO** (`POST https://studio.youtube.com/youtubei/v1/video_manager/metadata_update?alt=json` HTTP `200` at `2026-12-27T21:01:07Z`). No Google sensitive-action reauthentication modal appeared; Data API fallback was not used.
- **Scope & safety:** No public watch page or Short was opened or played. No spend (`£0`), upload, recut, privacy change, end-screen edit, T044 change, playlist edit, pinned comment edit, or Buffer change was made. `J4746`, `J4000`, `J2986`, `J4294`, and `J4754` were left untouched. Raw local dumps stay outside git in `~/_desk/J5023/`.

## 1. Pre-edit verification (Data API `2026-12-27T20:56:15.473Z`; Studio CDP 9223 hard reload `2026-12-27T20:57:42Z`)

- **Channel:** `UC_esArsDKd3GJvOkeO0DUog` (Orbit With Ben).
- **033 Uranus long `6mxqkWoUiPk` (v07b, `J6920`, confirmed in `UPLOADS.json` and `033/status.json`):**
  - `privacyStatus: public`, `uploadStatus: processed`, `publishedAt: 2026-12-27T18:00:04Z`, `publishAt: null`.
  - Exact live title: `Uranus Facts: What Knocked This Planet Onto Its Side?` (matches Chief's 27 Dec 19:44Z ruling verbatim).
  - Superseded `oASsmqZfWU4`: `privacyStatus: private`, `publishAt: null` (untouched).
- **034 Pluto long `jaAIgi5WuSM` (*Why Does Pluto Have a Heart? (And Why It Has Zero Craters)*):**
  - Observed scheduled transition to Public: `VIDEO_PRIVACY_PUBLIC` / `public`, `VIDEO_STATUS_PROCESSED` / `processed`, `publishedAt: 2026-12-06T18:00:28Z` (`timePublishedSeconds: 1796580028`), `publishAt: null`.
  - Protected settings: `madeForKids: false` (`VIDEO_MADE_FOR_KIDS_NOT_MFK`), `VIDEO_HAS_ALTERED_CONTENT_YES`, `categoryId: 28`, `defaultLanguage: en-GB`, `defaultAudioLanguage: en-GB`, `12` tags, `2` serving caption tracks (`en-GB` standard `AUieDaYo6bsCUGFrEpUYgXV4a6BzYGzidGU1Tg8KlzPWrUdT5YN741n2_c69VRbHLKQ` + `en` ASR), Real Worlds playlist `PLdoEpeiktw_Y` (position `13`), pinned comment `UgxnkZIuE_F-3GuCMut4AaABAg` (text SHA-256 `96a5a0aa1581975fc3334cbc45a1ab9d26923649bbd7039153031e8f1d820beb`), 3-way thumbnail-only Test & Compare T044 (`CREATOR_EXPERIMENT_STATE_FINISHED`, `CREATOR_EXPERIMENT_ARM_1`, `experimentId: 1`), end screen `Subscribe` (`17357792979098779324`) + `VIDEO_TYPE_BEST_FOR_VIEWER` (`17357792979098776509`, `startMs: 626933`, `durationMs: 20000` — set by `J5265`), `#save` disabled (`true`).
  - Live description before: `4,601` chars / `4,625` UTF-8 bytes, SHA-256 `6add821a8bfa6e8a53b2ab0b819b090913857f582e931c5f2980675ed88e478e` — exact byte-for-byte match across Studio DOM, Studio Creator API, and Data API v3 (no hand edit or drift detected).
  - Preserved prefix before line 7: `712` chars / `720` UTF-8 bytes, SHA-256 `3b2fa1cd63ef9885fe7088bd0bc6aca9d969e48dca23d656741d1424f6b9e778`.
  - Preserved suffix after line 7: `3,810` chars / `3,826` UTF-8 bytes, SHA-256 `cd601a822b91e9f70295064eb2b66dc5493dfe38813f882a126c82969540878a`.

## 2. Studio edit (`2026-12-27T21:01:07Z`)

- Reused the existing `studio.youtube.com` tab on CDP `9223` via `cdp_tabs.reuse_page(ctx, "studio.youtube.com")` (`tabs: 2 -> 2`) under `desk-lock studio`.
- Hard-reloaded `https://studio.youtube.com/video/jaAIgi5WuSM/edit` first and re-verified exact before SHA-256 `6add821a8bfa6e8a53b2ab0b819b090913857f582e931c5f2980675ed88e478e`.
- Replaced ONLY line 7 inside `#description-textarea #textbox`:
  - **Old:** `More in the Real Worlds series: Why Knocked-Sideways Uranus Has 21-Year Winters`
  - **New:** `More in the Real Worlds series: Uranus Facts: What Knocked This Planet Onto Its Side? (https://www.youtube.com/watch?v=6mxqkWoUiPk)`
- Verified exact byte-for-byte DOM match (`4,653` chars / `4,677` UTF-8 bytes, SHA-256 `c39e6c57daf5b0729d44f9f6ee0bbfa4a10f69c33110f734fbaeedf03f5be2ae`) BEFORE clicking `#save`.
- Clicked `#save`; Studio returned `POST https://studio.youtube.com/youtubei/v1/video_manager/metadata_update?alt=json` HTTP `200` (`saveDisabledAfter: true`, no reauth modal).

## 3. Post-save hard-reload & API read-back (Studio `2026-12-27T21:01:18Z`; Data API `2026-12-27T21:01:28.125Z`)

- **Description:** `4,653` chars / `4,677` UTF-8 bytes (`+52` chars / `+52` UTF-8 bytes exact delta), SHA-256 `c39e6c57daf5b0729d44f9f6ee0bbfa4a10f69c33110f734fbaeedf03f5be2ae` — exact byte-for-byte match across Studio DOM, Studio Creator API, and YouTube Data API v3; `#save` disabled (`true`).
- **Preserved segments verified byte-identical:**
  - Prefix before line 7: `712` chars / `720` UTF-8 bytes, SHA-256 `3b2fa1cd63ef9885fe7088bd0bc6aca9d969e48dca23d656741d1424f6b9e778`.
  - Suffix after line 7: `3,810` chars / `3,826` UTF-8 bytes, SHA-256 `cd601a822b91e9f70295064eb2b66dc5493dfe38813f882a126c82969540878a`.
- **Protected fields programmatically verified unchanged (`dataApiProtectedFieldDiffs == {}`, `studioProtectedFieldDiffs == {}`, `endscreensIdentical == true`):**
  - `title`: `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`
  - `chapters`: all 7 chapter lines preserved byte-for-byte (SHA-256 `68d40a84db74c2baabe2358d747725fcda3759470b1856a18a0d88cb8ce5e9a4`)
  - `tags`: identical `12` tags; `categoryId`: `28`; `defaultLanguage` / `defaultAudioLanguage`: `en-GB` / `en-GB`
  - `thumbnails` & Test & Compare `T044` (`videoCreatorExperiment`, 3 arms, `CREATOR_EXPERIMENT_STATE_FINISHED`, `CREATOR_EXPERIMENT_ARM_1`, `experimentId: 1`): unchanged
  - `end screen`: byte-identical via `/editor` `get_creator_endscreens` (`Subscribe` `17357792979098779324` + `VIDEO_TYPE_BEST_FOR_VIEWER` `17357792979098776509`, `startMs: 626933`, `durationMs: 20000`). Note: live end screen remains `Subscribe + Best for viewer` from `J5265` (9 Dec 2026) and was preserved untouched because `J5023` authorised ONLY the single description series-line edit.
  - `captions`: identical `2` serving tracks (`en-GB` standard + `en` ASR)
  - `playlist`: `PLdoEpeiktw_Y` membership intact (`jaAIgi5WuSM` position `13`, `6mxqkWoUiPk` position `10`)
  - `pinned comment`: `UgxnkZIuE_F-3GuCMut4AaABAg` intact (text SHA-256 `96a5a0aa1581975fc3334cbc45a1ab9d26923649bbd7039153031e8f1d820beb`)
  - `privacy` / `status` / `audience` / `disclosure`: `VIDEO_PRIVACY_PUBLIC` / `public`, `VIDEO_STATUS_PROCESSED` / `processed`, `publishedAt: 2026-12-06T18:00:28Z`, `madeForKids: false`, `VIDEO_MADE_FOR_KIDS_NOT_MFK`, `VIDEO_HAS_ALTERED_CONTENT_YES`
  - `033 Uranus` (`6mxqkWoUiPk`) and superseded `oASsmqZfWU4`: unchanged
  - `Buffer`: untouched (`BUFFER_POSTS.json` SHA-256 `68ca0c513f1f7025edff58037bbfa3fdaeb6d6bd1f398b7291210c9fc3d4c568`)

## 4. Sanitised evidence & local records updated in this commit

- `05_Analytics/live_fixes/2026-12-27_J5023_jaAIgi5WuSM_BEFORE.json`
- `05_Analytics/live_fixes/2026-12-27_J5023_jaAIgi5WuSM_AFTER.json`
- `05_Analytics/live_fixes/2026-12-27_J5023_jaAIgi5WuSM_RESULT.json`
- `05_Analytics/live_fixes/2026-12-27_J5023_jaAIgi5WuSM_description_receipt.md`
- `02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/11_Upload-Package/Descriptions/pluto_frozen_heart_long_description_v01.txt` (updated line 7 only; file SHA-256 with trailing LF `14f2a821bd9d8bd0ee3ce20bd357f0201fc092c0a259e8d540d2d60f428b75e6`, stripped SHA-256 `c39e6c57daf5b0729d44f9f6ee0bbfa4a10f69c33110f734fbaeedf03f5be2ae`; immutable `PACKAGE_MANIFEST.json`, `PACKAGE_UPLOAD_RESULT_2026-11-28T00-22-30-785Z.json`, `Captions/en-GB.srt`, `Chapters/pluto_frozen_heart_chapters_v02.txt`, `Tags/pluto_frozen_heart_long_tags_v01.txt`, and `Titles/pluto_frozen_heart_titles_v01.txt` untouched)
- `02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/status.json` & regenerated `STATUS.md` (recorded observed scheduled transition to Public on `2026-12-06T18:00:28Z` — not an agent privacy change — and `J5023` completion)
- `00_Brand/Channel-Setup/social/UPLOADS.json` (`videos["jaAIgi5WuSM"]`: recorded observed scheduled transition `private -> public` with explicit `privacyObservedNote` noting observed scheduled release and not an agent privacy change, plus `readbackAt` and description metadata only; all media hashes, paths, `registeredAt`, `publishAt`, `social`, and `bufferStatus` preserved untouched)
