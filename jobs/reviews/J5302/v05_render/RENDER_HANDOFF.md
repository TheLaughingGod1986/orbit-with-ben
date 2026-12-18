# J5302 step 3: v05 render and gate results (worker claudecode, 18 Dec 2026)

**Rendered. All 7 unchanged gates return rc=0, and the extra evidence below finds no failure. Parked for an independent non-producer media review.** No Short PASS. Nothing was uploaded, scheduled or made public, no UAT release, and the spend was £0. The v01/v02/v03 exports, rejected Short 4, J4931's hold and every failed-gate record are untouched.

## Render
- Builder: `_build_034_short05_pluto_reclassify_v03.py` at origin/main 7da88e61fe (sha256 `b1f6aa21…0943`, unlocked by PR #2077, v05 enrolled by PR #2079). Command: `--mode render --cut-version v05 --film <NAS film> --scratch /Volumes/MiniWork/scratch/J5302cc-v05-render-0338` with `STUDIO_SCRATCH=/Volumes/MiniWork/scratch`. Exit 0.
- Master: NAS `10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05.mp4`, sha256 **`8533f8afc5b3516e26f13004e681de6b8d1eb97da959fff3bbe3120b25f507a8`**. The render-time hash and a fresh NAS read match. All hashes are in `SHA256SUMS_NAS.txt`.
- The VO/bed/SFX stems are byte-identical to the v03 stems (`259ecfd7…`, `1912d276…`, `89f34bc0…`). The graphic is `code_graphic_…_v04_9x16.mp4` `5a338959…`, which matches the meta.
- Full decode: `ffmpeg -xerror -f null` ran with no errors. 710 frames at 30/1, 1080x1920, 23.666667 s.
- `terminal_loop.validate(cuts_v05, terminal_loop_v05, video=master)` gives `rendered_correspondence`, eligible cut 7 and no errors. The rendered-frame MAE values are 4.9441 / 2.6093 / 1.7751 / 1.8731, all under the unchanged limit of 8 (`TERMINAL_LOOP_RENDERED.json`). It still says human moving/phone/audio review is pending.

## Gates (`GATE_REPORT_v05.md`; same commands and thresholds as v03; picture_qa passes the enrolled `terminal_loop_v05.json`)
| # | Gate | rc | Note |
|---|---|---|---|
| 1 | gate_shorts_open | 0 | PASS. Only the expected warning that 23.67 s is outside 16–19 s (22–27 s band enrolled) |
| 2 | picture_qa | 0 | PASS, 0/8 fail. WARN R05: Arrokoth composite, look at it full size. WARN R08: prescribed terminal-loop return, human review pending |
| 3 | polish_gate | 0 | PASS, 0/8 fail, 1 to look at. R02b removed per Chief ruling 15 Dec |
| 4 | music_gate | 0 | PASS (own bed, 66.7 BPM in 64–74) |
| 5 | sfx_kit level | 0 | PASS (VO -21.1, SFX -43.1 LUFS) |
| 6 | thumb_preview short | 0 | cover preview written |
| 7 | orbit_cfr_delivery | 0 | ok |

## E1 table (from meta, cuts and the inherited locked words; stills only)
| E1 check | Evidence | Finding |
|---|---|---|
| Frame 0 | native New Horizons flyby, R01 source 22.00 s, full-bleed (gate 1 full-bleed 0/24 padded), hook "WHY RECLASSIFY / PLUTO?" | Moving full-bleed subject, no Orbit |
| First word | 0.12 s (gate acoustic onset 0.07 s) | ≤0.15 s |
| Surprise | "reclassify" onset 1.14 s, end 1.78 s | Onset pass under the J4117 convention, not an end-time pass (same as the J4944 ruling) |
| Named noun | "Pluto" 1.88–2.36 s | ≤2.5 s |
| Cut 1 / Cut 2 | 2.467 s / 4.700 s | ≤2.8 / ≤4.8 s |
| 4–8 s | R02 ESO Paranal native time-lapse to 4.70 s, then R03 animated Kuiper graphic (number onsets f242 = 8.07 s, f271 = 9.03 s) | Moving picture, no static crop-zoom |
| Later holds | R03 4.6 s animated graphic (Chief ruling 15 Dec, option 1). Stills R04 2.9, R05 3.7, R06 3.7, R07 3.467 s | Plates ≤4.0 s. The graphic is the ruled exception |
| Payoff | reclassified 17.12 s (72.3%), dwarf planet 18.74 s, because 20.04 s | After 70% |
| Last word / loop | 22.94 s / 23.667 s, tail 0.727 s | <1.2 s |
| Seam | R08 returns to flyby 21.4–22.0 s, same Lanczos 1.8x crop (1180,12), xfade 0. Last→first frame mean diff 14.5, which is in line with the in-motion frame diffs around it (12–14) | Matched framing (rendered correspondence). Motion and music through the seam need human review |
| CTA / end card / meta-promise | none in spoken text, cut list or inspected frames | Acceptable |
| Duration | 23.667 s | 22–27 s band enrolled |

## Captions (`captions.txt`, from the builder's own `caption_chunks` on the v05 words)
- The first caption shows at 2.20 s, when the hook ends. Every caption sits inside its spoken word span.
- No caption overlaps the 9.50–13.50 s title card (the chunks under the title are suppressed, as in v02/v03).
- The last caption, "orbital path", ends at 22.94 s with the last word.

## Splices (`splices.txt`, 108x192 grey frame diffs over all 710 frames)
- Each of the 7 cut frames (74, 141, 279, 366, 477, 588, 692) is a single-frame change (diff 21–93) with calm neighbours.
- The only other diffs above 8 are the native flyby pan in R01 (frames 1–30) and R08 (frames 693–709).
- No black or flash frames. The minimum frame luma is 54.4.
- The VO stem is byte-identical, so the source-clause splice is unchanged from v01–v03.

## Stills inspected (no motion or sound claimed)
- Hook on frame 0.
- Credit "ESO/B. Tafreshi" appears on frames 74 and 140, and not on 73 or 141.
- No number on f241. `30 AU` on f242 and f270. `30–50 AU` on f271.
- R04 Neptune at f279, so the graphic is gone before the 9.50 s title.
- f700 is the flyby return.
- The picture_qa WARN frames (R05 Arrokoth, R08 flyby) were viewed full size and look as expected.

## Phone cover and parent title
- Phone cover preview ("NOT A / PLANET?" on the flyby) was viewed and is legible at feed size in both crops.
- Fresh parent-title read (public oEmbed, 18 Dec ~03:41Z) for `jaAIgi5WuSM` returns "Why Does Pluto Have a Heart? (And Why It Has Zero Craters)". This exactly matches meta `long_title` and the title card.

## Next
Independent non-producer media review of this exact master (`8533f8af…`), with real audio_input and moving_video_input: seam motion, music through the loop, VO, and credit legibility in motion. That comes before any Short PASS or Ben watch. J4931 stays held. claudecode produced this render, so it must not do that review.
