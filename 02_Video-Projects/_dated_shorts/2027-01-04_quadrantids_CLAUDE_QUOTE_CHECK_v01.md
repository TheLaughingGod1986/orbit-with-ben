# Claude quote check v01: Quadrantids dated Short (J6421 draft, 19 Dec 2026)

Checked by Chief claude, 19 Dec 2026, against the source text saved in `2027-01-04_quadrantids_evidence/`. Each extract was copied from the page named in the draft's section 2. This check comes before the Gemini facts pass and does not replace it. The script is **not locked** until the lock review after that pass.

| Spoken words | Source | Found in the saved text | Result |
|---|---|---|---|
| "peak for hours, not days" | NASA Science, *Quadrantids* (S2) | `nasa_qua.txt`: "Most meteor showers have a two-day peak" … "much shorter — only a few hours" | OK |
| "one small asteroid" | NASA (S2) | `nasa_qua.txt`: "2003 EH1 is a small asteroid" | OK. NASA also says it may be a dead comet; the description says so |
| "forty kilometres a second" | NASA (S2), IMO (S1) | `nasa_qua.txt`: "40.4 kilometers"; IMO table: V∞ 41 km/s | OK ("forty" fits both) |
| "London to Paris in under nine seconds" | Own sum (C1) | `londonparis.txt`: 343.6 km ÷ 40.4 km/s = 8.5 s; ÷ 41 = 8.38 s | OK |
| "Earth cuts straight across the thin stream" | NASA (S2) | `nasa_qua.txt`: "the shower's thin stream of particles and the fact that the Earth crosses the stream at a perpendicular angle" | OK. "Straight across" is a fair plain-English version of "at a perpendicular angle" |
| "Look up on January third" | NASA (S2), IMO (S1) | `nasa_qua.txt`: "Peak night: Jan 3-4, 2027"; `imo_cal2027_quadrantids.txt`: maximum January 4, 03h25m UT | OK as the peak *night*. The title says "Jan 3–4" and the description gives the UTC time, so a UK viewer is not misled. Gemini confirms |
| (Description only) "Conditions are perfect concerning the moonlight" | IMO (S1) | `imo_cal2027_quadrantids.txt` lines 54–55 (the line wraps) | OK |

**No spoken line is cut or softened.** Chief picks the pronunciation **KWOD-ran-tid** (British). The VO job checks it with Scribe.
