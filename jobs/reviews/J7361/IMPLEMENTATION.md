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
