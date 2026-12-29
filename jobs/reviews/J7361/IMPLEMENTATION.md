# J7361 — delayed voice billing reconciliation

PR #2395 follow-up to J7360's FIX. Original J7359 remains held pending independent review.

`vo_take.py --reconcile-billing --out <voice-folder> --stem <existing-stem>`
reads original request history using GET only. It persists refreshed chapter CALL
receipts and take metadata. It never calls TTS, Scribe, audio processing, generation
or a subscription-changing endpoint.

New take/ledger receipts identify the invocation and its newly submitted calls.
Pending billing retains its provisional spend. Once all original requests settle,
one append-only difference corrects both the voice ledger and the shared spend
ledger. The shared ledger's stable receipt ID makes retries harmless and rejects
conflicting contents. Exports now check the subprocess result. A durable voice
adjustment can finish a previously interrupted shared-ledger export without
another provider read. Corrections retain the original spend date; the voice
adjustment separately records observation time. The estimator uses each corrected
invocation once, with only its submitted characters and new requests.

`--billing-event` selects a previous invocation after a cached retry superseded its
TAKE. Current billing stays intact; the prior settlement is recorded separately.
Legacy all-new receipts can migrate; legacy mixed cached/new receipts without
request allocation stop rather than infer which calls were charged. Requests
must match the selected take and chapter receipts. No automatic polling installed.

Validation (offline synthetic fixtures only):

- `python3 -m unittest discover -s 04_Audio/tools -p 'test_vo*.py' -q`: 37 tests passed.
- `python3 -m unittest discover -s scripts -p 'test_ai_spend*.py' -q`: 74 tests passed.
- Pending then settled across separate CLI invocations; repeat settlement changes
  neither ledger; refreshed chapter settings/counters persisted.
- Both downward and upward adjustments; mixed cached/new generation and subsequent
  reconciliation; cached retry can select the original event.
- Interrupted export between the two ledgers recovers without duplicate billing;
  legacy migration, allocation refusal, identity conflict refusal and original
  billing-month attribution covered.
- Existing conservative hard stop and reserve unchanged; an insufficient balance
  stops before generation. Dry run remains authentication-free.

No live reconciliation was executed, no credits spent and no sign-in attempted.
Usage-meter login remains separate. This is implementation evidence, not an
independent approval or merge decision.

## J7362 FIX follow-up (29 December 2026)

Implemented all four bounded defects from the independent review of `3e86ebcf9a`:

- Each newly paid chapter carries a durable invocation allocation and original
  date in its CALL receipt before history GET, conversion or Scribe can fail.
  Retry recovers unaccounted allocations and exports existing allocations with
  the same stable receipt ID. Accounted cached calls are not charged again.
  Recovered pending allocations remain selectable by `--billing-event` after
  the completed retry writes TAKE. Ambiguous legacy receipts are not guessed.
- Returned provider history IDs are verified rather than replaced; mismatching
  request IDs also fail closed before reconciliation writes the receipt.
- Unrelated sparse ledger identities and null call lists do not crash selection.
  A malformed matching request allocation is explicitly rejected.
- Failed history reads retain good receipt metadata. Auth, rate-limit and service
  errors raise actionable failures. Bounded HTTP 400/404 reads remain pending;
  they do not replace captured settings/model metadata with an error stub.

Validation: 46 offline voice tests and 74 spend tests pass. New regressions cover
failure after persisted paid CALL followed by cached retry/repeated retry and
settlement, mixed accounted/orphaned calls, original billing date, interrupted
recovery export, paid POST followed by failed GET, both identity mismatches,
sparse/null rows, HTTP 401/403/429/500 failures and pending 400/404 behavior.
Existing reserve/no-overage and between-ledger settlement recovery tests pass.
Python compilation and diff whitespace checks pass. All provider, generation,
Scribe and audio operations in the new regressions are mocked; no live request,
spend, sign-in or video change was made. Independent review of the new exact
head remains required; this implementation note is not approval.

## J7364 FIX repairs (Claude Code worker, 29 Dec 2026)

Three bounded fixes from J7364 (PR 2397), on top of ce759b17a9:

1. Accounting-only recovery. New `--recover-billing --out --stem` exports paid chapter CALL receipts to both ledgers with no token, balance read, retake order or TAKE. The same recovery now runs (outside dry runs) when the existing-output guard refuses generation, and before the balance gate, so a late failure after final WAV/MP3 (Scribe, loudness, balance or history read) or an empty balance no longer strands paid calls. Output guards for generation are unchanged. TAKE is written atomically (`write_json`). Reconciliation works without TAKE when given `--billing-event`, reading chapter receipts.
2. Saved settlements are validated: exactly one, correctly typed (`kind`, `id`, `original_event_id`, `stem`), and its request set (history item + request ids) must equal the original event's. Every chapter receipt's history and request identity is validated before any receipt is written.
3. Matching billing amounts must be non-negative ints with a boolean `settled`; an unsettled event with nonzero provisional spend and an empty request allocation refuses to settle to zero. The estimator skips corrections without a string identity, duplicate corrections, non-string dates and null/non-list allocations.

New regressions (11): late Scribe failure recovered without retake/budget and reconciled with no TAKE; insufficient balance still recovers; TAKE-before-ledger crash recovers and reconciles; substituted, dropped, duplicate and wrongly typed settlements rejected with spend unchanged; later chapter mismatch leaves earlier receipt bytes unchanged; empty unsettled requests; malformed amounts; malformed unrelated estimator rows.

Validation: 57 offline voice tests, 74 spend tests, 8 email-ratchet and 5 private-network tests pass; compile and `git diff --check` pass. The J7364 reproduce_output_guard.py now fails its "recovery not called" assertion, which is the defect being fixed. No generation, provider reads, paid calls, login or live video changes.

## J7365 FIX repairs (claudecode, 29 Dec 2026)

1. No-TAKE reconciliation keeps each matched `ch<N>_CALL.json` path, sorted by chapter number (not text), so a lone `ch01_CALL.json` after a legacy cached `ch00` (no CALL file) no longer reads `ch00_CALL.json`, and three-digit chapters stay aligned. The film key is only built as `CHANNEL:NNN` when the take names its channel; otherwise it stays empty (never `:NNN`).
2. A saved settlement row is validated completely before any baseline export, provider read or chapter receipt write: its request set must match, every saved call must be settled (int, non-negative delta and the current model) and the rebuilt adjustment (amounts, billing, date, film) must equal the saved row. Unsettled, wrong-model or conflicting saved rows now raise `ValueError` and leave both ledgers, TAKE and every chapter receipt byte-identical, with no new GET. Chapter receipt identity checks also run before export.
3. Every empty unsettled request allocation is rejected, including zero provisional spend.
4. Removed the redundant unlocked `recover_call_billing` after the locked pre-balance `recover_billing_only`.

New regressions (all fail on ffe66bcfd8, pass now): no-TAKE sparse receipts across pending then settled then repeated runs; three-digit chapter ordering; no bare film key; unsettled saved settlement (null, negative, non-int delta) and wrong model fail closed with no writes or GET; conflicting saved delta, spend_delta, film, at and billing leave receipts and ledgers unchanged; zero-spend empty allocation rejected.

Validation: 64 offline voice tests, 74 spend tests, 8 email-ratchet and 5 private-network tests pass; compile and `git diff --check` pass. No generation, provider reads, paid calls, login or live video changes.
