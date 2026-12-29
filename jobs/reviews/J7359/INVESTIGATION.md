# J7359 checkpoint — 29 December 2026

Live read-only probe: `ai_spend_daily.py --pools claude,cursor --dry-run --strict`.
Both readers were attempted; neither returned a reading. Claude redirects to claude.ai/login. Cursor's billing route redirects to accounts.x.ai/sign-in, showing “Log into your account”. Both require Ben's sign-in; no login or account change attempted.

The installed daily LaunchAgent still invokes ai_spend_daily.py --git without a pool filter. This is not a disabled-reader issue. Cursor's error classification missed the new login wording/redirect; fixed with a regression test. All 47 usage-reader tests pass.

Incomplete: voice-credit estimation, settled-counter accounting, historical take discovery, accounting tests, and review PR. No voice generated and no credit spent. Keep the existing conservative spend guard and reserve unchanged. A positive delta after one read must not be assumed settled without verification. Existing ledger rows inspected do not carry counter_delta, so historical TAKE receipts need discovery rather than assuming the new ledger schema has samples.
