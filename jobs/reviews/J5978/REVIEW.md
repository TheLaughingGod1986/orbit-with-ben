# J5978: independent review of J5972 (HOS 011 P4:09a oak manifest + disabled guarded driver)

Claude Code (claudecode), 15 Dec 2026. Non-producer reviewer: codex produced J5972. Rule H: the Chief (claude) changed this job to a review at 04:47Z so that claudecode could claim it. This is a review only. It authorises no attachments, live arming, Create, credits, status change or film-stage acceptance. Text/code review only; I made no audio or motion judgement.

Reviewed: local commit `4e960a2d` (codex/J5972-oak-driver, `/Volumes/MiniWork/scratch/J5972`). It is already published as **HOS draft PR #1120** at head `4e960a2d`. I retargeted #1120 onto `claudecode/J5968-p4-09a-prep-fix` (#1118, head `59ac2cb1`), so its diff is now exactly the 11 files under `jobs/reviews/J5972/`. #1113/#1116/#1118 are untouched. Nothing merged.

## Verdict: FIX (one small exact change). Everything else is verified.

The preparation is sound and fails closed on every pre-Create path. I found one post-Create gap against the stated contract ("ambiguous/mismatched attribution quarantines the output and stops"). Apply the fix below in the commissioning job's driver before any arming. It changes only `submit()`, so the 15 lineage hashes stay valid.

### Required change (still_driver.py, submit())

An exception during attribution leaves `dest` (`P4_09a_still_v07.png`) in place under its accepted-looking name, with no `.REJECTED_ATTRIBUTION` rename. Examples: `page.request.get` timeout, `Image.open` failure, `click_tile` raising "tile not found", or a `page.goto` timeout. The next run still stops (attempt.json trace + dest exists), so no retry happens, but the output is not quarantined. Exact change: wrap the block from `post = attrib.snapshot(page)` through `base.immutable_bytes(EVID / f'{t}.attribution.json', ...)` in

```python
try:
    ...existing block...
except BaseException as e:
    if dest.exists(): dest.replace(dest.with_name(dest.stem + '.REJECTED_ATTRIBUTION.png'))
    raise SystemExit(f'STOP: attribution errored for {t}: {e!r}')
```

Also add one offline test that injects an exception from a mocked `attrib.snapshot`/`page.request.get` after Create and asserts the rename happens and no receipt is written.

## Independently verified (rerun by me, /opt/homebrew/bin/python3)

- `PROMPTS_v07.json` sha256 = `df2e7061…c3e0e2` (pinned). v08 differs from v07 only in prompt/brief/resolved_full_prompt, their `_sha256`, the added `_v07_sha256` fields and `prompt_change`. For each of the three texts, v07 with `autumn leaves on branches` → `autumn oak leaves on branches` equals the v08 text exactly. Recomputed hashes: prompt `b29dceae`, brief `cb401596`, resolved `82b1c3d7`; suffix `1c0ad477` and continuity lock `ca602071` unchanged (and re-derived in `load_rows`).
- `mkprompts_v08.py --check` against the NAS → CHECK OK; manifest `761b1050…b198a`. Inputs in order with their NAS hashes: 1 `J5931…/P4_08a_still_v05.png` `f622d648`, 2 `_style_refs/04_sunny_window_v01.jpg` `cdb8b421`, 3 `J5932…/P4_09a_guide_clean_v05.png` `e20b07f6`.
- `test_offline.py`: 11 tests OK. `dry-run`: OFFLINE ONLY, live_authorized false, creates 0, attachments 0, base `aa1a5116`.
- `J5972_STILLS_SUBMIT=1 still_driver.py submit` → "STOP: offline preparation only…", exit 1, before any path, browser import or attachment.
- AST: J5953 `still_driver.py` at `257e360e` hashes to `780e5227`. All 15 listed function/class AST hashes match both the source and AST_LINEAGE.json. The changed/new definitions are exactly attribution_ok, digest, dry_run, load_rows, preupload, reject_duplicate, rgb_identity, style_refs, submit and verify_chips.
- Executable paths:
  - `LIVE_AUTHORIZED=False` is checked first in submit.
  - The SharedFlowAccounting lock spans pre-upload and Create.
  - `MAX_TOTAL_CREDITS=0`, floor 0 and reservation `none:J5972-zero-credit-still`.
  - Pre-upload: a gallery snapshot is persisted before any upload, and the balance must be unchanged.
  - pre_ids are taken after pre-upload, and any unknown tile before Create stops.
  - Chip count plus original-size decoded-RGB identity is checked in left-to-right order, followed by an exact editor-prompt readback.
  - The durable no-clobber pre-Create receipt (J5754 helpers, unchanged) is written before `guarded_still_create`.
  - Attribution requires exactly one new ID, the re-encoded `=s0` PNG hash equal to the saved dest (the same PIL RGB→PNG path as `_fetch_new_landscape`, so it is consistent), and the detail-page prompt to match exactly.
  - Byte-duplicates of any staged prior PNG (all NAS still dirs, including J5953 v06) are rejected. There is no retry loop: `submit_create` calls the guard directly, so any guard exception means no click.

## Risks for the commissioning job (not blockers; all fail closed)

1. **Chip identity on the JPEG ref (slot 2)** has not been validated live. If Flow re-compresses the uploaded JPEG, decoded RGB will differ and pre-upload stops before any Create (no credit). That is correct fail-closed behaviour, but the run could stall there. It must not be "fixed" by loosening to similarity. Any change to the identity policy needs its own review.
2. **CHIPS_JS selector**: it matches 24–160 px imgs with alt "ingredient image" OR in the bottom 35 % of the viewport, sorted by x only. Extra or wrapped chips give a wrong count or a wrong identity, so it stops (fails closed) but could false-stop.
3. **Detail-page prompt readback** slices `THREE ATTACHED IMAGES` … `keyboard_return` from body text. If the marker is missing, `shown=''`, so attribution fails and the output is quarantined (fail closed).

All eight J5968 CHECKS_v07 image criteria remain mandatory for any future still. Holds, accepted stills (P5:07b `5f9d1ba7`, P4:08a `f622d648`, P5:15a `a7c33f14`) and Ben's watch are unchanged. Nothing requires Ben.
