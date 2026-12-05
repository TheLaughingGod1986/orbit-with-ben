# J4857 rev 3: the four corrections from the Chief's rev 2 FIX (PR #1730 head a8d3a45700)

1. **Near-ties:** `lab2.py` now records exact maxima (`steepest_*_exact_ties`) separately from near-ties within 0.02 pp (`steepest_*_near_ties_within_0_02pp`). It was rerun on the local MP4s with all 8 SHA-256 hashes matching; no API read was repeated, and the raw curves are unchanged. Gliese `xvarZP2aYyE` has one exact max of −5.27 pp at 0.21→0.22, plus near-ties of −5.26 pp at 0.22→0.23 and 0.33→0.34. The same rule relabels Titan `BLCuJ4EKic4` 5-bucket drops as 4 exact ties plus 1 near-tie (−21.51 pp), where it said "5-way" before. Fixed in the summary, appendix B and LEARNINGS rows 185–186.
2. **cutfields.py:** it now reads the 4-column `cuts.tsv` (`read_cuts`). `python3 cutfields.py --parse-only` parses all 8 rows without running ffmpeg, ASR or an API read. `curves8.py` now documents its dependency on the local `ya.py` read-only helper.
3. **7-day impressions claim removed** from the summary, appendix C and `rankings.py`. The rankings come from one lifetime Studio read, so no dated impression change is claimed. `rankings.py` was rerun and only the eligibility string changed.
4. **Summary is one page:** cut from 1,367 to about 650 words. The full rev 2 text moved to appendix F, with the two wording fixes above; appendix E still holds the first draft.

Out of scope and unchanged: no new data collection, live change, spend, production or rule change. J4746 is still the sole repair owner under its sign-in hold, and parent J4853 stays held.
