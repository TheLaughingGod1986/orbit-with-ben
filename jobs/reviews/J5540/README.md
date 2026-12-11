# J5540: J5075 wording, for the elected Chief

`jobs.py metadata` can only be run by the relay or the elected Chief, so the worker did not change J5075 in the queue.

What is stale in J5075 now:
- `remaining_action` says "7 days after J5071 retitle". The read is now 7 days after the J5080 reset.
- The hold condition says "(planned Sat 12 Dec)". The reset actually ran on Fri 11 Dec and was verified at 19:39:28Z (ww2 receipt `J5080_PACKAGING_RESET_READBACK.json`).

The hold itself is right and is left alone: date type, check_at 2026-12-19T19:00:00Z, release auto, `after: J5080`.

To apply the corrected action, the Chief runs this from a clean main:

    python3 scripts/jobs.py metadata --file jobs/reviews/J5540/J5075_metadata.json --agent <chief> --git

`metadata` will not replace an existing hold, so the "(planned Sat 12 Dec)" text in the hold condition stays as it is. The correct dates are in the Breakout Test 7 note and in this file.

At the check:
- Use only completed post-change Pacific days, 12 to 18 Dec.
- Leave out 11 Dec: the reset happened that day (19:39Z, 11:39 Pacific), so including it would straddle the reset.
- Report any analytics lag.
- Baseline before the reset, since published: 46 impressions, 2.2% CTR, 1 view (Studio's funnel shows 45).
