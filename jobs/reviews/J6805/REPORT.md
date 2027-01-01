# J6805 — 7-day post-selection read after J6804 editorial B selections (T055, T056, T057)

- **Worker:** gemini (Mac mini). Read-only Studio specialist job (`kind: studio`); **£0 / 0 credits**, **0 YouTube writes**, **no public watch playback**.
- **Linked jobs:** [J5217](../J5217/CHIEF_DECISION.md) (B art approval) → [J5228](../J5228/REPORT.md) (Round-1 tests T055/T056/T057) → [J5229](../J5229/CHIEF_DECISION.md) (14-day readback & Chief ruling) → [J6804](../J6804/SELECTION.json) (editorial single-B selections, PR #2243) → **J6805** (this 7-day post-selection read).
- **Read timestamps:** Studio CDP 9223 (`UC_esArsDKd3GJvOkeO0DUog` asserted on every page) at `2027-01-01T12:03Z` (`2027-01-01 04:03 PST`); YouTube Data API v3 & Analytics API v2 at `2027-01-01T12:03:43Z`. `F-jImX5h7ws` (T054) and all other videos/tests untouched.

## 1. Exact J6804 save times, Pacific windows & data freshness

All three J6804 verified B selections (`jobs/reviews/J6804/SELECTION.json`) saved on **23 Dec 2026 UTC = 22 Dec 2026 PST**:
- `ziKBPJ6FY0U` (OWB:004, T055, `BORN TOO EARLY`): `2026-12-23T03:17:15Z` (`2026-12-22 19:17:15 PST`)
- `Yk1tLh23rko` (OWB:007, T057, `1 SUN, 20 KM`): `2026-12-23T03:18:25Z` (`2026-12-22 19:18:25 PST`)
- `m09jUdwC5hk` (compilation, T056, `10 TRILLION YEARS`): `2026-12-23T03:19:36Z` (`2026-12-22 19:19:36 PST`)

**Comparison windows (Pacific Time, change day excluded):**
- **Pre-change (7 complete PT days):** `2026-12-15` to `2026-12-21` PT (`dateIdRange` `20261215..20261222`)
- **Change day (excluded):** `2026-12-22` PT (`dateIdRange` `20261222..20261223`)
- **Post-change (7 complete PT days):** `2026-12-23` to `2026-12-29` PT (`dateIdRange` `20261223..20261230`; ended `2026-12-30T08:00:00Z`)

**Data freshness verified complete (no wait required):**
- **Studio `yta_web/join` (channel daily):** complete daily rows through **`2026-12-31` PT** (plus partial `2027-01-01` PT: 11 impr / 3 views). Across `2026-12-23`–`2026-12-29` PT, Orbit With Ben recorded **770 impressions and 110 views** (81–166 impr/day, 9–28 views/day), proving Studio Reach data are complete for every post-change day.
- **Studio Reach UI:** 7-day (`25–31 Dec 2026`) and 28-day (`4–31 Dec 2026`) charts visually confirm plotted data through **`31 Dec 2026`**.
- **YouTube Analytics API v2:** complete daily rows through **`2026-12-29` PT** (all 15 consecutive days `2026-12-15`–`2026-12-29` PT present; Dec 30–31 within normal ~2-day API lag).
- **Independent cross-checks:** closed `05_Analytics/owb/studio_reach_monthly_2026-12.json` (`readAt: 2027-01-01T07:14:58Z`, `closed: true`) and daily snapshots `2026-12-14.json`..`2027-01-01.json` agree identically.

## 2. Reloaded Studio live state (2027-01-01T12:03Z)

All three Studio details pages were reloaded first. Zero hand edits and zero new tests were detected; every title, privacy setting (`public`, Not Made for Kids), finished Experiment 3 report (`COMPLETED`, `NOT_ENOUGH_DATA`, `winnerArm: UNSPECIFIED`, `selectedArm: CREATOR_EXPERIMENT_ARM_2`), and served `maxresdefault.jpg` SHA-256 matches J6804 identically:

| Test / Video | Live title (unchanged) | Exp 3 state & selected arm | Served `maxresdefault.jpg` SHA-256 vs J6804 | Mean abs diff vs approved B | Lifetime views (API) |
|---|---|---|---|---|---|
| T055 / `ziKBPJ6FY0U` (004) | JWST Found Galaxies That Shouldn't Exist Yet | `FINISHED` / `NOT_ENOUGH_DATA` / `ARM_2` (`BORN TOO EARLY`) | `6282751e...5880` (exact match) | `1.743` | 45 |
| T056 / `m09jUdwC5hk` (comp) | How Long Will Anything in Space Last? | `FINISHED` / `NOT_ENOUGH_DATA` / `ARM_2` (`10 TRILLION YEARS`) | `5d29903c...7db6` (exact match) | `0.923` | 6 |
| T057 / `Yk1tLh23rko` (007) | What Happens If You Get Near a Neutron Star or Pulsar? | `FINISHED` / `NOT_ENOUGH_DATA` / `ARM_2` (`1 SUN, 20 KM`) | `04c710ae...5270` (exact match) | `1.094` | 16 |

## 3. Seven complete post-change PT days (23–29 Dec) vs pre-change (15–21 Dec)

Change day (`2026-12-22` PT) is excluded from both windows (all three videos recorded **0 impressions, null CTR, 0 views** on `2026-12-22` PT). CTR is reported as `null` (undefined) whenever impressions are `0` and is never inferred from views.

| Video (Test) | Window (PT) | Impressions | CTR | Views (Studio / API) | Traffic-source mix (Studio / API) |
|---|---|---:|---:|---:|---|
| `ziKBPJ6FY0U` (T055) | **Pre** (15–21 Dec) | 0 | `null` | 3 / 3 | `YT_CHANNEL` (Channel pages): 3 views (100%, 1/d Dec 18–20; 22.2 s watch time), 0 impr, `null` CTR |
| `ziKBPJ6FY0U` (T055) | **Post** (23–29 Dec) | 0 | `null` | 0 / 0 | None (0 impr, 0 views across all sources) |
| `m09jUdwC5hk` (T056) | **Pre** (15–21 Dec) | 0 | `null` | 0 / 0 | None (0 impr, 0 views across all sources) |
| `m09jUdwC5hk` (T056) | **Post** (23–29 Dec) | 0 | `null` | 0 / 0 | None (0 impr, 0 views across all sources) |
| `Yk1tLh23rko` (T057) | **Pre** (15–21 Dec) | 3 | 0.0% | 0 / 0 | `YT_CHANNEL`: 2 impr (66.7%), 0.0% CTR, 0 views; `YT_SEARCH`: 1 impr (33.3%), 0.0% CTR, 0 views (Dec 16: 1, Dec 19: 2) |
| `Yk1tLh23rko` (T057) | **Post** (23–29 Dec) | 0 | `null` | 0 / 0 | None (0 impr, 0 views across all sources) |

**Extended freshness check (30–31 Dec PT in Studio `yta_web/join` and Reach UI):** all three videos remained at **0 impressions and 0 views** through `2026-12-31` PT as well.

## 4. Interpretation limits & ledger status

- **Inadequate / inconclusive sample:** combined post-change delivery across all three videos was **0 impressions and 0 views** (vs. 3 impressions / 0.0% CTR and 3 non-impression channel-page views in the pre-change window). Zero post-change impressions provide **no evidence** that B won, lost, or is equivalent to A; sequential windows also do not isolate causality.
- **Ledger untouched on test results:** `05_Analytics/tests/THUMB_LEDGER.json` retains `winner: "draw"`, `wt_a: null`, `wt_b: null`, `NOT_ENOUGH_DATA`, and `editorial_selection.not_a_win: true` on T055, T056, and T057, adding only `editorial_selection.post_selection_7d_read` and a dated note addendum. `thumb_ledger.py verdict` remains 0 decided tests (no maker default).

## 5. Evidence locations

- **Git durable records (this PR):** `jobs/reviews/J6805/READBACK.json`, `jobs/reviews/J6805/REPORT.md`, `05_Analytics/tests/THUMB_LEDGER.json`.
- **NAS evidence (verified `SHA256SUMS.txt` in each folder):**
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/004_JWST-Discoveries-That-Change-Everything/08_Thumbnails/repackage_2026-12/J4885_v02/studio_finished_reports/J6805/`
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/005_The-Last-Star-In-The-Universe/08_Thumbnails/repackage_2026-12/J4885_v02/studio_finished_reports/J6805/`
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/08_Thumbnails/repackage_2026-12/J4885_v02/studio_finished_reports/J6805/`
  Each holds the reloaded details screenshot, Studio Reach screenshots (Since published, 28d `4–31 Dec`, 7d `25–31 Dec`), live `maxresdefault.jpg`, `get_creator_videos` JSON, Studio `yta_web/join` JSONs, YouTube API summary JSON, `READBACK.json`, `REPORT.md`, and `SHA256SUMS.txt`.

## 6. Parked for elected Chief decision

Per J6805 brief and J5229 `CHIEF_DECISION.md`, this completed read is **parked for the elected Chief** to decide Round 2 title work vs. keeping current packaging (or naming missing evidence and a dated retry vs. closing the proposal). **Note:** Orbit With Ben rests until 2 February 2027 (Ben, 30 Dec 2026), and all three videos currently have ~0 impressions/week.

**Round 2 title candidates (candidates only — NOT authorized tests; no test, swap, or fourth comparison started):**
- `ziKBPJ6FY0U` (T055): `"Why Did James Webb Find Galaxies That Shouldn't Exist?"`
- `m09jUdwC5hk` (T056): `"How Long Will Saturn's Rings, the Moon and Stars Last?"`
- `Yk1tLh23rko` (T057): `"What Happens to Your Body Near a Neutron Star?"`
