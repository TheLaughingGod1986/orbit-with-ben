# J6730 — OWB 033 Uranus (`oASsmqZfWU4`) Studio Thumbnail & Test Check

- **Date:** 22 December 2026 (`2026-12-22T18:20:55Z`)
- **Worker:** `gemini` (specialist worker on Mac mini; read-only on YouTube; £0 / 0 credits)
- **Channel verified:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) via `cdp_tabs.reuse_page` on CDP `9223` (reused single `studio.youtube.com` tab; no duplicate tabs opened)
- **Outcome:** **No change made in YouTube Studio.** Hard-reload inspection (Lesson 8) confirmed that a 2-arm Thumbnail-only Test & Compare (**T033**, `experimentId: 1`) is already armed on `oASsmqZfWU4`. Per J6730 instructions (*"If a Test & Compare is set, change nothing and report its arms"*), thumbnail C (`033_thumb_C_v01.jpg`, `97.77° SIDEWAYS`) was **not** set and the armed test was left untouched.

## Live Studio State (`oASsmqZfWU4`, hard-reloaded `2026-12-22T18:20:55Z`)

- **URL:** `https://studio.youtube.com/video/oASsmqZfWU4/edit`
- **Title:** `Uranus Facts: What Knocked This Planet Onto Its Side?` (matches `status.json` and `PACKAGE_MANIFEST.json`)
- **Privacy & Schedule:** `VIDEO_PRIVACY_PRIVATE`, scheduled `2026-12-27T18:00:00Z` (`scheduledTimeSeconds: 1798394400`, Sun 27 Dec 2026 18:00 London)
- **Description:** 4,801 chars, SHA-256 `955b5f3007d2dea7bf9f443c1d77df410e2374218c36adea6ed5ce56d282b065`
- **Default thumbnail (`maxresdefault.jpg`):** `21-YEAR WINTER` (`033_thumb_A_v01.jpg`, JWST ring-on Uranus plate)
- **`Save` button:** confirmed disabled (`save_button_disabled: true`) — zero edits made in Studio

## Armed Test & Compare (`T033`)

- **Experiment ID:** `1` (`videoCreatorExperiment.experimentId = 1`)
- **Type:** Thumbnail-only (`hasThumbnails: true`, `hasTitles: false`), 2 arms (`CREATOR_EXPERIMENT_ARM_COUNT_2`)
- **State:** `CREATOR_EXPERIMENT_STATE_INITIALIZED` (`finishedReason: CREATOR_EXPERIMENT_FINISHED_REASON_UNSPECIFIED`, `selectedArm: CREATOR_EXPERIMENT_ARM_UNSPECIFIED`, `resultsDisplayed: false`)
- **Ineligibility reason:** `CREATOR_EXPERIMENT_INELIGIBILITY_REASON_TYPE_NOT_PUBLIC` (Studio thumbnail tile shows split A/B preview with `Ineligible (?)`; test starts automatically when `oASsmqZfWU4` goes Public on Sun 27 Dec 2026 18:00Z, with 14-day readback due ~`2027-01-10`)

### Arms Verified Visually & via Studio API

| Arm | Studio Asset | Local File | Hook Text | Visual Summary |
|---|---|---|---|---|
| **Arm 1** | `hqdefault_custom_1.jpg` | `02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/08_Thumbnail/033_thumb_A_v01.jpg` | `21-YEAR WINTER` | Single JWST ring-on view of Uranus on deep blue field |
| **Arm 2** | `hqdefault_custom_2.jpg` | `02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/08_Thumbnail/033_thumb_B_v01.jpg` | `COLDER THAN NEPTUNE` | Split comparison: pale Voyager 2 disk (left) vs JWST glowing rings (right) |
| **Slot 3** | *(empty)* | — | — | Not set; `033_thumb_C_v01.jpg` (`97.77° SIDEWAYS`, `sha256: 48abb438ed7a...`) is not an arm |

## Decision / Next Step

- Because a set Test & Compare (`T033`) is armed on `oASsmqZfWU4`, J6730 took the no-change branch and preserved `T033`, title, description, and schedule untouched.
- Any decision to replace an armed pre-publish test (which Studio requires deleting the existing experiment to change) belongs to the Chief / Ben under `AGENTS.md` (Never list: never delete or replace a set Test & Compare without explicit authorisation).
- If `T033` runs as armed from `2026-12-27T18:00:00Z`, its 14-day readback is due around `2027-01-10`.

## Evidence

- Repo (text/JSON only; no media in git):
  - `jobs/reviews/J6730/REPORT.md`
  - `jobs/reviews/J6730/oASsmqZfWU4_readback_api.json`
- Local Mac mini screenshots & downloaded arm images (`~/_desk/jobs/J6730/`, not committed):
  - `oASsmqZfWU4_01_edit_20261222T182052Z.png`
  - `oASsmqZfWU4_02_thumb_20261222T182052Z.png`
  - `oASsmqZfWU4_live_thumb.jpg` (`98,670` bytes, SHA-256 `08273772b419ecb03760e332f01a1c03bd171570113bdca5a0017c9baf1827f0`)
  - `oASsmqZfWU4_arm_1.jpg` (`8,891` bytes, SHA-256 `35c8fdcea2532546905ee61d99f8c40540461b12ab30e7d0d2f61c19e4dd66b3`)
  - `oASsmqZfWU4_arm_2.jpg` (`11,422` bytes, SHA-256 `92d6649e19dd7a7e07fab566994b209e1fe6862b2ebbdd94ca58d919be56cc70`)
