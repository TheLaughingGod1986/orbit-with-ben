# J6870 Independent Review of PR #2252 — 23 December 2026

**Reviewer:** Gemini (`gemini`, specialist worker; PR #2252 was built by `claudecode`)
**Target:** PR #2252 (`j6838-topic-wave-write-safety`), head `3a00c79dd18ed4d442b362a18099fd410498256c`
**Recommendation:** **FIX** (worker independent review; no merge, no Chief PASS, no `--write` run, 0 API units, GBP 0)

---

## Executive summary

PR #2252 implements most of the Chief's 7 write-safety fixes on J6838 and passes its 49 offline tests when invoked directly (`python3 scripts/test_topic_wave.py -v`: 49 passed in 0.276s, 0 API calls). However, offline adversarial probing against invented edge cases and the real `05_Analytics/scorecard/scores.json` uncovered **six concrete code defects** (including an unreviewed `--exclude` write-safety bypass that can flip a red big-channel lane to green, quota spend before wrong-film/unreviewed config rejection, strike-out history clobbering across directories, zero-duration `P0D`/`PT0S` coverage contradictions, unhandled `TimeoutError`/`OSError`/`HTTPException` batch crashes, and description passthrough on `rescore()`/`migrate_evidence()`) plus **mutation-test gaps** where removing key safeguards leaves tests passing.

Hold merge and keep `--write` disabled until the items below are fixed and re-tested.

---

## Check-by-check summary (J6838 7 fixes + Chief description rule)

| Item | Status | Findings (PR #2252 head `3a00c79dd1`) |
|---|---|---|
| **Fix 1:** Older read never replaces newer; same-day/later other-source lane check refused; `laneChecks` date-ordered; API green never replaces another source's red | **PASS** | Verified offline: older read (`2026-12-22`) over newer red lane (`2026-12-23`, no `source` key as in real `scores.json`) refused; same-day other source refused; unsorted `laneChecks` sorted; newer API green over older no-source red refused; `scores.json` untouched when `_written` is empty. |
| **Fix 2:** `{}` and empty `items` list, or missing length/title/publish date treated as uncertain, never zero | **FIX** | `{}` and `{"items": []}` set `empty: True` in `Client.search()`, and absent `duration` marks `length` missing. **Bugs:** (a) `"P0D"` / `"PT0S"` / unparseable durations (`scripts/topic_wave.py:201, 206`) leave `missing=[]`, so `run()` reports `coverage[name]["complete"]=True` while `coverage_of()` (`:385`) reports `False`; (b) `{"items": [{"id": {}}]}` sets `empty: False` (`:170`) despite `got=[]`; (c) `test_fix2` (`scripts/test_topic_wave.py:579-584`) omits all 3 fields together, so removing `not r.get("seconds")` from `coverage_of` does not fail it. |
| **Fix 3:** Every struck-out video recorded on row with evidence file, sha256, pattern, read date; printed when 100k+ subs | **FIX** | **Bugs:** (a) unreviewed CLI `--exclude` is merged *after* the `--write` override guard (`scripts/topic_wave.py:674-680`), letting `--exclude r2 --write` flip a 500k-sub red lane to green using stale `reviewedBy`/`reviewedAt`; (b) `strike_outs()` records only `evidence.name` (`:496`) and `write_scores()` deduplicates on `evidence.name` (`:588`), so later weekly runs saving `<TOPIC>.json` in new folders (`scripts/topic_research.py:66`) overwrite prior strike-outs and drop the path; (c) `--rescore` + `--write` without `--out` hashes the pre-rescore file (`:711`); (d) `test_fix3` (`scripts/test_topic_wave.py:586-595`) never tests stdout printing (`:716-717`) and `markdown()` never prints struck-out 100k+ channels. |
| **Fix 4:** Config must match row's own phrase and carry `reviewedBy` / `reviewedAt` | **FIX** | `check_reviewed()` (`scripts/topic_wave.py:434-442`) is only called inside `write_scores()` (`:539`), *after* API searches run (`:692-695`) and `--out` is written (`:701-704`). A wrong-film or unreviewed config with `--write` spends 502 quota units before failing with exit 4. `scripts/topic_research.py:42-72` never checks `row["phrase"]` at all, so a wrong-film `--config` entry spends 502 units and saves evidence bound to the wrong film. |
| **Fix 5:** `scores.json` keeps 1-space layout, `YYYY-MM-DD` date format, temp file + atomic swap; one-row write changes only that row | **FIX (tests)** | Code passes real-file probe: 77-row `05_Analytics/scorecard/scores.json` roundtrips byte-for-byte with `indent=1, ensure_ascii=False`, `updatedAt` stays `YYYY-MM-DD`, and a one-row write (`WW2:024`) changes only that row + `updatedAt`. **Test gaps:** `test_fix5` (`scripts/test_topic_wave.py:610-617`) uses a single-row file (never checks sibling rows remain unchanged) and only checks no `.tmp` remains (removing `os.replace` still passes). Also minor: `write_scores()` (`:589`) adds `"strikeOuts": []` even when `exclude` is empty. |
| **Fix 6:** One topic's API error must not end batch; unknown topic id refused before any API call | **FIX** | Unknown topic id is refused before any API call in both CLIs (`scripts/topic_wave.py:656-658`, `scripts/topic_research.py:102-105`), and `RuntimeError` on topic 2 of 3 allows topic 3 to finish. **Bug:** `Client._get()` (`scripts/topic_wave.py:140-151`) only catches `HTTPError`/`URLError` and `topic_research.execute()` (`:73`) only catches `(RuntimeError, ValueError)`. Real `TimeoutError`, `ConnectionResetError`, `OSError`, or `http.client.HTTPException` on topic 2 of 3 crashes the entire batch. **Test gap:** `test_fix6` (`scripts/test_topic_wave.py:631-632`) does not patch `tw.Client` to assert zero API calls. |
| **Fix 7:** Weekly planner sorts by last API read (oldest/never-read first) | **PASS (note)** | Verified sorting `["N", "Z", "A"]` with due lanes still first (`scripts/topic_research.py:48-56`). Non-blocking note below on permanently bounded `wave` rows. |
| **Unmatched in-window report** (J6838 bottom note) | **PASS** | `unmatched_in_window()` (`scripts/topic_wave.py:596-604`, `620-623`) lists 4 min+ in-window videos missed by the pattern; tested by `test_report_lists_in_window_unmatched`. |
| **Chief rule:** Saved evidence and reports must never hold video descriptions | **FIX** | Live `tw.run()` drops `snippet.description` and channel `snippet.description` (verified offline with an injected email address: absent from JSON and `.md`). **Bug:** `rescore()` (`scripts/topic_wave.py:402, 407`) and `migrate_evidence()` (`:473`) spread `{**r, ...}` / `{**saved, ...}`, copying any `description` field from input/legacy JSON into both `raw` and `videos`. No test guards against description leakage. |

---

## Blocking fixes required (exact lines & offline reproductions)

### 1. Unreviewed `--exclude` bypasses the reviewed-config guard on `--write`
- **Where:** `scripts/topic_wave.py:674-680` and `711`
- **Cause:** Lines `674-679` refuse `--phrase`, `--pattern`, and `--gap-phrase` overrides when `a.write` is set (`"write overrides require updating the reviewed configuration first"`), but line `680` merges `a.exclude` into `config` *after* that check while preserving the existing `reviewedBy` / `reviewedAt`. `bind_evidence()` (`:690`, `:694`) then embeds that unreviewed `exclude` list as `topicResearch`, and `write_scores()` (`:527-531`) accepts it.
- **Reproduced offline:** With a reviewed `WW2:024` config (`exclude: []`), running `tw.main(["--topic", "WW2:024", "--scores", ..., "--exclude", "r2", "--out", ..., "--write"])` struck out the 500k-subscriber rival `r2`, exited `0`, and wrote `"lane": "green"` to `scores.json`.
- **Required fix:** Include `a.exclude` in the `a.write` override check (refuse any `--exclude` not already in the reviewed config when `--write` is set). Also ensure `--rescore` + `--write` cannot hash a stale pre-rescore file (`:711`) whose contents differ from `result`.

### 2. `strikeOuts` stores only basename (`evidence.name`), clobbering history across runs
- **Where:** `scripts/topic_wave.py:496`, `588-589` (interacts with `scripts/topic_research.py:66`)
- **Cause:** `topic_research.py:66` writes every run's evidence as `<TOPIC>.json` (e.g., `WW2-024.json`) inside per-run `--out` directories. `strike_outs()` records `"evidence": evidence.name` (basename only), and `write_scores()` drops all prior strike-out entries matching `evidence.name`. A second weekly run's `WW2-024.json` wipes out the first run's strike-out history and loses the directory path needed to locate the hashed file.
- **Required fix:** Record a repo-relative POSIX path (falling back to resolved POSIX path outside the repo) in `"evidence"` and deduplicate against that path. Also avoid adding `"strikeOuts": []` when `kept` and `strikes` are both empty (`:588-589`).

### 3. Wrong-film and unreviewed configs spend 500+ API quota units before rejection
- **Where:** `scripts/topic_wave.py:656-699` (check deferred to `:539`), `scripts/topic_research.py:42-72`
- **Cause:** `check_reviewed(config, row)` is only invoked inside `write_scores()` (`:539`), after `tw.main()` has run `Client(ledger)` (`:692-695`) and written `--out` (`:701-704`). In `topic_research.py`, `plan()` and `execute()` never verify `row["phrase"]` at all.
- **Reproduced offline:**
  - Putting `WW2:025`'s config (`["hawker typhoon"]`) under `WW2:024` (`"phrase": "p-39 airacobra"`) and running `tw.main(["--topic", "WW2:024", "--config", ..., "--out", ..., "--write"])` spent **502 quota units** and wrote `ev6.json` before failing with exit `4` (`not written: config phrases do not include the row's own phrase 'p-39 airacobra'`).
  - Passing the same mismatched config into `topic_research.plan()` + `execute()` marked the task `ready: True`, spent **502 quota units**, and wrote `WW2-024.json` bound to `"hawker typhoon"`.
- **Required fix:** Enforce row-phrase matching before any API call in both `topic_wave.py` (when loading a row/`--config` config) and `topic_research.py` (refuse mismatched configs before execution / mark not ready with explicit error), and run `check_reviewed(config, row)` before `Client(ledger)` whenever `--write` is passed.

### 4. Zero / invalid durations (`P0D`, `PT0S`, malformed) contradict between `run()` and `coverage_of()`
- **Where:** `scripts/topic_wave.py:201-206` vs `:385`, and `:170`
- **Cause:** `video_row()` checks `bool((v.get("contentDetails") or {}).get("duration"))`, which is `True` for `"P0D"` / `"PT0S"` (YouTube's API duration for active live streams / upcoming premieres) and malformed strings, while `parse_iso_duration()` returns `0`. Thus `run()` saves `missing=[]` and `coverage[name]["complete"]=True` / `coverageComplete=True`, whereas `coverage_of()` (`:385`) checks `not r.get("seconds")` and flips it to `False`. Separately, `Client.search()` (`:170`) uses `"empty": not items`, which is `False` for `{"items": [{"id": {}}]}` even though `got == []`.
- **Reproduced offline:** Injecting `{"duration": "P0D"}`, `{"duration": "PT0S"}`, or `{"duration": "BAD"}` produced `missing=[]`, `seconds=0`, `run.coverage.wave.complete=True` vs `coverage_of.wave.complete=False`. Injecting `{"items": [{"id": {}}]}` produced `ids=[]`, `empty=False`.
- **Required fix:** Compute `seconds = market_track.parse_iso_duration(...)` first in `video_row()` and treat `seconds <= 0` as `"length"` missing; use `"empty": not got` in `Client.search()`.

### 5. `TimeoutError` / `ConnectionResetError` / `http.client.HTTPException` on topic 2 of 3 crashes the batch
- **Where:** `scripts/topic_wave.py:140-151`, `scripts/topic_research.py:70-77`
- **Cause:** `Client._get()` catches only `urllib.error.HTTPError` and `urllib.error.URLError`, and `topic_research.execute()` catches only `(RuntimeError, ValueError)`. In Python 3, socket timeouts (`TimeoutError`), connection resets (`ConnectionResetError` / `OSError`), and `http.client.HTTPException` (`IncompleteRead`, `RemoteDisconnected`) are not subclasses of `URLError`, `RuntimeError`, or `ValueError`.
- **Reproduced offline:** On a 3-topic batch (`T1`, `T2`, `T3`), `RuntimeError` on `T2` gave `['review', 'api error', 'review']`, whereas `TimeoutError` and `ConnectionResetError` on `T2` crashed `execute()` and never ran `T3`.
- **Required fix:** Wrap `(TimeoutError, OSError, http.client.HTTPException)` in `Client._get()` into a clean `RuntimeError(f"{endpoint_name} failed: network error {type(e).__name__}") from None` (never printing URLs/keys).

### 6. Strip `description` in `rescore()` / `migrate_evidence()` and add a regression test
- **Where:** `scripts/topic_wave.py:402, 407, 473`; `scripts/test_topic_wave.py`
- **Cause:** Live `tw.run()` is clean (Probe 8 confirmed an email in `snippet.description` and channel `snippet.description` is dropped by `video_row()` and absent from JSON and `.md`). However, `rescore()` uses `{**r, "onTopic": ...}` (`:402`) and `{**saved, ...}` (`:407`), so any `description` key present in an input/legacy JSON passes straight into both `raw` and `videos` of the rescored/migrated output.
- **Reproduced offline:** Adding `"description": "Contact example-contact [at] example.invalid for sponsorship"` to a saved raw row and calling `tw.migrate_evidence()` / `tw.rescore()` retained `example-contact [at] example.invalid` in both `raw` and `videos`.
- **Required fix:** Whitelist the 12 `video_row` keys (or explicitly strip `description`) in `rescore()` and `migrate_evidence()`, and add an offline unit test injecting an email address in `snippet.description`, channel `snippet.description`, and a legacy raw row, asserting neither saved JSON nor `.md` ever contains `"description"` or the email address.

### 7. Test-coverage / mutation gaps and `unittest` import order
- **Where:** `scripts/test_topic_wave.py:13-16`, `562-648`
- **Issues found:**
  1. **Import order (`:13-16`):** `import topic_research as workflow` (line 13) runs before `sys.path.insert(0, ...)` (line 15), causing `python3 -m unittest scripts/test_topic_wave.py` to fail with `ModuleNotFoundError: No module named 'topic_research'` (only `python3 scripts/test_topic_wave.py` passes). Move `sys.path.insert` above both imports.
  2. **Fix 2 single-field length test (`:579-584`):** Because the test fixture omits `length`, `title`, and `published` together, removing `or not r.get("seconds")` from `coverage_of()` (`topic_wave.py:385`) does not fail the test. Add an end-to-end `run()` + `write_scores()` test for a video missing *only* `duration` (and one with `"P0D"` / `"PT0S"`).
  3. **Fix 3 big-channel print test (`:586-595`):** Only asserts `row["_bigStrikes"]`; never runs `main()` or checks stdout, so deleting `topic_wave.py:716-717` passes all tests. Add a CLI stdout assertion (and consider also surfacing struck-out 100k+ channels in `markdown()` for read-only review runs).
  4. **Fix 5 multi-row isolation & atomic swap test (`:610-617`):** Uses a single-row file and only checks no `.tmp` remains (replacing `dump_scores()` with `path.write_text()` passes). Test with 2+ rows verifying non-target rows are byte-for-byte unchanged, and spy on `os.replace` to prove atomic temp-file swap.
  5. **Fix 6 zero-API-call assertion & 3-topic batch (`:619-638`):** Patch `tw.Client` during the `WW2:999` test to assert zero API calls, and test an error on topic 2 of 3 (including `TimeoutError`).

---

## Non-blocking observation

- **Fix 7 (`scripts/topic_research.py:48-49`):** `last_api` currently checks only `wave.at` where `wave.source == "youtube-data-api"`. If a broad topic's `wave` is chronically bounded (so `write_scores()` writes `apiGap` and `laneChecks` but skips `wave`), `last_api` remains `""` and that topic stays ahead of later never-read topics in the weekly sort. Taking the latest API date across `wave` (`source == "youtube-data-api"`), `apiGap` (written by `topic_wave.py`), and `laneChecks` (`source == "topic_wave"`) avoids repeated starvation by bounded rows.

---

## Commands and probes run (offline, 0 API units, GBP 0)

- `python3 -m unittest scripts/test_topic_wave.py -v` -> `ERROR` (`ModuleNotFoundError: No module named 'topic_research'` due to import order on line 13)
- `python3 scripts/test_topic_wave.py -v` -> `Ran 49 tests in 0.276s — OK`
- Offline adversarial probes (in temp copies; real `05_Analytics/scorecard/scores.json` untouched):
  1. Real `scores.json` 1-space byte-for-byte roundtrip + one-row write (`WW2:024`) diff check
  2. Older read over newer red lane (no `source` key) & newer API green over older no-source red lane
  3. `Client.search()` with `{}`, `{"items": []}`, `{"items": None}`, `{"items": [{"id": {}}]}`
  4. Missing `contentDetails`, empty `duration`, `"PT0S"`, `"P0D"`, `"BAD"` through `video_row()`, `run()`, `coverage_of()`
  5. Struck-out 500k channel via CLI `--exclude r2 --write`
  6. Wrong-film config (`WW2:025` under `WW2:024`) through `tw.main(..., --write)` and `topic_research.plan()`/`execute()`
  7. 3-topic batch (`T1`, `T2`, `T3`) with `RuntimeError`, `TimeoutError`, and `ConnectionResetError` on `T2`
  8. Injected email address in `snippet.description`, channel `snippet.description`, and legacy raw JSON through `tw.run()`, `tw.markdown()`, `tw.rescore()`, and `tw.migrate_evidence()`
