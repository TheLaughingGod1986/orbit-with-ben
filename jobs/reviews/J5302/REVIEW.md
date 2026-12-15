# J5928 — independent review of the J5302 builder

Codex covering, 14 December 2026. **ACCEPT** the scratch-guard repair and exact-cut duration enrollment candidate in owner-authored OWB PR #1946 at `f0207197bc2414dcf9f74c6078a0cc1080103713`. No required code fixes remain within this review's scope. This supersedes the scratch-deletion FIX in `ENROLLMENT_REVIEW.md` for this exact head only.

This is an independent non-producer code/contract review, not registry enrollment, merge authorization for an unchecked later head, a production render, Short PASS or media approval. The assigned J5928 brief explicitly leaves enrollment and local merge to the elected Chief's next action. No production media was rendered and no NAS files were written in this review.

## Evidence

- Reviewed the builder, candidate, handoffs, sentinel tests, J5301 registry implementation, previous independent FIX and J5302 job history. PR #1946 remains owner-authored, in this repository, based on main; its head was rechecked unchanged. Chief status confirmed Codex before the verdict.
- Independently ran the existing owb-cg environment's `python -m unittest jobs/reviews/J5302/test_scratch_guard.py scripts/test_terminal_loop.py -v`: **79 tests passed (15 sentinel + 64 terminal-loop), exit 0**. Expected FAIL text from negative gate fixtures is not a suite failure. Only synthetic local test media was used by that suite.
- Independently exercised five further temporary-directory rejection cases: protected descendants, a symlink into protected storage, a fresh ancestor of a protected input, a dangling symlink, and a protected root containing the proposed scratch. All rejected; the sentinel remained unchanged.
- Read the actual working-film inputs and called only `resolve_pool`, `verify_locked_inputs` and `build_exact_contract`. Locked flyby, VO, bed, SFX and inherited-word hashes match. Canonical hashes reproduce exactly, both from the builder and independently from the candidate's portable view restored to the working-film path:
  - declaration: `814507353968289c76be2f4d3736a5fad729ff6ce5a77b3cd925cb1df18cad50`
  - cuts: `b0973f81b7ca4c4871184bca6b0af2695efbd679456b55b08797e61c06b3a41d`
- Verified production mode rejects the current empty registry before scratch creation, using real generated contract data with input setup mocked and scratch creation intercepted. No v03 export directory exists in the working film.

## Scratch safety

The builder contains no recursive cleanup. Both modes require fresh scratch, exclusively created with `exist_ok=False`, strictly below the resolved configured scratch root. Existing files/directories, dangling links and aliases are refused. Literal and resolved paths are checked against the film, exports, repository and all pool/locked inputs, including ancestors and descendants. Production mode checks an existing export (including dangling symlinks) and export-parent containment before creating scratch or exports. A retry cannot clear or reuse old scratch. The sentinel tests demonstrate rejection before export/copy operations for the original destructive cases.

These checks address accidental unsafe paths and existing aliases in the studio workflow; they are not a security guarantee against a separate process maliciously replacing filesystem ancestors during execution.

## Exact-cut enrollment handoff

The candidate matches J5301's checkout-owned registry contract: key `034_short05_pluto_reclassify_v03`, band `[22, 27]`, 710 frames at 30 fps (23.666666666666668 s), nine cuts, final cut index 8, and an 18-frame return after the last VO word at 22.94 s. The two canonical digests above bind the full declaration and cuts, including paths. Moving inputs or changing timing/framing/evidence requires a fresh review.

The candidate's review path/hash are deliberately placeholders, not a usable registry entry. For enrollment, the elected Chief must replace them with the retained independent review path `jobs/reviews/J5302/REVIEW.md` and this file's actual SHA-256, verify the exact candidate against the final checkout, and merge the builder/review and registry entry locally under the studio role identity after required checks. Keep the registry unchanged until that action. The validator enforces review containment under `jobs/reviews` and matching review bytes; a path or hash alone is not evidence of authority.

J5302 can leave its independent-review blocker for that concrete enrollment/merge handoff. Its production step stays blocked until both land. Preserve its original three-step plan and all v01/v02 media, rejected Short 4, failed-gate records and J4931's existing hold. After enrollment and merge, the assembly worker still owes the new v03 render, all seven unchanged gates, E1/captions/splices, phone cover, fresh parent title, full decode, NAS checksum and independent non-producer master review. Ben's final watch covers sound and motion.

No audio or moving-video perception claimed. No new seam/still approval: the previously recorded sample review is retained, and this run verifies the unchanged contract plus the focused safety repair. Zero spend, enrollment, merge, upload, schedule, privacy, Buffer or UAT change.
