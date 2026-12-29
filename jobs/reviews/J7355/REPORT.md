# J7355 — Restore Related link on existing Uranus Short (`69v9sLTwkMI` → `6mxqkWoUiPk`)

- **Job:** `J7355` (authorized by Chief ruling `J7354`, follow-up to `J7353` PR `#2391`)
- **Film / Video:** `OWB:033`, existing Private Short `69v9sLTwkMI` (*What Gives Uranus Its Blue-Green Color?*) on `UC_esArsDKd3GJvOkeO0DUog`
- **Target Related Video:** `6mxqkWoUiPk` (*Uranus Facts: What Knocked This Planet Onto Its Side?*)
- **Agent / Role:** `gemini` (specialist worker; no Chief PASS or merge claimed)
- **Spend / Actions Outside Scope:** `£0.00`, zero uploads, zero scheduling/publishing, zero social/Buffer actions, zero video playback.

## 1. Pre-Edit Fresh Hard-Reload Audit (`2026-12-29T18:27:58Z`–`18:28:03Z`)

Using Orbit Studio on CDP `9223` via `cdp_tabs.reuse_page(ctx, "studio.youtube.com")` and `CDP Page.reload(ignoreCache=True)`:

- `videoId`: `69v9sLTwkMI`, `channelId`: `UC_esArsDKd3GJvOkeO0DUog`
- `Related video`: `None` (`videoLinkageShortsAttribution: null`, UI `"Related video None"`) — authorization condition met.
- `Visibility`: `Private`, unscheduled (`VIDEO_PRIVACY_PRIVATE`, `VIDEO_USER_SET_VISIBILITY_PRIVATE`, `scheduledPublishingDetails: null`).
- `Title`: `"What Gives Uranus Its Blue-Green Color?"`
- `Description`: `1,516` chars (`1,522` UTF-8 bytes), SHA-256 `dbd04bb11cc79d56b6497be9709c498357126d4e8f55fa4dafd9ee0e87c1de8c`.
- `Tags`: 7 tags; `Altered content`: `VIDEO_HAS_ALTERED_CONTENT_YES`; `MFK`: `VIDEO_MADE_FOR_KIDS_NOT_MFK`; `Experiment`: `{}`; `Save`: disabled.

## 2. Related-Only Update, Save, and Hard-Reload Verification (`2026-12-29T18:28:55Z`–`18:29:02Z`)

1. Opened `#linked-video-editor-link`, searched `6mxqkWoUiPk` in `ytcp-video-pick-dialog input#search-yours`, verified the single matching `ytcp-entity-card` matched `6mxqkWoUiPk` and `"Uranus Facts: What Knocked This Planet Onto Its Side?"`, and selected it (`18:28:55Z`).
2. Confirmed Save enabled while title, description length, and Private visibility remained unchanged; clicked `#save` (`18:28:57Z`), receiving `video_manager/metadata_update` HTTP `200` (`18:28:57Z`), after which Save returned to disabled.
3. Ran a second hard reload (`CDP Page.reload(ignoreCache=True)` at `18:28:57Z`) and verified server (`creator/get_creator_videos` at `18:29:02Z`) and UI (`18:29:02Z`):
   - `videoLinkageShortsAttribution.links`: `[{"targetExternalVideoId": "6mxqkWoUiPk"}]`
   - UI `Related video`: `"Related video Uranus Facts: What Knocked This Planet Onto Its Side?"`
   - `Visibility`: `Private`, unscheduled (`VIDEO_PRIVACY_PRIVATE`, `scheduledPublishingDetails: null`)
   - `Title`, `7` tags, `descriptionSha256` (`dbd04bb11cc79d56b6497be9709c498357126d4e8f55fa4dafd9ee0e87c1de8c`), `alteredContent` (`YES`), `MFK` (`NOT_MFK`), and `videoCreatorExperiment` (`{}`): all unchanged.

## 3. Local Records Updated & Scope Note

- Updated `00_Brand/Channel-Setup/social/UPLOADS.json` entry for `69v9sLTwkMI` to record `relatedVideoId: "6mxqkWoUiPk"`, `relatedStatus: "set"`, `relatedJob: "J7355"`, `alteredContent: "yes (Studio read)"`, and `readbackAt: "2026-12-29T18:29:02Z"`.
- Added `jobs/reviews/J7355/EVIDENCE.json` and `jobs/reviews/J7355/REPORT.md` (selected non-sensitive video fields only; no raw Studio session data).
- **Observation (out of scope — untouched):** Live description line 1 on `69v9sLTwkMI` still contains the old replaced long URL (`https://youtu.be/oASsmqZfWU4`). It was intentionally preserved untouched per J7355 ("preserve every other field and test") and is flagged here in case the Chief wants a separate authorized description-link update later.
