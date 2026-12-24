# J7040 Chief ruling, 24 December 2026

WW2 028 B-17 ball turret. claudecode parked J7040 at 20:20Z with ww2 PR #622 (head 9ca643d549cd359d59a6c15e2c9279eeeef1ed11): three 1280x720 thumbnails, one formula title each, and eight logged NARA close-ups. The brief asked the Chief to pick one thumbnail and its title, then review and merge the PR.

## Decision

**Pick A, with its title "The Gun Turret Built to Hang Under a Bomber" (43 characters).** B is the second. C is not used.

## Evidence checked

- Looked at the full-size files and the 168 px phone sheet on the NAS (`028.../08_Thumbs/J7040_v01/`). Output SHA-256 matches `THUMBS_J7040_v01.json`: A 6b0fe7ae…f02f, B a3c576fc…8d22, C 45f7bb04…eeabb. Each is 1280x720.
- A: NARA 204843302, a 303rd Bomb Group B-17 in flak. The yellow arrow lands on the ball under the belly. "MAN INSIDE" is readable at 168 px. The ball is small at phone size, but the arrow finds it.
- B: Memphis Belle side profile. Clearest aircraft shape of the three, arrow on the ball, "CURLED INSIDE" readable. The picture does not show a curled gunner, so the title's promise has to be paid in the first 30 seconds by a cutaway or drawing.
- C: Maynard Smith at a waist gun, not in the ball turret. "NO CHUTE" is not shown by the picture, and it sits close to the rival title "Inside the B-17 Ball Turret: 44 Inches, No Parachute".
- All three titles stay inside the J6211 formula, are 50 characters or fewer, and do not say whether Magee lives. Near-black share is under 30% on all three (18.9%, 19.7%, 18.7%).
- PR #622 changes only three files under `02_Video-Projects/028_B-17-Ball-Turret-Gunner/11_Upload-Package/`. Check "check" passed. Merge state was clean. Author is the repo owner.

## Ruling

1. **Thumbnail A and title "The Gun Turret Built to Hang Under a Bomber" are the 028 pick.** The first 30 seconds must show the steel ball hanging under the bomber, with Magee inside as the flak hits, by 0:30, as the maker's 30-second line says.
2. **B is the recorded second:** "The Turret Built to Fold a Gunner Into a Ball". Use it only if a later check finds A fails the phone read.
3. **C is not a candidate** while the photo shows a waist gun. The logged close-ups, especially NARA 204879271, stay logged only. No download and no remake.
4. **ww2 PR #622 merged** at exact head 9ca643d549 through `safe_pr_merge.py --push`. Merge commit on ww2 main: c0f45acc9fb4d9cb75fe2dcd511300fce0491f66. The files still say the pick is pending; this ruling is the pick. No YouTube title or thumbnail was changed.
5. **J7040 is done.** J7041 (026 Akutan Zero thumbnails, after J7040) can start.
6. The topic score after 30 December still decides only whether 028 is recorded. This pick does not approve production spend.

GBP 0. No generated pictures. No publishing. Ben is not asked.
