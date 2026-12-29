**Verdict: KEEP**

No blocking correctness defects found in the supplied diff. All seven focus areas hold up on inspection:

### Focus-area checks

1. **Numeric chapter receipt paths**
   - `04_Audio/tools/vo_take.py` (new lines 384–393, 449–460): In no-TAKE reconciliation (`--reconcile-billing --billing-event`), chapter receipts are matched with `re.fullmatch(r"ch(\d+)_CALL\.json", r.name)`, sorted by `int(m.group(1))`, and stored in `receipt_paths`. Both validation and write-back use `receipt_paths[i]` directly, so sparse receipts (e.g., lone `ch01_CALL.json` after legacy cached `ch00`) and 3-digit chapters (`ch100`/`ch101`) stay aligned and never read/create the wrong `chXX_CALL.json`.
   - Covered by `test_no_take_sparse_receipts_use_their_own_paths` and `test_no_take_three_digit_chapter_numbers_sort_numerically` (`04_Audio/tools/test_vo_billing.py`, lines 595–627).

2. **Missing channel film key**
   - `04_Audio/tools/vo_take.py` (new lines 461–463): `film_key` only formats `CHANNEL:NNN` when both `film` and `take.get("channel")` are truthy; otherwise it falls back to `""` (never `:NNN`).
   - Covered by `test_no_take_without_channel_never_builds_bare_film_key` (`04_Audio/tools/test_vo_billing.py`, lines 629–646).

3. **Saved settlement validation before side effects**
   - `04_Audio/tools/vo_take.py` (new lines 421–484): Before baseline `log_billing_spend` (line 488), provider `refresh_call` GETs (line 491), chapter receipt writes (line 499), voice/spend appends (lines 517–518), or `TAKE.json` writes (lines 507, 524), `reconcile_billing` verifies:
     - at most one saved settlement row, with matching `id`, `kind`, `original_event_id`, and `stem`;
     - `api_calls` is a list of dicts matching the exact `(history_item_id, request_id)` set of `original_calls`;
     - all chapter receipts exist and match both `history_item_id` and `request_id`;
     - `billed_calls(calls, len(calls))` proves every saved call is settled (non-negative `int` delta, current `MODEL_ID`, unique `history_item_id`);
     - every field of the rebuilt adjustment (`billing`, `spend_delta`, `prior_spend_credits`, `chars`, `at`, `film`, `api_calls`, identity fields) equals `saved_adjustments[0]`.
   - `scripts/ai_spend.py` (lines 306–309, 450–460): Idempotent retries require exact row equality and reject conflicting receipt identities; `--receipt-id` requires a valid ISO `--at` and `--corrects` requires `--receipt-id`.
   - Covered by `test_unsettled_saved_settlement_fails_closed_before_any_write`, `test_wrong_model_saved_settlement_fails_closed`, and `test_conflicting_saved_settlement_leaves_receipts_and_ledgers_unchanged` (`04_Audio/tools/test_vo_billing.py`, lines 648–685).

4. **Empty unsettled allocations**
   - `04_Audio/tools/vo_take.py` (new lines 407–411): Rejects any unsettled event whose request allocation is empty (`if not original_calls and not billing["settled"]`), including `spend_credits == 0`, as well as null/non-list/non-dict allocations. Already-settled zero-spend cached takes (`billing["settled"] is True`) still exit cleanly at lines 412–416.
   - Covered by `test_empty_unsettled_requests_do_not_settle_to_zero`, `test_empty_unsettled_zero_spend_allocation_rejected`, and `test_matching_null_allocation_fails_closed` (`04_Audio/tools/test_vo_billing.py`).

5. **Locked recovery**
   - `04_Audio/tools/vo_take.py` (new lines 357–365, 370–372, 746, 808, 820): All CLI recovery paths (`--recover-billing`, existing-output guard outside `--dry-run`, and pre-balance recovery) go through `recover_billing_only`, which holds an exclusive `fcntl.flock` on `<out>/<stem>_TAKE.billing.lock`—the same lock path used by `reconcile_billing` (`path.with_suffix(".billing.lock")`). The redundant unlocked `recover_call_billing` call after `parts.mkdir` is gone.
   - `speak()` (new lines 690–699) persists the paid receipt with its `billing_allocation` and `submitted_chars` atomically before `refresh_call` can fail; pre-POST intents without `submitted_chars` and legacy receipts without `billing_allocation` are skipped by `recover_call_billing` (lines 322–329).

6. **Atomic TAKE (and receipts)**
   - `04_Audio/tools/vo_take.py` (new lines 281–287, 499, 507, 524, 696, 698, 854, 861, 895, 923): `TAKE.json` and all chapter `CALL` receipts are written through `write_json` (same-directory `.tmp` + `flush` + `os.fsync` + `Path.replace`).

7. **No overage / reserve / dry-run**
   - `04_Audio/tools/vo_take.py` (new lines 582–586, 811–827): `estimate_credits` sets `hard_stop_credits = max(chars, math.ceil(chars * ratio * 1.10))` (never lower than submitted characters), passes it with `a.floor` to `spend_check` before any `speak()` call, and exits `0` on `--dry-run` before `recover_billing_only`, `load_token`, or `credits`.

### Minor non-blocking notes (no FIX required)
- `04_Audio/tools/vo_take.py` (new line 320): `recover_call_billing` still iterates `sorted(parts.glob("ch*_CALL.json"))` lexicographically rather than numerically; this does not break reconciliation or accounting because downstream checks key by `history_item_id` and sum across calls, though matching the numeric helper used in `reconcile_billing` would keep `api_calls` in chapter order for 100+ chapter takes.
- `04_Audio/tools/vo_take.py` (new line 483): `saved_adjustments[0].get(k) != v` relies on Python value equality where `bool`/`float` could match an `int` (e.g., `True == 1` or `-56.0 == -56`) on synthetic manual JSON corruption; `billed_calls` already enforces `type(...) is int` on `history_char_delta`, and `vo_take.py` itself only writes `int`/`bool` with exact types.
- `04_Audio/tools/README.md`: Documents `--reconcile-billing` and `--billing-event` accurately; `--recover-billing` is documented in `--help` and `IMPLEMENTATION.md` but not yet mentioned in `README.md`.
