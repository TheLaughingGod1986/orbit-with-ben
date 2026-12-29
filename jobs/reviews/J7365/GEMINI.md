**Verdict: FIX** (2 bounded correctness defects + 2 small edge-case cleanups in `04_Audio/tools/vo_take.py`).

### Verified OK
- **Accounting-only recovery & guards:** `--recover-billing` (`recover_billing_only`) runs with no token, balance read, retake order, or `TAKE.json`, acquires the same `.billing.lock` as `reconcile_billing`, and rejects conflicting CLI flags. Output-guard recovery skips `--dry-run`, preserves the exit-2 generation refusal, and pre-balance recovery runs before `load_token`/`credits`/`spend_check`.
- **Atomic `TAKE` & receipt writes:** `write_json` writes a sibling `.tmp`, flushes, `fsync`s, and atomically `replace`s; used for `TAKE.json` and `ch*_CALL.json` throughout the diff.
- **All chapters validated before receipt writes (non-settlement path):** `reconcile_billing` validates every matching chapter receipt into `pending_writes` before writing any `ch*_CALL.json`.
- **Malformed amounts on `original["billing"]`:** non-dict `billing`, non-bool `settled`, and non-int/bool/negative `spend_credits`/`submitted_chars` all fail closed.
- **Estimator robustness:** `estimate_credits` tolerates missing files, bad JSON, non-string `original_event_id`, duplicate corrections, non-string `at`, `billing: None`, `new_api_calls: None`/non-list, and unhashable/malformed fields without crashing or double-counting.
- **Provider error/identity handling & `ai_spend.py` / `ai_spend_daily.py`:** identity mismatches and HTTP 401/403/429/500 fail closed while 400/404 stay pending without clobbering metadata; `ai_spend.py` idempotent append and Cursor sign-in classification are sound.

---

### Bounded FIX findings

1. **No-TAKE reconciliation reconstructs chapter receipt paths from dense list indices, breaking on missing earlier receipts or `>= 100` chapters (and can emit `":NNN"` film keys)**
   - **Location:** `04_Audio/tools/vo_take.py`, `reconcile_billing` (no-TAKE branch and chapter validation loop + `film_key` construction):
     ```python
     receipts = sorted((out / "parts" / stem).glob("ch*_CALL.json"))
     take = {"chapters": [{"history_item_id": json.loads(r.read_text()).get("history_item_id")}
                          for r in receipts], "api_calls": []}
     ...
     for i, chapter in enumerate(take["chapters"]):
         ...
         receipt = out / "parts" / stem / f"ch{i:02d}_CALL.json"
         saved = json.loads(receipt.read_text())
     ```
   - **Failure modes:**
     1. If chapter 0 was a legacy cached chapter with `ch00.mp3` and no `ch00_CALL.json` (permitted by `vo_take.py` for `LEGACY_VOICE_SETTINGS`) and chapter 1 was newly paid (`ch01_CALL.json`) before a crash prior to `TAKE.json`, `receipts` is `[ch01_CALL.json]` at `i = 0`; the validation loop then opens `ch00_CALL.json` and crashes with `FileNotFoundError`.
     2. For takes with `>= 100` chapters, lexicographic `sorted(...)` orders `ch100_CALL.json` before `ch11_CALL.json`, causing `i` to mismatch the filename and fail with `"Chapter receipt no longer matches original request"`.
     3. In the same no-TAKE path, `film_key = original.get("film") or (f"{take.get('channel', '').upper()}:{film.group(1)}" if film else "")` produces `":NNN"` whenever `original` lacks `"film"`, `take` has no `"channel"`, and `out` is under `02_Video-Projects/NNN_...` (which passes `ai_spend.py`'s `":" not in a.film` check and will conflict if a `TAKE.json` with `channel` is later present).
   - **Fix:** Preserve each matched receipt `Path` on the synthetic chapter entry when `not has_take` (e.g., `"receipt_path": r`) and open `chapter.get("receipt_path") or (out / "parts" / stem / f"ch{i:02d}_CALL.json")` in the validation loop. Only format `f"{take['channel'].upper()}:{film.group(1)}"` when `film and take.get("channel")`. Add a no-TAKE regression with a missing `ch00_CALL.json` / `ch01_CALL.json` only.

2. **Saved settlement validation misses unsettled `api_calls` and runs consistency checks only *after* mutating chapter receipts on disk**
   - **Location:** `04_Audio/tools/vo_take.py`, `reconcile_billing`:
     - Saved-settlement check only validates `id`, `kind`, `original_event_id`, `stem`, and `request_key` on `calls`, then skips `refresh_call` when `saved_adjustments` is truthy.
     - Chapter receipts are written in `for i, chapter, receipt, saved in pending_writes: write_json(receipt, saved)` *before* computing `billed = billed_calls(calls, len(calls))` and *before* checking `if any(existing[0].get(k) != v for k, v in adjustment.items()): raise ValueError("Settled billing conflicts with previous reconciliation")`.
   - **Failure modes:**
     1. If a saved `billing_reconciliation` row has valid `id`/`kind`/`original_event_id`/`stem` and matching request keys, but its `api_calls` are unsettled or corrupt (`history_char_delta: None`, negative/non-int delta, or wrong `history_model_id`), `refresh_call` is skipped, `billed` is `None`, and `reconcile_billing` returns `0` (`"Billing still pending; no spend correction recorded"`) instead of failing closed — permanently masking the corrupt settlement row and preventing provider refresh.
     2. If a saved `billing_reconciliation` row has tampered/conflicting settlement fields (e.g., `api_calls[0]["history_char_delta"]` changed to `999` while `spend_delta` still holds `-56`, or `spend_delta`/`billing`/`at`/`film` tampered), `ch*_CALL.json` is overwritten on disk with the rejected `saved["api_calls"]` before the `existing[0]` conflict check raises `ValueError`.
   - **Fix:** When `saved_adjustments` is present, compute `billed = billed_calls(calls, len(calls))` (raising `ValueError` if `billed is None`) and construct/verify `adjustment` against `saved` (`existing[0]`) *before* `log_billing_spend` and *before* writing any chapter receipts (`write_json(receipt, saved)`). Add regressions for (a) an unsettled/wrong-model saved settlement rejecting with `ValueError` and (b) a conflicting `spend_delta` / `history_char_delta` saved settlement leaving `ch00_CALL.json` bytes and `spend.jsonl` unchanged.

3. **Empty unsettled request allocation with `spend_credits == 0` is not rejected**
   - **Location:** `04_Audio/tools/vo_take.py`, `reconcile_billing`:
     ```python
     if not original_calls and not billing["settled"] and billing["spend_credits"]:
         raise ValueError("Unsettled billing has no request allocation; cannot settle provisional spend to zero")
     ```
   - **Issue:** An unsettled event (`settled is False`) can never legitimately have `original_calls == []` (`billed_calls([], 0)` is `0`, which sets `settled: True`). If a malformed unsettled event has `new_api_calls: []`, `spend_credits: 0`, and `submitted_chars > 0`, the `and billing["spend_credits"]` clause lets it fall through to `billed_calls([], 0) == 0` and append a bogus 0-credit settlement row.
   - **Fix:** Change to `if not original_calls and not billing["settled"]:`.

4. **Redundant unlocked `recover_call_billing` call in `main()`**
   - **Location:** `04_Audio/tools/vo_take.py`, `main()`:
     - `recover_billing_only(a.out, a.stem)` already runs under `.billing.lock` before `load_token`/`credits`/`spend_check`, and `parts.mkdir(...)` creates no receipts. The immediately following unlocked `recover_call_billing(parts, a.stem)` duplicates work (including a second `ai_spend.py` subprocess per existing allocation) without holding `.billing.lock`.
   - **Fix:** Remove the redundant `recover_call_billing(parts, a.stem)` call after `parts.mkdir(...)`.
