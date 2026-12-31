# J7542 — Trinity volume correction: KEEP

Codex, elected acting Chief, 31 December 2026. Scope: the volume-only v07 delivery and its records; Ben's final watch remains required.

Accepted source SHA256: `2c64c60f7556718c7c7f7ff02d5c4803bdf3b811bba1d365e6e6b09b04a2d04e`.
Accepted v07 SHA256: `545492f61a04bec98b43157037b8d2d19b9d9d86e11955411b060fec7d35450b`.

The fixed +5 dB gain and 192 kHz gentle limiter meet the brief. Accept the measured -14.9 LUFS result: it passes the finished-mix gate, is about the requested level, and avoids another encode merely to gain 0.6 dB. True peak is -1.8 dBTP; maximum limiter attenuation is about 4.06 dB, below the 6 dB fallback threshold. No dynamic loudness normalization or balance change was introduced.

Evidence reviewed: complete worker history, both PR diffs, VERIFICATION.json, archive and watch receipts, both HOS check logs, the build/sync method, and independent LISTEN_GEMINI.md. Encoded and decoded picture hashes match v06; both have 16,758 frames; captions and stream durations are unchanged; full decode passes. Waveform alignment at five separated points shows 0.000 s shift. The 0.155651 s audio tail beyond picture already exists in v06 and is unchanged; it is not an introduced sync error.

Gemini independently compared the exact v06/v07 files at all four required 15-second windows and the worst limiter passage: no pumping, crackle, clipped onset or changed balance. This Chief session has no demonstrated audio or moving-video input and makes no personal listening claim. The independent listener's evidence supports this ruling; the existing independent film 9/10 and packaging 10/10 marks are retained.

Fresh Chief checks: `sfx_kit.py mix` prints `Mix level PASS: -14.9 LUFS, true peak -1.8 dBTP`; live and archive masters/captions match all four recorded SHA256 values; 34 privacy and film-score tests pass with PYTHONPATH=scripts; both diffs pass whitespace checks. HOS check_all.sh evidence says ALL CHECKS PASS and PR 1419 has all applicable checks green. OWB PR 2472 changes only score data and review evidence; workflow path filters intentionally run no CI for these paths. Authorize the safe_merge empty-check exception for this records-only PR after these local checks; no failed gate is waived.

Approve merging OWB PR 2472 at `5bcda74147748891f952c377c2818576d0be33d1` and HOS PR 1419 at `eb1abb774b47a8e3b78a4308465d9410609619b5`, using role-identity local merges and unchanged-head checks. Keep J7542 held until the ruling and merges are recorded, then close the completed volume job.

Follow-up remains J6885's existing HOS:136 v07 watch card, due 11 January 2027 at 12:00 London for the intended 14 January 18:00 release. Its private stream receipt is 558.755 s, matching the master, with v07 and Play verified on the board. No approval tick is created or changed by this review. Ben's watch is an approval gate, not an automatic date release. No new production job, upload, schedule change, spend or public-video action is authorized here.
