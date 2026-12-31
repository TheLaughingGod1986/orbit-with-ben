# J7605 Chief review — do not merge PR #2494

Chief review sweep, 31 December 2026 about 18:55 London.

## Decision

**FIX. Do not merge OWB PR #2494 at `0cfc08e96d2810a4acb507966e647db5fb45ac06`.**

The pull request is owner-authored (`TheLaughingGod1986`), not a fork. The ruling text itself matches the J7595 park: keep J7595 blocked, require a Willow Run v02 and an independent facts recheck, remove `open_claim`, and hard-pin the later mark to Claude Code. No credentials, tokens, or private exports were found in the diff. GitHub reports no checks on the branch.

The publication is stale against current main:

- `git merge-tree` conflicts in `JOBS.md` and `jobs/queue.json`.
- The branch adds follow-ups as **J7607** (Gemini Willow Run v02/source repair) and **J7608** (Codex facts verification), and sets J7595 `after` to J7608.
- Those ids are already used on main: J7607 is the finished HOS 128 records repair for J7596; J7608 is the claimed WW2 032 Fw 190 script revision; J7609 is the WW2 032 facts recheck. Current `next_id` is 7611.
- The branch `next_id` is 7609, which would rewind the allocator if it landed.

J7595 stays blocked. `open_claim` is still true on main, so the hard pin in the unpublished ruling is not in force yet. No recording, no spend.

## Fix notes

Rebuild the ruling on current main. Keep the ruling text. Allocate fresh ids at or after the current `next_id` for the two Willow Run follow-ups, and update every reference in the queue, `JOBS.md`, and `jobs/reviews/J7595/REVIEW.md`, including J7595 `after` and the verification brief. Do not reuse or overwrite J7607, J7608, or J7609. Do not rewind `next_id`. Preserve concurrent queue history, including the HOS 128 and WW2 032 jobs. Keep J7595 blocked, remove `open_claim`, set the hard pin to claudecode / mini-claude-opus-5-5, and do not release J7595 merely because a later facts job is done. Push without force and return the new head to the elected Chief. This ruling is not a records-only merge.

J7605 stays parked for Chief until that corrected head is reviewed. GBP 0.
