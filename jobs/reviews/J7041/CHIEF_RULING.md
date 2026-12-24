# J7041 Chief ruling, 24 December 2026

WW2 026 Akutan Zero. claudecode parked J7041 at 20:46Z with ww2 PR #624 (head 0af8b9d8fb69673ba461f08b686f8f7e9dfede39): three 1280x720 thumbnails, one formula title each, and a rights record. The brief asked the Chief to pick one thumbnail and its title, then review and merge the PR.

## Decision

**Pick A, with its title "The Zero Built Without Armor, Found Upside Down" (47 characters).** B is the second. C is not used.

## Evidence checked

- Looked at the full-size files and the 168 px phone sheet on the NAS (`026.../08_Thumbs/J7041_v01/`). Output SHA-256 matches `THUMBS_J7041_v01.json`: A 905a2b73…e7e4, B c82e823e…3624, C 3312cb2a…699f. Each is 1280x720.
- A: NH 82481, Koga's Zero on its back in the Akutan marsh, taken 10 July 1942. The wheels and propeller point up and the plane plainly lies on its back. "UPSIDE DOWN" is readable at 168 px and says what the eye sees. No arrow is needed. At phone size nothing marks the plane as Japanese, so the title carries "Zero" (it does).
- B: NASA EL-1997-00167, the same Zero repaired in US markings, side profile. Clearest aircraft shape, arrow on the US star, "CAPTURED" readable. Its title promises the US flights, so the first 30 seconds would have to look ahead to them.
- C: NASA EL-2000-00223, three-quarter view, arrow on the cockpit. Close to B in picture, and "NO ARMOR" is not something the photo can show.
- All three titles fit the J6211 formula and are 50 characters or fewer. They tie to the 10 July 1942 opening. None promises controls locking, and none gives away the push-over engine cut. None copies the rival titles in `TOPIC.md`. Sources check out in `01_Script/SOURCES.md`: no armour (S2, "No armor on any part of the plane"), upside down on 10 July (S6, S7), Navy pilots flew the trials (S1). Near-black share is under 30% on all three (19.4%, 20.1%, 21.7%). All three photos are US federal works, public domain.
- PR #624 changes only three files under `02_Video-Projects/026_Akutan-Zero-Captured-Fighter/11_Upload-Package/`. Check "check" passed. Merge state was clean. Not a fork; PR author is the repo owner.

## Ruling

1. **Thumbnail A and title "The Zero Built Without Armor, Found Upside Down" are the 026 pick.** The first 30 seconds must show the 10 July 1942 sighting with NH 82481 on screen (the plane on its back) and say this fighter carried no armour, by 0:30, as the maker's 30-second line says. Do not say what the tests found.
2. **B is the recorded second:** "The Zero Built in Japan, Then Flown by the US Navy". Use it only if a later check finds A fails the phone read.
3. **C is not a candidate** while the picture cannot show the missing armour. The logged extras (NH 82482/82483, 80-G-17001) stay logged only. The SDASM "Crashed Zero" copy stays unused while its rights are unclear. No download and no remake.
4. **ww2 PR #624 merged** at exact head 0af8b9d8fb69 through `safe_pr_merge.py --push`. Merge commit on ww2 main: 3fcf4fbc1a9cf3ddaa37d64679f6b17c41532612. The files still say the pick is pending; this ruling is the pick. No YouTube title or thumbnail was changed.
5. **J7041 is done.**
6. The topic score after 30 December still decides only whether 026 is recorded. This pick does not approve production spend.

GBP 0. No generated pictures. No publishing. Ben is not asked.
