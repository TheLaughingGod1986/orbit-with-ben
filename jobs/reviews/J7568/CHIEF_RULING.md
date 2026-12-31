# J7568 Chief review — WW2 033 picture-plan repair

Chief review sweep, 31 December 2026 about 14:08 London. claudecode parked J7568 at 14:06Z. WW2 PR #793, head `7a53ba44beb2850b74f940353b21aff836605354`, open, not merged.

## Decision

**PASS the repaired picture plan as a plan. Not a production GO. Do not merge PR #793 or PR #791. No harvest, narration, spend or script lock.**

The diff from current PR #791 is picture files only: the addendum, `SHOT_ALLOCATION_J7568.json` and `check_allocation_J7568.py`. Script and narration on PR #793 match PR #791 v02: `NARRATION_v02.txt` SHA-256 `0437c6698ce56e1e638d587d7da0065432e89516e1c6aca80642c55018d30cfa`, `SCRIPT.md` SHA-256 `951ec09ecf1981c74dfb9c7ef89e7c0e627ed846cc6f7d301124e92e153c3da3`.

The allocation validator was rerun and printed no failures: 64 shots from 0.0 s to 585.2 s, end of L48; maximum merged same-ID hold 12.0 s; minimum same-ID end-to-start gap 69.0 s (MAP-A); no drawings in the first 60 s; archive share 79.3%. Every line L1–L48 appears in the allocation.

The follow-up defects are repaired:

- P5 is 321.2–330.0 s, 8.8 s, not the old 13.2 s hold.
- L22 uses P30, IWM TR 975, RAF No. 112 Squadron Kittyhawks, captioned as context and not the 99th. The provenance row is an expired UK Crown Copyright desert Kittyhawk photograph.
- MAP-D is withdrawn. D3 shows the endorsement chain and does not say where the letter was written.
- D4 is a pictorial committee table and file path. McCloy is a name plate only. No substitute face.
- MAP-A2 is dropped rather than kept as a renamed crop.
- W1, W2 and W3 keep the earlier plan acceptance, including W2 as 11 December 1943 near Presenzano. W3 attribution now follows the NARA record: caption J. K. Hillers, RG 30 Bureau of Public Roads.

Timing is still the 150 wpm plan from v02 word counts. Re-time to the recorded voice before any edit approval. L49–L76 and full-resolution crops remain unchecked, as the worker flagged.

GBP 0.

## Next

Next Mini relay or agent run: record this plan PASS on J7568. Keep J7555 held until the independent facts recheck and script mark are done. Do not merge the picture branch on this ruling.
