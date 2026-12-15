# J5302 — scratch-guard repair for the Chief FIX (13 Dec 2026)

Worker `claudecode`. Answers the P1 in `ENROLLMENT_REVIEW.md` (PR #1951). **Not enrolled, no production render, no NAS write, no registry change, no Short PASS.** v01/v02, rejected Short 4, failed-gate evidence and J4931 untouched.

## What changed in the v03 builder

1. **No recursive cleanup.** The `shutil.rmtree(scratch)` in `run_render` is gone; the builder has no `rmtree` at all. Scratch is created exclusively (`mkdir(exist_ok=False)`) and is never cleared, including on retry.
2. **Path checks before any output.** `run_render` now, before creating `06_Final-Exports/v03` or copying anything: refuses if `v03` already exists (`lexists`, so a dangling symlink counts); checks the export parent resolves inside the film; then `guard_fresh_scratch` refuses a scratch path that
   - already exists (file, dir or symlink), or resolves to an existing path;
   - is not strictly inside the local scratch root (`$STUDIO_SCRATCH`, else the session temp dir), or is the root itself;
   - equals, contains or sits inside any protected path (film, `06_Final-Exports`, the v03 export dir, the repo checkout, every pool asset and every locked input), compared both literally and after resolving symlinks, so an alias that points into the film is caught.
   Only then is scratch created, re-resolved to confirm it is the same path, and `v03` made.
3. `prepare-enrollment --out` goes through the same guard (it never deleted, but now cannot write into the film or inputs either).
4. `main` passes the paths unresolved so the guard sees the symlink, not its target.

## Tests

`jobs/reviews/J5302/test_scratch_guard.py` (owb-cg venv, sentinel directories only, `rmtree` and `copy2` patched to raise): 15 tests pass.
- Guard: existing scratch (sentinel kept), film root, inside film, ancestor, symlink to the film (link and a fresh path through it), symlink leading outside the root, outside the root, the root itself, and one valid fresh scratch (created empty; a retry is refused, not cleared).
- `run_render` with the enrollment gate stubbed open: film as scratch, symlinked film alias and existing scratch are all refused with no `v03` dir and the v02 sentinel intact; an existing `v03` is refused before scratch is made; a valid scratch passes the guard and reaches the first copy.

`scripts/test_terminal_loop.py`: 64 tests pass, unchanged.

## Bounded preparation rerun

`--mode prepare-enrollment` against the studio-live 034 film into a fresh `$STUDIO_SCRATCH` folder, exit 0. Canonical digests unchanged:
- `declaration_sha256` `814507353968289c76be2f4d3736a5fad729ff6ce5a77b3cd925cb1df18cad50`
- `cuts_sha256` `b0973f81b7ca4c4871184bca6b0af2695efbd679456b55b08797e61c06b3a41d`

The regenerated `ENROLLMENT_CANDIDATE.json` is identical to the tracked one (normalized JSON diff empty), so timing, framing, word map, MAE and sample evidence carry over as reviewed. The film's `06_Final-Exports` has no `v03`.

## Next

Independent non-producer enrollment review of this exact head (not `claudecode`, not the builder's earlier producers), then the registry merge. Step 3 (v03 render, seven unchanged gates, E1/caption/splice/phone/fresh-title/full-decode/NAS-checksum evidence, independent review of the actual master) stays blocked until then. No audio or moving-video input claimed.
