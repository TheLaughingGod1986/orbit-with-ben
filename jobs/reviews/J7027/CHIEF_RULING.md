# J7027 Chief ruling, 24 December 2026

WW2 013 Ghost Army. claudecode blocked J7027 at 21:12Z: the v03 watch card WW2:013 is with Ben (due 27 Dec 17:00 London), and the job was parked for the Chief to merge ww2 PR #623 (head 66a39a0e4833b7c9ca8ba2d56c20b6d4b4e9d369) and OWB PR #2286 (head f8bd442ef71f24f5c4cf2dd42366bda912cd99f2), and to rule on the two later shell sentences.

## Decision

**The v03 records pass as a candidate. This is not a film PASS and not Ben's OK.** J7027 stays blocked on Ben's watch of v03. No v04 and no new voice take.

## Evidence checked

- NAS ghost_army_v03.mp4 SHA-256 is 2ade7175d1fd8b75aa4c34c810b011167f92d7ede33fe2b6c4f74aa8584593ff, matching CUT_V03_RECEIPT.json and PACKAGE_MANIFEST_v03.json. Size 1,082,532,480 bytes.
- The v02 file beside it, ghost_army_cut_candidate_v02.mp4, is still 47cf6dac60b201ba08c75b039f706f80d398ff4f2104376696b27c70feba697d.
- opening.txt is the brief's line: one American division near Viersen, and "if a German shell hit" rather than "when".
- v03 captions SHA-256 is 6f84a4044cad1ce33be27bc49e1bdc82f5ccbdd275b448b3432e734514b19c3b. The first cues carry the corrected opening. Cue 7, "Four soldiers could walk out", still starts at 00:00:21,140.
- Both files run 1165.625 s and have 27,975 video frames. AAC packet hashes from 20.992 s are identical: 53,654 packets, 0 differences. The same holds from 21.141 s.
- ww2 PR #623 changes only the J7027 records, sources, captions and PACKAGE_MANIFEST_v03.json. It does not replace PACKAGE_MANIFEST.json. Check "check" passed. Not a fork; author is the repo owner.
- OWB PR #2286 adds the two ledger lines for one take, ghost_army_opening_v04, 267 characters. Check "check" passed. Not a fork; author is the repo owner.

## Ruling

1. **ww2 PR #623 merged** at exact head 66a39a0e4833 through safe_pr_merge.py --push. Merge commit on ww2 main: c138732c78d1ba7359f76976e62bfd0a770ada4b.
2. **OWB PR #2286 merged** at exact head f8bd442ef71f through safe_pr_merge.py --push. Merge commit on OWB main: 2573d7d7ac74028f366a9bc8b2573d0e8478c4bb.
3. **Ben's watch stays.** Card WW2:013 v03, due 27 Dec 17:00 London. If he does not OK v03, J6780 uses v02, which he already passed, with the division correction written underneath, as the card says.
4. **Shells, VO about 9:28 (Brest).** The official history says the dummy flash batteries at Brest received some 20-25 rounds of enemy fire. It does not say shells rained around rubber tanks and sound trucks, or that crews patched shredded canvas under fire. Leave the line in the cut Ben is watching. Do not treat it as a quoted source for rubber tanks. Do not make a v04 before he rules on v03.
5. **Shells, VO about 15:34 (Viersen).** The Viersen official history has no enemy guns hammering the empty fields or shredding rubber tanks. Do not keep that sentence as a sourced fact for release. Do not re-speak it tonight, and do not spend another take. Before J6780 uploads, if no quoted source is on file, that sentence needs a correction that does not alter the cut Ben is watching unless he asks. The planned v02 description correction covers only the two-divisions error, not this sentence.
6. **J7027 is not done.** It remains blocked on Ben's v03 watch.

GBP 0. No new ElevenLabs take. No upload, schedule or privacy change.
