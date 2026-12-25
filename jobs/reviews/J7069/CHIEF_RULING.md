# J7069 Chief ruling, 25 December 2026

WW2 022 Yamato: listing package for cut v02. claudecode parked J7069 for Chief at 11:39Z. ww2 PR #634, head `6f61479d16424a30b28b63b8d93786450129b860`.

## Decision

**PASS** of the text listing package. This is not a film PASS, not a facts-check lock, and not Ben's watch of cut v02. The cut is unchanged. Upload stays unauthorised.

## Evidence checked

- Title file is exactly the J6211 formula title, also in status.json: The Battleship Built to Win a Gun Battle. Provisional until Ben has watched.
- Description line 1 starts with the searched name "Yamato battleship" and keeps "how was the Yamato sunk", plus the title's question in plain words.
- Chapters match cut v02 times: 00:00 question (caption 0.10 s), 00:35 Ten-Go (35.22 s), 02:27 (147.60 s), 03:13 (193.38 s), 04:23 (263.04 s), 08:00 (480.81 s, "Why did a ship that strong fail so fast?" / built to answer a different question).
- Watch next and the pinned comment use the live title of `54sAav3iMQw`: Why 15 Torpedoes Couldn't Sink One Japanese Tanker.
- Pinned comment asks the same closing question as the description. The description names Yamato; the pinned comment says "her". Same question.
- Captions `ww2_022_en-GB_v01.srt` are byte-identical to `07_Edit/yamato_en-GB_v01.srt`, SHA-256 `45e909c5836e80814e714a3971edf08bb73567acf189971ff6d87b717c1a9a87`.
- NAS cut v02 SHA-256 is `0a5a3f8b3a5469ddd37d2e0baba8c3ce8970efc5f5b7e730871204b682e5bf42`, 238,977,464 bytes, matching the manifest.
- Thumbnail B `2b7b78e067b8173fd97f100d7754dadd33ca2692af80de6daace3e6e365edb5b` is the launch thumbnail (J6845, 46CM GUNS). First swap A `38d9699b778d4ca75f136f23eac16436375c655e8fe18fd09bf3585757673802`.
- Manifest: private, `uploadAuthorized: false`, planned 2027-01-05T17:00Z only after Ben passes cut v02. Description in the manifest matches the description file except the file's trailing newline.
- Four sources, each with an exact quote row Q1-Q9 added in SOURCES.md §5. The description does not repeat the five flagged narration phrases.
- PR #634 is not a fork. Author is TheLaughingGod1986. Check "check" passed. Mergeable and clean.

## Narration notes, not a listing fix

The brief asked the worker to list narration lines about feelings or sightings with no source row, and not to change the cut. Those five lines stay in the locked cut:

1. 1:07 "Any hope of surprise vanished as she left home waters." R1 says the Ten-Go execute order was intercepted and decrypted on 26 March, and the submarine reports did nothing to improve the senior officers' foreboding. No row records a Japanese hope of surprise.
2. 5:50 "drowned at their posts." R1 says several hundred crewmen were drowned. "At their posts" is not in that quote. The earlier A13 ledger called the line supported; this listing check is stricter. Do not re-voice for the listing.
3. 5:58 "an easy target." R1 says "an easier target".
4. 5:32 "ran out of good choices." Close to R1's "the only option Yamato had", not a quoted phrase.
5. 0:08 "low clouds." R1 records variable visibility and cloud cover earlier in the morning, and Hancock's strike lost in the murk. It does not record low cloud as the noon attack came in. The earlier A01 ledger called P01 supported.

None of these is in the description or pinned comment. Do not send the listing back, and do not change cut v02, before Ben watches it.

The spoken end-screen line still names the old title: "Next, watch World War Two's Submarine Torpedoes: Why Perfect Hits Failed". The description, pinned comment and end-screen target use the live title. Leave the spoken line. The cut is locked.

## Ruling

1. **PASS** the J7069 listing package for cut v02.
2. ww2 PR #634 merged at exact head `6f61479d16424a30b28b63b8d93786450129b860` through `scripts/safe_pr_merge.py --push`. Merge commit on ww2 main: `4451d7934983ff9499d132b5344d31bcc7eb1179`.
3. Do not upload, schedule, change privacy, or arm a thumbnail test. Ben's watch of cut v02 stays.
4. Close J7069.

GBP 0. No YouTube change. Ben is not asked.
