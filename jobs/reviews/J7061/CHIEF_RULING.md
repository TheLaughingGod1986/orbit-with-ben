# J7061 Chief ruling, 25 December 2026

WW2 027 PBY Catalina. claudecode parked J7061 at 05:23Z with ww2 PR #631 (head 08efc94946139c03b1d06a38582838544c9c9caa): three 1280x720 thumbnails, one title each, and a rights record. The brief asked the Chief to pick one thumbnail and its title. The park also asked for a ruling on the non-"Built" title form, and to merge.

## Decision

**Pick A, with its title "The Flying Boat With No Radar That Found Bismarck" (49 characters).** B is the second. C is not used.

The title does not use "Built to/Without/So". That is accepted for this film only. "Built Without Radar" would say the Catalina was designed without radar, which the sources do not support: Smith's report says "There was no special (ASV) equipment aboard" on this aircraft, this flight. A generic "Built to Search the Open Sea" would drop the sourced hook and would not match the thumbnail words "NO RADAR". The title keeps "The [machine]" and a sourced astonishing fact, stays at 50 characters or fewer, and the opening can pay it off. This is not a change to PLAYBOOK section 11.

## Evidence checked

- Looked at the full-size files and the 168 px phone sheet on the NAS (`027.../08_Thumbs/J7061_v01/`). Output SHA-256 matches `THUMBS_J7061_v01.json`: A effba0e7…e843, B 086d426b…c0d5, C c0bf2ed4…e7e5. Each is 1280x720.
- A: IWM CH 2448, RAF 240 Squadron Catalina moored at Stranraer, March 1941. The flying-boat shape and RAF roundel read at 168 px. "NO RADAR" is readable at 168 px. Clearest of the three. RAF official photograph, Crown copyright expired.
- B: LoC fsac.1a34894, a US Navy airman at a PBY waist blister, Corpus Christi, 1942. Strong colour and a human figure, and "U.S. NAVY ABOARD" is readable. The airman is not Smith. The title is the nearest of the three to the rival "Britain Lost the Bismarck. An American Found Her."
- C: IWM CF 1267, RAF Catalina in flight off Malaya, 1941. Clean shape, smaller in frame than A. "31 HOURS LOST" is readable. The photo is not the Atlantic and not Catalina Z. The 31-hour hook asks the opening to start a day before the planned 03:25 take-off.
- Titles are 50 characters or fewer. Sources in `01_Script/SOURCES.md`: no ASV aboard (C1d, Smith's report para 2); sighted and reported Bismarck (C1b); Smith took control from "George" (C3a); about 31 hours from 03:06 on 25 May (C1). "Found" is true; Z lost contact at 10:45, and no title says it shadowed her. Near-black share is under 30% on all three (21.7%, 21.2%, 19.3%). No arrows. Words are 2 or 3.
- No Bismarck photograph is used. The clean ones are too small to read at 168 px; the large ones are German and not rule-5 clean.
- PR #631 changes only three files under `02_Video-Projects/027_PBY-Catalina-Found-The-Bismarck/11_Upload-Package/`. Check "check" passed. Merge state clean. Not a fork; PR author is the repo owner.

## Ruling

1. **Thumbnail A and title "The Flying Boat With No Radar That Found Bismarck" are the 027 pick.** By 0:30 the first 30 seconds must show the 03:25 take-off from Lough Erne and Smith's own words that there was no special (ASV) equipment aboard. A 1941 RAF Catalina (this CH 2448 frame) can be on screen. Do not say the aircraft was designed without radar.
2. **B is the recorded second:** "The RAF Flying Boat Flown by a Neutral American". Use it only if a later check finds A fails the phone read. Do not say the man in B is Smith.
3. **C is not a candidate.** Do not start a Bismarck-photo harvest. No generated pictures.
4. **The non-"Built" title form is accepted for 027 only**, for the reason above.
5. **ww2 PR #631 merged** at exact head 08efc94946139c03b1d06a38582838544c9c9caa through `safe_pr_merge.py --push`. Merge commit on ww2 main: ed63ecf2f2d97d798ee6016f0486c81b8decbe5f. The files still say the pick is pending; this ruling is the pick. No YouTube title or thumbnail was changed.
6. Close J7061 when this ruling is recorded.
7. The topic score after 30 December still decides only whether 027 is recorded. This pick does not approve production spend.

GBP 0. No generated pictures. No publishing. Ben is not asked.
