# J4377 / J4384: Field Order History 7d Studio Analytics Read & Verified Evidence — `qfc6EBStOfo` (`2026-12-02`)

Gemini covering (specialist worker; read-only verification for `J4384` correcting `J4377` evidence on OWB PR #1601; £0, no YouTube edits, no merge).

## 1. Channel, Tab, and Date-Range Verification (Read-Only)

- **Browser & channel lock:** Reused the existing YouTube Studio tab on CDP port `9222` via `scripts/cdp_tabs.py` `reuse_page(ctx, "studio.youtube.com")` (zero new tabs opened; already signed into Field Order History `UCu94mInMFosxu3W0H6jlI6Q`). Verified `ytcfg.get('CHANNEL_ID') === 'UCu94mInMFosxu3W0H6jlI6Q'` before every page read. No account switching, public playback, saves, packaging changes, spend, or sign-in occurred.
- **Video & reporting window:** `qfc6EBStOfo` (*Battle of the Atlantic: The Month U-Boats Lost*, `WW2:002`, published `2026-11-24T17:00:12Z`), strict 7-day Pacific calendar window **`2026-11-24` through `2026-11-30` inclusive** (`time_period=1795507200000,1796112000000` = `2026-11-24T00:00:00-08:00` through `2026-12-01T00:00:00-08:00` PT; Studio Advanced mode date picker verified as `24 – 30 Nov 2026 Custom`, matching `channels/ww2/05_Analytics/detail.json` `takenAt: 2026-12-02T06:40:28.585Z`, `through: 2026-11-30`). Lifetime ("Since published": `1.4k` impressions / `61` views through `2 Dec 2026, 07:54`) was **not** substituted.
- **Re-verification timestamp:** `2026-12-02T07:56:48Z`.

## 2. Resolution of Chief-Review Discrepancy (`Views` vs `Engaged views` Scope)

Codex's Chief review of `dd5e459d7f` flagged that `Views × Average view duration` did not reconcile with `Watch time (hours)` (e.g., Browse `22 × 11:24 = 4.18 h` vs `0.4 h`; Total `59 × 6:27 = 6.34 h` vs `3.3 h`; Suggested `29 × 4:35 = 2.22 h` vs `1.8 h`; Direct `6 × 12:44 = 1.27 h` vs `1.1 h`).

Direct Studio re-verification on the exact `24 – 30 Nov 2026 Custom` Advanced mode tables proves that:
1. **No column shift, cross-view mix-up, or API/lifetime substitution occurred** — every figure in `dd5e459d7f` came verbatim from the same `24 – 30 Nov 2026 Custom` table.
2. **The discrepancy was caused by omitting YouTube Studio's `Engaged views` (`ENGAGED_VIEWS`) column.** Studio Advanced mode defines the displayed columns (exact tooltip copy captured on `2026-12-02T07:56Z`):
   - **Views (`EXTERNAL_VIEWS`):** *"Total views for the selected date range, region and other filters."* (Includes brief/unengaged plays such as inline/Home previews.)
   - **Engaged views (`ENGAGED_VIEWS`):** *"How many times viewers stay to watch past the initial seconds. Doesn't include co-views."*
   - **Watch time (hours) (`EXTERNAL_WATCH_TIME`):** *"Estimated total hours of viewing time of your content from your audience."*
   - **Average view duration (`AVERAGE_WATCH_TIME`) & Average percentage viewed (`AVERAGE_WATCH_PERCENTAGE`):** Computed over **`Engaged views`**, not total `Views`.
3. **Direct proof inside the table:**
   - **YouTube search** has `2` total Views, **`0` Engaged views**, and `0.0` watch hours — and Studio displays **`—`** for both `Average view duration` and `Average percentage viewed` (zero engaged-view denominator).
   - **Browse features** has `22` total Views but only **`2` Engaged views** (20 unengaged plays). `2 × 11:24 (684 s) = 1,368 s = 0.380 h`, which rounds to the displayed **`0.4` h**.
   - **Direct or unknown** has `6` total Views and **`5` Engaged views**. `5 × 12:44 (764 s) = 3,820 s = 1.061 h`, matching the displayed **`1.1` h** (`32.7%` of `3.3` h ≈ `1.08` h).
   - **Suggested videos** has `29` total Views and **`22` Engaged views**. `22 × 4:35 (275 s) = 6,050 s = 1.681 h` vs **`1.8` h** displayed total watch time (`55.2%` of `3.3` h ≈ `1.82` h; the `~0.12` h / `~7` min difference reflects watch time outside the engaged-view/non-co-view denominator and rounding across the 7 non-engaged views).
   - **Total** has `59` total Views (`29 + 22 + 2 + 6`) and **`29` Engaged views** (`22 + 2 + 0 + 5`). `29 × 6:27 (387 s) = 11,223 s = 3.118 h` — matching the sum of row engaged-view products (`1.681 + 0.380 + 1.061 = 3.122 h` to within `14` s) — while total `Watch time (hours)` is **`3.3` h** (`1.8 + 0.4 + 0.0 + 1.1`, the `~0.18` h difference coming from watch time on the 30 unengaged views / co-views / rounding).

No values were repaired by arithmetic or substituted from API/lifetime views; all figures below are verbatim from Studio Advanced mode (`24 – 30 Nov 2026 Custom`).

## 3. Verified Scoped Studio Tables (`24 – 30 Nov 2026 Custom`, Pacific)

Sanitized cropped screenshots (Controls/date range + full unclipped metric headers and rows; zero account identity, email, or avatar) are stored alongside this file:
- `jobs/reviews/J4377/studio_2026-11-24_30_traffic_source.png`
- `jobs/reviews/J4377/studio_2026-11-24_30_by_day.png`
- `jobs/reviews/J4377/studio_2026-11-24_30_new_returning.png`

### 3a. Traffic Source Breakdown (`dimension=TRAFFIC_SOURCE_TYPE`, `24 – 30 Nov 2026 Custom`)

| Traffic source | Thumbnail impressions | Thumbnail click-through rate | Views | Engaged views | Watch time (hours) | Average view duration | Average percentage viewed | `Engaged views × AVD` (check only) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **1,471** | **1.1%** | **59** | **29** | **3.3** | **6:27** | **29.7%** | `3.12 h` |
| Suggested videos | 1,332 | 1.1% | 29 (49.2%) | 22 (75.9%) | 1.8 (55.2%) | 4:35 | 20.9% | `1.68 h` |
| Browse features | 117 | 0.9% | 22 (37.3%) | 2 (6.9%) | 0.4 (12.1%) | 11:24 | 54.2% | `0.38 h` |
| YouTube search | 22 | 0% | 2 (3.4%) | 0 (0.0%) | 0.0 (0.0%) | — | — | `0.00 h` (`—`) |
| Direct or unknown | — | — | 6 (10.2%) | 5 (17.2%) | 1.1 (32.7%) | 12:44 | 60.6% | `1.06 h` |

### 3b. Daily Breakdown (`dimension=DAY`, `24 – 30 Nov 2026 Custom`)

| Date (Pacific) | Thumbnail impressions | Thumbnail click-through rate | Views | Engaged views | Watch time (hours) | Average view duration | Average percentage viewed | `Engaged views × AVD` (check only) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **1,471** | **1.1%** | **59** | **29** | **3.3** | **6:27** | **29.7%** | `3.12 h` |
| 24 Nov 2026 | 822 | 1.0% | 16 (27.1%) | 10 (34.5%) | 0.5 (14.2%) | 2:14 | 10.0% | `0.37 h` |
| 25 Nov 2026 | 221 | 1.8% | 9 (15.3%) | 5 (17.2%) | 0.3 (10.4%) | 3:39 | 16.3% | `0.30 h` |
| 26 Nov 2026 | 250 | 0% | 9 (15.3%) | 2 (6.9%) | 0.4 (11.6%) | 11:14 | 53.5% | `0.37 h` |
| 27 Nov 2026 | 70 | 2.9% | 12 (20.3%) | 2 (6.9%) | 0.0 (0.5%) | 0:13 | 1.0% | `0.01 h` |
| 28 Nov 2026 | 34 | 0% | 3 (5.1%) | 1 (3.5%) | 0.2 (6.0%) | 11:39 | 55.4% | `0.19 h` |
| 29 Nov 2026 | 45 | 4.4% | 3 (5.1%) | 3 (10.3%) | 0.1 (3.3%) | 2:10 | 10.3% | `0.11 h` |
| 30 Nov 2026 | 29 | 0% | 7 (11.9%) | 6 (20.7%) | 1.8 (54.0%) | 17:37 | 83.8% | `1.76 h` |

### 3c. New & Returning Viewers (`dimension=DAY`, `24 – 30 Nov 2026 Custom`)

| Date (Pacific) | Returning viewers | New viewers | Views | Engaged views |
|---|---:|---:|---:|---:|
| **Total** | **0** | **—** | **59** | **29** |
| 24 Nov 2026 | 0 | — | 16 (27.1%) | 10 (34.5%) |
| 25 Nov 2026 | 0 | — | 9 (15.3%) | 5 (17.2%) |
| 26 Nov 2026 | 0 | — | 9 (15.3%) | 2 (6.9%) |
| 27 Nov 2026 | 0 | — | 12 (20.3%) | 2 (6.9%) |
| 28 Nov 2026 | 0 | — | 3 (5.1%) | 1 (3.5%) |
| 29 Nov 2026 | 0 | — | 3 (5.1%) | 3 (10.3%) |
| 30 Nov 2026 | — *(processing band)* | — | 7 (11.9%) | 6 (20.7%) |

- Studio Audience tab *Audience by watch behaviour* (`Since published`) displays `"Not enough data"` (`Unique viewers = 28`; Device watch-time share since published: TV `63.3%`, Mobile `22.8%`, Tablet `9.6%`, Computer `4.3%`).
- Imported as `returningViewers: 0` (matching the displayed `Total = 0`, with the `30 Nov` processing-lag band documented in `missing.newViewers`) and `newViewers: null`.

### 3d. Thumbnail & Test & Compare State (`2026-12-02T07:56Z`)

- Native Studio Video Details (`ytcp-video-thumbnail-editor` on `/video/qfc6EBStOfo/edit`) shows a single uploaded thumbnail (*U-BOAT HUNTED*, Design E) with no active Test & Compare and no test report (the earlier 3-arm test ended `2026-11-25T10:48:50Z` in `J3561` without watch-time shares).
- Studio Reach tab (`/video/qfc6EBStOfo/analytics/tab-reach_viewers/period-default`) has no A/B test card or watch-time shares.
- Imported as `testCompare: { "status": "unavailable", "variants": [] }` with explicit `missing.testCompare` note.

## 4. Imported Fields, API Preservation & Strict Tests

- **Confirmed imported fields (`jobs/reviews/J4377/studio_read_qfc6EBStOfo_7d_2026-12-02.json`):** `impressions: 1471`, `ctr: 1.1`, `returningViewers: 0`, `newViewers: null`, `testCompare: { status: "unavailable", variants: [] }` for `2026-11-24`..`2026-11-30`.
- **Preserved files & prior windows:** `channels/ww2/05_Analytics/detail.json` API 7d window (`views: 52`, `estimatedMinutesWatched: 90` / `1.5` h, `averageViewDuration: 213` s, `averageViewPercentage: 16.18%`, `subscribersGained: 0`, traffic sources, suggested-from list, and retention/checkpoints) is untouched. Merging `origin/main` before re-importing via `07_Content-Ops/scripts/field-order-studio-import.ts` preserves `J4379` (#1602)'s `channelTotals` (`subscribers: 2`, `watchHours: 11.6`, `channelTotalsReadAt: 2026-12-02T07:04:26Z`), `eligibleWatchHours: 2`, `whenViewersTimezone`, channel `missing`, and all earlier video windows (`ek9F61FVYqY` 48h/7d, `qfc6EBStOfo` 48h, `RqYjADxvJy8` 48h).
- **No raw browser payloads, tokens, credentials, or account identity committed.**

## 5. Downstream & Hold Notes (Read-Only; No Live Packaging Action)

- **Mixed-window packaging boundary (`J3706` preserved):** The `24–30 Nov 2026` 7d window straddles the `25 Nov 10:48:50Z` title + Design E thumbnail swap (`J3561`), so this mixed window cannot judge whether current packaging failed. Preserve `J3706`'s `2 Dec 10:50 UTC` date hold and `18:00 UTC` deadline; `J3706` must judge only clean post-change Pacific days.
- **Downstream WW2 PR #261 (`J4378`) flagged:** WW2 PR #261 cites `J4377`'s unapproved stranger metrics (including Browse `22` views / `11:24` AVD without noting that only `2` of the `22` Browse views were engaged). It must remain unmerged pending independent review of this corrected PR #1601 evidence and renewed review/revalidation of its dependent claims.
