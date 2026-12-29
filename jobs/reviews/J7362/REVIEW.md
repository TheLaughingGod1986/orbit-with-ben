# J7362 — independent delayed voice billing review

**Chief verdict: FIX.** Codex remains elected acting Chief; authority rechecked before ruling.

Independent Gemini (gemini-4-neon-high via agy) reviewed the complete supplied diff and source and returned FIX. See `GEMINI_REVIEW.md`. Its first attempt could not request shell permission; the successful attempt used directly supplied source without tools. Codex separately ran all tests and the reproductions below.

Reviewed PR #2395 at exact head `3e86ebcf9ae38b879f3e7d6169fc05cd62c98254`.

## Verified evidence

- Full ten-file diff inspected, including all new reconciliation tests.
- `python3 -m unittest discover -s 04_Audio/tools -p 'test_vo*.py' -q`: 37 passed.
- `python3 -m unittest discover -s scripts -p 'test_ai_spend*.py' -q`: 74 passed.
- `git diff --check origin/main...HEAD`: clean.
- GitHub: owner-authored, same-repository PR to main; exact head unchanged;
  Rules check SUCCESS, Studio core check SKIPPED, no failing or pending checks.
- All verification was offline. No voice, provider request, credit spend,
  sign-in, production reconciliation or live-video change occurred.

## Reproduced defect: interrupted calls disappear from accounting

`04_Audio/tools/vo_take.py:674–690` treats any usable cached audio and CALL
receipt as previously accounted. Only calls submitted during the current
process enter `new_calls`. The original billing row is not durable until
the end of generation, after conversion, assembly, transcription and checks
(`vo_take.py:747–764`).

Run `python3 jobs/reviews/J7362/reproduce_interrupted_take.py` at the reviewed
head. It mocks one successful TTS request with a settled cost of 2, saves its
audio/CALL receipt, then fails the first conversion. No voice ledger exists.
The next invocation reuses that chapter, submits nothing and writes
`settled: true, spend_credits: 0, submitted_chars: 0`. There is no original
event for `--billing-event` to recover. The two billed credits vanish from
both accounting ledgers. This is a real interrupted-run path, not the
documented ambiguous legacy mixed-receipt limitation.

Required bounded fix: persist stable request/invocation allocation and an
accounting recovery record before later processing can fail. A retry must
distinguish an accounted cached request from an unaccounted paid receipt,
recover its original billing date, and append/export it exactly once. Do
not simply charge every cached request again. Add an offline regression for
failure after the first saved CALL, retry completion, and repeated retry /
reconciliation; cover mixed previously-accounted and orphaned requests and
retain the existing between-ledgers recovery test.

The existing GET-only reconciliation route, append-only corrections,
original-date handling, saved-settlement replay, reserve floor and
conservative hard-stop tests pass. Passing these does not cover the earlier
failure boundary above.

## Parent scope

J7359 also covers signed-out Claude/Cursor usage meters. Its investigation
records the redirect diagnosis and Cursor classification regression. The
separate requirement for Ben to sign in remains; it neither excuses nor
blocks this accounting fix. J7359 must remain held until a new independent
review accepts the completed code change.

## Additional independently identified fixes

Gemini identified these issues; Codex reproduced each offline at the exact head:

1. **Preserve and verify provider history identity** (`vo_take.py:506`, `refresh_call`). The fetch helper replaces the returned history ID with its input. A mocked response with `history_item_id: WRONG`, no request ID and a 44-credit counter is accepted and settled as the expected request. Validate any returned history ID rather than overwriting it; retain request-ID mismatch rejection. Add both mismatch tests.
2. **Handle unrelated sparse historical rows** (`vo_take.py:302–304`). Adding an unrelated `{at, kind}` historical row causes `KeyError: stem` while reconciling a valid new event. This is synthetic schema-compatibility evidence, not a claim that production contains that shape. Safely skip non-candidate rows with no identity; malformed matching events must still fail closed. Test absent fields and null API-call lists.
3. **Preserve receipts and distinguish provider errors from pending counters** (`vo_take.py:260–271`). Mocking HTTP 401 returns exit 0, erases the captured model ID and replaces history metadata with an error stub. Preserve successful metadata on failed reads and return an actionable nonzero error for auth/rate-limit/server failures; explicitly define pending/not-yet-visible history behavior. Test 401/403/429/500 and the chosen 404 behavior.

Together with the interrupted-request accounting defect above, these are the bounded repair list for J7361. Gemini's remaining defensive suggestions are advisory, not additional release gates. No implementation work is included in this review job.

## Disposition

Do not merge PR #2395 at this head. Reopen J7361 for the four bounded fixes and fresh tests, then obtain a new independent review at its new exact head. Keep J7359 held; usage-meter sign-in remains separate. J7362 completes the review only and grants no implementation approval.
