# J7675 — FOH 013 Ghost Army (`SgOLz79Yc6E`) 48h Studio read (29–30 Dec 2026 PT)

Read-only Studio collection on CDP 9222 (`reuse_page` on `studio.youtube.com`, under `studio-9222.lock`; CDP 9224 skipped because `CHANNEL_ID == UCXp7HkBIl1LgaznXuZHJyRg` and CDP 9223 skipped because `CHANNEL_ID == UC_esArsDKd3GJvOkeO0DUog`), `CHANNEL_ID == UCu94mInMFosxu3W0H6jlI6Q` verified on every page (`2027-01-01T06:47:03Z`–`06:54:17Z`). Zero saves, edits, account switches, publishing, packaging changes, or spend (£0). No raw browser responses, credentials, or account identity persisted.

## Strict dated window: `2026-12-29` through `2026-12-30` PT (`time_period=1798531200000,1798704000000`)

- **Totals (Studio Advanced mode, pill `29 – 30 Dec 2026 Custom`, zero lag clocks or processing notices):** `152` impressions, `0.7%` CTR, `3` views (`1` engaged view), `0.0` watch hours, `0:31` AVD, `2.7%` AVP, `0` subscribers.
  - `29 Dec 2026` PT: `138` impr, `0.7%` CTR, `2` views (`66.7%`), `1` engaged (`100%`), `0.0` h (`100%`), `0:31` AVD (`2.7%`), `0` subs.
  - `30 Dec 2026` PT: `14` impr, `0%` CTR, `1` view (`33.3%`), `0` engaged (`0%`), `0.0` h (`0%`), `—` AVD, `—` AVP, `0` subs.
- **Traffic sources (`29–30 Dec 2026` PT, read `2027-01-01T06:47:03Z`):**
  - Suggested videos: `115` impr, `0.9%` CTR, `1` view (`33.3%`), `0.0` h (`76.2%`), `0:31` AVD (`2.7%`).
  - YouTube search: `24` impr, `0%` CTR, `1` view (`33.3%`), `0.0` h (`0.0%`), `—` AVD / `—` AVP. Drill-down (`dimension=TRAFFIC_SOURCE_DETAIL`, `ddr_dimension=TRAFFIC_SOURCE_TYPE`, `ddr_value=YT_SEARCH`, read `06:47:10Z`) shows `Total` only (`24` impr, `0%` CTR, `1` view, `0.0` h, `—` AVD) and zero itemized search terms (`searchTerms: []`).
  - Browse features: `13` impr, `0%` CTR, `1` view (`33.3%`), `0.0` h (`23.8%`), `—` AVD / `—` AVP.
  - Direct or unknown: `—` impr, `—` CTR (`0` views, `0.0%`) — not mapped to `other`.
  - External: no row in dated traffic-source table — stored `null`.
  - Other YouTube features: no row in dated traffic-source table — stored `null`.
- **New & returning viewers (`29–30 Dec 2026` PT Date breakdown, zero lag clocks):**
  - New viewers (`06:54:17Z`): `—` on `Total`, `29 Dec 2026`, and `30 Dec 2026` — stored `null`, never zero.
  - Returning viewers (`06:53:59Z`): `Total: 0`, `29 Dec 2026: 0` (`2` views, `1` engaged), `30 Dec 2026: —` (`1` view, `33.3%` of window, `0` engaged); Audience watch behaviour (`Since published`, `06:47:33Z`) says `Not enough data` (`Unique viewers = 1`). Stored `null`, not a settled zero.
- **Test & Compare (`06:47:22Z` Reach / `06:47:40Z` Details):**
  - Studio Details (read-only `get_creator_videos`) confirms `VIDEO_PRIVACY_PUBLIC`, exact title `"The Rubber Tanks Built to Fool Germany"`, single thumbnail (`v=6b368eae`, Ben-approved `I002`/`T074` straight swap to `DID IT WORK?` at `2026-12-31T17:19:41Z` in `J7039`, following single Option A `RUBBER TANK` launch), and `videoCreatorExperiment: {}` (zero active or completed Test & Compare). Reach tab (`Since published`) has no A/B test card or watch-time shares. Stored as `status: "unavailable"`, `variants: []` with explicit missing reason.
- **Since-published context only (not substituted for dated window):**
  - Reach tab (`29 Dec 2026 17:00 – 1 Jan 2027 06:47 UTC`, `06:47:22Z`): `157` total impressions (`152` on impressions-to-watch-time funnel: `0.7%` CTR, `1` engaged view from impressions, `0:31` AVD, `0.0` h), `3` views, `0.6%` CTR, `1` unique viewer, `0` subscribers; traffic share Browse `33.3%`, Search `33.3%`, Suggested `33.3%` (`How HIV Started a Century Before Anyone Noticed` `100.0%`), Direct `0.0%`; `External`, `YouTube search terms`, `Playlists`, `Subscriber notifications` all `Not enough data`.
  - Engagement tab (`06:47:28Z`): `0.0` h, `0:31` AVD, `0` shares, `0` likes, `1` comment; `Key moments for audience retention: Audience retention isn't ready yet. Processing can take up to two days.`
  - Audience tab (`06:47:33Z`): `1` unique viewer, `0` subs, `Audience by watch behaviour: Not enough data`, Mobile `100.0%`, `en-GB` captions `66.7%` / no CC `33.3%`, Demographics `Not enough data`.
- **API `detail.json` preserved as-is:** `channels/ww2/05_Analytics/detail.json` (`through: 2026-12-30`, `takenAt: 2027-01-01T06:40:34.196Z`, `48h` `2026-12-29..2026-12-30`) reports `2` views, `0` min (`0` h), `31` s (`0:31`) AVD, `2.74%` AVP, `0` subscribers, sources (`NO_LINK_OTHER: 0`, `SUBSCRIBER: 1`, `RELATED_VIDEO: 1`), `suggested` (`61bgzr1LE8A: 1`), `engaged` (`views: 2`, `engagedViews: 1`, `estimatedMinutesWatched: 0`), and empty `retention: []` (suppressed by API). Kept untouched; nothing inferred.

## Import & Triggers

- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/studio_read.json` (merging cleanly with all earlier videos and channel totals), automatically rebuilding `channels/ww2/05_Analytics/board.json` and `channels/ww2/05_Analytics/READS.md`.
- **Trigger check:**
  - Playbook §6 automated flags (`field-order.ts`): `152` impressions (`<= 1,000`) does not trip the `> 1,000` impr automated CTR flag; `2.74%` API average viewed (`< 25%`) trips the automated `"Tighten the next script's first two minutes."` flag (caveat: based on `n = 2` API views / `n = 1` engaged view from an off-topic Suggested video `61bgzr1LE8A` with retention curve suppressed — not a reliable retention sample).
  - Channel Rule 8 (`ww2/studio/RULES.md`): **`152` stranger impressions (`>= 100` floor) with `0.7%` CTR (`< 2.0%` Rule 8 bar; Suggested `115 @ 0.9%`, Search `24 @ 0%`, Browse `13 @ 0%`)** triggers a packaging review — **already acted on via Ben-approved `I002`/`T074` straight thumbnail swap (`RUBBER TANK` -> `DID IT WORK?`) at `2026-12-31T17:19:41Z` in `J7039`**, which restarted the packaging clock.
- **Recommendations (no packaging changed in this read job):**
  1. **Thumbnail first, then title — HOLD current `I002`/`T074` (`DID IT WORK?`) untouched until the clean 7-day post-switch read (`J7601`, `7 Jan 2027`):** `I002` already executed the thumbnail-first change on `31 Dec 17:19:41Z`; do not stack a second change or start a title test (LEARNINGS Rule 57 not met: `138` and `14` daily impr across 2 complete PT days = `76.0/day << 300/day`, decaying, and Film #1 of the `J6211` six-film title-formula trial).
  2. **Tighten the next opening (per `field-order.ts` trigger and `J7598` autopsy):** Speak both the titled subject (`"rubber"`) and searched name (`"Ghost Army"`) inside `0:00–0:30` and avoid opening caption-vs-narration theatre/year clashes on `021+`.
  3. **Follow-up:** Once Chief Codex merges this PR, blocked rules review **`J7676`** (`Field Order History rules review SgOLz79Yc6E 48h`) can reopen and run against `main`.
