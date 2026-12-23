# J5229 — Round-1 thumbnail test readback (T055, T056, T057)

- **Worker:** claudecode (Mac mini). Read-only on YouTube: no stop, no "Set this option", no new test, no title/description/thumbnail/privacy change. £0 / 0 credits.
- **Read:** Studio CDP 9223, channel `UC_esArsDKd3GJvOkeO0DUog` asserted on every page. `get_creator_videos` videoCreatorExperiment at 2026-12-23T02:37:31Z; report modals opened via the Experiments button at 02:39:42Z–02:40:16Z and closed with the X.

| Test | Video | Exp | Started (UTC) | Finished (UTC) | Result | Watch-time A / B | Selected | Live thumb |
|---|---|---|---|---|---|---|---|---|
| T055 | ziKBPJ6FY0U (004) | 3 | 2026-12-09T00:51:11Z | 2026-12-23T00:52:53Z | NOT_ENOUGH_DATA (COMPLETED) | — / — (null) | ARM_1 = A TOO EARLY? | 165,566 B sha256 a25ab957… = A |
| T056 | m09jUdwC5hk (compilation) | 3 | 2026-12-09T00:52:06Z | 2026-12-23T01:28:24Z | NOT_ENOUGH_DATA (COMPLETED) | — / — (null) | ARM_1 = A THE LAST LIGHT | 143,414 B sha256 d86457f3… = A |
| T057 | Yk1tLh23rko (007) | 3 | 2026-12-09T00:52:58Z | 2026-12-23T01:11:57Z | NOT_ENOUGH_DATA (COMPLETED) | — / — (null) | ARM_1 = A CRUSHED FLAT | 145,839 B sha256 557d2e88… = A |

winnerArm is CREATOR_EXPERIMENT_ARM_UNSPECIFIED on all three. Modal headline on all three: "Not enough impressions to declare a winner". vidIQ badge: T055 "4 views during test period"; no badge rendered on T056/T057. Modal footers: "Ran from 9 December 2026 at 00:51 to 23 December 2026 at 00:52" (T055), "00:52 to … 01:28" (T056), "00:52 to … 01:11" (T057).

Exact modal text and full API JSON per test: `jobs/reviews/J5229/T05x_<video>_readback_api.json`.

## NAS evidence

Each video's `08_Thumbnails/repackage_2026-12/J4885_v02/studio_finished_reports/J5229/` under `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/` (004, 005, 007 folders) holds the edit-page screenshot, report-modal screenshot, modal text, live maxresdefault.jpg, the API JSON, modals.json and SHA256SUMS.txt.

## Ledger

`thumb_ledger.py result T055|T056|T057 --winner draw --read 2026-12-23`, then enriched with wt null, result_state, finished_reason, winner/selected arm, timestamps and evidence paths; experiment_state set to FINISHED.

`thumb_ledger.py verdict`:

```
ben: won 0 of 0 decided tests (0%), 1 draws
claudecode: won 0 of 0 decided tests (0%), 1 draws
codex: won 0 of 0 decided tests (0%), 16 draws
cursor: won 0 of 0 decided tests (0%), 8 draws
gemini: won 0 of 0 decided tests (0%), 20 draws
house: won 0 of 0 decided tests (0%), 42 draws
unknown: won 0 of 0 decided tests (0%), 8 draws
11 test(s) still running
CALL: no default yet (needs 4+ decided tests and 75% wins); keep testing every new design as B
```

## Chief watch point (J5217 CHIEF_DECISION §4) — parked for Chief

This is the third NOT_ENOUGH_DATA in a row on each of the three videos. Per §4 the job is parked for the next Chief to decide on a direct single-thumbnail swap (FOH rule 2 row 26 precedent) instead of a fourth test. Round 2 (title-only DECISION.md titles, `title_b_round2` in the ledger) stays parked for Chief ruling. Nothing armed; F-jImX5h7ws (T054) and every other test untouched.
