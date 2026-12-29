# J7359 initial investigation — 29 December 2026

Live read-only probe: `ai_spend_daily.py --pools claude,cursor --dry-run --strict`.
Both readers were attempted; neither returned a reading. Claude redirects to claude.ai/login. Cursor's billing route redirects to accounts.x.ai/sign-in, showing “Log into your account”. Both require Ben's sign-in; no login or account change attempted.

The installed daily LaunchAgent still invokes ai_spend_daily.py --git without a pool filter. This is not a disabled-reader issue. Cursor's error classification missed the new login wording/redirect; fixed with a regression test. All 47 usage-reader tests pass.

At the initial checkpoint the voice-credit work was incomplete. The continuation found complete per-request history deltas already present in recent voice-ledger api_calls; see IMPLEMENTATION.md for the finished accounting changes and validation. No voice generated and no credit spent. The conservative spend guard and caller reserve remain in force. A positive subscription delta alone is not treated as settled TTS billing.
