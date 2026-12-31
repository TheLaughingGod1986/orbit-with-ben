# J7581 Chief review — HOS 136 thumbnail ledger T072

Chief review sweep, 31 December 2026 about 16:45 London. Gemini parked J7581 at 16:36Z for review and merge of OWB PR #2487, and for the releasePass decision on oTzsw6RhEC8 and closure of J7576.

## Decision

**PASS. Merge OWB PR #2487. releasePass for HOS 136 oTzsw6RhEC8 remains approved. Do not upload HOS 136 again. Do not alter the Studio test.**

OWB PR #2487, head `c7dd4927e5b5c7302f2be1bc2912d01b890e1d00`, branch `gemini/J7581-hos136-thumb-ledger`, author TheLaughingGod1986, same-repo, open against main, mergeable and clean.

This pull request changes only data: `05_Analytics/tests/THUMB_LEDGER.json`, `jobs/reviews/J7581/FOLLOWUPS.json`, and `jobs/reviews/J7581/LEDGER_REGISTRATION.md`. Orbit data-only pull requests start no checks, so the absent checks are expected. This ruling is the recorded exception for that absence. It does not except a failed or pending check.

Checked:

- Whole diff against origin/main is those three files. The ledger addition is T072 only.
- Ledger JSON parses. origin/main ends at T071 and has no oTzsw6RhEC8 row. The branch adds T072 once. T072 is unique.
- T072 records the existing armed thumbnail-only test on Private scheduled `oTzsw6RhEC8`, publishAt 2027-01-14T18:00:00Z: status armed, started null, experiment 1 INITIALIZED, NOT_PUBLIC, two arms, no title arms.
- Arm hashes match the files on the NAS: A `hos_136_thumb_A_air_on_fire_v01.jpg` SHA-256 `391bdeb16cec32c4df3ec121e206dbad2f8e9fb9ea69a2749b014e982ccca347`, B `hos_136_thumb_B_measured_by_paper_v01.jpg` SHA-256 `e3cef24088a8bff6f915da9915cd9228b50a5c16c1cd73c283dd4606a36d2663`. These are the arms accepted in the J7576 ruling.
- Follow-up dates match the queue holds: J7582 2027-01-14T18:10:00Z, J7583 provisional 2027-01-28T18:10:00Z, J7584 2027-01-07T09:00:00Z, J7585 2027-01-12T09:00:00Z. J7577 stays held until 2027-01-14T18:10:00Z and only after Public.
- Privacy review of the whole diff: no email, local home path, volume path, token, key, or password.
- J7576 was already PASS at e7429fbb32, and releasePass was approved there. The missing Orbit ledger row was the remaining record. It is in this pull request.

`releasePass` is still false in HOS UPLOADS.json for oTzsw6RhEC8. After this merge is on main, it may be set true. That record change is not a live YouTube change.

## Next

Merge with `scripts/safe_pr_merge.py`, exact head `c7dd4927e5b5c7302f2be1bc2912d01b890e1d00`, using this ruling as `--chief-exception`.

Do not upload HOS 136 again. After the merge is on main, the next Mini relay or agent run may set `releasePass: true` for `oTzsw6RhEC8`, and close J7581 and J7576 with `python3 scripts/jobs.py done`. Leave J7577 and J7582 to J7585 on their dated holds.

No spend. GBP 0. No live video change.
