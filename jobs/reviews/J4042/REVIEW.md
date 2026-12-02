# J4042: re-check of Geminids dated Short v04. Verdict: script KEEP for lock; picture plan FIX (2 items)

- **Reviewer:** `claudecode` (worker, Mac mini, 28 Nov 2026, review lane, rule E/H). This is a review-lane verdict. It is not a Chief PASS, not a footage KEEP and not a packaging approval.
- **Input:** v04 `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v04.md` on PR #1441 (branch `gemini/j4041-geminids-v04`, head `b37d6bf18a`, not merged). Checked against `jobs/reviews/J4013/REVIEW.md` (fixes A–C), `jobs/reviews/J4012/REVIEW.md`, `jobs/reviews/J4014/REVIEW.md` and the Chief's J4014 ratification on the queue, and `studio/RULES.md`.
- **Media:** I can't watch moving video or hear audio, so nothing here is a moving-picture check. What I did: pulled single frames from the NASA master `288_ISSMeteorGeminids~orig.mp4` with ffmpeg at src 71.1, 71.5, 71.9, 72.3, 72.7, 73.0, 73.2 and 73.4 s; applied v04's exact crop and grade; looked at each still and at a 168 px version; measured where the meteor head sits in each frame. I also made a contact sheet of the whole NASA video (one frame every 3 s) and pulled stills at 78.5–81.7 s and 208–216 s. The stills are scratch only, not in git: `/Volumes/MiniWork/scratch/j4042-frames/`.
- **Spend:** £0. No VO, build, YouTube, Buffer or Studio change.

## Verdict

1. **Script: KEEP for script lock.** The spoken lines, the source rows, the description and fixes A–C all hold up. No spoken word changes.
2. **Picture plan: FIX before footage can be cleared.** Frame 0 passes. But the payoff shot has no real meteor, which the Chief's J4014 ruling requires, and the opening caption is placed where the meteor's flare ends up. Details in §3.

The 5 Dec 23:59 UTC deadline needs a script lock **and** cleared footage (J4012 §3). This review gives the script lock. The footage still needs the two fixes in §3 and a footage KEEP.

## 1. Fixes A–C and the source rows

| Item | v04 | Ruling |
|---|---|---|
| A. On-screen ESO credit | Full `ESO/Gianluca Lombardi (glphoto.it)` through every ESO segment (6.3–17.7 s) and across the loop seam, clear of caption, overlay, meteors and UI. Labelled a credit, not the teaching overlay. The old "proposal only" line is gone. | **OK.** Shot 1 is NASA footage now, so 0.0–2.4 s needs no ESO credit. Matches the J4012 exception in `studio/RULES.md`. |
| B. Description credits | Exact URL for each ESO clip used (7, 3, 6, 4), with a build note to swap in 9 if the backup is used; CC BY 4.0 link; a true edits line; no-endorsement line; PIA22185 removed; NASA 288 credit and URL added. | **OK.** |
| C. Cohort and dates | 1 Dec is a checkpoint, not the seven-day read; ISS read after 2 Dec 11:30:07 UTC; the full four after 3 Dec 11:30:39 UTC; Thu 10 Dec 11:30 reserved as a conditional one-off fifth Short; Tue 8 Dec is the recorded alternative only; lock deadline 5 Dec 23:59 UTC. | **OK.** Matches J4012 lines 15–16, 22, 36–40 word for word. |
| S5 SBDB | 6.25 km, sigma 0.15, Taylor et al. 2019, doi 10.1016/j.pss.2019.01.009 | **OK.** Matches the Chief's direct read recorded on J4041. |
| S5 JPL release | "a diameter of about 3.6 miles (6 kilometers)", jpl.nasa.gov/news/arecibo-radar-returns-with-asteroid-phaethon-images/ | **OK.** Same. Line 2 "almost sixty football pitches wide" (6,000–6,250 m ÷ 105 m = 57.1–59.5) and description "about 6 km across" are KEEP on source. |
| Line 4 / line 5 / description | 120 an hour "under perfect conditions"; "Expect 40 to 50 meteors per hour" under dark skies; IMO "roughly 10–12 hours"; hemispheres. | **OK** against the S1/S3 quotes. |

## 2. Words, timing, answer start (my own recount)

- Words: 6 + 10 + 7 + 9 + 12 = **44** ("They're" counted as one word). OK.
- 44 ÷ 2.7 = 16.30 s, plus four 0.2 s pauses = **17.10 s**, plus a tail of 0.6 s or less = **≈17.70 s**. That's inside the **16.0–19.0 s** gate. A slow take (2.5 words/s) comes to 19.00 s, right on the edge, so on a slow take shorten the tail first (kept as a lock condition).
- Answer start: 32 words before line 5 = 11.85 s + 0.80 s = **12.65 s**; 12.65 ÷ 17.70 = **71.5%** (71.6% at 2.5 words/s). It drops under 70% only if the tail goes past ≈0.97 s. OK; the tail of 0.6 s or less stays a lock condition. Measure on the real take.
- Title "How Many Geminids Can You See on December 13?" = 45 characters and matches line 1. First cut at 2.4 s (rule: by 2.8 s); every shot is 4 s or less. OK.

## 3. Picture plan

### Frame 0: PASS on stills (NASA `288_ISSMeteorGeminids`, src 71.1–73.5 s)

- With v04's crop (534×950 at x=940, y=0, 2.02× upscale) and grade, src 71.1 s shows a bright violet-white meteor head with a long green trail. The head sits at **59–62% of frame height** and 61% across, inside the 16:9 centre band (34–66%), and it's still clear in the 168 px still. The crop leaves out the `science@NASA` bug and the "Photometric Footage from Meteor Camera" badge.
- Licence: NASA HQ ScienceCast; metadata gives no third-party credit for this shot, and the frame carries no "Photo Credit" line, unlike the third-party stills elsewhere in the same video. v04's credit line (NASA / ISS Meteor Camera, NASA/CASIS/SwRI/Chiba Institute of Technology PERC) is right.
- **Honesty note (not a fix):** NASA never says this meteor is a Geminid. The ScienceCast was made on 13 Dec 2018, before that year's peak, and in the narration (SRT 1:08–1:21) the shot shows what the camera can do. v04 doesn't call it a Geminid anywhere (caption "HOW MANY METEORS?", alt text "A bright meteor…", credit "Opening meteor footage"). Keep it that way in every later file: never caption, describe or tag this shot as a Geminid.

### FIX 1: the payoff has no real meteor (Chief's J4014 condition)

- The Chief's J4014 ratification on the queue says: *"Frame 0 and the payoff still need a real, phone-visible meteor."* v04's payoff (Shot 5, 12.65–16.4 s, under "40–50 AN HOUR · DARK SKY") is ESO `Geminidstimelapse6` src 2.0–5.75 s. J4014's own table lists that clip as **"no real bright meteor"** (the only streak, at 11.16–11.24 s, is a satellite or aircraft). So the payoff fails the condition as written.
- v04 §5.1 item 6 offers "a fainter second ISS meteor around src 79–81 s" as an option. **That's wrong.** My stills at 78.5, 79.3 and 80.1 s show a diffraction-spectrum smear with the on-screen label **"Spectroscopic Footage from Meteor Camera"**, not a meteor streak. From about 80.9 s on, the shot is a studio product shot of the camera. Take this option out of v05.
- The other bright meteor in the same NASA video (a fireball over mountains, around 212 s) carries **"Photo Credit: Alvin Wu"**. It's a third-party still, not cleared, so it's out.
- **What the script lane needs to do (one of these, in v05):**
  (a) Use a real, cleared, phone-visible meteor stretch at the payoff. The candidates on record are the Rezman Observatory `l7740o4HT0g` (CC BY 3.0, real Geminid fireball, but J4041 measured polish_gate luma std 4.51, which fails low detail, plus a label strip), or a stretch of `288_ISSMeteorGeminids` other than 71.1–73.5 s that really shows a meteor (not the spectrum stretch). Check it against the 10 s rule and polish_gate.
  (b) Or ask the Chief to amend the J4014 condition so the payoff can be dark-sky B-roll with no meteor. That's a Chief ruling, not a review call. Until it's recorded, the payoff stays a fail.

### FIX 2: the caption sits in the meteor's path

- Measured from the stills: in the 9:16 crop the meteor head climbs from **62% of frame height at 0.0 s** to 50% (0.4 s), 40% (0.8 s), 29% (1.2 s), 17% (1.6 s) and **10–14% at 1.9–2.4 s**, where it flares. Across the shot it stays 54–61% across the frame.
- v04 puts `HOW MANY METEORS?` in the "upper safe zone, clear of the rising bolide head and flare". But from about 1.5 s the head and flare **are** in the upper zone, centred. So write an exact spec in v05: either the caption sits outside the path (rows 10–62% at 54–62% across, plus the flare's glow), or the caption leaves before the head reaches it (by about 1.2 s if the caption's lower edge is at about 25%). The build must check the frames at 1.6, 1.9 and 2.3 s for overlap.

### For the Chief (no change asked of the writer)

- **The "Illustration" corner label on Shot 2.** `studio/RULES.md` says Shorts carry no corner credit labels. The J4012 exception covers only the ESO credit. The J4041 brief asked for Shot 2 to be "labelled as an illustration", and v04 did that. Either record it as part of this Short's one-off exception, or drop the label. Our own code graphic needs no "Illustration" tag to be honest.
- **Shot 2 is labelled and the Short has one overlay.** The scale-bar beat ("~6 KM ACROSS", "~60 PITCHES") is in the picture itself, so I don't count it as the Short's one overlay. The teaching overlay stays at 12.65 s. No action, unless the Chief reads that rule more strictly.
- The ESO segments, the zero-reuse plan, the 25 fps lengths and the credit placement match J4014. They still need the footage KEEP from the Chief or from a reviewer who can check moving video.

## 4. Next

1. **Script lock: KEEP** (this review, rule E). The spoken lines in v04 are locked as written. Lock conditions: tail of 0.6 s or less, total cut 19.0 s or less, answer start 70% or more, all measured on the VO take.
2. **v05 (script/footage lane, £0):** FIX 1 (payoff meteor, or the Chief's amendment), FIX 2 (caption spec), and take out the false "second ISS meteor at 79–81 s" line. No spoken word changes.
3. Then a footage KEEP on v05's Shot 1 and payoff by a reviewer with recorded moving-video input, then J4015 packaging panel. Everything by **5 Dec 2026, 23:59 UTC**, or J4005 closes no-go.
4. VO, the Shot 2 build and the upload are not released by this review. They wait for cleared footage and the J4005 cohort read.
