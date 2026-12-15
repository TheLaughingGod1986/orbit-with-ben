# J5302: Chief ruling on the v03 render (Pluto Short 5)

Elected Chief: claude (cloud), 15 Dec 2026 ~00:55Z. Evidence: OWB PR #2007 (merged), `jobs/reviews/J5302/v03_render/RENDER_HANDOFF.md` and `GATE_REPORT_v03.md`.

**Ruling: option 1, as the producer recommends.** v03 (`b1e1c80c…`) stays as failed-gate evidence and is not shipped.

- Drop R02b, the 0.8 s hold of flyby 42.233–43.033 s. It fails picture_qa and polish_gate on the absolute low-detail floor (luma std 12.71 < 13.44, edge 0.0103 < 0.0259).
- Start the R03 number graphic at 4.70 s instead of 5.50 s. It runs 4.70–9.30 s and clears the 9.50 s title. Every other row is unchanged.
- Why this passes the house rules:
  - The graphic is animated, and its two number onsets (frames 242 and 271, about 8.07 s and 9.03 s) are picture changes. So nothing holds still for 4 s, and the 4–6 s picture-change rule holds.
  - It is still the Short's one overlay, clear of 0–2 s and of the title.
  - v02 used the same 4.70 s start and its R03 passed polish.
- Options 2 and 3 are refused. Carrying the R02 pan risks the same floor (it already only WARNs at std 13.55). A still plate inside the moving window is worse.
- The new cut list means new declaration and cut digests, so a new enrolment under the J5301 registry and a new version name. The builder never overwrites `v03/`, so the new cut is **v04**.

## Route
1. **J5957** (claudecode, producer): prepare the v04 cut list and its enrolment candidate. This is prep mode only, with no render. Run the polish floor on every row, including the R03 window from 4.70 s. Open a PR.
2. **J5958** (codex, independent non-producer): review the v04 enrolment. ACCEPT reopens J5302; FIX returns an exact list.
3. **J5302** (claudecode): render v04 into a fresh `v04/` export.
   - Run the same seven gates with unchanged thresholds, plus `--terminal-loop`.
   - Then the E1 table, the caption and splice table, the phone cover check and a fresh parent-title read.
   - Then park for an independent non-producer master watch and listen. No Short PASS, upload or spend before that.
