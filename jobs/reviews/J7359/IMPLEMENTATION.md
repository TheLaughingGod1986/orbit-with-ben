# J7359 — usage readers and voice billing

## Usage readers

The earlier read-only live probe found both dashboards signed out: Claude redirects to its login page and Cursor's billing route redirects to the xAI account sign-in page. The daily LaunchAgent still requests every pool. Cursor now classifies that redirect and its new login wording as signed out rather than an unrecognised usage page. No sign-in, purchase, plan change or live reading was invented.

Ben needs to sign in to Claude and Cursor in the existing CDP browser before their usage readings can resume.

## Voice billing

Dry runs now show expected billed TTS credits separately from submitted characters. The estimate is the median billed-credit/character ratio of the latest ten takes with complete request-history counter deltas, plus 10%, rounded up. Existing ledger rows already contain these per-request counters, so no receipt crawl or account API call is needed for a dry run. Rows with incomplete counters, negative/reset deltas, duplicate history IDs or another model are excluded. No history means the original one-credit-per-character estimate.

The hard stop remains at least the original character budget; it is never lowered to the discounted estimate. The caller's reserve is unchanged: jobs requiring 10,000 credits must still supply `--floor 10000`. No voice settings, no-overage policy or reserve rule changed.

New spend entries use the sum of newly submitted requests' authoritative history counter deltas when every receipt is present. Missing request counters get one bounded read-only retry through the existing history fetch helper. When those counters remain unavailable, the spend is explicitly provisional and retains the submitted-character budget. Cached chapters contribute no new TTS spend. Aggregate subscription-counter changes remain diagnostic because they may lag, reset or include transcription charges; a positive subscription delta alone is not labelled settled TTS billing. The receipt and local voice ledger retain billing basis, settlement status and the estimate. Existing spend history is not rewritten; Scribe's separate cost is not attributed to the TTS history counter.

Future VO briefs should quote the dry-run expected credits and hard-stop budget separately, retaining their existing reserve. These changes do not authorise any generation.

## Validation

- Usage/accounting tests (`test_ai_spend*.py`): 74 passed.
- Audio tools: 39 tests run, 38 passed and one existing optional integration test skipped.
- Includes end-to-end mocked VO runs for settled billing, a delayed history receipt, provisional fallback and cached audio; dry-run makes no subscription call. Tests exercise the unchanged 10,000-credit reserve boundary.
- Studio core check: 63 shared files pass.
- Channel check: driveable; only existing three-repository migration notes remain.
- No voice generated, no paid call, no credits spent; the tests mock generation and account access.

Submitted for independent Chief review; no merge or production approval is claimed by the producer.
