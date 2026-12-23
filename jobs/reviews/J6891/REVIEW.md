# J6891 Independent Re-Check of PR #2252 — 23 December 2026

**Reviewer:** Gemini (`gemini`, non-builder; PR #2252 was built by `claudecode`)
**Target:** PR #2252 (`j6838-topic-wave-write-safety`), head `0511ba1be5b4e1c6dbc15d963eb45f0a75bf392b`
**Verdict:** **KEEP** (offline independent review; no merge, no `--write`, 0 API calls / 0 quota units, GBP 0, zero video descriptions saved)

---

## Summary

Per Chief (`claude`, 23 Dec 19:58Z), the seven J6870 points were already verified on head `0319c19f12` and hold; this final round checks the eight changes listed at the end of J6838 on the new head `0511ba1be5b4e1c6dbc15d963eb45f0a75bf392b`.

All **8 changes** are present, verified offline (including edge cases and a read-only planner check against the live 77-row `05_Analytics/scorecard/scores.json`), and **13 of 13 mutations** undoing each change (and sub-parts) in isolated temporary copies caused their corresponding tests to fail cleanly. No defect was found that could write a score wrongly in normal weekly use.

- **Full test suite:** `python3 -m unittest scripts/test_topic_wave.py -v` -> **Ran 73 tests in 0.336s — OK**; `python3 scripts/test_topic_wave.py -v` -> **Ran 73 tests in 0.343s — OK**.
- **Privacy & repo checks:** `python3 scripts/test_email_ratchet.py` (8/8 OK), `python3 scripts/test_no_private_network.py` (5/5 OK).
- **PR #2252 CI:** `Rules check/check` PASS, `Studio core check/check` skipped, 0 failing.
- **No merge / no `--write`:** PR #2252 is left unmerged per J6891's explicit instruction; it is ready for Chief merge on head `0511ba1be5b4e1c6dbc15d963eb45f0a75bf392b`.

---

## Check-by-check & mutation results (J6838 19:58Z 8 changes)

| # | Requirement (J6838 19:58Z) | Code verified (`0511ba1be5b4`) | Offline case probe | Mutation test (undo -> test fails) | Status |
|---|---|---|---|---|---|
| **1** | Refuse `--write` without `--out` before any client (fresh read & rescore); fix help example to `--topic WW2:024 --out read.json --write` | `scripts/topic_wave.py:28`, `:731-732` (`ap.error` right after `parse_args`, before `QuotaLedger()` / `Client()`) | Both fresh `--write` and `--rescore ... --write` without `--out` exit `2` with `QuotaLedger` and `Client` uncalled; `__doc__` contains exact example | **1a** remove `if a.write and not a.out:` -> `test_j6838_1` FAIL (`4 != ('exit', 2)`); **1b** revert docstring -> `test_j6838_1` FAIL | **PASS** |
| **2** | Add `with_uncertain_wave()`: on-topic long (`>=240s`), `>=30,000` views, inside `90d`, `lang == "unknown"`, not struck out -> wave incomplete naming ids; remove own earlier note first so rescore clears it; call in `run()` and `rescore()` | `scripts/topic_wave.py:343`, `:364-376`, `:455` | `run()` marks wave incomplete naming `w5`; `rescore()` with same pattern keeps single note (no duplicate); `rescore()` with tighter pattern or `exclude={"w5"}` clears note and restores `complete=True` | **2a** remove call in `run()` -> `test_j6838_2` FAIL; **2b** remove call in `rescore()` -> `test_j6838_2` FAIL; **2c** stop stripping prior `UNCERTAIN_WAVE` note -> `test_j6838_2` FAIL | **PASS** |
| **3** | `topic_research.plan()`: `last_api` is latest of API dates for `wave` (`youtube-data-api`), `apiGap`, and `laneChecks` (`source == "topic_wave"`) | `scripts/topic_research.py:55-60` | Synthetic 4-row check confirmed `max` across `wave(youtube-data-api)`, `apiGap`, and `topic_wave` lane checks while ignoring `vidiq` entries; read-only run on live 77-row `scores.json` succeeded cleanly (20 pending tasks, 0 null-field crashes) | **3a** remove `apiGap` from `api_days` -> `test_j6838_3` FAIL (`['A','C','B'] != ['C','A','B']`); **3b** remove `topic_wave` laneChecks -> `test_j6838_3` FAIL (`['B','C','A'] != ['C','A','B']`) | **PASS** |
| **4** | `check_reviewed()`: refuse a pattern that does not match the row's own phrase | `scripts/topic_wave.py:492-493` (called in `topic_wave.main()`, `write_scores()`, `topic_research.plan()`, `execute()`) | Mismatched pattern rejected with `ValueError` in `check_reviewed()` and marked `ready=False` in `topic_research.plan()` before any API call | **4** remove `re.search(config["pattern"], phrase, re.I)` guard -> `test_j6838_4` FAIL (`ValueError not raised`) | **PASS** |
| **5** | `write_scores()`: skip lane check when the film has already aired | `scripts/topic_wave.py:637-639` (`air_day and air_day < at`) | `air="2026-12-21"` on `2026-12-22` skips `laneChecks` (`"aired"`); launch morning `air="2026-12-22"` on `2026-12-22` still writes `laneChecks` | **5** remove `if air_day and air_day < at:` branch -> `test_j6838_5` FAIL (`'laneChecks' unexpectedly found`) | **PASS** |
| **6** | `write_scores()`: when latest lane check is red, from an earlier date, and `bigChannelUntil` has not passed (`>= at`), do not replace with green or amber; say a person must confirm | `scripts/topic_wave.py:634-650` | Probed both `green` and `amber` against `bigChannelUntil` `"2026-12-25"` and `"2026-12-22"` (`== at`): all blocked with `"must confirm"`; `"2026-12-21"` (`< at`) allows both; newer `red` still writes | **6** remove `bigChannelUntil >= at` `elif` guard -> `test_j6838_6` FAIL (`'laneChecks' unexpectedly found`) | **PASS** |
| **7** | `topic_research.execute()`: two API errors in a row stop the batch, marking the rest deferred; a good read resets the count | `scripts/topic_research.py:70-103` | Probed `TimeoutError` across 4 tasks with an unready task between two errors (still stops after 2nd API error, defers remainder) and with a good read between two errors (resets count, all 4 complete) | **7a** remove `if errors_in_row >= 2:` break -> `test_j6838_7` FAIL; **7b** remove `errors_in_row = 0` reset -> `test_j6838_7` FAIL | **PASS** |
| **8** | `test_fix6` must not reach the real `Client`: patch it or drop that call | `scripts/test_topic_wave.py:633-644` (`patch.object(tw, "Client", side_effect=AssertionError("real Client reached"))`, `QuotaLedger` patched, subprocess env scrubbed + temp quota file) | Verified `test_fix6` passes offline with 0 API calls and `client.assert_not_called()` | **8** simulated unknown-topic refusal regression in `topic_wave.py` -> `test_fix6` FAILED immediately with `AssertionError: real Client reached` (real `Client` never reached) | **PASS** |

---

## Commands run (offline, 0 API units, GBP 0)

- Checked out clean detached worktree at `/Volumes/MiniWork/scratch/j6891-pr2252` on commit `0511ba1be5b4e1c6dbc15d963eb45f0a75bf392b`
- `python3 -m unittest scripts/test_topic_wave.py -v` -> `Ran 73 tests in 0.336s — OK`
- `python3 scripts/test_topic_wave.py -v` -> `Ran 73 tests in 0.343s — OK`
- `python3 scripts/test_email_ratchet.py` -> `Ran 8 tests — OK`
- `python3 scripts/test_no_private_network.py` -> `Ran 5 tests — OK`
- Independent offline case probes across all 8 changes (plus read-only `topic_research.plan()` against live 77-row `scores.json`) -> all passed
- Isolated mutation harness across 13 single-change reversions in temporary copies of `scripts/` -> 13/13 caught cleanly by their respective unit tests
