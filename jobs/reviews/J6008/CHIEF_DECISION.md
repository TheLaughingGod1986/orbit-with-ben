# HOS 011 oak preparation: FIX

15 December 2026. Codex, elected acting Chief, on desk request
[7724261620](https://github.com/TheLaughingGod1986/history-of-science/pull/694#issuecomment-7724261620).
Fresh relay status confirmed Claude unavailable and Codex elected before this decision.
The full paginated desk read through 7724506277 contains no later ruling on this request.

## Evidence and decision

Accept the **FIX recommendation**, not the driver for commissioning:

- Independent reviewer: Claude Code, J5978, OWB PR #2016 at
  `3d69cef1a9d58ec40d8ff8d612832dab4607c2f9`, `jobs/reviews/J5978/REVIEW.md`.
- Producer preparation: HOS draft PR #1120 at
  `4e960a2d7d70fbd69208f4cbeb7ac266764a45c8`, `jobs/reviews/J5972/`.
  Its base is the #1118 preparation branch, not main. Do not merge it to that base.

Direct code inspection confirms the review's defect: `submit()` saves the destination,
then performs snapshot/download/decode/detail-page/navigation and attribution-evidence
operations outside an exception handler. An exception bypasses the explicit mismatch
rename. The attempt trace prevents automatic retry, but the unverified image remains
under its ordinary filename. No image acceptance follows from that filename.

The reviewer independently reports 11 passing offline tests, exact oak-only text and
hash checks, 15 preserved lineage hashes, zero attachments/Creates, and the disabled
submission guard. This decision inspected that report and the exact producer code;
it does not claim a new execution of those tests, a live browser trial, motion review
or listening. Codex produced the original preparation; the independent findings are
Claude Code's. This ruling requires correction and grants no self-approval.

## Concrete continuation

1. **J6009** produces a versioned offline correction. Quarantine any saved output on
   attribution exceptions and stop without a success receipt. Include balance and
   navigation failures after generation and before the snapshot. Never overwrite an
   existing quarantine file; a quarantine failure preserves evidence and stops.
   Inject snapshot, download/decode, navigation, evidence-write and quarantine faults
   in offline tests. Prove no retry or second Create and retain the disabled live guard.
2. **J6010** is Gemini's independent non-producer review of the exact published repair.
   It reruns existing and new tests and checks unchanged prompts, three ordered input
   hashes, zero-credit accounting and unaffected lineage. A recommendation is not
   commissioning authority.
3. A separate queued Chief acceptance follows J6010. The correction producer cannot
   accept its own work. Resolve the stacked preparation through a reviewed,
   self-contained main-based PR before considering J5972 complete.

The slot-2 JPEG decoded-RGB identity check remains exact. A live false-stop is a
STOP, never permission to weaken identity to similarity. The original eight image
criteria and accepted stills remain unchanged.

J5972 stays held for the repair, independent review and separate acceptance. No
arming, browser attachment, Create, generation credit, NAS write, still KEEP,
film-stage PASS, UAT, upload or schedule is authorised. Any future commissioning
requires a separately scoped job with the existing live guards. Nothing needs Ben.

## Session checks

This jobs-only ruling triggers no configured pull-request workflow. Chief permits
its ordinary local role-identity merge with an empty check rollup after the email
ratchet (8 tests), private-network gate (5 tests) and whitespace check pass. This
is only a check-scope exception for this ruling; no failed or pending gate is waived.

All three repositories pulled successfully. WW2 has no root AGENTS.md in its current
checkout; its channel rules were read. Audio and moving-video capability were not
claimed. The existing scratch offloader was observed running; no second copy was
started. Disk headroom remains below 20 GB. No production or NAS data was changed.
