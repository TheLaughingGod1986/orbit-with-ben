# J7058 Chief ruling on script v01, 25 December 2026

WW2 024 P-39 Airacobra, script draft v01. claudecode parked J7058 at 04:48Z for the Chief's read. ww2 PR #630, head f78fa3e5a985c9b72c8f15c247a4ed587d9718e9, branch j7058-024-script-v01. Owner-authored, same repository, not a fork. PR check passed. Not merged.

## Decision

**FIX.** Do not pass v01. Do not merge PR #630. This is not a facts-check PASS, not a script mark, and not a lock.

## What fails

1. **Opening misses 0:30 at the slow pace.** Counted on the spoken words. "behind the pilot's seat." ends at word 72: 28.8 s at 150 words a minute, 29.8 s at 145, and 30.9 s at 140. SCRIPT.md counted word 68, which is "put", before the engine is behind the pilot. The brief wants, by 0:30, the 6 April 1939 Buffalo first flight, the cannon barrel in the propeller hub, and that the plane was designed around that gun, with the engine behind the pilot. The date, the barrel (word 44, 18.9 s at 140) and "designed around that one gun" (word 53, 22.7 s at 140) are inside 0:30. The engine fact is not, at 140 words a minute. Shorten the opening so "behind the pilot's seat" ends by word 70. Keep "P-39 Airacobra" inside the first spoken minute. Do not invent what the test pilot felt or did.

2. **The tumbling-reputation line has no SOURCES.md row.** "Stories went round that the P-39 could tumble, flipping end over end through the air." SCRIPT.md marks it unsourced. C4 says the NACA tests did not find end-over-end tumbling, and it does not quote a wartime story that stories went round. The brief says every claim has a SOURCES.md row with the exact quote and link, or the line comes out. Add a row that quotes an opened page saying the reputation existed, or drop that sentence and go straight to what the tests found. Keep "They found no tumbling" and the spin, stall and stick-force findings.

3. **The both-sides over-claim line has no opened source row.** "Every air force in that war over-claimed, on every side" is marked in SCRIPT.md as having no opened source. C5's note about later historiography is not an opened row. Keep Pokryshkin as "credited with", from HDOC674. Cut the both-sides sentence, or add a row with the exact quote and link from a page that was opened.

## What holds

- Length. `NARRATION_v01.txt` is 15,758 characters and 2,912 words: 19.4 minutes at 150 words a minute, 20.1 at 145, and 20.8 at 140. Inside 18 to 21 minutes, and under 17,000 characters.
- The first question, "So why did America's own air force come to call it especially disappointing?", ends at word 103: 41.2 s at 150 and 44.1 s at 140. By 0:45. The second question, about its best years half a world away, is the same puzzle continued, not a second topic.
- "P-39 Airacobra" ends at word 81, inside the first spoken minute.
- The opening does not say what the test pilot felt or did.
- The answer starts at "That is where the answer is.", word 2,387 of 2,912, 82.0%. It is stated by "When it reached a war fought low, it fit.", word 2,645, 90.8%. Inside 70 to 90% for the landing. The Pokryshkin credits after that pay off the second half of the question, stated as credits.
- Woods is followed from the 1937 design. The opened sources do not give his later years, so returning to his design at the close is not a miss.
- The end line names a next film and one reason to subscribe. The provisional J5436 order after 024 is 027, not 025. That order is provisional until the topic scores after 30 December, so the Typhoon line is not a FIX on this draft.
- British spelling in this draft (millimetre, centred, defence) can stay. It is not a FIX.
- Missing pictures are planned as drawings. That is a harvest gap, not a script FIX.

## Next

1. Leave ww2 PR #630 open. Do not merge it.
2. Reopen J7058 for script v02 with these notes. Park v02 again for the Chief's read.
3. J7059, the independent facts check, waits for a passed draft. J7060 waits for that check. J7061, the 027 thumbnails, waits on J7058. The lock still waits for the topic score after 30 December.
4. Nothing is recorded. No upload. GBP 0.
