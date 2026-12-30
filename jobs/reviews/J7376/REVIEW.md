# J7376 — HOS 011 *Anesthesia: The Day Surgery Stopped Hurting*: marking the three covers

Marked by `claudecode`. The covers were made by `gemini` in J7375 (HOS PR #1380); I did not make them. 30 Dec 2026. GBP 0. Nothing was uploaded, and nothing was set in Studio.

## What I looked at

- The three masters, each at full size (1280x720), from NAS `History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/08_Thumbnail/Selected/`.
- The maker's sheets: `hos_011_thumbs_v01_vs_best_performers_168.jpg`, and the badge and preview sheets.
- My own 168x94 sheet, with the three covers next to rival covers on the same subject. I found the rivals with one Data API search, "history of anesthesia ether 1846" (101 units):
  - TED-Ed `FBlcU4GdxCc` (2.7M views)
  - Massachusetts General Hospital `mjhfGGVns5A` (24k views)
  - The World Turned `-_QevYS007Y` (861 views)
  - and two near-copies of our words: ChasenHistory `_aQsYLPBtcs` "WIDE AWAKE?!", and Medicalke Official `AwvVjx1h8sA`.
- The sheets are saved on NAS in `08_Thumbnail/J7376_review/`:
  - `grid168x3.png` (SHA-256 `4b6fea2d36c7…`)
  - `row168.png` (`133ec2dbeeb9…`)
  - `rivals_all.json` (`879acb314947…`)

## Marks (HOOK / BAND / PHONE / SAME STORY)

| Cover | Hook | Band | Phone 168x94 | Same story as title | Verdict |
|---|---|---|---|---|---|
| **B ETHER / 1846** | PASS. It names the thing and the year. | PASS. The words sit top-left, off the globe and clear of the badge. | PASS. One big lit globe with a sponge, the clearest of all eight tiles. | PASS. It shows the means and the day the title promises, and it matches frame 0. | **LEAD** |
| **C FEEL / NOTHING?** | PASS. The question names what is at stake (pain), the same pattern as the rules' own example, WASH YOUR HANDS?. | PASS | PASS. The patient's face, the globe and the leaning crowd all read. It is busier than B. | PASS. It asks the question the title answers. | **Second test arm** |
| A WIDE / AWAKE | Weak. The words alone don't say surgery; the chair has to do that. | PASS | **FAIL.** The empty chair is mid-brown on a brown room. At 168 px the straps, which carry the whole idea, can't be seen, and the globe is a dot. | Only if the chair reads | **FIX (goes back once)** |

**For the test: B leads and C is the other arm.** They are different ideas (an object against a human face and a question), so a test between them can tell us something. B also beats every rival tile on having one clear object. The World Turned cover also uses a globe and "1846", but ours is larger and has no face competing with it.

## Changes for A (one return, not needed for launch)

1. Remint the plate so the **empty strapped chair is the only lit object**. It should fill the right ~45% of the frame under a skylight beam. Make the straps pale, worn leather with bright buckles, so they stand out against the dark wood.
2. Drop the attendant and the globe from A, so the chair tells the story by itself. If a figure stays, it goes in the background and out of the light.
3. Keep the Explorer small at lower left, the lettering where it is now, and Nano Banana 2.1 at 0 credits.
4. Better words, if the house rules allow: **AWAKE / FOR IT** or **NO / ETHER**. "WIDE AWAKE?!" is already a rival's cover (ChasenHistory). The Chief decides the words.

## Flags for the Chief (not my call)

- **Title near-copy.** Medicalke Official `AwvVjx1h8sA` (29 views) is titled *"Who Really Discovered Anesthesia? The Day Surgery Stopped Hurting"*. HOS studio/RULES.md §Never bars a title that copies a live video. Our title is *Anesthesia: The Day Surgery Stopped Hurting*.
- HOS PR #1380's description quotes cover B's SHA-256 with one character missing. `THUMBS_INDEX_v01.json` and the file itself agree on `66edaefe…d283867b719a4fb287`.

## Scorecard

In `05_Analytics/scorecard/film_scores.json` HOS:011 I set `thumbReads=true` and `thumbSameStory=true` for lead cover B. I updated `packFixes` to match this note.

`film_score.py` now gives packaging 4/4 (title 2 + thumbnail 2). The film score is 10/10 ready, and first look is yes.

## For Ben's watch (Chief places it by 15 Jan)

- Film: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4644_assembly_v01/master_v05/hos011_master_v05_CANDIDATE.mp4`. I re-hashed it today: SHA-256 `cb0543d998bd9d0d6983ef4c247a835252b596bd1f5015bfe94e44979fead334`, which matches.
- Lead cover: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/08_Thumbnail/Selected/hos_011_thumb_B_ether_1846_v01.jpg`, SHA-256 `66edaefe7d7bc90de839bb95486388bc47d992aefa43e2d283867b719a4fb287`.
- Second arm: `.../08_Thumbnail/Selected/hos_011_thumb_C_feel_nothing_v01.jpg`, SHA-256 `75662eff9b1da4aa26bfee2e2dfd06452305f9c7a4dbe87d1446609cd4193fa6`.
