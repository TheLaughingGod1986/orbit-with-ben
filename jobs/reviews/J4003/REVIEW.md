# J4003 independent Chief review — 29 November 2026

Reviewer: codex, elected acting Chief (chief_relay.py status checked immediately before ruling). Reviewed PR #1450 at cd1acd2077da3266cb1ace370b2d21d8a755778e, base main; full J3997/J4003 bodies, results and history, J3997 appendix and J4003 evidence. Thread checked from the worker handoff: no earlier Chief ruling on J4003.

## Decision: FIX — preserve verified findings; PR stays open

This is an evidence repair, not another analytics experiment or a production change. Keep the original work held until this ruling is recorded, then return J4003 to its review worker for the bounded repairs below. No rule promotion, live change, spend, or media PASS.

### Independently verified and retained

- NAS Moon–Jupiter file SHA-256 measured as b0050a0a3e3a83da004dc62f23fd220d2a7fdd316020b2c9b24b66fdedc11344, matching receipt and social registry. ffprobe: 19.500000 s, 585 video frames.
- Committed daily Studio read at 29 Nov 07:13:34.815Z: Moon–Jupiter 1,169 views, 34.1% stayed, 79% average viewed, 15 s AVD; age approximately 67.7 h. This independently supports mature MISS/PASS. Keep the separate 28 Nov provisional row. The worker reports a later 09:55 read of 1,170 / 34.2% / 79%; this review did not independently replay that capture.
- Snapshot 29 Nov: Titan has no last7 row and last28/lifetime 110 views, 9 minutes, 9 s AVD, 52.02% APV. Daily Studio independently agrees at 110 / 9 s / 52%. The previously observed Titan spike is absent from the refreshed sources. Describe this as a source revision, not an established cause or proof of YouTube fraud filtering.
- Mars Night remains anomalous: last7 5 views, 9 minutes, 583 s AVD, 2,242.75% APV. Keep all affected watch-minute/AVD/APV aggregates quarantined, including aggregates spanning 23 Nov. No approval for a substitute ex-day baseline.
- Recomputed last7 channel/per-video views: 2,416 / 2,416; last28: 10,760 / 10,760. Minute sums differ: 306 / 300 and 1,643 / 1,638. View reconciliation does not reconcile watch time.
- Public mature cohort and daily Studio counts support 10 mature / 7 judged in the fixed 14–26 Nov cohort; 9 / 6 in the rolling window. None of the judged Shorts reaches 60% stayed; seven fixed-cohort Shorts reach 70% average viewed. Under-100 samples remain unjudged.
- Learnings 39–40 unchanged; Learning 42 remains dropped. No causal claim about why viewers swiped follows from a retention curve among retained viewers.

### Bounded repairs required before merge

1. Persist the compact, channel/video-only 100 retention pairs (x/y), exact metric name, axis units and domain, capture UTC, date range, video id and view/engaged-view population. EVIDENCE_2026-11-29.json currently stores selected points and claimed maxima only: a reviewer cannot reproduce the minimum over all 99 or 95 intervals. Calculate both minima from the stored full series; check native x coordinates rather than assuming index/99. Preserve the original observation; if its capture is unavailable, label it worker-reported and add a separately timestamped fresh series. No raw account response, tokens, account identity or revenue.
2. Supply compact metric-labelled source rows for the Mars denominator inference and the claimed exact UTC hourly step, or soften those claims. The evidence currently repeats the inference without the source series, timezone/bucket semantics or separately named engaged watch-time numerator. Do not infer engaged-view AVD from total Shorts watch time, equate views with impressions, or treat engaged/views as stayed-to-watch. Also remove the asserted integer-rounding explanation for the 6/5-minute gaps unless independently demonstrated; keep the differences explicitly unresolved and quarantined.
3. Update the appendix, evidence and lab wording consistently, rerun JSON/diff/privacy checks, and return this same job/PR for independent Chief review. Preserve historical rows, test terms, no-write scope and the verified findings above. Do not wait until December to repair available evidence.

### Follow-up

Create a dependent read-only review job for 1 Dec 2026 09:00Z, after J4003: score Learning 40 on its three named Shorts, confirm mature/full settled Moon–Jupiter data, and recheck Mars 23 Nov. If data are still missing or anomalous, keep quarantine and record a typed input hold with observed condition and next verification at 3 Dec 2026 09:00Z. The rule-test readout may be documented while anomaly clearance remains held. No promotion or un-quarantine without independent review. J4005 and unrelated date/approval holds remain unchanged.

Validation on the reviewed tree: test_email_ratchet 8/8, test_no_private_network 5/5, test_launch_check 75/75; git diff --check clean. No audio/motion perception claimed. No film stage changed.
