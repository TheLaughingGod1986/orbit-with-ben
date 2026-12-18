# J6375 — OWB 033 Uranus private title-only retitle (`What Knocked This Planet Onto Its Side?`)

- **Date:** 2026-12-18T17:50Z (claudecode, Mac mini)
- **Authorisation:** Ben in chat, 18 Dec 2026: "Ok go with your recommendation" (the Chief's 2-day hook check recommendation; job J6375 added by the Chief)
- **Video:** `oASsmqZfWU4` (`UC_esArsDKd3GJvOkeO0DUog`, Orbit With Ben)
- **Spend:** £0. No privacy change, no re-upload, no public playback.

## Guard check (lesson 8)
- Read the Data API (`part=snippet,status`) and Orbit Studio (`/video/oASsmqZfWU4/edit`, CDP 9223 under `desk-lock studio`, existing Studio tab reused, ignore-cache reload) before editing.
- Live title was `Uranus Facts: Why This Planet Has 21-Year Winters`, as expected (no hand edit). Private, scheduled `2026-12-27T18:00:00Z`.
- T033 Test & Compare: `hasThumbnails=true`, `hasTitles=false`, state `CREATOR_EXPERIMENT_STATE_INITIALIZED` (waiting for public). No warning or dialog appeared before or on Save.

## Before → after (Studio hard reload + Data API)
- **Title:** `Uranus Facts: Why This Planet Has 21-Year Winters` (49) → `Uranus Facts: What Knocked This Planet Onto Its Side?` (53). Saved through Studio `metadata_update` 200.
- **Privacy / schedule:** private, `publishAt 2026-12-27T18:00:00Z` → unchanged.
- **Description:** unchanged (sha256 `955b5f3007d2…`). **Tags:** 14 unchanged (sha256 of list `e63b2df6fd67…`). Category 28, en-GB/en-GB unchanged.
- **T033 test:** still 2 thumbnail arms, `INITIALIZED`, `hasTitles=false`. Thumbnail, end screen, playlist untouched.

## Uranus Shorts (step 5)
- Scanned the descriptions of all 235 channel uploads via the Data API for the long's id or old titles.
- `69v9sLTwkMI` (Short 03 "What Gives Uranus Its Blue-Green Color?", Private, scheduled 2027-01-06T11:30Z): line 1 only
  `Watch the full film: Why Knocked-Sideways Uranus Has 21-Year Winters https://youtu.be/oASsmqZfWU4` →
  `Watch the full film: Uranus Facts: What Knocked This Planet Onto Its Side? https://youtu.be/oASsmqZfWU4`.
  Description sha256 `74f0bd46b06d…` → `dbd04bb11cc7…` (matches the expected one-line change; Studio + API read back). Privacy and schedule unchanged.
  Its immutable upload `PACKAGE_MANIFEST.json` is left as uploaded; this file is the record of the live line.
- `ZpEA8stoSPA` (public Short "Why Does Uranus Have 21-Year Winters?"): line 1 is its own hook ("This Planet Has 21-Year Winters"), does not name or link the long. Left as is.
- **Not a Short, outside this brief, parked for the Chief:** public long `jaAIgi5WuSM` (Pluto) description line 7 reads
  `More in the Real Worlds series: Why Knocked-Sideways Uranus Has 21-Year Winters` (the first Uranus title, two titles ago). Untouched.

## Buffer
- No post copy in `BUFFER_POSTS.json` quotes the old title (only the `title` record field, updated here). J5095 found the three live Buffer bodies lead with the hook, not the title.

## Records updated
- `Titles/uranus_21_year_winters_titles_v04.txt` (new), `PACKAGE_MANIFEST.json` title + titlesFile, `status.json` title/previous_titles/upload note
- `05_Analytics/scorecard/scores.json` OWB:033 title + previousTitles; `05_Analytics/tests/THUMB_LEDGER.json` title
- `social/UPLOADS.json` oASsmqZfWU4 title (+ publishAt to the live 2026-12-27T18:00:00Z, same as PR #2099); `social/BUFFER_POSTS.json` title
