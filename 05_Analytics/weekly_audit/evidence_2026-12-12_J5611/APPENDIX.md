# Appendix to OWB_2026-12-12.md (rev 2, J5620)

Rev 1 text is kept verbatim in `APPENDIX_rev1_superseded.md` (superseded where rev 2 differs). Home, NAS and scratch paths in scripts were replaced by `<OWB>`, `<NAS>`, `<scratch>`.

## A. Retention, curves6_2026-12-12.json (YTA audienceWatchRatio, 1 Oct–11 Dec, requested 17:58:37Z)

| Short | Body drop (≤95% length) | Full-curve max |
|---|---|---|
| `71tXqugE-AI` Roman | 4.19–4.37 s, −8.24 pp | not re-read in rev 2 |
| `5qw8oW5Pwpc` magnetic | 4.95–5.28 s, −4.74 pp | 32.01–32.34 s, −7.11 pp (Chief figure) |
| `BTuL_QBbEgY` | 4.16–4.39 s, −7.09 pp | not re-read in rev 2 |
| `fpc_Z3RkN_U` Pluto | 4.28–4.52 s, −7.75 pp | not re-read in rev 2 |
| `lsOCcIYCud0` night sky | 4.16–4.39 s, −4.44 pp | 22.176–22.407 s, −11.57 pp (Chief figure) |
| `8A81QH9kNAA` Geminids | no curve | no curve |

## B. Cut fields per row: status

All rev 1 cut times are scdet threshold 10 (`fields.py`): detector candidates, estimates only. RMS onset is mixed audio. Rev 2 has not yet matched the cut lists by SHA:
- **lsOC v07:** the nearest list, `cuts_v05.json`, has cut 1 at 2.47 s. The detector said 10.3 s. Unresolved until a v07 cut list or receipt is matched.
- **BTuL v07:** only `cuts_v04/v05.json` exist.
- **magnetic v02:** NAS has only v01 cuts, words and gate.
- **Roman:** `assembly_j3331_v01/cuts.json`.
- **Pluto:** NAS `cuts_v01.json`.
- **Geminids:** `j4049_build/cuts_s*.json`.

Frame-0 source, first word, first cut, longest hold, payoff and loop: **UNKNOWN pending a SHA match** for every row. Remaining work for J5620.

## C. Competitor provenance

`fetch.sh` (yt-dlp, public channel pages, `--playlist-end 25`, uploads ≥ 12 Nov) wrote TSVs, logs and thumbnails to a scratch folder outside this evidence folder. Those raw responses are **not** checked in. Rev 1's "every raw response is in the evidence folder" is withdrawn for competitors.

## D. Learning 51 comparators: TODO (J5620)

Each named comparator still needs:
- publication date
- measurement window
- Studio views
- feed/search split

The comparators are `5qw8oW5Pwpc`, `2YiV_zDgLJg`, `_dVWVUnbDzA`, `MScK2CK2ZFg`, `71tXqugE-AI`, plus the six question openers. Not yet filled.

## E. Prospective design: TODO (J5620)

Candidates must be 2–4 named, genuinely unbuilt eligible Shorts. If none qualify, name the exact production dependency.

The design will set:
- comparator
- 48 h and 7 d settled metrics
- floors: at least 100 Studio views and at least 50% feed
- decision criterion
- confounders: topic, length, timing, packaging

It must not touch locked, scheduled or UAT-approved cuts.
