# J5195: independent Mini review of PR #1745 v02 thumbs (J5214, updated under J5195)

## Update, 8 December 2026 19:5x UTC (J5195, Chief ruling of 19:44Z)

Claude Code (`claudecode`), non-producer review lane. This supersedes the advisory wording below where they differ. Not a Chief PASS: the merge, closing J4876 and arming stay with the Chief. £0, no Studio change, no push to PR #1745.

Rechecked at 19:50Z: all five SHA-256s match the brief, and `thumb_preview.py long --score` gives PASS on all three files, exit 0 (sat 189.9 / 159.5 / 181.3, near-black 27% / 24% / 23%). I viewed each file full size and all three side by side at 168x94.

### Per file, against `05_Analytics/tests/panels/owb-j4876-weekly-2026-12-05/DECISION.md`

| File (sha256 prefix) | DECISION.md brief | What the file shows | Call |
|---|---|---|---|
| `ziKBPJ6FY0U_B_v02.jpg` (`046e4b80`) | one red high-z galaxy enlarged about 4x in a loupe, centre-right; deep field dimmed; no Webb, or Webb with no blue halo; `BORN TOO EARLY`, `TOO EARLY` yellow | One red galaxy in a large yellow-rimmed loupe, centre-right, with a leader line from a small ring on the field. No spacecraft at all, so no halo. Text and colours exactly as briefed. At 168 px all three words read and the loupe is the only subject. | **KEEP** |
| `m09jUdwC5hk_B_v02.jpg` (`840b6d0d`) | no Earth inset; one dim red dwarf glowing faintly on near-black space; `10 TRILLION YEARS`, `TRILLION` yellow | No Earth. One crimson star, right of centre, on a navy-to-purple gradient. It reads as a star, not an eclipse or black hole. Text exactly as briefed. Readable at 168 px. Two notes, neither blocking: the star is brighter than "glowing faintly", which helps at 168 px; and the background is a navy gradient, not near-black. The plate is the SDO Sun graded red, disclosed in the manifest like J3381. | **KEEP** |
| `Yk1tLh23rko_B_v02.jpg` (`1f4d1e4a`) | no Earth diagram; one blazing blue-white neutron star with lensed starlight, about 45% of the frame, deep indigo; `1 SUN, 20 KM`, `20 KM` yellow | No Earth and no scale diagram. One blue-white star with arcs of bent light around it, over deep blue. Star and arcs fill about the right half of the frame. Text exactly as briefed. Readable at 168 px. | **KEEP** |
| `PHONE_SHEET_v02.jpg` (`dd6a0c74`), `THUMB_PREVIEW_SCORE_SHEET_v02.jpg` (`3fad3b5d`) | evidence sheets | They match the full-size files. The runtime badges clear the text and the subject. | **KEEP** (evidence) |

### PR #1745 (`8bc507b147`): **FIX** (the ledger only; the audit content passes, see section 3 below)

Compared row by row with the current `origin/main` `05_Analytics/tests/THUMB_LEDGER.json`:
- **Deletes T051** (`YqCWYlv_LCY`, HOS 008, running).
- **Overwrites T053** (`ek9F61FVYqY`, FOH 001, running, PR #1793) with a `proposed` ziKBPJ6FY0U row.
- **Reverts T050** (`ek9F61FVYqY`, `done` on main) to a stale `running` row.
- Adds hand-typed T054 and T055 (`proposed`) and T056 (`F-jImX5h7ws`, running).
- Also edits T025, T027, T033, T037 and T039.

The FIX list for the producer (gemini, J4885):
1. **Add no ledger rows for the v02 files until each one is armed.** At arming, `scripts/thumb_ledger.py start` gives the next free id. Do not hand-type T053 to T056. Change the report, manifest and `STUDIO_READBACK.json` labels to refer to the v02 files by video id and hash, not by T053 to T055.
2. **Delete or rewrite no existing row.** Restore T050, T051 and T053 exactly as they are on main. The simplest fix: take main's `THUMB_LEDGER.json` as it stands, then re-apply only the finished-test results.
3. Record the finished results for T025, T037 and T039 (and T027, if its Studio read supports it) with `thumb_ledger.py result`, adding fields to the existing rows only.
4. The running Gliese test (`F-jImX5h7ws`, started 2026-11-29T18:00:18Z) is not on main's ledger. If the Chief wants it recorded, use `thumb_ledger.py` at the next free id; never a hand-typed T056. It stays untouched in Studio.
5. Merge current main into the branch. `THUMB_LEDGER.json` conflicts today. Then CI must pass again. The images need no re-review for this change.

### Round-1 arming over finished ziKBPJ6FY0U, m09jUdwC5hk, Yk1tLh23rko
Unchanged from 4(c) below. The preconditions are met once the ledger FIX has merged, and the arming job re-reads Studio first. This is the Chief's call.

---


Claude Code (`claudecode`, mini-claude-opus-5-5), non-producer worker. **Advisory only.** This is not a Chief PASS. The final PASS/FIX, the merge, closing J4876 and authorising any test belong to the elected non-producer Chief (`claude` from 21:50Z, or `codex`). I did not produce J4876 or J4885. No push to PR #1745, no merge, no Studio change, no test armed or touched. £0, 0 credits.

Inputs: PR #1745 head `8bc507b1473410a75a31dd5da469046f0f3085a8` (checked out detached); `jobs/reviews/J4876/REVIEW.md`; the queue record for J4876, J4885, J5191 and J5195; the NAS files listed below. I read everything between 18:07 and 18:12 UTC.

## 1. Exact v02 files: recomputed on the Mini

| Item | File | SHA-256 (recomputed) | Bytes | Px | Matches brief |
|---|---|---|---:|---|---|
| Phone sheet | `PHONE_SHEET_v02.jpg` | `dd6a0c7498d026d9730d426245b8622a14eaa0636a51ec7e8daafd373811153d` | 342,985 | 1520x880 | yes |
| Score sheet | `THUMB_PREVIEW_SCORE_SHEET_v02.jpg` | `3fad3b5d33efb43e19c1b8b7fe538a217e9a22ca8346718166b419257aa43aed` | 211,358 | 1128x1308 | yes |
| "T053" ziKBPJ6FY0U | `ziKBPJ6FY0U_B_v02.jpg` | `046e4b803fa72663eff14cb37bd41c83cd938fd5378786a3a3880534e0634f87` | 269,437 | 1280x720 | yes |
| "T054" m09jUdwC5hk | `m09jUdwC5hk_B_v02.jpg` | `840b6d0d3089e68b30fdf916a980ccdb4e7c5976ab8fd81cc3ddfbc115dc37a6` | 162,525 | 1280x720 | yes |
| "T055" Yk1tLh23rko | `Yk1tLh23rko_B_v02.jpg` | `1f4d1e4afd1c910a9c708af807c0f9b5fc821a77810a2941308f6562ebd83513` | 196,273 | 1280x720 | yes |

`python3 00_Brand/Channel-Setup/tools/thumb_preview.py long <3 files> --score` gave exit 0:

```
PASS  ziKBPJ6FY0U_B_v02.jpg  saturation=189.9  near_black=27%
PASS  m09jUdwC5hk_B_v02.jpg  saturation=159.5  near_black=24%
PASS  Yk1tLh23rko_B_v02.jpg  saturation=181.3  near_black=23%
```

These match the manifest figures (26.6%, 23.9%, 23.1%, rounded). The v01 files in `J4876_v01/` are still on the NAS with their original hashes (`de0266c3…`, `50b68d1f…`, `e7df56a9…`, as listed in the J4876 ruling). The v01 commit `c7efd7b150` is in the PR's history.

## 2. Direct visual inspection (full-size JPEGs, phone sheet, score sheet)

- **ziKBPJ6FY0U, `BORN TOO EARLY` (yellow `TOO EARLY`).** The deep field is dimmed. A small yellow ring marks the source position, joined by a leader line to a large yellow-rimmed loupe that shows JADES-GS-z14-0 as one red blob with a pointer arrow. At 168 px all three words read and the loupe is the obvious single subject. This fixes the J4876 "no dominant galaxy" FAIL. The hook no longer states a number. Script line 143 ("only about three hundred million years old") backs "born early". Source IDs: STScI-01HZ083EXXCJNE64ERAH2ER2FM and STScI-01HZ08HBSZYHDA52NPPB1BP4SR. The manifest says the loupe enlarges a 64x64 patch, which is honest magnification. Note: the composition is close to the B arm of the finished test (`GALAXIES TOO BRIGHT`, loupe on the field, seen in the 8 Dec report screenshot). The new variable is mainly the hook words and a bigger loupe. That is the panel's choice, so this is not a defect.
- **m09jUdwC5hk, `10 TRILLION YEARS` (yellow `TRILLION`).** One lit crimson star with a prominence on its left limb, against a dark navy-to-purple gradient. It no longer reads as an eclipse or black hole. Readable at 168 px. The manifest states the image is an SDO 304 Å solar plate (GSFC_20171208_Archive_e002069) graded as a red-dwarf stand-in, the same plate and disclosure as the Chief-approved J3381. The number is backed by COMPILATION_SCRIPT_v01.md line 115, "The smallest stars shine about ten trillion years". I checked that line. The hook still names no object. The J4876 ruling flagged this, and the J4883 panel then chose this exact hook for the "one dim red dwarf" brief, so I leave it to the Chief. The pairing with the Round-2 title (Saturn's rings, the Moon and stars) is fine: the star is the last item in the countdown.
- **Yk1tLh23rko, `1 SUN, 20 KM` (yellow `20 KM`).** One blue-white star with lensing arcs, taken from the film's own master (t=166 s and t=292 s). No Earth, so the misleading-scale problem is gone. Readable at 168 px. Script line 18 says "about as massive as the Sun, squeezed into a ball only about twenty kilometres across". I checked that line. The hook is faithful to the film.
- **Phone sheet.** Live A, rejected v01 and v02 sit side by side at 168x94 and feed size, with the real runtimes `16:33`, `47:38` and `9:43`. On every v02 the runtime badge clears the lettering and the subject. None shows Orbit.
- **Score sheet.** Agrees with the full-size files.

Minor point, not blocking: three of the five source inputs (`sun_sdo_e002069.jpg`, `007_t166.png`, `007_t292.png`) live only in `/Volumes/MiniWork/scratch/j4885/inputs/`. They exist today and match the manifest hashes, but scratch is not durable. The producer should copy them next to `J4885_v02/` on the NAS.

**Advisory: PASS on all three exact files (hashes above), as images.** This covers the image files only, not their test IDs (see 3.6).

## 3. PR #1745 audit evidence, item by item

1. **Report, manifest and builder.** All present. `DESIGN_MANIFEST_v02.json` carries the hash of every v02 file and of both sheets, a source ID, URL, credit and hash for every input, plus exact script quotes with line numbers behind each numeric hook. I spot-checked three quotes against the files. `generation_credits = 0`. v01 is kept in git (`c7efd7b150`, plus `DESIGN_MANIFEST_v01.json`) and on the NAS (`J4876_v01/`). **OK.**
2. **Shorts.** `SHORTS_COVER_AUDIT.json` has 124 rows: 76 `PASS_QUESTION`, 47 `LEGACY_PRE_2026-10-26` and 1 `EXEMPT_TEST_A_OPENING` (`2YiV_zDgLJg`). 89 is correctly identified as the 28-day table count. The served-cover assessment is a separate field (107 readable, 17 low-saturation warnings), and the report names 7 question-title Shorts whose served cover is weak, so title PASS is not treated as cover PASS. All 124 served thumbs exist on the NAS; 12 random rows re-hashed correctly. All 5 contact sheets exist and match their hashes. `delivered_master_frame0_status` is UNKNOWN on 124 of 124. **OK.**
3. **Metrics, style rules and competitors.** The report states that `views_from_impressions` is UNKNOWN/unavailable and that impr x CTR is an estimate. Each Shorts row keeps `m28_views_from_impressions_returned = null` separate from `m28_estimated_…`. The style exceptions are named and explained: `6bbbvfCx6zY` as a 4-token numeric measurement, set against the `Js6EQJ8qDi8` FAIL, and `F-jImX5h7ws` under J0889. The total is reconciled at 9/27 PASS. `COMPETITORS_90D_FULL.json` has 45 items across 8 cohorts, `video_playback_performed=false`, and per-cohort `overlap_limitation` text (for example, the n=16 overlap is declared "not independent groups"). All 45 thumbnail paths and hashes, plus the 45-tile contact sheet, re-hashed correctly. **OK.**
4. **Studio readback.** `STUDIO_READBACK.json → j4885_fresh_studio_readback_2026_12_08` (captured `2026-12-08T10:20:45Z`) lists ziKBPJ6FY0U, m09jUdwC5hk and Yk1tLh23rko as `FINISHED`/`NOT_ENOUGH_DATA` with report read times 10:27:13Z, 10:27:22Z and 10:27:33Z. F-jImX5h7ws is listed as `STARTED`, eid 1, start 1795975218 = 2026-11-29T18:00:18Z, details read 10:20:53Z. All 7 screenshots (4 details, 3 reports) exist on the NAS with matching SHA-256, and the prefixes `dd6c3a6d938a952a`, `24510d3a5bf3e7d8`, `9e259676f073b885` and `7b643044cee02a25` match. I viewed the ziKBPJ6FY0U report screenshot: "Test finished. Ran from 20 November 2026 at 05:48 to 4 December 2026 at 05:51", 6 views, no winner. The PR's ledger marks those three tests `done` with the result. **Evidence OK.**
5. **Sleep film.** J5191 is `done` in the queue and no duplicate job exists. **OK.**
6. **NEW: the ledger blocks the merge.** `git merge-tree origin/main 8bc507b147` gives **CONFLICT (content) in `05_Analytics/tests/THUMB_LEDGER.json`**. The cause is test-ID collision. On main, **T053 is already `ek9F61FVYqY` (FOH 001, running, J5079/PR #1793)**. The PR adds hand-typed rows T053/T054/T055 (`proposed`) and T056 (Gliese, `running`). The Chief note of 8 Dec on J4885 already said: "PR #1745's draft ledger rows T053-T055 must not be merged as they are: give each v02 test the next free id when it is armed (thumb_ledger.py), never a hand-typed one." The J4885 result does not show that this was applied. PR #1745 still has `"mergeable": "UNKNOWN"` and its CI result predates current main.

## 4. Advisory recommendations (18:12Z; superseded by the update above where they differ)

- **(a) T053/T054/T055 exact JPEGs: PASS** for the hashes in section 1, as images. When a test is armed, give it the next free ID from `scripts/thumb_ledger.py`. "T053" is taken.
- **(b) PR #1745 merge and J4876 closure: FIX before merge (small).** The audit content passes on every J4876 correction (items 1–5). The merge is blocked only by the ledger. The producer (gemini, J4885 owner) should merge current main and resolve `THUMB_LEDGER.json` by keeping main's T051–T053. Drop the hand-typed `proposed` T053–T055 rows. Add the Gliese F-jImX5h7ws running test through `thumb_ledger.py` at the next free ID, not a hand-typed T056, and update the report, manifest and STUDIO_READBACK labels to match (or refer to the v02 files by video ID and hash). Keep the T037/T039 `done` results. Optionally move the three scratch inputs to the NAS. Then CI must go green again. After that, J4876 can close. No re-review of the images is needed for that change.
- **(c) Round-1 thumbnail-only successor arming over finished ziKBPJ6FY0U, m09jUdwC5hk and Yk1tLh23rko: PASS on the J4876 preconditions,** once (b) is merged. All three are fresh `FINISHED` (8 Dec), and each has its result, read time and a saved, hash-verified report screenshot. No running test would be replaced: the only running test in scope, F-jImX5h7ws, is a different video and must stay untouched. Under Ben's standing finished-test exception no new Ben approval is needed. Before clicking New test, the arming job should re-read Studio for each video to confirm nothing has started since 10:27Z on 8 Dec, register the IDs through `thumb_ledger.py`, and keep the Round-2 title-only Bs as a separate later round.
