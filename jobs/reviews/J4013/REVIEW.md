# J4013: independent review of Geminids dated Short v03. Verdict: FIX (not lockable yet)

- **Reviewer:** `macbook` (worker, MacBook Pro, 28 Nov 2026). This is a review-lane verdict. It is not a Chief PASS, not a script lock and not a packaging approval.
- **Inputs:** v03 `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v03.md` at PR #1432 head `20591a2a9` (not yet on main); `jobs/reviews/J4008/REVIEW.md` FIX 1–8; the J4012 Chief rulings, `jobs/reviews/J4012/REVIEW.md` on PR #1433 (branch `codex/j4012-geminids-rulings`, not merged yet); `studio/RULES.md`.
- **Media:** none heard or watched. **No clip is KEEP.**
- **Spend:** £0. No VO, build, YouTube, Buffer or Studio change.

## Verdict

**FIX.** v03 does J4008's FIX 1–8 correctly in text, and its word count and timing are right. Two things stop a lock today:

1. **The direct source read this job asks for was not done.** This MacBook run has no web access (WebSearch refused by the permission mode, the same as J4011's run). So JPL SBDB (`sstr=3200`, 6.25 km) and the JPL 22 Dec 2017 release have still not been read by anyone after J4008. Line 2 ("almost sixty football pitches wide") and description S3 ("about 6 km across") cannot be locked on a copied quote (AGENTS.md, "Quotes must be real"). **This part is parked for a worker with web.**
2. **v03 does not yet follow the J4012 rulings** (they landed after v03 was written). Text fixes A–C below.

Not a no-go: there is time before the **5 Dec 2026, 23:59 UTC** lock deadline (J4012 §3), if the source read and fixes A–C are done by then.

## 1. J4008 FIX 1–8 against v03

| Fix | v03 | Ruling |
|---|---|---|
| 1. Line 2 size | "almost sixty football pitches wide"; 6,250 ÷ 105 ≈ 59.5, 6,000 ÷ 105 ≈ 57.1 | Arithmetic OK. **Source not re-read (see Verdict 1).** |
| 2. Description S3 | "about 6 km across" | OK in text; same source hold as fix 1. |
| 3. Description S4 | Northern evening scoped; southern "only rises around midnight"; IMO "roughly 10–12 hours" named | OK. Matches the IMO quotes J4008 read (pp. 20–21). |
| 4. Length | 44 words, ≈17.7 s cut | **OK** (section 2). |
| 5. Shot 2 credit | `Arecibo Observatory/NASA/NSF`, PIA22185 | OK. |
| 6. Footage IDs | ESO `Geminidstimelapse4` (two stretches, 14.0 s apart), `7`, `8`, `10` | IDs named, return check OK (no return inside 10 s; clip 4 in 2 stretches). `10`'s page unread: J4014 must read it. Credit placement now ruled by J4012: **fix A**. |
| 7. IMO page label | printed pp. 20–21 = PDF pp. 20–21, quotes pasted | OK. |
| 8. Shot 7 asset | Replaced by real ESO footage (clip 4, later stretch) | OK. |

## 2. Words and timing, recounted

- Words by line: 6 / 10 / 7 / 9 / 12 = **44** (my own count, whitespace, "They're" as one word). Matches v03.
- Speech: 44 ÷ 2.7 = 16.30 s + four 0.2 s pauses = **17.10 s**; tail ≤0.6 s gives **≈17.70 s**. Inside the **16.0–19.0 s** gate (`studio/RULES.md`, Ben 19 Nov 2026). OK.
- Slow take (2.5 words/s): 17.60 + 0.80 + 0.60 = **19.00 s**, right on the gate edge. v03 already says shorten the tail first on a slow take; keep that as a lock condition.
- Answer start: 32 words before line 5 = 11.85 s + 0.80 s = **12.65 s**; 12.65 ÷ 17.70 = **71.5%**. At 2.5 words/s, 13.60 ÷ 19.00 = 71.6%. It falls under 70% only if the tail goes past about 0.98 s (12.65 ÷ 0.70 = 18.07 s). OK; the ≤0.6 s tail stays a lock condition. Measure on the VO take.
- Shot lengths: each ≤4 s (longest 3.9 s, shot 2); first cut at 2.4 s (rule 40, by 2.8 s). OK on paper.

## 3. Fixes needed to follow the J4012 rulings (exact file)

All in a new `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v04.md`; v01–v03 unchanged.

- **A. On-screen ESO credit (J4012 §2).** In §5, add the full, unshortened credit `ESO/Gianluca Lombardi (glphoto.it)` as a readable on-screen line **throughout every ESO segment** (0.0–2.4, 6.3–16.4 and 16.4–17.7 s, and across the loop seam), clear of the frame-0 caption, the `40–50 AN HOUR · DARK SKY` overlay, the meteors and the Shorts interface. Say it is a credit, not the teaching overlay. If it can't be read at phone size, that clip is out. v03's line "the ESO credit line here is a proposal only" goes.
- **B. Description credits (J4012 §2).** Add the exact ESO source URL of each clip used (`https://www.eso.org/public/videos/Geminidstimelapse4/`, `…7/`, `…8/`, `…10/`), the CC BY 4.0 link (`https://creativecommons.org/licenses/by/4.0/`), and a true line about the edits (e.g. "cropped to vertical and trimmed"). No implied endorsement.
- **C. Cohort and dates (J4012 §1 and §3).** §2 and the header: 1 Dec is a checkpoint, not the seven-day read; ISS is read after 2 Dec 11:30:07 UTC and the full first four after 3 Dec 11:30:39 UTC. Slot: Thu 10 Dec 11:30 UTC reserved as a one-off fifth Short, conditional; Tue 8 Dec only as the recorded alternative. Lock deadline: script lock **and** cleared footage by 5 Dec 23:59 UTC.

No change to the spoken lines is needed for A–C, so the 44-word count and the 71.5% share stand.

## 4. Still open after this review

1. **Direct source read (worker with web):** open `https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=3200&phys-par=1` and record the diameter, sigma and reference as read; find and record the URL of the JPL news release of 22 Dec 2017 on the Arecibo radar images of 3200 Phaethon and its size quote ("about 3.6 miles (6 kilometers)" per J4008). If both hold, line 2 and description S3 are KEEP; if not, line 2 changes and the count is redone.
2. **Fixes A–C** in v04 (script lane, no spend).
3. Then a short re-check of v04 (A–C and the source rows only) can rule KEEP for script lock.
4. J4014 footage review and J4015 packaging panel as already queued. VO and build are not released by this.

**If the source read and v04 are not done by 5 Dec 2026, 23:59 UTC, close J4005 no-go** (J4008 §4, J4012 §3). Don't publish late.
