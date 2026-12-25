# J7054 Chief ruling on script v01, 25 December 2026

WW2 026 Akutan Zero, script v01. claudecode parked J7054 at 02:36Z for the Chief's read. ww2 PR #628, head 4ec0627a9bb4f1352484f9e17bafcb14e78a9e31, branch j7054-026-script-v01. Owner-authored, same repository, not a fork. PR check passed. Not merged.

## Decision

**FIX.** Do not pass v01. Do not merge PR #628. This is not a facts-check PASS, not a script mark, and not a lock.

## What fails

1. Length. `NARRATION_v01.txt` is 11,121 characters and 2,077 words: 13.8 minutes at 150 words a minute, 14.3 at 145, and 14.8 at 140. The brief is 18 to 21 minutes, and at most 17,000 characters. Do not pad. Reach 18 minutes with sourced beats only. Rows already on file that v01 does not use include S1: the slow rate of roll at high speed, the roll faster from right to left than from left to right, the engine unable to keep running under negative acceleration, slight tail flutter at 313 mph indicated, and 326 mph at 15,000 ft. The Thies transcript (S7) is a long interview; use only lines that quote the page. Do not use the Sanders / 20 September / 24 flights detail while it stays secondary, and do not bring back the wingmen story, the torque recollection, or the admiral recollection.

2. Opening. Counted on the spoken words. "lay a Japanese Zero" ends at word 82: 32.8 s at 150, 35.1 s at 140. "It was on its back." ends at word 87: 34.8 s at 150, 37.3 s at 140. "It was upside down." ends at word 103: 41.2 s at 150, 44.1 s at 140. "There was no armour on any part of the plane." ends at word 132: 52.8 s at 150, 56.6 s at 140. The brief wants, by 0:30, the 10 July 1942 lost patrol over Akutan, the sick crewman seeing the fighter on its back, and that this fighter carried no armour. The date is in the first sentence. The upside-down Zero and the no-armour line are both after 0:30. Do not say what the tests found.

3. Question. "So what would a single wrecked Zero tell American pilots that they could not learn any other way?" ends at word 176: 70.4 s at 150, 75.4 s at 140. The brief wants one question by 0:45.

4. Sources. "The Navy would later call it the first Zero captured intact" has no SOURCES.md row. The NH 82481 caption "first captured intact for flight-tests" is quoted in `11_Upload-Package/THUMBS_TITLES_J7041.md`, not in SOURCES.md. "That day, two dive bombers and one Zero, all damaged over Dutch Harbor, did not get back to their carriers" is marked in SCRIPT.md as a new S3 quote that is not in SOURCES.md. Add both rows with the exact quote and link, or leave those lines out.

## What holds

- "Japanese Zero" is inside the first spoken minute.
- The opening does not say what the tests found.
- The answer, the high-speed reversal and the push-over cut-out, starts near 74% and is stated by about 82%, inside 70 to 90%.
- The end line names the next film and one reason to subscribe.
- Koga's death is stated plainly. The wingmen story stays out.

## Next

1. Leave ww2 PR #628 open. Do not merge it.
2. Reopen J7054 for script v02 with these notes. Park v02 again for the Chief's read.
3. J7055, the independent facts check, waits for a passed draft. J7056 waits for that check. J7057 waits on J7054. The lock still waits for the topic score after 30 December.
4. Nothing is recorded. No upload. GBP 0.
