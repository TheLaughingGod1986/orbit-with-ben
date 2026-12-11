# J5465 — WW2 021 Atlantic Wall: pre-lock topic/title feasibility review (worker recommendation)

- **Reviewer:** `claudecode` (Claude Code on the Mini, `claude-opus-5-5`), worker lane for `review` kind; Claude out until 2026-12-11T07:50Z. **Not** the elected Chief (Codex). No PASS, no lock, no merge, no credit authorisation here.
- **Date:** 2026-12-11 (UTC). Spend: GBP 0, 0 vidIQ credits, 0 ElevenLabs credits. No YouTube writes. Text/records only; no audio or motion perception claimed.
- **Input:** WW2 PR #452 (`gemini/J5463-021-evidence`), head `f6102000ec73c253676d99f39187b3ef58a1e12a`, base `9f60a6d25141bd0eccb43b684b95417992beb674`; `jobs/reviews/J5399/CHIEF_RULING.md`; WW2 `studio/RULES.md` Rule 2.
- **Author independence:** PR #452 was written by `gemini`. `claudecode` did not write it.

## 1. Records check of PR #452 (task 1)

| Check | Result |
|---|---|
| PR state / CI | OPEN; the one check is SUCCESS at head `f6102000` |
| Base on `main` | `9f60a6d` is an ancestor of `origin/main`; no later commits on `main` touch the 021 folder |
| Files changed | Only 4: `status.json`, `PACKAGING.md`, `TOPIC.md`, new `FAILURE_QUERY_EVIDENCE_J5463.md` (+173 / −40) |
| J5399 KEEP files left as they were | `NARRATION_v06.txt` `dbeed997…`, `SCRIPT.md` `ac75c83c…`, `SOURCES.md` `9923bde0…`, `ARCHIVE_PROVENANCE.md` `793cefae…`: same at base and head, and the same as the brief |
| Output hashes (head) | `status.json` `c4611fcb…`, `PACKAGING.md` `5289eb96…`, `TOPIC.md` `89b8f91d…`, `FAILURE_QUERY_EVIDENCE_J5463.md` `968ab5db…`: all four match the brief |
| Reconciliation wording | TOPIC/PACKAGING/status describe J5399 KEEP as bounded text/record acceptance only. Script, topic, sources and packaging all stay unlocked. The 2,400-mile title stays held (J5339). The old views/subs ratios are marked invalid and replaced with the new baseline. The image, rights and pixel checks are listed as still to do. **Consistent.** |
| Minor note | `status.json` top-level `title` now reads the candidate `Atlantic Wall: Why Five Beaches Broke in a Day (candidate only, not package-locked; 2,400 Miles title held)`. It is labelled correctly; it is not a lock. |

No defects found. I did not repeat the J5385/J5399 script or label review.

## 2. Topic/title feasibility under Rule 2 (task 2)

What Rule 2 asks (WW2 `studio/RULES.md` lines 42–55), and what the evidence shows:

| Rule 2 requirement | Evidence | Verdict |
|---|---|---|
| Searched name ≥10k/mo, competition ≤50 (PLAYBOOK §7) | `atlantic wall` 43,905/mo, comp 47, 6/6 (scores.json, Chief 3 Dec); vidIQ control 11 Dec: Volume High | **Pass** |
| On-intent / English-speaking audience / busy ≤6 per day / no 100k+ channel long in 7 days | TOPIC §1 (3 Dec): 20/20 on-intent, 0.14–0.29 per day, no 100k+ | Pass at 3 Dec. **Needs re-checking** at the Rule 2 lane checks before air (7 d / 48 h / launch morning) |
| <50k-sub ≥5× outlier | WW2 Flavin (10.6K) `ngllrhnECMs` *Why the Atlantic Wall Failed So Quickly*, 179,004 views: vidIQ 10.6×, 37.3× channel median, 36.9× cohort median (mean 5.54×) | **Pass** (median and vidIQ figures are clearly over 5×; the mean is close to the line but not the bar used) |
| Hook = a specific question people type (autocomplete, with volume) | Signed-out US autocomplete returns `why the atlantic wall fail so quickly` for the prefixes `why did the atlantic wall fail`, `atlantic wall fail`, `why the atlantic wall`. vidIQ gives both forms **Volume: Very low**, with "not enough search data" for views per hour; no exact number at 0 credits | **Weak but present**: real autocomplete, low-tier volume (see below) |
| That question's page one has ≥3 old / small (<50k) / off-target results | 6/10 (5/10 if the collab result is not counted) | **Pass** |
| Question in the first spoken sentence, description line 1 and one chapter title | NARRATION_v06 opens "Why did the Atlantic Wall fail?"; PACKAGING §3 description line 1 and the Chapter 1 heading carry it | **Pass** (already in the accepted text; no spoken change needed) |
| 14-day hook crowding (<5 recent videos using the hook) | 0 (3 Dec) for the candidate title hooks | Pass at 3 Dec; re-check at the 48 h point |

### Reading the "Very low" result

1. Rule 2 sets a **number** only for the searched name (≥10k). For the hook question it asks for "autocomplete, with volume" plus the page-one gap. It does not say the question must clear a numeric bar. The question is in signed-out autocomplete, so people do type it. vidIQ says the volume is very low, not zero.
2. The film's search demand comes from the searched name `atlantic wall` (43,905/mo). The question decides **which page one we can win**, and on that page one 6 of 10 results are beatable.
3. Demand for this angle is visible outside the search-volume tool: a 10.6K channel's video titled with almost this exact question has 179k views. That is 37× its usual views, in 5 months.
4. **Would a 5-credit exact number change the call?** No. vidIQ's free panel has already put it in the lowest tier. Any number in that tier would be far below 10k. Rule 2 has no question-specific threshold that a number could pass or fail. So spending the 5 credits buys no decision. **I recommend no credit lookup.**

### Worker recommendation on Rule E (Chief decides)

**GO on the topic and the failure angle.** Keep `why did the atlantic wall fail` / `why the atlantic wall fail so quickly` as the Rule 2 hook question, recorded honestly as long-tail (vidIQ Very low, score 26/31, page one 6/10). `atlantic wall` (43,905/mo) carries the search demand. Conditions:

- The title must still start with the searched name `Atlantic Wall`. The current pick, `Atlantic Wall: Why Five Beaches Broke in a Day`, does. The Chief chooses the title; J5340's note that "Five Beaches Broke" can read as the *beaches* failing still stands, and *Why the Coast Broke in Hours* is the clearer alternative.
- **Keep the 2,400-mile title held** (J5339; no opened official source).
- Do not let "Very low" be restated as a pass on question volume. The record should say: long-tail question, rule met through autocomplete plus the page-one gap.
- Repeat the Rule 2 lane checks 7 days and 48 hours before air, and on launch morning.

If the Chief reads "with volume" as needing a measurable integer, the alternative is a **no-go on the question hook only**, not on the topic. In that case, pick another autocomplete question with a vidIQ tier above Very low. Even then, a 5-credit lookup on the current question would not help, because the free tier already answers it.

## 3. Thumbnail-lane routing (task 3)

Conditional on a Chief GO: route the three archive thumbnail builds (Thumb A `SC 191331` `UNFINISHED`, plus `26-G-2398` and `111-SC-275759` per PACKAGING §4) to the `thumb` lane (Codex first). Each needs a full-size and 168×94 phone-size check, a rights line per NARA/NHHC catalogue record, insignia (no swastika/SS runes), no bodies, crop check, near-black luma check, and hook text clear of the duration badge. No generation, no Test & Compare, no upload. **This must come before any package lock.** It is queued as a separate job after the Chief ruling job (see the job record). It is not started here.

## 4. Parked for the elected Chief (task 4)

- Merge of WW2 PR #452 (records look correct; see §1).
- Rule E go/no-go on the failure angle (worker recommendation: GO, §2).
- Title choice. The 2,400-mile title stays held.
- Credit authorisation: **none requested**. The 5-credit lookup would not change the decision.
- Any package or script lock (not requested; thumbnails are still unbuilt).

No external input is missing, so there is no typed hold. J5319 DONE, the 30 Dec ElevenLabs credit/date hold, the image/rights/render gates and Ben's watch gate are all left as they were.
