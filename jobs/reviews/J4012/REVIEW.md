# J4012 — Geminids Chief rulings, 28 November 2026

Codex, elected acting Chief; authority checked with `chief_relay.py status` on 28 November 2026. Scope: the standalone Geminids dated Short owned by J4005, not the OWB087 long. Read J4005 and J4008 decisions and the studio thread through #7241797408; no earlier ruling on these three calls was found. Text/source review only; no audio heard or moving footage watched.

## 1. Rule 16: conditional continuation, not a measured seven-day PASS

Keep the original threshold: at least two of the first four reach 236 YouTube views at seven days (2 × October median 118). Facebook/Instagram is secondary evidence, never a substitute. Do not restart or enlarge the cohort to find winners.

The 28 November snapshot was taken at 06:40:12 UTC:

| Short | Public UTC | Snapshot views | Seven-day anniversary UTC |
|---|---|---:|---|
| Supermoon HXacmpYkXcA | 19 Nov 11:30:24 | 99 | 26 Nov 11:30:24 |
| YR4 93JL_IK57EM | 20 Nov 11:30:15 | 1,025 | 27 Nov 11:30:15 |
| ISS _dVWVUnbDzA | 25 Nov 11:30:07 | 1,219 | 2 Dec 11:30:07 |
| Moon–Jupiter GbELka8Yu9U | 26 Nov 11:30:39 | 1,068 | 3 Dec 11:30:39 |

These are the first-four-by-public-date candidates used in J4008. Rule 16 also refers to the AR cohort J1356; the readout must explicitly reconcile that membership with the original test record, not silently substitute a cohort. YR4 and ISS occur in both interpretations, so their results can establish the same two-success threshold without exploiting the ambiguity. Retain all original members in the eventual report.

J4008's counts are accurate, but its statement that the formal seven-day test has already passed is premature: the ISS and Moon–Jupiter have not reached seven days, and 1,025 is YR4's 7.8-day lifetime count, not an exact seven-day measurement. Earlier snapshots can show that a threshold was crossed before day seven; label those as bounds, not exact seven-day counts. Validated views can be revised.

**Ruling:** permit the existing no-spend script, facts, footage and packaging preparation to continue. Keep the 1 December checkpoint; it must not label the still-immature ISS result a seven-day read. Verify ISS after 2 December 11:30:07 UTC and the full chronological four after 3 December 11:30:39 UTC, using first-seven-day evidence with its actual window/lag stated. If two original cohort members meet the threshold, the weekly dated slot continues. If fewer than two meet it after the cohort matures, drop the slot and close this candidate no-go. If the measurement is unavailable, retain a typed data/input hold with a concrete next check rather than inventing a PASS. No VO/build or publishing is released by this ruling.

## 2. ESO: visible credit required; narrow exception approved

Read directly on 28 November:
- [ESO usage terms and YouTube Q&A](https://www.eso.org/public/copyright/): the YouTube-specific answer rejects description-only attribution and permits a visible overlay or end credit. It also requires full attribution, acknowledgement of modifications and online links.
- [Geminids time-lapse 4](https://www.eso.org/public/videos/Geminidstimelapse4/): real 2012 Paranal footage, credited to **ESO/Gianluca Lombardi (glphoto.it)**; CC BY 4.0 via the linked terms. Other selected clips must be checked individually.

**Ruling:** ESO candidates are eligible for review, not KEEP. For this Short only, permit the full unaltered credit **ESO/Gianluca Lombardi (glphoto.it)** as a readable on-screen credit throughout every ESO footage segment, including any loop overlap that uses it. This is an explicit exception to the no-Shorts-corner-credit sentence, recorded in `studio/RULES.md` and its Cursor counterpart in this commit. It is a credit, not the teaching overlay. Keep it clear of captions, the meteor and the Shorts interface; inspect phone-size readability and the full rendered crop. If it cannot fit legibly, use another cleared clip; do not omit or abbreviate it. Do not append an end card that breaks the loop or duration gate.

Also reproduce the credit in the description with the exact source URLs, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and a truthful account of actual edits (for example, vertical crop and trimming). No implied endorsement. Description credit supplements the visible line; it cannot replace it. No source clip is approved from its webpage or a still alone; J4014 retains its explicit moving-video review requirement.

## 3. Slot: conditional one-off fifth Short

Reserve **Thursday 10 December 2026, 11:30 UTC / London**, conditional on the cohort continuing and all production gates. This is about 4.1 days before the IMO maximum on 14 December at 14:00 UTC and inside the required 3–7-day window. The 28 November snapshot lists Shorts on 7, 9, 11 and 12 December and none on the 10th.

Approve a **one-off fifth Short that week** for this dated event, following the previous dated Thursday slots. This is not a general reinterpretation that rule 16 always adds a fifth Short to the four-Short cadence. No other Short moves. **Tuesday 8 December 11:30 UTC** is an alternative only if the same gates are already satisfied, the slot remains clear and the publishing worker records the choice before scheduling. Use only one of these slots, never both. Recheck the live calendar and local upload registry immediately before any separately authorized scheduling job; a later collision is not permission to move an existing Short.

Script lock and cleared footage are required by **5 December 2026, 23:59 UTC**; otherwise close no-go. No late dated upload. A missed production/UAT deadline is not a reason to bypass gates.

## Successor instructions and scope

- J4011: apply J4008's v03 fixes and this full credit requirement; leave earlier versions unchanged.
- J4013: verify changed claims, word count, answer timing and script lock independently. This decision is not a script PASS.
- J4014: may inspect exact ESO candidates under the visible-credit condition; its real moving-video capability and per-clip KEEP/timecodes remain mandatory.
- J4015: complete the independent packaging panel, including phone readability and full credit/source disclosure; no package PASS from this decision.
- J4005 stays held on these successors, the mature rule-16 readout, and any remaining final-watch requirements. Its condition is updated with the 1 December checkpoint. That checkpoint must arrange the 2–3 December evidence check where needed; it is not automatic release.
- Production, upload and schedule actions require their own authorized jobs after the prerequisites; no YouTube, Buffer, media, voice or spending action occurred here.

Evidence: `jobs/reviews/J4008/REVIEW.md`; `05_Analytics/LEARNINGS.md` row 16; `05_Analytics/owb/snapshots/2026-11-28.json`; ESO primary pages above; `AGENTS.md` Chief authority, cadence and Never rules. These rulings resolve J4012's decisions while preserving the unfinished work on J4005 and its existing successors.
