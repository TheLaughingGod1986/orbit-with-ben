# J5957 — corroborating preparation check, 15 December 2026

Worker: `macbook`. The reassigned original brief was still the option-1 prep
brief; live inspection found the existing owner-authored PR #2010 and its later
J5958 repair ruling. That existing work is preserved. This adds corroborating
source-window samples only, not another candidate or repair scope.

Before discovering the existing PR, a separate local v04 adaptation reproduced
its exact declaration digest `dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef`
and cut digest `39c3eb4b6720ec4e83f7245acdd1751ae3c6d4f2399b2fa2e2f889de39d86040`.
It removed only R02b, extended R03 to 4.70–9.30 s / 138 frames, compared all other
row objects and caption chunks equal to v03, verified locked input hashes,
passed synthetic source_preflight (cut 7) and found zero reuse failures.
R01/R08 overlay/grain MAEs were 4.9352, 6.2298, 0.1756 and 0.3169 (limit 8).
That duplicate adaptation is preserved locally in a named stash; it is not
published alongside the existing prep-only implementation.

`SOURCE_WINDOW_SPOTCHECK_macbook.json` records first/middle/last source-frame
samples, using the exact crop/composite recipes before final captions and grain.
It agrees with this PR's stronger every-frame evidence: original R02 fails;
R03 clears the absolute floor from its new 4.70 s start. Unchanged thresholds
are std 13.44 and edge 0.0259; both must be below their floors to fail.

| Row | First std / edge | Middle std / edge | Last std / edge | Failed samples |
|---|---|---|---|---:|
| R01 | 18.63 / .0026 | 16.75 / .0020 | 17.21 / .0021 | 0 |
| R02 | 6.95 / .0025 | 7.06 / .0034 | 7.01 / .0039 | 3 |
| R03 | 13.70 / .0222 | 22.06 / .0358 | 27.04 / .0513 | 0 |
| R04 | 28.32 / .0098 | 28.16 / .0106 | 28.06 / .0104 | 0 |
| R05 | 30.86 / .0177 | 30.36 / .0195 | 29.99 / .0195 | 0 |
| R06 | 60.73 / .2751 | 60.15 / .2790 | 59.60 / .2805 | 0 |
| R07 | 44.38 / .6641 | 45.01 / .6767 | 45.07 / .6738 | 0 |
| R08 | 17.97 / .0034 | 18.10 / .0029 | 18.63 / .0027 | 0 |

The 15 existing scratch-guard tests and 13 email/private-network tests passed.
A first email test invocation lacked `PYTHONPATH=scripts`; the corrected run
passed. One endpoint probe used rounded time seeking and returned no last
frame; exact decoded frame-index selection fixed the sampling invocation.
The pre-existing scratch directory was refused; successful bounded prep used
fresh exclusive local scratch. No extra replacement source windows were
investigated, so the prior exhausted three-window budget is not reset.

No production master, NAS write, registry change, spend, YouTube operation,
Short PASS or sound/motion review occurred. The candidate remains rejected;
the Chief must choose the next bounded repair on the existing failed evidence.
