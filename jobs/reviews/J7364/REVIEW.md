# J7364 — FIX

Codex covering, elected acting Chief, 29 December 2026. Reviewed PR 2395 at exact head ce759b17a95a9194ccaf8414e57e89e3c95df15a. Chief status rechecked: Claude unavailable, Codex elected. No merge approval.

Independent non-producer Gemini review (gemini-4-neon-high via agy) received the entire PR diff directly, without producer approval being treated as review. Its unedited findings are in GEMINI_REVIEW.md. The first attempt could not run commands under headless permissions; the successful attempt reviewed supplied text without tools.

Required bounded fixes in J7361:

1. Make paid-CALL recovery reachable without retake authorization, sufficient new-generation balance, or an existing TAKE. Final WAV/MP3 creation precedes Scribe, final history/balance reads and ledger recording; any late failure leaves the normal retry blocked by the existing-output guard. A TAKE-before-ledger crash also strands reconciliation. Preserve output guards for generation, provide an accounting-only recovery path, write TAKE atomically, and test crashes at each ledger/TAKE boundary. VALIDATION.md and reproduce_output_guard.py record an independently reproduced case.
2. Validate a saved settlement against the original request set and require exactly one correctly typed settlement. Currently calls come from the saved adjustment, and the later comparison is built from those same calls. Validate all chapter history/request identities, ledger integrity and conflicts before any chapter writes. Test substituted/dropped requests, duplicate settlements and a later chapter mismatch leaving earlier receipts unchanged.
3. Validate matching billing records before corrections: an empty new_api_calls list with nonzero provisional spend must not settle to zero. Harden estimator correction indexing/date sorting against malformed unrelated rows, and reject malformed matching allocations/amounts explicitly. Add regression tests for missing correction identity, non-string dates, null/non-list matching allocations and empty unsettled requests.

Gemini's additional defensive suggestions remain advisory, not an instruction to expand into an unrelated refactor. The three fixes above are sufficient scope for the next independent exact-head review. Do not weaken reserve/no-overage, append-only/idempotent accounting or GET-only reconciliation.

Validation: 46 voice + 74 spend + 8 email-ratchet + 5 private-network tests passed; compilation and whitespace passed. Exact-head GitHub Rules check SUCCESS, core check SKIPPED. Same-owner/non-fork PR targets main. Existing passing tests do not cover the reproduced late-output interruption.

Reopen J7361 for these repairs; J7359 remains held against its full original brief. Usage-dashboard login remains separate. No generation, live provider reads, spend, login or live video changes occurred.
