# J7543 — HOS 137 volume correction: PASS

Chief review sweep, 31 December 2026. Scope: the volume-only v07 delivery and its records. Ben's watch of the finished cut remains required.

Accepted source v06 SHA256: `77fb0bd42178dd16571482c57f1f83640065f322f727f2639fdb89abd3826eb9`.
Accepted v07 SHA256: `0ba429019856d582251ea0b00e89d82dd453ec42314a1241e09cd45c61230b4d`.

The fixed +5.9 dB gain and 192 kHz gentle limiter meet the brief. The measured result is -14.9 LUFS and true peak -1.9 dBTP. Maximum limiter attenuation bound is about 4.24 dB, below the 6 dB fallback. No dynamic loudness normalisation or balance change was introduced. -14.9 is about the requested level; another encode merely to gain 0.6 dB is not required, matching the J7542 acceptance of the same measured level.

Fresh Chief checks on the Mac mini:
- `sfx_kit.py mix` on the studio-live v07 master: `Mix level PASS: -14.9 LUFS, true peak -1.9 dBTP`.
- studio-live and mac-mini-archive v07 masters both SHA256 `0ba42901…30b4d`; captions on both copies and the v06 captions are SHA256 `3f9565b4…22ba3`, and v06/v07 caption files compare identical.
- Scratch output used for the Gemini listen has the same v07 SHA256.
- Packet picture MD5 `fca9bd23356ac58013eb139254e7c69b` and decoded picture MD5 `6096b778e8e7e7143b6c282ade116323` match on v06 and v07. Both have 17,885 video packets and video duration 596.166016 s.
- Full decode of v07 with `-xerror` exited 0 with an empty error log.
- Audio is 48 kHz AAC. The worker verification records sync shift 0.000 s at five windows, unchanged durations, and picture identical.

Independent Gemini by-ear A/B in `LISTEN_GEMINI.md` covers the loudest window, a quiet window, a chapter change, the last line, and the two biggest limiter places: no pumping, crackle, clipped word, or changed balance. This review does not claim a personal listen.

Watch card: J6996 history at 11:09Z records the Ben wait for HOS 137 cut v07, due 18 January 2027 12:00 London, airs Thursday 21 January 18:00 London. Worker `WATCH_VERIFIED.json` records HTTP 200, 596.18 s, matching the master. No approval tick is created or changed here.

OWB PR #2473 at `f772ca06009e08be3bff2ac659d9659d15a74a1c` changes only the HOS:137 score row (cut v07, loudness -14.9) and adds review evidence. Marks stay as recorded. HOS PR #1420 at `b4a79140cfd3b28682e8edfc2522c84893647c39` records the volume-only v07 and leaves the edit waiting on Ben's watch. J7530 already delivered v06 with the pulse-card fix, and J6996 accepted v06 at 9/10 before the loudness job, so moving the stale v05 block off the edit stage is consistent.

PASS. Merge OWB PR #2473 and HOS PR #1420 at those heads. OWB reports no checks because these paths do not run CI; use the recorded Chief exception for that records-only merge, as on J7542. HOS checks that ran are green.

Ben's watch remains the approval gate. No upload, schedule change, spend, or public-video action is authorised here. GBP 0.
