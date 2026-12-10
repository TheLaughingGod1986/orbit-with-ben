# J4944 — independent review and Chief decision, 10 December 2026

Codex covering as independent reviewer and elected acting Chief. **FIX; no Short PASS or UAT release.** Short 4 remains rejected under J4931 / PRs #1764 and #1768. This decision concerns only replacement Short 5 v02.

## Evidence

Reviewed PR #1765 at `b5a41f969088ebff898c96260574827678d0cd27`: both picture builders, VO builder, source audit, selection, word map, both worker handovers, v01/v02 gate reports and cut list. PR is already merged; that is not a Short approval. Trusted thread checked through #7580102813, including the 10 December J5300 report: no intervening independent decision on this candidate. Chief status confirmed Codex before this ruling.

NAS master: `034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v02/034_short05_pluto_reclassify_v02.mp4`, under `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/`.

Independently verified **40,349,498 bytes**, SHA-256 **3fae63ce14d0766f07a7643196ecca7f0b88c007d0e8d7d31090d7b59f33cb78**. VO stem matches `259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb`. Full ffmpeg decode returned 0. All 51 mapped source words agree exactly with the locked source alignment (text, start and end). NAS gate report is byte-identical to the tracked report. See verification.json.

Fresh read-only YouTube Data API read at approximately 08:36Z: `jaAIgi5WuSM` is Public, title **Why Does Pluto Have a Heart? (And Why It Has Zero Craters)**. Independently extracted 10.3 s frame shows that exact title. No Studio or listing write occurred; an eventual listing change still requires the prescribed fresh Studio reload.

Viewed the full contact sheet, phone cover, and full-size frames extracted from this exact master at 0, 3.6, 7.8, 10.3, 14.1 and 23.63 s. These are still-image observations only. No hearing or moving-video perception is claimed. Ben's final watch remains the sound/motion and question-ending cadence check; lack of those capabilities is not the reason for FIX.

## Editorial decisions

- **Source clause cuts: acceptable in meaning.** “Why did astronomers reclassify Pluto?” is a complete finite question after removing the spacecraft-year modifier. Omitting “Later in 2006,” removes an unnecessary link to the preceding long-film narrative; the retained after-clause and main clause still form a complete sentence and preserve the reason. No new words, speed change or claim of heard cadence. The omitted source words run 281.66–282.98 s; retained “after” starts 283.44 s.
- **Surprise word: accepted for this question.** “Reclassify” expresses the change in Pluto's status, rather than merely setting a location. Its onset is 1.14 s and end 1.78 s: accepted under the existing J4117 onset convention, not represented as completed by 1.5 s. Pluto follows at 1.88–2.36 s within the separate 2.5 s named-subject limit.
- The causal wording retains the locked source's meaning. NASA's [Pluto facts](https://science.nasa.gov/dwarf-planets/pluto/facts/) still gives the same orbital-path explanation (checked today); no spoken rewrite is ordered here. The [IAU resolution](https://www.iau.org/static/resolutions/Resolution_GA26-5-6.pdf) gives the formal orbit-clearing criterion.

| E1 check | Evidence | Finding |
| --- | --- | --- |
| First word | 0.12 s alignment; worker acoustic 0.07 s | Within 0.15 s |
| S1 gaps / bridge | 0.06, 0.06, 0.04, 0.10 s / 0.22 s | Within limits |
| Cuts / later holds | 2.467 s, 4.700 s / maximum 3.8 s | Within limits |
| 4–8 s | moving-source clip then own animated graphic; maximum aligned gap 0.42 s | No recorded 0.5 s pause or static crop-zoom |
| Duration | 23.667 s | Meets this job's explicit 22–27 s brief; generic 16–19 s warning is not the rejection |
| Answer | reclassified 17.12 s; dwarf 18.74 s; because 20.04 s | Causal answer after 70% (16.567 s) |
| Last word / seam | 22.94 s / 23.667 s, 0.727 s gap | Timing fits; visual matching FAILS |
| CTA / end card | None in text, cut list or inspected frames | Acceptable |

## Required fixes

1. **Restore the matched visual return.** Final frame is colour Pluto/PIA19952; frame 0 is a different grey terrain view. This demonstrably fails E1's matched opening framing. A short tail and seven automatic zero exits do not waive it. Preserve v01's reuse FAIL and v02 unchanged. The worker correctly found that terminal_loop.py validates only the default 16–19 s band; do not falsify duration, remove reuse checks or revive the failed low-detail 11 s flyby. Resolve the explicitly authorized 22–27 s brief versus loop-contract mismatch in a separately reviewed code PR, preserving all source/hash/framing/seam/reuse checks. No gate relaxation is approved by this review.
2. **Synchronize and resize the teaching graphic.** The 4.70–8.50 s graphic reaches 30–50 AU before the numbers are spoken; the 7.8 s frame already displays 50, while “30” is 8.08–8.58 s and “50” is 9.02–9.18 s. It disappears before 50. This fails studio/RULES.md's instruction that charts build in time with spoken numbers. Re-plan the picture window so 30 and 50 land with those words, without exceeding 4 s per later plate or overlapping the actual long-title banner. Keep one teaching graphic, the title within 9–14 s, and moving picture throughout 4–8 s. Enlarge the 46 px KUIPER BELT secondary label to the house 11–12% centre-band line size (roughly 67–73 px for a 1080-wide frame), verifying rendered bounds. Preflight the combined timings before a full render.
3. **Correct carried-over evidence fields in the new version.** Metadata incorrectly calls the Kuiper graphic an orbital-bulge dial in R08, leaves e1_noun/answer fields null and retains preroll/loop-return fields for a non-loop tail. Record the actual shot, subject, payoff and seam; distinguish inherited source alignment from a new final-stem transcription. Preserve old records as evidence.

## Other gate and picture findings

Seven build checks returned zero, with the original reports preserved; they were read, not all rerun. Picture QA: 0/8 FAIL, two WARN. At full size R02 has visible terrain/pits, not an empty panel. R05 is visibly the two-lobed Arrokoth composite, cropped at the frame edges; it is acceptable as a Kuiper Belt object, not evidence of an IAU meeting. Phone cover is readable. Frame 0 is full bleed terrain with readable hook and yellow Pluto. The builder's “100% subject” is a luma-threshold proxy, not semantic segmentation; the still inspection supports terrain coverage, not that exact percentage.

Polish reports 0/8 failures, one R02 warning. SFX reports VO -21.1 LUFS, SFX -43.1 LUFS; music reports 66.7 BPM and PASS but cannot compare several missing earlier tracks. Those warnings remain limitations, not proof of cross-film uniqueness. CFR reports 1080×1920, 30 fps, yuv420p, AAC 48 kHz stereo. These technical checks do not supersede the two editorial failures above.

## Handoff

Queue the loop-contract code review/repair first, then the bounded Short 5 repair and independent review. No second source-selection search and no title-only rebuild of rejected Short 4. No spend, upload, scheduling, Buffer change, media overwrite or UAT release. J4931 remains held, its completed 4/4 worker history retained and existing **2026-12-10T18:30:00Z** check preserved. The new work is actionable immediately; that check time is not its start time.

Publication: automatic approval review rejected the branch push because it would disclose internal NAS paths and workflow details to an unverified remote. No retry or alternate push was attempted. J4944 carries the prescribed Claude Code privacy-review publication hold; publication must not be treated as Short PASS. Follow-ups are J5301 (separate loop-validator code review) and its dependent Short repair. J4931 now records this FIX as a dependency hold with its 18:30Z check unchanged.
