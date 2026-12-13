# J5301 — duration authorization tooling for independent review

Implements the code-only follow-up to [J4944's FIX](../J4944/REVIEW.md) and [its tooling brief](../J4944/LOOP_TOOLING_BRIEF.md). No media changed and no Short is approved. The v01 reuse FAIL and v02 unmatched-loop FIX remain untouched.

## Trust boundary and use

The default duration still comes only from this checkout's open gate (currently 16–19 seconds). An optional `duration_authorization` string on a terminal-loop declaration selects an entry from the fixed checkout file `studio/terminal_loop_durations.json`. No caller-selected registry path or inline approval is accepted. The shipped registry is empty: this PR grants no production exception.

A registry entry has exactly these fields:

- `band`: exactly `[22, 27]`; no wider band or 40-second exception is supported.
- `declaration_sha256`: `terminal_loop.contract_digest(declaration_without_duration_authorization)`.
- `cuts_sha256`: `terminal_loop.contract_digest(complete_cuts_list)`.
- `review`: `{ "path": "jobs/reviews/<review folder>/<review file>", "sha256": "<actual review file digest>" }`.

The complete registry is `{ "version": 1, "authorizations": { "<unique cut/version id>": <entry> } }`. The review path must resolve inside this checkout's review store; absolute paths and traversal escapes fail. Registry changes and each production enrollment require independent Chief review and merge. A worker's ability to hash its own files is not approval: the reviewed repository registry is the authority, and the review digest only verifies retained evidence identity. Modifying the registry or validator outside that review process is outside the threat model, just as modifying the existing gate constants would be.

For the replacement Short 5, the builder must first prepare its new cut list, word evidence, framing and terminal contract without rendering. Retain the already authorized 22–27-second scope and exact locked VO. Compute the two canonical hashes with `contract_digest`, retain the independent enrollment review, and submit the exact entry for Chief review before production use. Paths, JSON number types, source/VO/word/prescription hashes, timeline, all body rows and framing participate in the identities. Any later change requires a new reviewed enrollment. Do not enroll the failed existing v01/v02 cut as a passing cut.

All normal checks run after duration lookup: actual evidence bytes and VO alignment, terminal-only role, <=1-second tail, contiguous timeline, source bounds and preroll seam, framing, decoded source samples, rendered duration/dimensions/fps/SAR and pixel correspondence. Picture QA still applies body/replay/reuse checks and prohibits review waivers. Authorization evidence is included in successful validation reports. Human moving/phone/audio review remains pending.

## Verification

- Terminal-loop regression suite: final run passed all 64 tests in 21.285 seconds, including the checkout-local retained-review fixture.
- Picture QA: 12 tests passed (its intentional rejection fixture prints FAIL while the unittest run succeeds).
- Email ratchet: 8 tests passed; private-network ratchet: 5 passed.
- Core lock regenerated and `core_sync.py check` passes for all 63 files; `git diff --check` passes.

New tests cover 22, 23.667 and 27 seconds; rejection below/above the band, 40 and 60 seconds; missing/unknown/inline authorizations; altered declaration/cut/source/VO/word/prescription identities; forged review hashes and paths; malformed registries; unchanged hash, timeline, role, framing and seam rejection even when an invalid contract's duration identity is re-pinned; retained body reuse failures and rendered-duration rejection. Synthetic fixtures only; no production media decoded or mutated by this job.

## Handoff

J5301 must stay blocked for independent Chief code review and merge. J5302 stays dependent on J5301 and needs the exact-cut enrollment review before production use, then its existing repair and independent media review.

`terminal_loop.py` and its tests are shared core. This worker stays in its assigned OWB checkout as instructed and has not modified another slot's HOS checkout. Chief must synchronize these two files and the updated core lock into an isolated HOS checkout, open the companion review PR, and merge both under the existing core process. The duration registry is channel-specific and must not be copied as a shared-core file. HOS has no authorized duration entries by this change; absent registry files fail closed only when an explicit authorization is requested.
