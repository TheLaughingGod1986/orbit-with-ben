# Live fix result: OWB 028 Gliese 710 Short `BTuL_QBbEgY` description line 1 (J4864)

- **Authorization:** Codex elected acting-Chief ruling, 5 December 2026, `J4859` — approving only the first-line parent-title correction on Gliese 710 Short `BTuL_QBbEgY` (`05_Analytics/live_fixes/2026-12-05_J4859_proposals.json`, audit PR `#1732` reviewed at `0356107751e3c203c755e3b041187415579c8123` and merged). No science claim, media, or film-stage PASS is claimed or granted.
- **Worker:** `gemini` on Mac mini, 5 December 2026.
- **Channel:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`), verified on both Orbit Studio CDP `9223` (`ytcfg.get('CHANNEL_ID')` + `get_creator_videos`, reusing the single existing `studio.youtube.com` tab via `cdp_tabs.reuse_page`, `tabs: 3 -> 3`) and authenticated YouTube Data API v3 (`channels.list`, `videos.list`, `captions.list`). All Studio operations ran under `desk-lock studio`.
- **Outcome:** **APPLIED AND RELOAD-VERIFIED DIRECTLY IN YOUTUBE STUDIO** (`POST /youtubei/v1/video_manager/metadata_update` HTTP `200` at `2026-12-05T15:13:54Z`). No Google reauthentication modal appeared on description save; Data API fallback was not needed.
- **Scope & safety:** No public watch or Shorts page was opened or played. No pinned comment, spend (`£0`), upload, recut, or Buffer change was made. `J4746` and its existing Google reauthentication hold on `5qw8oW5Pwpc` were left completely untouched. Raw local dumps stay outside git in `~/_desk/J4864/`.

## 1. Pre-edit verification (`2026-12-05T15:13:16Z` Studio CDP 9223 / `2026-12-05T15:12:13.786Z` Data API v3)

- **Channel:** `UC_esArsDKd3GJvOkeO0DUog` (Orbit With Ben) on both `BTuL_QBbEgY` and parent `F-jImX5h7ws`.
- **Parent long `F-jImX5h7ws`:** `VIDEO_PRIVACY_PUBLIC` / `public`, published `2026-11-29T18:00:15Z`, title exact match: `What Happens When a Star Enters Our Solar System?`.
- **Short `BTuL_QBbEgY` (*How Close Will Gliese 710 Come to the Sun?*):**
  - Observed state: `VIDEO_PRIVACY_PUBLIC` / `VIDEO_STATUS_PROCESSED` (`public` / `processed`), published `2026-12-05T11:30:34Z` (`timePublishedSeconds: 1796470234`), `madeForKids: false`, `VIDEO_MADE_FOR_KIDS_NOT_MFK`, `VIDEO_HAS_ALTERED_CONTENT_YES`, `videoCreatorExperiment: {}`, Related video `F-jImX5h7ws` (`videoLinkageShortsAttribution.links[0].targetExternalVideoId`), 2 serving caption tracks (`en` ASR + `en-GB` standard), `#save` disabled (`true`).
  - Live description precondition: `1,033` chars / `1,045` UTF-8 bytes, SHA-256 `5e6aaeb577ae4c35a7065295b63b082e7743658a0ef16d051632dfdfc6236996` — exact byte-for-byte match across Studio DOM, Studio Creator API, Data API v3, and `05_Analytics/live_fixes/2026-12-05_J4859_proposals.json` (no hand edit or drift detected).
  - Line 1 before: `What Happens When a Star Passes Through Our Solar System?`
  - Tail including separating newline before: `976` chars / `988` UTF-8 bytes, SHA-256 `bbf646c1768e98bccf5f4ccfe83015aade6ed0a6db23b8bf235d9f28c1440a7f`.
- **Local record note:** `00_Brand/Channel-Setup/social/UPLOADS.json` still listed pre-air `"privacyStatus": "private"` (scheduled `2026-12-05T11:30:00Z`). Live YouTube shows observed `public` since `2026-12-05T11:30:34Z` via scheduled transition (not an agent privacy change).

## 2. Studio edit (`2026-12-05T15:13:54Z`)

- Reused the existing `studio.youtube.com` tab on CDP `9223` via `cdp_tabs.reuse_page(ctx, "studio.youtube.com")` (`tabs: 3 -> 3`).
- Replaced only offsets `[0, 57]` of the first text node in `#description-textarea #textbox`:
  - Before line 1: `What Happens When a Star Passes Through Our Solar System?`
  - After line 1: `What Happens When a Star Enters Our Solar System?`
- Verified exact byte-for-byte DOM match to `2026-12-05_J4859_proposals.json` (`215b561e84a9a07ffbd18f1e24c87da0aad591baae8114b5ea0b2a6d9d91286c`) before clicking `#save`.
- Clicked `#save`; Studio returned `POST https://studio.youtube.com/youtubei/v1/video_manager/metadata_update` HTTP `200` (`saveDisabledAfter: true`).

## 3. Post-save hard-reload & API read-back (`2026-12-05T15:14:13Z` Studio CDP 9223 / `2026-12-05T15:14:20.389Z` Data API v3)

- **Description:** `1,025` chars / `1,037` UTF-8 bytes (`-8` chars / `-8` bytes exact delta), SHA-256 `215b561e84a9a07ffbd18f1e24c87da0aad591baae8114b5ea0b2a6d9d91286c` — exact match across Studio DOM, Studio Creator API, Data API v3, and `05_Analytics/live_fixes/2026-12-05_J4859_proposals.json`; `#save` disabled (`true`).
- **Line 1 after:** `What Happens When a Star Enters Our Solar System?`
- **Tail including separating newline after:** `976` chars / `988` UTF-8 bytes, SHA-256 `bbf646c1768e98bccf5f4ccfe83015aade6ed0a6db23b8bf235d9f28c1440a7f` — byte-identical to before (line 2 `https://www.youtube.com/watch?v=F-jImX5h7ws`, body, Sources DOIs including `10.1051/0004-6361/201629835`, Pictures, and Image credits preserved untouched).
- **Protected fields programmatically verified unchanged (`diffs == {}` across both Data API v3 and Studio Creator API):**
  - `title`: `How Close Will Gliese 710 Come to the Sun?`
  - `tags`: identical 7 tags; `categoryId`: `28`; `defaultLanguage` / `defaultAudioLanguage`: `en-GB`
  - `Related video`: `F-jImX5h7ws` (`What Happens When a Star Enters Our Solar System?`)
  - `captions`: identical 2 serving tracks (`en` ASR + `en-GB` standard `English (United Kingdom)`)
  - `thumbnailVersions` (6 sizes) & `videoCreatorExperiment` (`{}`): identical
  - `privacy`: `VIDEO_PRIVACY_PUBLIC` / `public`, `status`: `VIDEO_STATUS_PROCESSED` / `processed`, `publishedAt`: `2026-12-05T11:30:34Z`
  - `audienceRestriction` (`VIDEO_TARGETED_AUDIENCE_ALL`), `mfkSettings` (`VIDEO_MADE_FOR_KIDS_NOT_MFK`, `madeForKids: false`), `alteredContentSettings` (`VIDEO_HAS_ALTERED_CONTENT_YES`)
  - Parent long `F-jImX5h7ws`: Studio and Data API metadata unchanged (`VIDEO_PRIVACY_PUBLIC` / `public`, title `What Happens When a Star Enters Our Solar System?`)
  - `Buffer`: untouched (`00_Brand/Channel-Setup/social/BUFFER_POSTS.json` SHA-256 `30ca6212f5b5a3577d3adc8d95f26551f44b8603f7b3c5c14ccaff3972e62586` unchanged)

## 4. Sanitized receipts & local records updated in this commit

- `05_Analytics/live_fixes/2026-12-05_J4864_BTuL_QBbEgY_BEFORE.json`
- `05_Analytics/live_fixes/2026-12-05_J4864_BTuL_QBbEgY_AFTER.json`
- `05_Analytics/live_fixes/2026-12-05_J4864_BTuL_QBbEgY_RESULT.json`
- `05_Analytics/live_fixes/2026-12-05_J4864_BTuL_QBbEgY_line1_receipt.md`
- `02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/10_Shorts/fri04_scale/11_Upload-Package/v07-J1100/LIVE_LISTING_2026-12-05_J4864.json` (live listing amendment; immutable `PACKAGE_MANIFEST.json` SHA-256 `46cb4b5da8d7e34eb3752537cd2975f7792851f3c4e796a0025f99bac292761e`, `PACKAGE_UPLOAD_RESULT_2026-11-05T23-38-31-860Z.json` SHA-256 `b478d7f7f82ba21af82c18b441c17040d22ec53f5457424100b5e1a7c0bb7414`, `PACKAGE_UPLOAD_RESULT_2026-11-05T23-35-55-067Z.json` SHA-256 `eb66a55024d05f8befe89206ce19d78c895980cc7dd552986452dd3628bf720c`, and video media SHA-256 `d5589ad4fa328ecf08ef737c272a32a3eef4bb4ddf28b420f8fb25cc1dfa626d` preserved untouched)
- `00_Brand/Channel-Setup/social/UPLOADS.json` (`videos["BTuL_QBbEgY"]`: synced observed scheduled transition to `privacyStatus: "public"` + `publishedAt`, `readbackAt`, `descriptionSha256`, `descriptionUpdatedAt`, `descriptionUpdateJob: "J4864"`, `liveListingRecord`; upload/media/related fields preserved untouched)
- `02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/status.json` & regenerated `STATUS.md` (`next` updated with observed public transition and verified J4864 line-1 correction; no film-stage PASS)
