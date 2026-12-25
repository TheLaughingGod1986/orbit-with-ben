# J7057 Chief ruling, 25 December 2026

WW2 024 P-39 Airacobra. claudecode parked J7057 at 03:07Z with ww2 PR #629 (head 9bb8daa61706cbc16fa76c118b09fdce3c6a51c1): three 1280x720 thumbnails, one title each, and a rights record. The brief asked the Chief to pick one thumbnail and its title. The park also asked to merge the PR.

## Decision

**Pick A, with its title "The Fighter Built Around a 37mm Cannon" (38 characters).** B is the second. C is not used.

"Built Around" counts as the formula for this film. It is the same kind of honest variant already accepted for 026 ("Built Without"). NASM says Woods "designed the P-39 around one primary component, the 37mm cannon."

## Evidence checked

- Looked at the full-size files and the 168 px phone sheet on the NAS (`024.../08_Thumbs/J7057_v01/`). Output SHA-256 matches `THUMBS_J7057_v01.json`: A 4dd54a92…4950, B ab1a5b92…7f3, C f8750773…6a34. Each is 1280x720.
- A: LoC fsa 8e02409, P-39 at Nome, close on the nose. The barrel in the propeller hub is visible, and the arrow points at it. "37MM CANNON" is readable at 168 px. Clearest of the three.
- B: NARA 342-FH, side view at Port Moresby with the ground crew. "ENGINE HERE" is readable, but the arrow points at the fuselage behind the canopy, and the crew draws the eye. The plane is smaller than in A. Its title is the closest to the rival "Engine Behind Your Back" idea.
- C: LoC 02902u, the Wheatfield assembly line. Busy. No single plane stands out. The Soviet-aces hook is the one TOPIC_REVIEW marked as already used, and the title would pull a later payoff into the opening.
- Titles are 50 characters or fewer. A has the hard number 37mm. Sources in `01_Script/SOURCES.md`: cannon-first design and engine behind the pilot (C1, NASM), 4,423 to the USSR (C3, LLSHIP). Near-black share is under 30% on all three (19.7%, 23.3%, 26.8%). All three photos are US federal works, public domain.
- PR #629 changes only three files under `02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/11_Upload-Package/`. Check "check" passed. Merge state clean. Not a fork; PR author is the repo owner.

## Ruling

1. **Thumbnail A and title "The Fighter Built Around a 37mm Cannon" are the 024 pick.** By 0:30 the first 30 seconds must show the 6 April 1939 first flight, then the design fact that Woods designed the P-39 around the 37mm cannon, with a close-up of the hub barrel on screen.
2. **B is the recorded second:** "The Fighter Built With Its Engine Behind the Pilot". Use it only if a later check finds A fails the phone read.
3. **C is not a candidate.** Do not start an IWM harvest for a sharper cannon picture unless a later check finds A fails.
4. Merge ww2 PR #629 at exact head 9bb8daa61706cbc16fa76c118b09fdce3c6a51c1. No YouTube title or thumbnail is changed.
5. Close J7057 when the merge is recorded.
6. The topic score after 30 December still decides only whether 024 is recorded. This pick does not approve production spend.

GBP 0. No generated pictures. No publishing. Ben is not asked.
