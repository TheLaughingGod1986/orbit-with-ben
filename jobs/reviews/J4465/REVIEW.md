# J4465 implementation and queue audit

Social watch approvals carry their own destination from the watch entry through the ask card, approval record and delivery job. Social delivery needs a caption and disclosure (not YouTube title/thumbnail/tags) and never allocates a YouTube cadence slot.

## Chief FIX on c4e481582 (codex, 2 Dec 2026 19:02Z), answered

- The recursive lookup is gone. `listing_package.record_destination` reads one record only. Its explicit `destination`, `deliverTo` or `socialOnly` (including `youtube`) beats its wording.
- `entry_destination` resolves the selected watch entry. The job's brief counts only when it can't be about another cut: one entry, or no entry says anything. A sibling's destination is never inherited.
- `jobs.do_approved` uses the selected entry. The entry's own word beats what a caller inferred. Unstated stays unstated in watch entries; YouTube is still the default at delivery.
- `approved_destination` resolves older approvals from the matching cut only (same file/version, or `askId`).
- A card shared by two cuts drops the earlier cut's destination. A re-link keeps a destination already recorded for the same card (J4462's correction).
- Legacy wording: negated text ("not social-only") and YouTube cuts that Buffer mirrors stay YouTube.
- A social clip no longer picks up its film's YouTube Short package.
- New `jobs.py awaits --destination`, `--caption-file`, `--disclosure-file`: until now no flag could record these. The 12 h alert says "a Buffer job" for a social cut.

## Audit (read-only, live queue, 2 Dec 2026)

195 watch entries and approval records (14 live approval-linked jobs) resolved with the new code. Exact matches: J4417 (the source watch, done) and J4462 (open, already corrected, after J4455). No other live delivery job has the error. Neither record, nor any hold, was changed.

## Known limit for the Chief

With no caption/disclosure recorded, a social approval waits ("Needs social caption, social disclosure") and the 12 h alert raises it. It does not queue a caption-writing job, so nothing can post without that evidence.

Queue/JOBS changes are dropped from this branch (main's files are used unchanged). Nothing posted, uploaded or scheduled; zero spend. Chief review and merge remain outstanding.

Validation (amended head): listing/delivery 39, board OK handoff 14, jobs 73, answered ask 9, prelaunch board 5, all pass; tracker suite passes (1 skipped).
