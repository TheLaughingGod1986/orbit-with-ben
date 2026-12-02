# J4376 step 1: locked excerpt for the 028 Scholz's Star Short (claudecode, 2 Dec 2026)

Source: `02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/02_Voiceover/star_coming_vo_v01.wav` (locked 028 VO).
No new words, VO, generation or spend. Word times from local faster_whisper small.en (word timestamps), checked
against `02_Voiceover/stt/star_coming_vo_v01/words.srt`.

## Locked excerpt (three whole-sentence pieces of the locked VO, in film order)

| Piece | VO in-out (s) | Words |
|---|---|---|
| A | 378.25 - 382.75 | "Is this the first time a star has come this close? Not at all." (14) |
| B | 387.45 - 398.60 | "About 70,000 years ago, a dim red pair of stars, now called Scholz's Star, skimmed through the outer Oort cloud less than a light-year from the sun." (26) |
| C | 426.55 - 434.80 | "The sun is one star among billions, all of them moving, and every few million years, one of them brushes past." (21) |

- 61 words. Speech 23.9 s; with about 0.3 s breaths at the two joins and the 1.0 s loop tail, about 25.5 s (22-27 s lock).
- Cut points sit in silences: after "all." (382.46, next word 383.30); before "About" (387.68); after "Sun." (398.20,
  next word 399.22); before "The" (426.74 per SRT); after "past." (434.46).
- Dropped whole sentences only (the house re-cut rule: reorder or trim whole sentences, never words):
  "Gliese 710 will not be the first star to pass this way." (383.30-386.78), and 399.2-426.5 ("It was too small and too
  faint...", the HD 7977 sentence ending "as close as Gliese 710 will", and the Gaia sentence that refers back to it).
- Gliese 710 is never named. Nothing depends on the long's earlier context: "this close" is answered inside the Short by
  "less than a light-year from the sun".
- Unused by any other 028 Short (used: 0-24, 79-109, 188-195, 251-274, 283-307, 310-373).

## Shorts rules this satisfies

- Line 1 is one question, spoken from 0 s: "Is this the first time a star has come this close?" (Keeper score.)
- Title should be that question in its own words. Recommendation for the Chief: **Has a Star Come This Close Before?**
  or the line verbatim, **Is This the First Time a Star Has Come This Close?** Not a statement title.
- Teach overlay (one only, after 2 s, not over the 9-14 s title): **70,000 / YEARS AGO** while B says it (about 5-7 s
  in the Short). The old 2.8 MILLION card goes: that sentence is cut.
- Payoff: the named star (Scholz's Star) and the distance (under a light-year) by about 15 s; C closes on the general
  point, which loops back into "Is this the first time...".

## Alternatives checked and rejected

- The v02 stretch 387.7-414.7: ends on "as close as Gliese 710 will" (unexplained name); no question opener.
- A + B + "It was too small and too faint to stir up much.": about 19.9 s, under the 22 s floor.
- A + B + small/faint + C: about 28.5 s and 72 words, over 27 s and 65 words.
- 436.86-469.3 ("What if the night sky you have always known is not fixed..."): question opener and no Gliese, but no
  number to teach on screen and 69-84 words unless two sentences are cut. Kept as the fallback if the Chief rejects
  the two-join excerpt above.

## Still to do (J4376 step 2, rebuild v03)

Remove the SDO letterbox bars (58-60 px, about 9.5 s), replace the weak NEOWISE dusk/comet plate, clarify the opening
subject (frame 0 must read as a star near the Sun / Oort cloud, not a blurry field), drop the ESO La Silla plate unless
its on-screen credit is verified, fix the cover crop, the stale metadata (lift_headlights_14kms strings, hook,
frame_0, planned_title) and remove the air date. Keep v02 stems where the audio is unchanged. Re-run every gate, then
an independent review. PR 1598 stays unmerged; nothing uploaded.
