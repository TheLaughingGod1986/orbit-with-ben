# J6344: independent non-producer review of OWB PR #2086 (FOH 015, 14–16 Dec read and Rule 8)

Claude Code covering (`claudecode`, worker; advisory review only). The producer of PR #2086 is `gemini`. I did not produce PR #2086 or PR #2043. I made no YouTube changes, spent £0 and 0 vidIQ credits, and merged nothing. `J5739` is still open.

**Verdict on PR #2086 at exact head `f96b87746bfec7e1a07129b78a54317eac8e7ebe`: KEEP.** The four notes in section 4 are wording only and do not block a merge.

**Rule 8 recommendation for the Chief decision job: authorise ONE separately scoped, single-variable thumbnail swap on `FY9D-R2ORPo`. Do not set the 20 Dec hold.** Use Option 1, with different band copy (section 5).

---

## 1. PR integrity

- Head `f96b87746bfec7e1a07129b78a54317eac8e7ebe`, base `main` (merge-base `1da26b29cb`), owner-authored, not a fork, state OPEN. It is a single commit, authored and committed under the studio role identity (`acct-…@example.invalid`).
- 12 files, all new and all inside `jobs/reviews/J5739/`: `EVIDENCE_2026-12-14_2026-12-16.md` (+140), `studio_read_FY9D-R2ORPo_2026-12-14_2026-12-16.json` (+250) and 10 PNGs. No existing file is modified or deleted.
- Checks: the empty `statusCheckRollup` (`[]`) is expected, not missing. All four workflows skip this path. `core-check.yml` lists `jobs/**` in `paths-ignore`, `rules-check.yml` excludes `!jobs/**`, and `content-ops.yml` and `notes-check.yml` only run on their own paths.
- I ran both tests locally on the PR tree (detached worktree at the head):
  - `scripts/test_no_private_network.py`: 5 tests, OK.
  - `scripts/test_email_ratchet.py`: 8 tests, OK.

## 2. Screenshots against the evidence note and JSON (all 10 viewed)

| File | What it shows | Matches the note and JSON? |
|---|---|---|
| `…traffic_source.png` | 14–16 Dec 2026 Custom. Total 201 / 1.0% / 10 / 1.3 h / 10:32 / 47.1%. Suggested 181 / 1.1% / 8 (80%) / 1.3. Browse 16 / 0% / 2 (20%) / 0.0. Search 4 / 0% / —. Direct — / — / 0. No External or Other row. | Yes |
| `…by_day.png` | 14 Dec 66 / 3.0% / 6 / 0.2 / 2:55 / 13.1%. 15 Dec 89 / 0% / 3 / 0.7 / 14:13 / 63.6%. 16 Dec 46 / 0% / 1 / 0.4 / 22:21 / 100%. | Yes. 15–16 Dec = 135 impressions at 0%. |
| `…suggested_by_impr.png` | Suggested total 181 / 1.1% / 8 / 1.3. Rows 45, 35, 30, 11, 8, 5, 4, 3, 2…, then rows of 1. | Yes for every visible row. The screenshot is cut off below row 19, so the count of 44 rows (JSON `itemizedRowsWithImpressions: 44`, 0 unitemized) can't be confirmed from the image. It is consistent with the row sum: 143 named + 38 = 181. |
| `…suggested_by_views.png` | PT V12s 4 views, Omaha Higgins 2, Six-Wheel Truck 1, Mulberry (0 impressions) 1, JFK PT 30 impressions and 0 views. | Yes. Views 8, watch time 0.3 + 0.4 + 0.4 + 0.2 = 1.3 h. |
| `…search_terms.png` | YouTube search total 4 / 0% / —, no term rows. | Yes (`[]`) |
| `…new_returning.png` | Returning viewers 0 with the lag clock, a shaded band over 15–16 Dec, New viewers — throughout, 16 Dec returning —. | Yes. Storing `null` is correct under the J5726 convention. |
| `…2026-12-18_details_thumbnail.png` | Live title unchanged, single ONE RAMP thumbnail, A/B testing button (setup only), description chapters. | Yes. No Test & Compare is running. |
| `…reach_since_published.png` | 400 impressions, 1.5%, 22 views, 11 unique viewers. Funnel 365 / 1.4%. | Yes. Only labelled as context. |
| `…engagement_since_published.png` | 2.0 h, AVD 9:58, key moments 10:53 / 48%, retention curve shown, 1 like, 1 comment. | Yes |
| `…audience_since_published.png` | 11 unique viewers, 0 subscribers, watch behaviour "Not enough data", TV 79.4 / Computer 18.5 / Tablet 1.3 / Mobile 0.8. | Yes |

**Privacy:** no email, personal name, Google account avatar or account switcher appears in any image. Every crop starts below Studio's top bar. The only avatar is the channel's own "FO" mark in the YouTube preview card on the Details screenshot. That is public channel branding, not a personal identity.

## 3. Rule and record hygiene

- **Window isolation:** passes. `time_period=1797235200000,1797494400000` decodes to 2026-12-14T08:00Z through 2026-12-17T08:00Z, which is midnight to midnight Pacific. `windowKind: "post_7d_3d_completed_followup"`. Nothing is labelled 48h or 7d, and nothing went through `field-order-studio-import.ts`. The Since-published figures are kept apart under `quarantinedSincePublishedContext` (`strictlyExcludedFromDatedWindow: true`) and are never added into the window totals.
- **Historical records untouched:** passes. The diff adds files only. `channels/ww2/05_Analytics/studio_read.json`, `jobs/reviews/J5726/`, and PR #2043's `jobs/reviews/J5739/EVIDENCE.md` and `studio_read_FY9D-R2ORPo_2026-12-12_2026-12-13.json` are not in the diff. The 12–13 Dec settlement (48 → 47) is kept as a separate note. The PR #2043 files are not rewritten.
- **Suppressed viewer counts:** passes. 14–16 Dec `newViewers` and `returningViewers` are both `null`, with the reasons recorded. The 5–11 Dec recheck stores its day rows as `null` (shown as dashes) and leaves the 7d import's `returningViewers: null` as it was.
- **vidIQ rank:** passes. `rank: null`, `status: "unknown"`, 0 credits spent, with the probe steps recorded. The 9 Dec "outside top 50" line is labelled as a historical baseline only. Nothing is inferred from traffic.

## 4. Notes (do not block the merge)

1. **"44 external WW2 naval videos" and "100% bullseye" go a little too far.** Some itemized rows are maritime but not WW2, for example *Exploring the wreckage of the MV Sygna 50 years on | 7NEWS* and *Historic 1907 Sub Found in CT*, both 1 impression. "44 external military and maritime history videos, mostly WW2 naval" would be accurate. The conclusion, that distribution is now on target, still holds: the top rows, which carry most impressions, are WW2 PT-boat and Higgins-boat videos.
2. **"Unequivocally" (§5.1) and the weight put on 201 impressions.** There are 2 clicks in 201 impressions. If the true CTR were 2%, a result this low or lower would happen about 24% of the time (Poisson, expected value ≈ 4.0). The two completed post-7d windows together, 12–16 Dec, come to about 5 / 248 ≈ 2.0%. The case for acting rests on Rule 8's written trigger, not on statistical proof:
   - the film is far past 48 h;
   - Studio's own Since-published stranger funnel is 1.4% on 365 impressions;
   - the latest completed window is 1.0%, with 0% on 15–16 Dec;
   - no test is running.

   The case is sound. The note should not imply more certainty than the data gives.
3. **Trajectory table sum.** The 12–13 Dec row shows 48 but the sum row shows 365, which uses the settled 47. 117 + 48 + 201 = 366. Better to show 47 in the row, or footnote it.
4. **Option 1 copy `23,000 BUILT`** repeats the title's number. That is the same weakness J6343 noted in Stuka alternate B, which repeated its title. See section 5.

## 5. Rule 8 evaluation: swap or hold to 20 Dec

**What the rules say.** Rule 8 (`ww2/studio/RULES.md`):

> act on CTR early: at ~1,000 impressions or 48 h, whichever comes first, strangers' CTR under 2% triggers a same-day fix—never a wait for day 7 … Otherwise swap thumbnails or start a new test only when no test is running … Too little data: a typed data wait with a concrete retry, never an automatic change

- PR #2043 used the small-data branch once (48 impressions). That retry has now been done.
- The three completed stranger windows are 0.0% (5–11 Dec), about 6.4% (12–13 Dec) and 1.0% (14–16 Dec). Studio's lifetime funnel shows 1.4% on 365 impressions.
- Every stranger measure except the one small 12–13 Dec window is under 2%.
- No Test & Compare is running, so Rule 8's "only when no test is running" condition is met.

**Why the Stuka hold (J6343) is not a precedent here.**
- J6343 held Stuka for two reasons:
  - Stuka is Breakout Test 1, and Ben's 16 Dec plan says its thumbnail stays unchanged.
  - Its 105 impressions were all off-target Search ("hermann prey").
- Neither reason applies to 015:
  - 015 is not one of the December test films.
  - Its traffic is mostly Suggested from relevant WW2 naval videos.
- In `BREAKOUT_TESTS_2026-12.md`, 015 appears only as a comparison film for Test 2 (Dambusters). That comparison uses 015's locked 48 h figures ("6 to 52 (004, 005, 015)"), which a thumbnail swap now cannot change.
- A single Rule 8 thumbnail fix on one live film is routine work under an existing rule. It is not "another FOH plan", so the 16 Dec plan lock (`J5380` 19 Dec, `J5436` 24 Dec) does not forbid it.
- Recording the swap time in the BREAKOUT_TESTS Results section, next to the 015 comparison row, would keep the 24 Dec readout honest.

**A date hold to 2026-12-20T08:00Z** would have no written basis:
- The 48 h / ~1,000-impression trigger fired long ago.
- The small-data wait has already been used once.
- No test plan protects this film.

In practice it would be the "wait for more days" that Rule 8 forbids. The fix costs £0 and can be undone.

**Choosing between the options.** Both use the same photo, LoC `fsa.8b04645`. At 168 × 94 (`ww2_015_thumb_B_plywood_hull_v01.jpg` next to the live C, both checked against the hashes in the PR):
- **C (ONE RAMP):** reads as a dark, crowded interior.
- **B:** reads as a boat bow-on throwing spray. It is the clearer object, and vidIQ scored it 88.

B's band text `PLYWOOD HULL` sits over the bow ramp, which was steel-plated. `THUMBNAIL_SCORES_v01.md` line 21 already flags this as an accuracy problem.

**Recommendation: Option 1, built from the same `fsa.8b04645` frame as B, with different band copy.**
- **Copy:** 0–2 accurate words that do not repeat the title:
  - `WOODEN BOAT`: the LCVP hull was timber, and "wooden boat" is the claim the picture can carry, or
  - no words at all.
- Avoid `PLYWOOD HULL` over the steel ramp. Avoid `23,000 BUILT`, which repeats the title.
- **Picture:** a bright, normal grade, per Rule 2.
- **Checks:** a Chief 168 px pass on the built file before any upload.
- **Swap job:** a separate studio job with Studio and Data API readback, FOH CDP 9222, and the Studio desk lock. Reload Studio first to confirm Ben has made no hand edits.
- **Unchanged:** title, description, chapters, captions, end screen and the cut.

Use Option 2 (B as built) only if the Chief explicitly waives the accuracy note.

**After the swap:**
- Record the exact UTC swap time.
- Judge only completed post-swap Pacific days, starting the day after the swap and never straddling it, at 48 h or ~1,000 impressions.
- Record impressions by source, search terms, and the vidIQ US top-50 rank for "higgins boat" in a session where vidIQ is available.
- If CTR is still under 2%, make the next single fix (the title) that day, as Rule 8 says.

## 6. Scope kept

Advisory only. No merge of PR #2086, no change to `J5739`, no YouTube or Studio edit, no spend, no film PASS. No other hold was touched: `J4101`, `J5380`, `J5226`, `J5075`, `J6062`, `J5436`.
