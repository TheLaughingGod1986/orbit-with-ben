# J4008: independent review of Geminids dated Short v02. Verdict: FIX (narrow)

- **Reviewer:** `claudecode` (worker, Mac mini, 28 Nov 2026). This is an independent review-lane verdict. It is not a Chief PASS, not a slot lock and not a packaging approval.
- **Inputs:** J4005 Chief FIX (`jobs/reviews/J4005/REVIEW.md`, local review commit `0c805917d5`); draft v02 `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v02.md` (commit `4e6251b189`); Gemini facts `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v02_GEMINI_FACTS.md` (commit `e92a95f115`); `AGENTS.md`; `studio/RULES.md`; `05_Analytics/LEARNINGS.md` row 16; snapshot `05_Analytics/owb/snapshots/2026-11-28.json`.
- **Media:** text and source inspection only. No audio heard and no motion watched. **No clip is KEEP.**
- **Spend:** £0. No VO, build, YouTube, Buffer or Studio change.

## Verdict

**FIX.** v02 fixed every J4005 point it could fix in text. One spoken figure must change, the length must come under the current gate, two description sentences need correcting, and two credit/asset lines need fixing. Footage is still the blocker: a real-camera candidate pool now exists (ESO), but it needs a Chief ruling on credit placement and a moving-video review before any shot is KEEP. The script cannot be locked for VO until items 1–4 below are done. **Not a no-go:** the cohort and the slot are both valid (sections 3 and 4).

## 1. Facts I checked myself (direct quotes, read 28 Nov 2026)

| Claim | Source | Quote I read | Result |
|---|---|---|---|
| Parent is an asteroid | NASA Science, *Geminids* | "Unlike most meteor showers which originate from comets, the Geminids originate from an asteroid: 3200 Phaethon." | OK |
| 120/hour only in perfect conditions | same | "During its peak, 120 Geminid meteors can be seen per hour under perfect conditions." | OK (line 4 keeps "Perfect skies") |
| 40–50/hour dark-sky answer | same, Fast Facts | "Observed Under Dark Skies Expect 40 to 50 meteors per hour" | OK (line 5 and overlay) |
| Peak night | same, Fast Facts | "Active Dec. 4 to Dec. 17, 2026 (Peak Dec. 13-14)" | OK |
| 35 km/s is meteor speed | same, Fast Facts | "Meteor Velocity 22 miles (35 kilometers) per second" | OK: removed from all copy |
| Phaethon size | same | "its diameter measures only 3.17 miles (5.10 kilometers) across." | **Superseded, see FIX 1** |
| Phaethon size (radar) | JPL SBDB API `sstr=3200&phys-par=1` | diameter `6.25`, sigma `0.15`, ref "Taylor et al, Arecibo Radar Observations of near-Earth asteroid (3200) Phaethon…" | Newer, and from the radar images used in shot 2 |
| Radar image credit | NASA Science page caption | "Credit: Arecibo Observatory/NASA/NSF" | **v02's credit line is wrong, see FIX 5** |
| Southern hemisphere | NASA page | "starts around 9 or 10 p.m." / "a nearly 24-hour broad maximum" | context for FIX 3 |
| IMO maximum | IMO *2026 Meteor Shower Calendar*, PDF p. 20 (read with PDFKit) | "Active: December 4–20; Maximum: December 14, 14h UT (λ⊙ = 262.2°); ZHR = 150;" and "broad moon-free maximum on December 14 centred at 14h UT." | OK; no clock time in public copy |
| IMO peak window and plateau | same, PDF p. 21 | "2026 December 13, 21h to December 14, 18h UT" and "ZHR of 100 and more over roughly 10–12 hours." | **FIX 3** (description says "lasts most of the 14th") |
| IMO southern hemisphere | same, PDF p. 20 | "southern hemisphere, the radiant appears only around local midnight or so." | **FIX 3** |
| IMO Moon | same, PDF p. 1 | "moon-free nights for the peaks of the Perseids and the Geminids." | OK |
| ESO footage licence | eso.org/public/copyright | "licensed under a Creative Commons Attribution 4.0 International License … provided the credit is clear and visible" and "The credit should not be hidden or disassociated from the image footage." | **Needs a Chief ruling, see FIX 6** |
| ESO clip identity | eso.org/public/videos/Geminidstimelapse4 | "On 14–16 December 2012 the Geminids meteor shower made a spectacular appearance over ESO's Paranal Observatory." "Credit: ESO/Gianluca Lombardi (glphoto.it)" "Duration: 17 s" | Real-camera time-lapse; candidate only |

The IMO page label: printed pp. 20–21 are 1-indexed PDF pp. 20–21 (Gemini is right; v02's "PDF pp. 19–20" is a 0-index slip). The Moon line ("thin crescent that sets early") rests on Gemini's timeanddate moonsets (London 20:02 GMT, New York 20:42 EST, Los Angeles 21:00 PST on 13 Dec). I accept it for the description. It is not spoken.

## 2. Each J4005 point against v02

| J4005 point | v02 | Ruling |
|---|---|---|
| 1. Words and timing | 50 words (9+10+7+9+12+3); I recounted 50. Estimated 18.5 s of speech + pauses ≈ 19.8 s. | **FIX 4.** The current gate is **16.0–19.0 s** (`studio/RULES.md`, "Shorts duration gate warns outside 16.0–19.0 s (Ben, 19 Nov 2026)"). v02 cites the old 22–27 s band, which is stale. 19.8 s would WARN. |
| 1. Opening timing | "Geminids" is word 3, ≈1.1 s | OK on estimate. Measure at VO. |
| 1. Loop tail, shot length | Final shot 17.8–19.8 s; tail ≤1.5 s after "up"; every shot ≤4 s | OK on the plan. Measure at build. |
| 2. 35 km/s | Removed | OK |
| 2. Rate qualifier | 120 = perfect skies; 40–50 = dark site | OK |
| 2. Viewing night / Moon | "the night of the thirteenth"; no Moon promise in VO or cover | OK |
| 3. IMO maximum | Primary IMO used; no clock time | OK; fix page label (FIX 7) |
| 4. Footage | SVS 20271 removed; one overlay; source diagrams dropped | Overlay and diagrams OK. **Footage still open (FIX 6). Shot 7 asset unnamed (FIX 8).** |
| 5. Title, hook, answer | Title "How Many Geminids Can You See on December 13?" (45 chars); hook "How many Geminids can you really see this December?"; answer "expect forty or fifty" | **OK: one question all the way through.** Frame-0 caption `HOW MANY METEORS?` and cover `DARK SKIES` share no word with the title. Description and tags complete apart from the footage credit line. No pinned comment, no Related video. |
| 5. Packaging panel | "queued as a later step" | Not yet queued. **Queue it after lock** (section 5). No package PASS before it. |
| 6. Rule 16 measure | Restored: 2 of first 4 at ≥236 YouTube views at 7 days | OK |
| 6. Rule 6 | Answer start ≈14.0 s of ≈19.8 s ≈ 71%, recorded as marginal, no PASS | OK as recorded. After FIX 4 trims, recompute: if the trim comes from lines 1–4, the share falls. Measure on the VO take; if under 70%, the Chief records a dated-test exception or the script trims before line 5. |

## 3. Rule 16 cohort (checked against the 28 Nov snapshot)

| Short | Public (UTC) | YouTube views |
|---|---|---|
| `HXacmpYkXcA` Supermoon | 19 Nov 11:30 | 99 at 8.8 d (96 on 26 Nov at 6.8 d) |
| `93JL_IK57EM` YR4 (AR1) | 20 Nov 11:30 | 1,025 at 7.8 d (1,023 at 6.8 d) |
| `_dVWVUnbDzA` ISS (AR2) | 25 Nov 11:30 | 1,219 at 2.8 d |
| `GbELka8Yu9U` Moon–Jupiter | 26 Nov 11:30 | 1,068 at 1.8 d |

Whether the first four are counted by date or as the AR cohort (J1356), YR4 and ISS are both in them and both are over 236. Views do not fall short of a spam purge. So the pass condition is met on YouTube views alone; the weekly slot carries on. **The formal readout is the Chief's, already set for 1 Dec 2026.** Geminids is a continuation Short, not one of the first four. **Eligible.** If the Chief's 1 Dec readout says otherwise, this candidate closes no-go.

## 4. Slot recommendation (for the Chief; no lock here)

Calendar from the 28 Nov snapshot: Shorts Mon 7, Wed 9, Fri 11, Sat 12 Dec at 11:30 UTC; longs Tue 8 18:00 and Wed 9 18:00. Thu 10 Dec has nothing.

- **Recommend Thursday 10 December 2026, 11:30 UTC (11:30 London).** About 3.2 days before dusk on the 13th and 4.1 days before the IMO maximum: inside rule 16's 3–7 days. No other Short that day. No other Short moves.
- **Fallback: Tuesday 8 December, 11:30 UTC** (≈5.2 days before; no Short that day; the 18:00 long is not a Short).
- **Cadence:** AGENTS.md sets 4 Shorts a week (Mon, Wed, Fri, Sat). A Thursday dated Short is a fifth that week, the same as the dated Thursdays of 19 and 26 Nov. Rule 16 is its own weekly slot on top of the four, and "never two Shorts on the same day" holds. The Chief confirms that reading with the slot.
- **No-go date:** if the script is not locked by **Sat 5 Dec**, close J4005 as no-go. Don't publish late.

## 5. FIX list (exact files)

All edits go in a new `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v03.md`. v01 and v02 stay unchanged.

1. **VO line 2 size.** Shot 2 shows the 2017 Arecibo radar images, and JPL's figure from that radar is 6.25 ± 0.15 km (JPL release: "about 3.6 miles (6 kilometers)"). The same radar can't sit beside the older 5.1 km. Use 6 km: 6,250 m ÷ 105 m ≈ 59.5, so "almost sixty football pitches wide" (same word count). The description says "about 6 km across". Cite JPL SBDB / JPL 22 Dec 2017 release as source S5.
2. **Description S3:** "about 5 km across" becomes "about 6 km across" (follows FIX 1).
3. **Description S4:** scope the evening advice to the Northern Hemisphere (IMO: in the south the radiant appears "only around local midnight or so"). Replace "the broad peak lasts most of the 14th" with wording one source supports, e.g. IMO's high rates over "roughly 10–12 hours" around the 14th, or NASA's "nearly 24-hour broad maximum", with that source named.
4. **Length.** Measured VO must land at **16.0–19.0 s**. At 2.7 words/s that means about **46–47 words or fewer**. Trim lines 1–4, not the answer. Keep the line-5 answer and "Perfect skies" qualifier. Re-state word count, estimated answer-start share, and record the length against the 16–19 s gate (not 22–27 s).
5. **§5 shot 2 credit:** `Arecibo Observatory/NASA/NSF` (as on NASA Science and Photojournal PIA22185). Note both forms exist: 1440×960 still and an animated GIF. Check the 9:16 upscale against the 2.35× limit at build.
6. **Footage.** Name exact clip IDs per shot from ESO `Geminidstimelapse1`–`13` (real-camera 2012 Paranal time-lapses, CC BY 4.0, credit "ESO/Gianluca Lombardi (glphoto.it)"), or a cleared NASA MEO clip with its exact URL. 4K 16:9 gives a 1215×2160 9:16 crop, so resolution is fine on paper; framing and motion need a moving-video review. **Protected call parked for the Chief:** `studio/RULES.md` says Shorts carry no corner credit labels, while ESO requires a credit that is "clear and visible" and "not hidden or disassociated from the image footage". The Chief rules whether a description credit line is enough, or whether ESO footage needs an on-screen credit exception, or is out. If no real clip clears by 5 Dec, the Short is no-go.
7. **§6 S3 page label:** printed pp. 20–21 = PDF pp. 20–21. Paste the IMO quotes from section 1 above in place of "Quote not captured by me".
8. **Shot 7:** name the exact existing approved Orbit asset file, or replace it with a further real meteor clip.

## 6. Follow-up (queued with this review)

- **Script revision v03** (script lane, no spend): FIX 1–5, 7, 8 and the clip-ID list for FIX 6. A Gemini re-check is needed only for the changed lines (6 km and pitches, description S3/S4) and can be done by the follow-up reviewer reading SBDB and the JPL release directly; no full re-run.
- **Chief:** rule 16 readout (1 Dec), ESO credit placement (FIX 6), slot and cadence (section 4).
- **Footage review** (needs `moving_video_input`): watch the named ESO clips, check 9:16 framing, meteor visibility at frame 0 and motion, and rule KEEP per clip.
- **Independent packaging panel:** after v03 lock, before any package approval. No package PASS before it.
- VO/build is **not** queued here. It is queued separately only after v03 is locked, footage is KEEP and the Chief has ruled on the cohort and slot.

J4005 stays held. Its dependencies are now v03, the footage review, and the Chief's credit and readout rulings.
