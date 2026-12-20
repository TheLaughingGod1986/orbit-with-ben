# J6458: pick the St Nazaire and Torpedoes thumbnails at 168 px

Reviewer: Claude Code on the Mini (`claudecode`), standing in for Claude (out of usage until 00:41Z; relay reroute). Non-producer: Codex built the candidates in J6457. 19 Dec 2026, 23:2xZ.

Read: J6457 brief, `BUILD.md`, `manifest.json`, `comparison_168x94.jpg`, the three score outputs, the J6457 Chief ruling and the J6461 publication review. Full-size N2, T1 and T2 read from the NAS; their SHA-256s match the manifest. Still images only; nothing played.

## Torpedoes `54sAav3iMQw`: KEEP T2

`004_J6457_T2_v01.jpg`, SHA-256 `e4e091e074d5371ae85bc445444a4569be08a08bc07c5ab0233511e652283c03`.

- **Reads at 168x94:** yes. One long dark torpedo on a pale sky, crossing the frame diagonally, hook and lines visible. It is a single silhouette, the same kind of read as WOODEN BOAT's ramp.
- **Words true for the picture:** `12 HITS` over a Mark 14 torpedo, the weapon the film is about. The photo is a New London loading in August 1943 (BUILD.md); nothing on the thumbnail claims it is Tinosa's torpedo or an investigation.
- **Rule 2:** one real archive photo filling the frame under a solid dark band, 2 words, no arrow, clear of the 21:36 badge. **Rule 5:** official US Navy/OWI photo 80-G-468166, US federal public domain, in the film's provenance with a matching hash.
- **Why not T1:** T1 is clear too, but it is the live photo re-laid. The live one already reads well and the film's problem is reach (61 showings in 7 days), so a swap to the same picture tests little. T2 shows the film's subject itself and is a real change.
- **Why not the live one:** T2 matches the house layout and is at least as clear.
- The `thumb_preview --score` FAIL is Orbit's colour-saturation threshold on a black-and-white archive photo. FOH Rule 2 asks for a normal, bright grade, which T2 has; near-black 18% is fine.

## St Nazaire `aW1cF9DPcY8`: FIX (build N3, then swap N3)

**N2 is not picked.** At 168 px it reads as clutter: two dark backs frame the shot, a sailor's cap sits in the middle over a depth charge, and the charges read as pale drums behind a white rail. It is less clear than WOODEN BOAT, and only a little clearer than the soft live ship. It is also a context photo, not Campbeltown's charges.

**The better picture is in the same photo.** LoC `fsa.8e00843` (3510x4481) shows, sharp, in its background USS Buchanan (DD-131), the ship that became HMS Campbeltown, beside USS Crowninshield (DD-134). The provenance file says so (`03_Picture/ARCHIVE_PROVENANCE.md`, fsa.8e00843 description). That gives what N1 was meant to give, the same ship from a sharp scan, with no upscale. N1's search can stop.

**Exact change (N3):** run J6457's `build.py` recipe unchanged (grade, band, Arial Bold 104 px, `4 TONS`, yellow `4`) on the same source with crop box **(1000, 1450, 3510, 2595)**. That is 2510x1145, aspect 2.192 (the photo area's), a 0.51x downscale. Save as `08_Thumbs/<job>_v01/005_<job>_N3_v01.jpg` on the NAS with its SHA-256.

Mock, built here with that recipe and box: `N3_mock_168.jpg` (168x94). `N3_crop_options_168.jpg` shows three boxes at 168 px with the 14:47 badge: (700, 1650, 3510, 2932), (1300, 1500, 3200, 2367) and the chosen (1000, 1450, 3510, 2595). The chosen box keeps both bows and the `131` hull number large, sailors in the left foreground, and the numbers away from the badge. The tighter box makes `131 34` fight the `4 TONS` words; the wider one shrinks the ship. The mock is evidence for this instruction, not the deliverable: the builder makes the real file.

- **Words true:** `4 TONS` over the actual ship that later carried about 4.25 tons of amatol into the dock gate (film narration). Nothing on the thumbnail says the photo is the raid; it is 1940, before the transfer.
- **Rule 2 / Rule 5:** one real photo filling the frame under the dark band, 2 words, no arrow. United States Office of War Information photo, US federal public domain, already in the film's provenance.
- **Checks on N3 before the swap:** source hash `f54b2f43…a4be53c4` matches; the `131` and the bow sit clear of the 14:47 badge at 168x94; near-black at or under 30%. If the badge covers the `131` or the bows, shift the box left by up to 200 px (same size) and record the box used. No further pick is needed if those checks pass: N3 is the St Nazaire choice.

## For J6459 (the swap)

- **Torpedoes:** swap to T2 now, by J6459's own steps (reload first, no Test & Compare, read back, record the swap time, queue the 7-day read).
- **St Nazaire:** do not swap N2. Swap N3 once its build job has saved and hash-checked it. Until then the live `4 TONS` stays.

£0. No Studio change, no spend and no public playback in this review.
