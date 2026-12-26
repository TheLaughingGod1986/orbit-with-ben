# J7098: thumbnail marks for WW2 013 Ghost Army and WW2 022 Yamato

Marked by claudecode (Mac mini, claude-opus-5-5), 26 Dec 2026, GBP 0. Nothing was changed in Studio.

**Who made what.** Ghost Army thumb_A_v03 was made by macbook-2 (J6544) and recropped by codex (J6624). Yamato option B
was made by gemini (J6540). claudecode made neither file, so this mark is allowed. Something to know: an earlier
claudecode session *picked* B from the three Yamato options in J6845 (it did not make it). This mark is stricter than
that pick and comes out differently.

**How they were checked.** Both files were copied from the NAS and their hashes matched the brief. Each was viewed at
1280 x 720 and scaled with Lanczos to 168 x 94, then viewed at that true size:

- `/Volumes/data/studio-live/ww2/02_Video-Projects/013_WW2-Ghost-Army-Inflatable-Tanks/03_Picture/thumbs/thumb_A_v03.png`
  sha256 74073f592999c9b64e7737b492eba09ac6aacea31718db027f7adbbaa96b8cdc
- `/Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/08_Thumbs/v01/ww2_022_thumb_B_yamato_46cm_guns_sibuyan_v01.jpg`
  sha256 2b7b78e067b8173fd97f100d7754dadd33ca2692af80de6daace3e6e365edb5b

## WW2:013, "The Rubber Tanks Built to Fool Germany": RUBBER TANK, 2 of 2

| Point | Mark | Why |
|---|---|---|
| Reads at phone size | **yes** | At 168 px you can still see the long gun barrel, the round turret and a soldier standing at each end. That is the outline of a tank, with men for scale, and "RUBBER TANK" can be read. The flat, wrinkled hull is what gives the fake away, and that is the point of the picture. |
| Same story as the title | **yes** | A rubber tank beside real soldiers is the title's "rubber tanks built to fool" promise in one frame. |

On the earlier worry: without its words the hull does read as a grey sheet. But the barrel and turret still read as
a tank at 168 px, and the words are part of the thumbnail. No fix needed.

## WW2:022, "The Battleship Built to Win a Gun Battle": 46CM GUNS, 1 of 2

| Point | Mark | Why |
|---|---|---|
| Reads at phone size | **no** | At 168 px the top-down deck, cut off at both ends, turns into a grey diagonal band among white spray blobs. The turrets are a few pixels wide and the ship has no outline, so a stranger could not say it is a battleship without the words. |
| Same story as the title | **yes** | "46CM GUNS" plus an arrow on a main turret is the title's promise of a ship built for a gun battle. |

**Cheapest fix.** None of the three existing options earns both points as it stands:
- A v02 (`08_Thumbs/v02/..._72000_tons_v02.jpg`, sha256 38d9699b...) reads clearly at 168 px: a side-on ship under bomb smoke. But "72,000 TONS" is the old title's hook, so swapping to it would trade one point for the other.
- C has no words and is a thin, dark strip at phone size.

The cheapest fix that earns both points: rebuild A v02 from its recipe (`08_Thumbs/build_thumbnail_A_v02.py`, photo
L42-09.06.05, same crop) with B's words "46CM GUNS" on the band. That is a config change and costs GBP 0. Then
mark it again, by someone who did not make it. This is recorded in `packFixes`.

## Ledger

`05_Analytics/scorecard/film_scores.json`: WW2:013 thumbReads true, thumbSameStory true (packaging 10/10). WW2:022
thumbReads false, thumbSameStory true, plus a packFixes entry (packaging 9/10). `scripts/test_film_score.py`: 11 tests OK.
Both films are still unpublished: 022 yWXi2WMHj-U oEmbed returns 403 (private), so the rows can still be changed.
This is a worker mark, not a final OK.
