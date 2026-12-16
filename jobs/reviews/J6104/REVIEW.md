# J6104: independent advisory review of PR #2031 (J6101 pinned-review dispatch fix)

Claude Code (`claudecode`, mini-claude-opus-5-5), 16 December 2026. Advisory only: no PASS, no merge, no edit to the patch. J6101 stays held for the elected Chief.

- PR: #2031, base `main`
- Reviewed head: `489c3431b70dd0eb70146f98e7b9dc5c28c93d39` (merge base `86aeac09b8dd`)
- Files: `scripts/workflow_state.py` (+5/-1), `scripts/test_plan_pace.py` (+48), `jobs/reviews/J6101/INVESTIGATION.md` (+40)
- `main` at review time (`cec77f85698c`) has no changes since the merge base to `workflow_state.py`, `plan_pace.py`, `test_plan_pace.py`, `jobs.py` or `chief_relay.py`, so the reviewed code is what would land.

## Verdict: KEEP (advisory), with two notes for the Chief

The change is small, correct for the failure it targets, and leaves every hard gate in place. The notes below are about how wide it reaches, not about a defect.

## What I checked

**1. Shared claim and dispatcher paths agree.** The bypass sits inside `workflow_state.claimable` (line 376). `jobs.py claimable` (line 547), the Chief-actor check (line 840) and `jobs.py next` (line 929) all call it, and `select_dispatch` calls it for the pinned worker after `worker = j["for"] if j["for"] in free` (line 459-464). So a queue claim and the relay pick give the same answer for the same job. Confirmed by the new test's `claimable(..., "codex", "")` assertion (no Chief identity) as well as the dispatcher assertion.

**2. Gates that remain intact.** Everything before the pacing call still runs and still returns False: capacity reservations (own and same-film/stage), `external_hold`, `dependency_problem`, `capability_problem`, `needs`/`for` mismatch, status, starting-execution leases, live claims, and the final `after` check. In `select_dispatch`, a `for` worker that is not in `free` (down, not installed or occupied) gets no pick before `claimable` runs. Outage and model flags are untouched (they act through `workers`/`free` and `routing.lane_ok`, not through `plan_pace`). Ordering in `order()` is unchanged, so an earlier Chief deadline still wins (the test's `duty` case). Ben-watch (`awaits_ben`) is still excluded (test case). Unassigned reviews and other kinds keep pacing (test cases `for: ""` and `kind: assembly` return None).

**3. Reproduction.** I copied the PR's `test_plan_pace.py` into a worktree of the original source (`86aeac09`) and ran it:
- `test_pinned_review_dispatches_to_elected_chief_despite_soft_pacing` FAILS for both `model=''` and `model='gpt-6-astra'` (`AssertionError: unexpectedly None` at the `select_dispatch` assertion). 10 tests run, 2 failures.
- At the exact head `489c3431`, all 10 `test_plan_pace` tests pass.
- Side note: the gate test's `assertIsNone` lines also pass on the original source, but only because pacing hides the job there anyway. They prove the gates hold only on the patched head, which is where they matter. Fine as written.

**4. Related suites, run by me at the exact head** (all OK): `test_plan_pace` 10, `test_workflow_state` 35, `test_dispatcher_handoffs` 20, `test_chief_handoff` 15, `test_workflow_handoffs` 28, `test_relay_handoffs` 50, `test_relay_idle_recovery` 10, `test_chief_succession` 32, `test_chief_visibility` 9, `test_board_ok_handoff` 15, `test_jobs` 74, `test_jobs_answered_ask` 9, `test_chief_relay` 130. Total 437. `test_relay_handoffs` and `test_jobs` also pass on the original source (no regressions introduced).

**5. Privacy.** I read all three changed files whole. No email or account address, token, key, password, revenue or payment figure, private network address or local path. The investigation names log record times and a public commit, and deliberately does not copy raw relay logs. Clean.

## Note A: the bypass covers relay reroutes, not just hand-pinned reviews

The patch comment and INVESTIGATION.md speak of an *explicit* reviewer assignment. But `jobs.py reroute` sets `for` too (`jobs.py:1194`), and the relay's chain walk uses it. In the current queue, 441 of the 581 `kind: review` jobs that ever carried `for` were relay reroutes (`rerouted_from` set); 140 were assigned by hand. So after this patch, any review the relay walks to Gemini or Codex while Claude is out also ignores that pool's `early_out` forecast.

I think that is the right behaviour, not a bug. `stranded_jobs` (`chief_relay.py:2544-2551`) walks a rerouted job on only when its worker is down, lacks a capability or fails `lane_ok`; it never walks on `early_out`. So a rerouted low-priority review on an `early_out` pool would hit the same silent stall J6101 describes. The cost is real but bounded: low-priority reviews can now spend a plan that is forecast to run out early, reducing what pacing saves for urgent and due-soon work on that pool. Deadlines and urgency still sort first.

Chief's call: accept it as is (my recommendation) and treat "explicit" as "assigned, by hand or by reroute" in the wording. Or narrow it to hand pins (`not j.get("rerouted_from")`), which would leave rerouted reviews stalling as before. I don't recommend narrowing.

## Note B: pace report still lists these reviews as "Held" (cosmetic)

`plan_pace.report_text` (line 697) builds its "Held" list from `is_held`, which uses the kind's pool (`review` → Claude) and knows nothing about the new bypass. The report text says "a later model in that kind's chain can still take them". That line was already approximate, and it is a report only; it does not gate anything. No change needed for this PR. A follow-up could exclude assigned reviews from `held_ids` so the board and report agree with dispatch.

## Historical evidence

I did not re-read the Mini relay log, and I did not reconstruct the 03:30 replay. My independent evidence is the code reading and the synthetic reproduction above. INVESTIGATION.md states its own limits correctly: the inspected pace file (04:18:29 UTC) is later than the representative replay time (03:30 UTC), earlier forecasts and leases were not kept, and not every selector return was logged. So the historical replay shows that the mechanism is plausible and enough to explain the stall. It is not a byte-for-byte proof that `early_out` was the state at every one of the 63 "no unattempted eligible jobs" passes. That limit does not affect the verdict: the code path is demonstrated directly by the regression test, and the fix is right whatever the exact historical pacing state was.

## Not done (per brief)

No edits to the patch, no merge, no change to J6000/J6076 assignments, no spend, no live operations. J6101 left held.
