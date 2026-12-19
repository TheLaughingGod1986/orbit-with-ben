# J6137: FOH 005 dated reach and referral reassessment, 19 December 2026

Claude Code covering (worker, claudecode). Read-only. £0, 0 vidIQ credits, no live edits, no film played.
Film: `aW1cF9DPcY8` *St Nazaire Raid: Disguised as a German Warship* (WW2:005). This is the sole follow-up to the J6131 review.

## Collection
- FOH Studio on CDP 9222. Reused the single existing Studio tab under `desk-lock studio`; `ytcfg CHANNEL_ID == UCu94mInMFosxu3W0H6jlI6Q` was asserted on every page. Tab returned to the channel dashboard afterwards.
- Collected `2026-12-19T10:02:38Z` to `10:13:11Z`. Started after the brief's `10:00Z` floor, so 18 Dec Pacific had ended about 2 h earlier.
- Windows (Advanced mode, Pacific midnights):
  - 9–18 Dec `1796803200000,1797667200000`
  - 16–18 Dec `1797408000000,1797667200000`
  - 9–15 Dec re-read `1796803200000,1797408000000`, as current context only. The J5235/J6131 record is not overwritten.
- 17 screenshots, named `studio_2026-12-19_*.png`. Each is cropped below the Studio header, so no account identity is visible.
- Processing lag: no lag band or clock appeared on impressions or views in either window's chart or table. Even so, 17–18 Dec are 1–2 days old and **must not be treated as settled**, because Studio has since revised already-read days (see "Revision").

## Traffic source
| Source | 9–18 Dec impr | CTR | Views | Watch h | 16–18 Dec impr | CTR | Views | Watch h |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | **101** | **1.0%** | **9** | **0.8** | **17** | **0%** | **3** | **0.5** |
| Suggested videos | 51 | 2.0% | 7 | 0.8 | 9 | 0% | 2 | 0.5 |
| Browse features | 45 | 0% | 2 | 0.0 | 7 | 0% | 1 | 0.0 |
| YouTube search | 3 | 0% | — | — | 1 | 0% | — | — |
| Channel pages (non-stranger) | 2 | 0% | — | — | — | — | — | — |
| Direct or unknown | — | — | 0 | 0.0 | — | — | 0 | 0.0 |
| External | row absent (unavailable, not zero) | | | | absent | | | |

- **9–18 Dec:** AVD 6:08, 41.5% average viewed.
- **16–18 Dec:** row-level AVD 14:46 / 99.9%. That is an aggregate over 3 views. It does not show individual completed watches.
- **Stranger cohort (Suggested + Browse + Search):**
  - 9–18 Dec: **99 impressions, about 1 click** (the Higgins Boat `FY9D-R2ORPo` row: 1 impression, 100%), 9 views.
  - 16–18 Dec: **17 impressions, 0 clicks**.
- **Supplementary diagnostic (excludes only the one identified Higgins Boat impression):** 0/98 for 9–18 Dec.
  - The 7 previously unitemized 9–15 Dec Suggested impressions still have unknown referring-video identity.
  - Higgins Boat is an own-channel referring video. That does not make the view a self-view.
- **By day, 16–18 Dec:** 16 Dec 11 impressions / 3 views; 17 Dec 5 / 0; 18 Dec 1 / 0. Impressions in the incremental window are falling.

### Suggested drill-down (`TRAFFIC_SOURCE_DETAIL`, `YT_RELATED`)
- **9–18 Dec:** 51 impressions, 2.0% CTR, 7 views.
  - The top row is "Putin's notorious spy ship…" with 9 impressions, 0% CTR and 2 views at row AVD 14:46.
  - "WW2: The Month Hitler's U-Boats Lost" (1 impression) is **not** our 002: oEmbed for `qfc6EBStOfo` returns "Battle of the Atlantic: The Month U-Boats Lost".
  - A page-text parse found 27 rows with at least 1 impression, summing to 51. This read itemizes all of them, unlike the 16 Dec read.
- **16–18 Dec:** 9 impressions, 0% CTR, 2 views (both on the Putin spy-ship row, 1 impression).
  - The other 8 impressions come from 7 non-FOH naval-history videos, 1 each, except the Karen collision video with 2.

### Search terms
- 9–18 Dec: YouTube search 3 impressions, 0% CTR; **no search terms displayed**.
- 16–18 Dec: 1 impression; no terms displayed.
- Dashes mean Studio displayed no terms. They do not prove there were no queries.

## Revision: Studio's current 9–15 Dec figures differ from the 16 Dec read
| 9–15 Dec | J5235/J6131 read (16 Dec 08:08–08:41Z) | Re-read now (19 Dec 10:06Z) |
|---|---:|---:|
| Impressions / CTR | 84 / 1.2% | 84 / 1.2% (unchanged) |
| Views | 8 | **6** |
| Watch h / AVD / avg % | 0.8 / 6:08 / 41.5% | **0.3 / 3:58 / 26.9%** |
| Suggested views | 7 | 5 |
| 13 Dec views | 3 | **1** |
| `qfc6EBStOfo` end-screen shown | 2 | **1** (9–18 shows 2, minus 1 in 16–18) |

- The two 14:46 views that J5235 attributed to "FV Antares" on 13 Dec no longer appear there. Two 14:46 views now sit on 16 Dec under the Putin spy-ship row.
- Totals reconcile under the current read: 84 + 17 = 101 impressions; 6 + 3 = 9 views.
- I did not edit the locked 1–7 Dec record or the 9–15 Dec record. Chief decides whether the J5235 9–15 Dec view, watch-time and end-screen figures need an erratum note.

## Source 005 end screen and cards (direct, `ENDSCREEN_ELEMENT_ID` / `INFO_CARD_ID`)
| Element on `aW1cF9DPcY8` | 9–18 shown | clicks | 16–18 shown | clicks |
|---|---:|---:|---:|---:|
| Total (3 elements) | 6 | 0 | 3 | 0 |
| Video: Battle of the Atlantic: The Month U-Boats Lost (`qfc6EBStOfo`) | **2** | **0** | **1** | **0** |
| Best for viewer | 2 | 0 | 1 | 0 |
| Subscribe | 2 | 0 | 1 | 0 |

- The video element's thumbnail on the page is `i9.ytimg.com/vi/qfc6EBStOfo/…`, which identifies the target.
- Cards, 9–18 Dec and 16–18 Dec: 0 teasers shown / 0 clicks; 0 cards shown / 0 clicks. The rate is undefined (`—`), not a measured zero.
- **Target 002 incoming (`qfc6EBStOfo`, 9–18 Dec):** 77 impressions, 7 views, all from Suggested. There are no End screens or Cards rows. This only bounds arrivals; it does not measure 005's elements. 002 had 7 views for 9–15 Dec too, so it gained 0 views on 16–18 Dec.

## Audience (provisional)
- **9–18 Dec:** 9 views. Returning viewers: Total 1 (12 Dec 1, other days 0 or —). New viewers: — throughout.
- **16–18 Dec:** 3 views. Returning 0, new —.
- Treat these as provisional. Source cohorts do not identify individual viewers.

## Test state and packaging (Details page, 10:12Z)
- Title is unchanged: *St Nazaire Raid: Disguised as a German Warship*.
- The Details page shows no running test text (only the "A/B testing" entry and "View all A/B Tests"). Single 4 TONS thumbnail, as J5082 left it.
- Nothing was changed.

## vidIQ US top-50 ("st nazaire raid" and the full title)
**Not run: unavailable in this session.**
- There is no vidIQ MCP/API in this Claude Code worker session.
- On the 9222 Chrome, vidIQ appears only as an `app.vidiq.com/iframe/checkout` frame (a purchase surface) and the extension. No vidIQ page with a readable credit balance is open.
- The brief requires verifying the existing balance before any charge. I could not do that without opening a payment surface, and there was no time inside the 25-minute run.
- 0 searches, 0 credits. No rank is asserted. Row #40 (9 Dec, outside the US top 50) stays historical only.

## Comparison
| | 1–7 Dec (locked, J5231) | 9–15 Dec (now) | 16–18 Dec | 9–18 Dec |
|---|---:|---:|---:|---:|
| Impressions | 86 | 84 | 17 | 101 |
| Stranger impressions / clicks | 86 / 1 | 82 / ~1 | 17 / 0 | 99 / ~1 |
| CTR | 1.2% | 1.2% | 0% | 1.0% |
| Search impressions | 43 | 2 | 1 | 3 |
| Views | 10 | 6 | 3 | 9 |

## Predictions (no automatic failure count, no RULES edit, no swap at 100 impressions)
- **#20 (post-swap CTR rising from 0.8% toward 2% or more): still inconclusive.**
  - At 99 stranger impressions there is 1 click (1.0%), and that click came from an own-channel referring video.
  - 16–18 Dec added 17 impressions and 0 clicks.
  - Reach is falling (11 → 5 → 1 per day), so the sample is not growing usefully.
- **#39 (4 TONS + the `qfc6EBStOfo` pairing): unresolved.**
  - End-screen denominator: 2 showings for 9–18 Dec, 0 clicks. Card denominator: 0.
  - Neither can judge conversion. Search reach collapsed after the test ended (43 → 2–3); that is a packaging-independent context signal, not a measured cause.

## Recommendation for Chief
1. Keep the current title and the single 4 TONS thumbnail, the J4101 pause, the J5380 assessment and the J6062 22 Dec hold.
2. Do not swap packaging at 100 impressions. The data cannot tell a thumbnail effect apart from the falling Browse/Suggested supply.
3. Rule on an erratum note for J5235's 9–15 Dec views, watch time and end-screen figures. Studio now reports 6 views / 0.3 h / 1 qfc6 showing, against 8 / 0.8 / 2 on 16 Dec; impressions are unchanged. Any J6062 retention read should use fresh figures.
4. vidIQ rank is still unmeasured. If Chief wants it, route a short job to a session that can read the vidIQ balance on an existing account page (not the checkout frame) before searching.
5. With 1–2 impressions a day, I see no value in another dated Studio read before J6062 on 22 Dec. Fold any further check into J6062.
