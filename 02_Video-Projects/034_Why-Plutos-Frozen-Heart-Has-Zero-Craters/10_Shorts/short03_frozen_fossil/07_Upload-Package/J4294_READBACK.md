# J4294 Studio & Metadata Finish Read-Back (OWB 034 Short 3 v01)

- **Video ID:** `fpc_Z3RkN_U` (https://youtu.be/fpc_Z3RkN_U) — **DO NOT UPLOAD AGAIN.**
- **Channel:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`).
- **Parent long:** `jaAIgi5WuSM` — *Why Does Pluto Have a Heart? (And Why It Has Zero Craters)*.
- **Verified at:** `2026-12-07T03:35:40Z` (YouTube Data API v3) and `~2026-12-07T03:38Z` (Desktop Studio CDP 9223 full reload on Mac mini, `reuse_page`).
- **Spend:** £0.

## 1. Parent Long Verification (YouTube Data API `videos.list`, HTTP 200)

- `id`: `jaAIgi5WuSM`
- `channelId`: `UC_esArsDKd3GJvOkeO0DUog`
- `title`: `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`
- `privacyStatus`: `public`
- `uploadStatus`: `processed`, `processingStatus`: `succeeded`
- `madeForKids`: `false` (`selfDeclaredMadeForKids`: `false`)
- `duration`: `PT10M47S`

## 2. Short 3 Live Data API Read-Back (`videos.list` + `captions.list`, HTTP 200)

- `id`: `fpc_Z3RkN_U`
- `channelId`: `UC_esArsDKd3GJvOkeO0DUog`
- `title`: `Was Pluto a Frozen Fossil Where Nothing Changes?` (unchanged)
- `description` line 1: `Watch the full film: Why Does Pluto Have a Heart? (And Why It Has Zero Craters) https://youtu.be/jaAIgi5WuSM` (exact match to live parent listing title; remainder of description byte-identical to `PACKAGE_MANIFEST.json`)
- `defaultLanguage`: `en-GB`
- `defaultAudioLanguage`: `en-GB`
- `tags`: 7 tags unchanged (`pluto`, `was pluto a frozen fossil`, `why plutos frozen heart has zero craters`, `how big is pluto`, `pluto size compared to earth`, `new horizons pluto`, `space documentary`)
- `privacyStatus`: `private`
- `publishAt`: `2026-12-07T11:30:00Z` (preserved per J4749 PR #1713 and J5033 reopen note; NOT re-uploaded and NOT reverted to 23 Dec)
- `uploadStatus`: `processed`, `processingStatus`: `succeeded`, `duration`: `PT24S`
- `madeForKids`: `false` (`selfDeclaredMadeForKids`: `false`)
- `captions.list`:
  - Standard track `AUieDaZaZj9_djVoQOCefYE8p_hUklY5leoYUc2qvu_Ncxzk`: `trackKind: standard`, `language: en-GB`, `isDraft: false`, `status: serving`, `lastUpdated: 2026-12-07T03:28:09.464913Z` (uploaded from `Captions/034_short03_frozen_fossil_v01_en-GB.srt`, sha256 `af0babe256c3f7ee129653b0cbcae20bcaf71a756c710d2522d2afb440353f0d`).
  - Existing ASR `en` track (`AUieDab_npDfKewRRz0So7GSlIYQ-SVvIQtPkt1vIncQQONSc_M`, `status: serving`) preserved alongside.
- `thumbnails.shortsAspectRatio`: `1080×1920` (`sardefault.jpg`), visually inspected side-by-side against approved `034_short03_frozen_fossil_v01_cover.jpg` (sha256 `f4192ee39783bbaef92273cafd1ccf3d5008dfbc896ce50768bc54ae648f4e84`): exact match (`FROZEN` white / `FOSSIL?` yellow over full-bleed 9:16 New Horizons cratered Pluto surface).

## 3. Desktop Studio Reload Read-Back (Mini CDP 9223, `https://studio.youtube.com/video/fpc_Z3RkN_U/edit`)

Explicit full page reload performed after save; `Save` button disabled (all settings persisted):

- **Channel:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`).
- **Related video:** `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)` (`jaAIgi5WuSM`).
- **AI use / Altered content:** `Yes` (`VIDEO_HAS_ALTERED_CONTENT_YES`, `aria-checked="true"`).
- **Audience:** `No, it's not Made for Kids` (`VIDEO_MADE_FOR_KIDS_NOT_MFK`, `aria-checked="true"`).
- **Custom Shorts cover:** `FROZEN / FOSSIL?` confirmed in both the Thumbnail panel and the left-nav/player preview.
- **Visibility:** `Scheduled` (`private` until `2026-12-07T11:30:00Z`).
