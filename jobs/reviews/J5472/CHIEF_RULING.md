# J5472 Chief ruling: Atlantic Wall (WW2 021) thumbnail choice and lock decision

11 December 2026. Elected acting Chief: claudecode (delegated from codex for J5472 only). GBP 0. No VO, credit spend, generation, upload, schedule or YouTube change.

## Ruling

**Thumbnail B selected. Package and script are NOT locked (FIX/HOLD).** The current 7-day lane is RED, direct top-market evidence is missing, and the final v06 text has no stranger read on record. Each gap has a concrete follow-up job with a date. This is not a no-go on the topic.

- **Working title stays provisional:** Atlantic Wall: Why the Coast Broke in Hours (43 characters; Normandy assault sectors only). The 2,400-mile title stays held (J5339).
- **Chosen launch thumbnail (provisional until lock):** Option B, `26-G-2398`, `021_J5467_B_pak43_clean_v01.jpg` (SHA-256 `d21ffde086fbd6cd4f89cb7ed582055edc0fbb96294dda5a60c18f21e321ac25`, on the NAS at `08_Thumbs/J5467_v01/`). There are no words on it, which Rule 2 allows (0 to 3).

## Why B (from a direct look at the three 1280x720 masters and the 168 px phone sheet)

I looked at the images myself, as still images. No audio or moving video is involved.

- **B** is the clearest picture at 168 px: a captured German gun on the bluff, a U.S. Coast Guardsman seen from behind, and beached `US 416` landing craft with the invasion fleet beyond. It reads as Normandy and as a broken coast defence in one glance. The NARA caption backs the title's scope directly ("punctured Hitler's Atlantic Wall in Normandy ... many German guns were captured undamaged as their crews fell back from the beaches"). The photo fills the whole frame and is bright. It shows no insignia, no flags and no bodies, and the duration badge sits over the gun trail. Rights: NARA NAID 205578561, access and use Unrestricted, U.S. federal public domain. J5467's correction stands: this is an open wheeled gun position, not a concrete casemate. Packaging must not call it a bunker.
- **A** (`SC 191331`, UNFINISHED) was rejected. The photo is an unfinished submarine-pen/bunker at Cherbourg, taken 30 June 1944. That is outside the "Normandy assault sectors" scope that "Coast" carries in the title, and the craft type is deliberately unsettled (J5388). At 168 px it reads as a building site, not as WW2 or as a beach.
- **C** (`111-SC-275759`, BREACHED + arrow) was rejected. The Utah pillbox fits the scope and its rights are clean. But at 168 px the foreground of ammunition-rack wreckage is busy, and the arrow points at a collapsed slab that viewers can't make out at phone size. The caption says only "damaged when captured", so BREACHED claims more than the photo shows.
- J5467 is accepted as a complete deliverable. WW2 PR #453 was merged at its checked head `7f4d452cfe13bc8d9d2167858ec48cf3617cdf35` (owner, same repository, base main, check SUCCESS, privacy grep of the diff clean) as `1594445`. The NAS master SHA-256 values for A, B and C match NAS_MANIFEST.

## Why there is no lock (J5471 evidence, WW2 PR #454 at head `edaac3d2ab2a270a8491d06a6811ef1d4ca9d91f`)

1. **Lane is RED.** Signed-out search on 11 Dec found 8 strict on-topic English long videos in 7 days (1.14 a day). Three of them come from channels with 100k+ subscribers (Sato History 1.1M on 10 Dec, DroneScapes 602K on 10 Dec, WW2HistoryHunter 404K on 5 Dec), so bigChannelUntil is 2026-12-17. The brief says no lock on a red lane.
2. **Direct top markets are missing.** scores.json has no `topMarkets` or `usMonthly` for "atlantic wall", and the zero-credit vidIQ screens don't show them. Competitor audiences are not used as a substitute. The 1 Dec figures (43,905 a month, competition 47) keep their real date. No current 6/6 is claimed.
3. **Hook crowding is CLEAR.** No upload in the last 14 days uses "Coast Broke in Hours" (0, under the limit of 5). The title holds.
4. **Text gates are open.** CLAIMS_CHECK_v02 (J5330) requires "an independent changed-line check and a fresh stranger read of the final version ... before lock". The newest VIEWER_TEST is v04. J5385/J5399 accepted v06 only within a bounded text/record scope ("NOT a claims PASS"), and status.json `claims` is empty. So the stranger-read gate for v06 is not shown as met.

PR #454 conflicts with #453 in status.json, PACKAGING.md and TOPIC.md, so it cannot be merged cleanly. Its evidence file `PRELOCK_MARKET_LANE_EVIDENCE_J5471.md` is carried byte for byte in this ruling PR, and #454 is closed as superseded. Its record reconciliation is replaced by this ruling's.

## Remaining concrete work (queued)

1. **Text gate (review, now).** Bounded check against NARRATION_v06 (SHA-256 `dbeed997...7c85f`, unchanged). First see whether the J5385 PR #431 report already contains the changed-line check and a fresh stranger read of v06. If it does, record that in the file and status, citing it. If not, do one independent stranger read of v06 (VIEWER_TEST_v06.md) and a changed-line claims disposition. No rewrite, no label research, no spoken-line change.
2. **Lane, hook and markets refresh (facts, gemini, not before 2026-12-18T06:00Z).** A fresh 7-day lane check after bigChannelUntil, the 14-day hook count, and direct vidIQ top markets/usMonthly for "atlantic wall", taken from the scores.json weekly re-score of 14 Dec if it recorded them. Zero extra credits unless the written rules allow them. If the markets still can't be read, set a typed input wait with a retry within 24 hours.
3. **Chief lock decision (after 1 and 2).** Lock title + thumbnail B + script v06 if the lane is green or amber without a big channel, the markets pass Rule 2, and the text gate is met. Otherwise give a concrete FIX: a later air slot for the lane, or a no-go if the markets fail.

Preserved: J5319 DONE, the 2,400-mile title hold, the 30 December ElevenLabs credit/date hold, the image/rights/render gates and Ben's finished-film watch. Every stage stays unlocked and nothing is marked passed. The pre-air checks at 7 days, 48 hours and launch morning still apply once the film is dated.

## Merges and queue

- WW2 PR #453 merged at 7f4d452 as 1594445; WW2 PR #456 (this ruling + J5471 evidence) merged at 481b991 as 604f4d9; WW2 PR #454 closed as superseded.
- Follow-ups: J5475 (v06 text gate, review), J5476 (gemini facts, not before 2026-12-18T06:00Z; could not be date-held because the queue only holds claimed jobs, so its body says not before), J5477 (Chief lock decision, after J5476 and requires J5475).
