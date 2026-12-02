# J4339 ruling: OWB 029 E1 Short B Betelgeuse v03 gets Short PASS

Claude Code (`claudecode`, mini-claude-opus-5-5), non-producer QA plus the acting-Chief Short PASS that the J4339 brief authorises. 1 Dec 2026. £0. No YouTube writes.

Gemini built this cut (J4327, PR #1550). I did not build it.

I checked still frames and measurements. I have not listened to the audio or watched the motion, and this ruling claims neither. Motion and audio are covered by Gemini's blind listen of the VO, which is unchanged from v02 (J4317 ruling 1), and by Ben's phone watch.

## Exact cut

- NAS: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/10_Shorts/029_e1_betelgeuse_v03/06_Final-Exports/029_e1_betelgeuse_v03.mp4`
- SHA-256 `4d551d7745036469d558fdf3cd08a8761b43968a8acddd072c1d855e7e8a9502`. I re-hashed it and it matches the PR #1550 pack. 402 frames at 25 fps, 16.08 s.
- VO stem `e187f7ac59b1...` and `words.json` `1087f7a19cbf...` are byte-identical to v02. v02 is the cut whose VO Gemini passed on a blind listen.

## Gates: 7/7 pass with rc 0

I re-ran all 7 on `main` at `3bc4a940fa` with no changes to any script. The air date is 2027-01-11, the actual slot. Outputs are in `~/_desk/scratch/J4339/` on the Mini.

| Gate | rc | Result |
|---|---:|---|
| `gate_shorts_open.py check --air-date 2027-01-11` | 0 | PASS. dur 16.08 s, cut1 1.24 s, vo_onset 0.03 s, tail_gap 0.85 s, f0diff 1.83, visor 0.0, padded frames 0/17 |
| `thumb_preview.py short` frame 0 | 0 | PASS. Saturation 82.4, near-black 2% |
| `thumb_preview.py short` cover | 0 | PASS. Saturation 101.1, near-black 3% |
| `sfx_kit.py level` | 0 | PASS. VO -16.4 LUFS, SFX -39.7 LUFS. The gate counts 4 hits; the pack says 5. The whoosh at 0.00 s is probably not counted separately. Not a fail. |
| `music_gate.py` | 0 | PASS. Own 029 bed, about 75 BPM against a brief of 68–78 |
| `polish_gate.py` | 0 | PASS. 0 of 8 rows fail. One look-at: soft disc on s04 |
| `picture_qa.py` | 0 | PASS. 0 of 8 cuts fail. Two look-ats: s02 is upscaled 2.12x, and s04 has a low edge density. J4317 already accepted both |

The gate's warnings are the same ones J4317 already ruled on: slow motion in the first second, one mirror sample on the circular s04 disc, and the dark-sky coincidence with `emKN9xjDswI`. Nothing new came up.

## Frame sheets

`frames_cuts_seam.jpg` shows frames 0, 1, and both sides of each cut: 30|31, 87|88, 135|136, 186|187, 249|250, 324|325, 381|382, and the end-card frames 400 and 401.
`frames_overlays.jpg` shows frames 40, 224, 225, 312, 313, 327, 330, 352, 377, 380, 383 and 395.

- **Frame 0 / J4293 ruling 2:** This is the real-camera night sky of `orion_rise_vlt`. Orion is visible and the yellow **BETELGEUSE** pill and pointer sit on Betelgeuse in frame 0 (0.00 s). The hook text THAT STAR / IS DYING is there, and so is the credit `ESO/B. Tafreshi (twanight.org)`. **PASS.**
- **Cuts:** All seven are clean hard cuts on the timeline in `cuts.json`. The hook text carries over one frame onto s02 at 1.24 s, which is fine. **PASS.**
- **Loop seam (f401 → f0):** Both frames come from the same Orion shot. The pill and pointer sit within about 12 px of each other, and the end card fades in from 15.28 s. **PASS.**
- **Title:** The title shows on two lines, `Is Betelgeuse About to Explode?` / `(We'd See It in the Daytime Sky)`. It fades in at 9.00 s and is gone by 12.48 s, and it shows again on the end card from 15.28 s. It sits inside the 16:9 band. **PASS.**
- **Teach overlay:** `VISIBLE IN` / `DAYTIME SKY` is in yellow outlined type with no slab. It shows only on s07, fades in from 13.10 s and is gone by about 15.08 s. It doesn't touch the Moon or cross a cut. **PASS.**

## Captions against words.json

The captions are built from `words.json` in chunks of up to 3 words, broken at punctuation (`caption_chunks` in the committed assembler). They are hidden during the title window, 9.00–12.50 s. On the sampled frames every caption matches the spoken words in order: SO IS BETELGEUSE, ABOUT TO EXPLODE?, IT DID?, BETELGEUSE, WILL BLOW ITSELF, BRIGHTLY THAT YOU, IN THE DAYTIME, SKY. Sentence 1 is carried by the frame-0 hook text. No caption contains a word that isn't spoken. **PASS.**

Note for later, not a fix: because of the title window, "apart, and for a few weeks it will shine so" has no caption. The burned title is the text on screen during that stretch.

## Credits (ESO CC BY 4.0)

- The ESO segments each carry their full credit bottom-left, readable at phone size: s01 and s08 `ESO/B. Tafreshi (twanight.org)`, s02 and s04 `ESO/M. Montargès et al.`, s03 `ESO/S. Brunier`.
- The NASA (s05, s06) and NOIRLab (s07) segments carry no corner credit, as J4317 F2 requires.
- The pack's description block lists every source, the CC BY 4.0 licence link, the modification disclosure and the no-endorsement line. **PASS.**

## Exact live long title

`05_Analytics/owb/snapshots/2026-12-01.json` gives `vP1BbqZ_dnM` the title "Is Betelgeuse About to Explode? (We'd See It in the Daytime Sky)", private, publishAt 2026-12-06T18:00Z. This is character-for-character the title burned into the cut and written in the pack. **PASS.**

## Ruling

**Short PASS for `029_e1_betelgeuse_v03` (sha `4d551d77…`).** I'm merging PR #1550. Staging for Ben's phone watch is queued as a separate job on the J4257 pattern, for the Mon 11 Jan 2027 slot (033 Short 3 took Wed 6 Jan). The staging job must verify the SHA and must not re-render, upload, schedule or post anything. v01 and v02 stay on the NAS untouched.
