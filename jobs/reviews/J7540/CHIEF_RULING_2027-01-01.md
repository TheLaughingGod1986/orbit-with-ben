# J7540: FIX willow-run wave count before merge

Chief review sweep, 1 January 2027, about 08:20 London. PR #2514 head 0760984c9e559bbdf138a56a82e674a9f07b1ccf is not merged.

## Verdict

FIX. Do not merge PR #2514 yet.

The fw190, p-40 and mig 15 wave rows match the saved reads and the hand counts: fw190 7 hits / 949,468 views / 7 small; p-40 8 / 1,037,465 / 5; mig 15 5 / 579,608 / 2. Film 007 stays out.

WW2:idea-willowrun is short by one video. WFLtDYAriCE, Mr. WWII, "German POWs Laughed At American Factories—Then They Saw This Michigan Plant!", was left out because the title does not name Willow Run. The public description does: "A B-24 Liberator rolls out of Ford's Willow Run bomber plant in Michigan." It is English, 13.1 minutes, 291,307 views, 1,430 subscribers, and 58.6 days old, so it meets the wave rule and is really about the subject.

## Required correction

1. On PR #2514, set WW2:idea-willowrun wave to hits 3, views 414,520, small 3, at 2027-01-01, days 90. 59,845 + 63,368 + 291,307 = 414,520. All three channels are under 25,000 subscribers. scorecard.py marks a wave strong when small is at least 3.
2. Add "willow run b-24" to WW2:idea-willowrun topicResearch.phrases so a later reviewed run is not refused. Keep the existing "willow run" phrase.
3. Update jobs/reviews/J7540/REVIEW.md to record that WFLtDYAriCE is counted, and why.
4. Return the updated PR for Chief review. Do not merge it in the correction run. No new YouTube search is required. GBP 0.

Optional pattern notes (fw190 plural s?, and Ford's bomber factory) are not required for this correction.
