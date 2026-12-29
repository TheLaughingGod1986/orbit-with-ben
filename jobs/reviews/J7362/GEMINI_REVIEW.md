# Independent Gemini review

Model: gemini-4-neon-high via agy. Complete diff and source supplied directly; reviewer ran no commands. Local link prefixes normalized for publication; review wording unchanged.

**Verdict: FIX**

Independent source review of PR #2395 head `3e86ebcf9ae38b879f3e7d6169fc05cd62c98254` (no commands executed, no files modified).

The overall design (GET-only reconciliation, append-only locked ledgers with idempotent `receipt-id`, original billing date attribution, crash recovery between ledgers, mixed cached/new separation, `--billing-event` selection, and conservative reserve/hard-stop) is sound, but there are three concrete blocking defects in [vo_take.py](../../../../04_Audio/tools/vo_take.py) that must be fixed before `KEEP`.

---

### Blocking Findings (FIX)

1. **History receipt identity check is dead code — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L263-L265), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L506)**
   - `fetch_applied_settings` returns `"history_item_id": history_item_id` (its own input parameter) at line 506 instead of reading `item.get("history_item_id")` from the response JSON.
   - As a result, `refresh_call`'s guard at lines 264–265 (`if history.get("history_item_id", call["history_item_id"]) != call["history_item_id"]: raise ValueError("History receipt identity mismatch")`) can never trigger against a mismatched provider payload.
   - **Fix:** Return `item.get("history_item_id") or history_item_id` (preserving compatibility with minimal mocks that omit the key, while rejecting any non-matching value returned by the API) and add a test in [test_vo_billing.py](../../../../04_Audio/tools/test_vo_billing.py) covering both `history_item_id` and `request_id` mismatches.

2. **Reconciliation crashes on schema-sparse historical ledger rows — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L232-L237), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L302-L304)**
   - `reconcile_billing` scans every row in `04_Audio/elevenlabs_ledger.jsonl` and unconditionally calls `billing_identity(r)` on every non-reconciliation row without an `"id"` (lines 303–304).
   - `billing_identity` unconditionally indexes `row["stem"]`, `row.get("at") or row["made_at"]`, and iterates `calls = row.get("new_api_calls", row.get("api_calls", []))` (lines 234–236).
   - Unlike `estimate_credits` in the same file ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L411-L422)), which explicitly guards `if "stem" in original` and catches `KeyError`/`TypeError`, any single pre-existing row in `elevenlabs_ledger.jsonl` lacking `"stem"` or `"at"`/`"made_at"`, or with `"api_calls": null`, will crash `--reconcile-billing` with `KeyError`/`TypeError` even when reconciling a brand-new J7361 take with an explicit `"id"`.
   - **Fix:** Guard `billing_identity` matching during ledger scans (skip/return `None` for rows missing identity fields, and normalize `None` `api_calls` to `[]`) and add a regression test with historical/sparse ledger rows.

3. **Non-200 GET responses clobber chapter `CALL` metadata and exit 0 as "pending" — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L260-L271), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L353-L359), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L519)**
   - On HTTP 401/403/429/500 (or exhausted 400/404 retries), `fetch_applied_settings` returns `{"history_item_id": history_item_id, "history_fetch_status": last_code}` (line 519, without `model_id` or `character_count_change`).
   - `refresh_call` (lines 268–269) unconditionally overwrites `call["history_model_id"]` with `None` and overwrites `call["history_record"]` with that error stub, erasing previously captured 200 metadata.
   - `reconcile_billing` then persists the degraded dict to `chXX_CALL.json` and `<stem>_TAKE.json` (lines 349–357), prints `"Billing still pending; no spend correction recorded"`, and exits `0`, silently masking auth/API failures as pending settlement.
   - **Fix:** Do not overwrite `history_model_id`/`history_record` when `history_fetch_status` is present, and fail non-zero (raise) on provider/auth errors (at minimum non-404/non-pending status codes) instead of reporting exit 0 "Billing still pending".

---

### Non-Blocking / Defensive Findings

- **Partial side effects before validating all chapter receipts — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L331-L352):** In a multi-chapter take, if `ch01_CALL.json` is missing or mismatched (`saved.get("history_item_id") != ident`), `reconcile_billing` has already run `log_billing_spend`, issued GETs, and rewritten `ch00_CALL.json` before failing. Pre-validating all target `chXX_CALL.json` receipts before network/write operations keeps failures side-effect-free.
- **Legacy mixed denominator mismatch in `estimate_credits` — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L413-L418):** `reconcile_billing` refuses legacy mixed rows (`"new_api_calls" not in original and billing["submitted_chars"] != original["chars"]`, line 318), but `estimate_credits` lacks that guard; if a settled legacy mixed row existed without `new_api_calls`, it would divide all `api_calls` credits by only `submitted_chars`.
- **Empty `"film": ""` fallback — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L363):** `original.get("film") or ...` treats an explicit empty string `"film": ""` as absent; if a take originally logged outside `02_Video-Projects/NNN_` is later moved inside it before reconciliation, the adjustment's `film` key would diverge from the baseline spend row's `""`. Use `original["film"] if "film" in original else (...)`.
- **CLI flag rejection consistency — [vo_take.py](../../../../04_Audio/tools/vo_take.py#L584-L586):** The error message states `--reconcile-billing only accepts an existing --out and --stem` (plus `--billing-event`), but silently ignores `--order`, `--channel`, `--voice-preset`, `--floor`, and `--gap`.

---

### Requirement Checklist

- **GET-only reconciliation:** Pass — returns early at [vo_take.py](../../../../04_Audio/tools/vo_take.py#L584-L589); only calls `fetch_applied_settings` (`GET /v1/history/{id}`). No TTS, Scribe, ffmpeg, or subscription calls.
- **Original identity:** **Fail** — Findings 1 and 2 above.
- **No double counting across pending/settled/repeats:** Pass — idempotent exact-match appends in both [vo_take.py](../../../../04_Audio/tools/vo_take.py#L249-L253) and [ai_spend.py](../../../../scripts/ai_spend.py#L306-L309), reuse of durable `saved_adjustments` without extra GETs ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L320-L322), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L333)), and deduplication in `estimate_credits` ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L406-L409)).
- **Mixed cached/new & legacy mixed fail-closed:** Pass — `new_api_calls` isolates newly submitted requests ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L667-L686), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L723-L727)); legacy mixed takes fail closed at [vo_take.py](../../../../04_Audio/tools/vo_take.py#L318-L319).
- **Cached retry original-event selection:** Pass — `--billing-event` verifies `set(ids) <= chapter_ids` ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L326-L328)) and stores settlement under `billing_reconciliations[event_id]` without overwriting the current retry's `billing` ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L381-L384)).
- **Chapter `CALL` persistence:** **Fail** on non-200 error responses (Finding 3); atomic `write_json` updates work for 200 responses.
- **Append-only audit in both ledgers:** Pass — locked append + `fsync` + torn-ledger checks + conflict rejection in [vo_take.py](../../../../04_Audio/tools/vo_take.py#L240-L257) and [ai_spend.py](../../../../scripts/ai_spend.py#L287-L318).
- **Original billing date:** Pass — adjustment keeps `original["at"]`, records `observed_at` separately ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L365), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L378)), and passes `--at` to [ai_spend.py](../../../../scripts/ai_spend.py#L450-L460).
- **Crash recovery between exports:** Pass — repairs failed initial export for new events ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L312-L313), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L331-L332)) and replays failed correction export from durable `saved_adjustments` without extra GETs ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L320-L322), [vo_take.py](../../../../04_Audio/tools/vo_take.py#L372-L380)).
- **Unchanged reserve / no-overage:** Pass — `hard_stop_credits` is always `>= chars` ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L428)), `spend_check` and `--floor` enforcement are unchanged ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L656)), and `--dry-run` exits before loading auth or calling `credits()` ([vo_take.py](../../../../04_Audio/tools/vo_take.py#L649-L651)).
- **Cursor signed-out classification:** Pass — [ai_spend_daily.py](../../../../scripts/ai_spend_daily.py#L339) and [test_ai_spend_daily.py](../../../../scripts/test_ai_spend_daily.py#L606-L610) cleanly classify `accounts.x.ai/sign-in` and `"Log into your account"` as signed out.

---

### Coverage Limitations

- **Unexercised failure paths in [test_vo_billing.py](../../../../04_Audio/tools/test_vo_billing.py):**
  - No test for mismatched `history_item_id` or `request_id` in the GET `/v1/history/{id}` response (which allowed Finding 1 to slip through).
  - No test for non-200 HTTP errors (401/403/429/500/404) during `--reconcile-billing` (which allowed Finding 3 to slip through).
  - No test with schema-sparse historical rows in `voice.jsonl` (which allowed Finding 2 to slip through).
  - No test for multi-chapter partial settlement (one chapter settled, one still pending across invocations), missing/mismatched `chXX_CALL.json`, or crash recovery after `append_billing` during initial generation (baseline export missing, both settled and pending cases) or after `log_billing_spend` before `TAKE.json` update.
  - No test for zero-delta settlement (`billed == spend_credits`), wrong-stem `--billing-event`, or absent original requests after a non-cached retake.
- **Architectural boundary (mid-generation crash before ledger write):** If a multi-chapter `vo_take.py` run fails after generating `ch00.mp3`/`ch00_CALL.json` and before `append_billing`/`log_billing_spend`, a retry treats `ch00` as cached (`0` new spend) and only bills newly generated chapters, leaving the aborted run's `ch00` credits unlogged in both ledgers.
- **Offline mocks only:** All billing tests use mocked `el_client`/`el_auth`/subprocesses; no live ElevenLabs `/v1/history/{id}` response payload or production `04_Audio/elevenlabs_ledger.jsonl` schema compatibility was verified in this review.
