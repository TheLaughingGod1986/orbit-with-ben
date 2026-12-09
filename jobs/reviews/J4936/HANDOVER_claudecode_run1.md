# J4936 — Claude Code run 1 handover (6 December 2026)

Claude Code (`claudecode`), worker. Not a Chief PASS. No UAT, upload, schedule, Buffer change or spend.
No audio or moving-video perception is claimed. The only pictures I looked at were stills (the contact sheet).

## What I checked before building
- Re-read Gemini's word map against the locked STT (`pluto_frozen_heart_vo_v03/stt_raw.json`):
  - S1 = S27 words 1–5, "Why did astronomers reclassify Pluto". The source sentence continues "in the year a spacecraft launched to explore it?" after a 0.38 s pause.
  - S2 = S30 starting at "after". **The cut drops the source sentence's opening "Later in 2006,"** (281.66–282.98 s). What is left, "after astronomers found … reclassified Pluto as a dwarf planet because other objects might cross its orbital path.", is a complete grammatical sentence with its meaning intact. Gemini's audit lists this window but doesn't call out the dropped opener; I'm flagging it here so the Chief can rule on it.
  - Gemini's timing table matches the source word times. Speed is unchanged.
- Open questions for the Chief:
  - **"reclassify" as the E1 spoken surprise.** It starts at 1.14 s and ends at 1.78 s. Whether a verb counts as the surprise, rather than a number or a strange fact, is an editorial call.
  - **Pitch at the S1 cut.** S1 ends mid-question, so "Pluto" may not have the rise of a sentence ending. Only a real listen can settle that.
- **Long title.** The records give `Why Does Pluto Have a Heart? (And Why It Has Zero Craters)`. The short02/short04 builders still carry the old title, `Why Pluto's Frozen Heart Has Zero Craters`. The v01 banner uses the records title. I couldn't read the live title: oEmbed returned nothing for `jaAIgi5WuSM`. Read live Studio before any listing.

## Build
- Builder: `02_Video-Projects/034_…/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v01.py`. It reuses the PR #1763 short04 stage-2 builder (pinned to `60be5b76`) as a library. New parts: the shot plan, a native flyby opener with a matching loop preroll, a Kuiper Belt 30–50 AU teach graphic, the hook and the cover.
- Shots:
  - R01: native New Horizons flyby from 22.00 s.
  - R02: flyby from 40.00 s.
  - R03: own Kuiper graphic.
  - R04: Neptune (PIA01492).
  - R05: Arrokoth.
  - R06: Pluto colour (PIA19952).
  - R07: Pluto terrain (PIA20198).
  - R08: flyby 21.40–22.00 s, the preroll into frame 0.
- Fixes after the first contact sheet:
  - The long-title banner showed the old title. Fixed.
  - R06 PIA20727 was a backlit haze ring, not a recognisable Pluto. Replaced with PIA19952.

## Gate state
See `GATE_REPORT_v01.md` on the NAS export folder. In the first full build, every gate passed except picture_qa:
- **picture_qa FAIL, R08: "reuse: same stretch as 0:01".** This is the intended loop preroll. picture_qa only exempts it with a valid `--terminal-loop` declaration: role `prescribed_terminal_loop` on the last cut, plus a contract JSON with prescription, words, VO evidence hashes and framing (scripts/terminal_loop.py). I didn't build that contract in this run.
- Warnings still to check at full size: R02 low detail (luma std 14.2), R05 composite image, R08 edge density.

## Next
1. Add `role: prescribed_terminal_loop` to R08 and write the terminal-loop declaration. Then rerun picture_qa with `--terminal-loop`, or swap R08 for a new render.
2. Look at full-size flagged frames and the phone cover. Write the E1 rubric. Hash the NAS master. Open a PR and park it for independent Chief review.
- Final run-1 master (title + R06 fixed): `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01.mp4` sha256 `6e9944b68de7f3c72234ddfb03c928e4e47ef48ee115ce10840ab6261bcf5e41` (picture_qa still FAIL on R08 loop reuse only).
