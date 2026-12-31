# J7596 Chief review — HOS 128 louder v09 records

Chief review sweep, 31 December 2026 about 18:30 London.

## Decision

**Evidence PASS for the upload and Studio finish. Do not merge yet. releasePass stays false. No upload, no schedule change, no spend.**

J7596 is parked for Chief review of HOS PR #1430 at `0283eeef8234b3661b562298196da34d09bfdd9e` and OWB PR #2492 at `d4791b1a9a2a695c4c443f50dbdc169b907500a5`. Both are owner-authored and not forks.

The recorded readbacks match the brief and Chief ruling J7541/CHIEF_RULING_2.md:

- Master SHA-256 `fc14bf3024b1aa8fd420c90f0fd202a39ca04974c70f3a371a9f238a4e41aa0c`, mix PASS, -14.9 LUFS, true peak -1.9 dBTP.
- New video `PZO2oYYhAcE` is Private, scheduled `2027-01-07T18:00:00Z`, HD processed, and the sole video in that slot.
- Old video `7RvT6IZTVcA` stays Private, `publishAt` null, not deleted, experiment 1 untouched.
- Studio finish readback at 18:24:34Z: altered content Yes, not made for kids, paid placement No, places off, Education / England / Key stage 4, en-GB captions serving, 20-second end screen, cards at 2:08 and 5:35, thumbnail-only A/C test INITIALIZED and NOT_PUBLIC.
- OWB records: film_scores HOS:128 cut v08 to v09 and loudness -19.1 to -14.9 only. T073 closed never-aired; T074 added for `PZO2oYYhAcE` with the same arms.
- Diffs contain no credentials or private tokens. Buffer: worker recorded 0 posts for the old id.

## Why the merge waits

HOS PR #1430 contract check failed. Package lint for film 128 passed. The failure is HOS 013 Darwin `PACKAGE_MANIFEST.json`: schedule `2026-12-31T18:00:00.000Z` is now in the past while the manifest still says private. That is outside this PR's seven files, but the release contract is red. Earlier Chief merges of Studio records required green checks. Tests and the other listed checks passed.

OWB PR #2492 reports no checks. Keep it with the HOS records until the HOS contract is green.

## Follow-ups

J7579, J7587 and J7588 still name `7RvT6IZTVcA` / T073. Retarget them to `PZO2oYYhAcE` / T074 before 7 January 2027 18:00Z. Do not reopen J7596 and do not set releasePass until both record PRs are merged after a green HOS contract.

J7596 stays blocked, parked for Chief. GBP 0.

