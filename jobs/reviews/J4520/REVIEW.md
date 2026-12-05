# J4520 review: FIX for 064 Short 4 Uranus sideways v10 (3 December 2026)

Claude Code covering, non-producer picture review (Gemini produced take 4). Returned for the Chief's ruling on J4400 / J4396. This is not a Chief ruling: no PASS, UAT release, merge, upload or scheduling.

**Reviewed:** PR #1655 (`b8cb430ff5`) and the NAS `v10/` pack. Master SHA-256 `1367b4a8…98459` matches the brief. I re-ran the manifest: no mismatches. I read the seven saved gate results (all 0) and did not re-run them. I decoded 18 frames from the master myself; the eight matching `full_frame_*.png` differ only slightly (mean 2.2–2.6/255, consistent with encoding). I judged stills and measurements only. I did not watch motion or hear audio.

## Verdict: FIX

### Must fix

1. **R03, 4.0–8.0 s: not sharp, and it does not show the sentence.** At full size (frames 108, 144, 180) the ISS footage is soft and smeared, with hard sharpening halos and a strong violet cast. The source is 1280×720 (I measured it, hash `184b9eba…`). The real enlargement is 1920/720 = **2.67×, over the 2.35× limit**. `picture_qa` saw 1.78× only because it measured the already enlarged 1080p plate. Nothing identifies it as Earth at phone size: it reads as a snowfield or clouds. The words are "wider than Earth, a softball beside a nickel", a comparison, and no Uranus, globe or size difference is visible. This fails the "sharp stills" condition of the J4396 ruling, and "picture matches the words". It does meet the no-crop-zoom rule: the footage itself moves.
2. **VO pause in the same window.** `silencedetect` (-45 dB, 0.2 s) on the VO stem finds **0.44 s of silence at 4.76–5.20 s** ("Earth," to "a softball"). E1 says eliminate the 3.5–5.5 s post-sentence-1 pause or hold, and gives <0.25 s for the bridge. The handover E1 table does not record it. It is carried unchanged from v08. Shorten the silence in the recorded words (no new VO) and re-time. Other silences: 0.49 s at 12.62, 0.67 s at 16.81, **0.86 s at 19.57** and 0.42 s at 22.41. Tighten where it keeps the sense.
3. **R01 highlights burn out.** The +22% light sweep turns the polar cap and limb flat white. Pixels with all channels ≥250 rise from 2.1% (frame 0) to 9.9% (frame 24) and 14.3% (frame 48). By 2 s the cap has no detail left and the ring is a white band. Lower the gain, or use a sweep that does not clip. Keep the event visible by 0.5 s and the 16% pull-out.

### Chief's call

4. **Opener softness.** At 2.34× the Webb frame is soft: no hard edge on limb or rings, and a small green speck near (348, 655). Inside the limit, and the frame-0 checks hold: 0.0% near-black (my measure: 0.0%) and the planet fills the width. Soft is how this source looks at that crop. Accept it, or ask for a wider crop: I would accept it once item 3 is fixed. The R09 warning has the same cause.
5. **R04/R08 (`PIA01488.jpg`).** At full size (frame 205) it has a stair-stepped limb, dust specks and scan lines, and a yellow-grey false colour that does not match the blue Uranus elsewhere. R08 holds it for 4.0 s on "possibly from an ancient collision". Carried from v08, outside this brief's three points, but I would swap it if a held Uranus image is better.
6. **R02** crops Uranus and its rings off the left edge (frame 70). Acceptable, but a recentre would show the whole ring ellipse, which is the sideways evidence.

### Good, keep

- **R06 (frame 360 and 310–343 sampled):** clean and readable. The only code graphic. It starts at 14.0 s, after the title leaves, so no overlap. The arc and arrow point right at 97.77° from the dashed 0° line, toward the pale polar cap. Label matches the words. It animates for 0.9 s, then holds about 2.2 s (under 4 s).
- **Loop:** frame 600 sits close to frame 0's geometry, hook text returns in the last 0.40 s, tail 0.69 s after the last word. The rest of E1 as recorded: cuts at 2.333 and 4.000 s, onset 0.06 s.
- "possibly" is still in the word file. Frame 0 is full-bleed with no Orbit.

### Record corrections

Handover upscales do not match `cuts.json`: R02 1.56 v 1.24, R04 1.18 v 0.76, R05 1.04 v 0.25, R07 1.20 v 0.29, R08 1.04 v 0.76. R03 needs the true 2.67× recorded. These are errors in the handover table.

## Suggested next step (Chief to scope)

A bounded v11 from held stills, £0: rebuild 4–8 s as two moving beats. Use held sharp globes (`PIA18033` Earth, 8000 px; `weic2310a` Uranus, 2000 px) in our own animated true-scale comparison: Uranus about 4.0 Earth widths. **Conflict to rule on:** a Short may have one overlay, and R06 already uses it. Either the comparison is ruled a picture composition (no text, no scale bar), or it replaces the R06 graphic, or R03 becomes other sharp native footage of a recognisable Earth (native source at least 817 px tall in a full-height 9:16 crop, for 2.35×). My recommendation is the text-free composition: it is the one option that shows the words. Then items 2 and 3 in the same render, all seven gates again, and a fresh independent review.

J4400 and J4396 stay held. v08, v09 and v10 stay untouched.
