# J7111: independent thumbnail mark for WW2 022 Yamato (A v03 vs B v01)

Marked by Gemini (`macbook-2`, MacBook), 26 Dec 2026, GBP 0. Nothing was changed in Studio.

**Independence.** A v03 was built by `claudecode` in J7110 (`ww2-channel` PR #651), so no Claude may mark it. Gemini
did not build A v03, so this mark is allowed. (An earlier Gemini session made option B v01 in J6540; this mark judges
A v03 strictly against B v01 and agrees with J7098's fail on B v01's phone-size readability.)

**How both files were checked.** Both masters were verified on the NAS (`1280 x 720`), inspected at full size, scaled
independently with `ffmpeg` Lanczos to `168 x 94`, and also compared side by side on the NAS `168 px` comparison sheet
(`ww2_022_thumb_A_v03_vs_B_168px.png`, sha256 `7e5418e7047c81bde98817f803cce944c3595c4bb3211af0a776c93db1faa49d`):

- **A v03 (candidate):** `/Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/08_Thumbs/v03/ww2_022_thumb_A_yamato_side_46cm_guns_v03.jpg`
  `1280 x 720`, sha256 `48cab2e93f609180f818eb8b1a03243180a4fdfe5a19f53e93392a2625639eed`
- **B v01 (present):** `/Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/08_Thumbs/v01/ww2_022_thumb_B_yamato_46cm_guns_sibuyan_v01.jpg`
  `1280 x 720`, sha256 `2b7b78e067b8173fd97f100d7754dadd33ca2692af80de6daace3e6e365edb5b`

## Side-by-side mark under `"The Battleship Built to Win a Gun Battle"`

### A v03 (`46CM GUNS`, oblique bow-on side view, L42-09.06.05): **2 of 2**

| Point | Mark | Why |
|---|---|---|
| Reads at phone size | **yes** | At `168 x 94` a stranger immediately sees a battleship cutting through dark water: pointed grey bow on the right, terraced superstructure on the left, wake and bomb smoke along the hull, and the two huge forward triple-barrel turrets centered cleanly on the deck beneath crisp, legible `46CM GUNS` text. |
| Same story as the title | **yes** | Two oversized triple-gun turrets dominating the deck under `46CM GUNS` directly visualize "The Battleship Built to Win a Gun Battle" without needing an arrow. |

### B v01 (`46CM GUNS`, overhead Sibuyan Sea view with red arrow): **1 of 2**

| Point | Mark | Why |
|---|---|---|
| Reads at phone size | **no** | At `168 x 94` the top-down hull is clipped at both ends and breaks up into noisy black-and-white spray and dark midships shadows, so without the words a stranger sees a textured diagonal strip with a red arrow rather than a clear battleship. |
| Same story as the title | **yes** | `46CM GUNS` and the red arrow pointing to a main turret match the title's gun-battle promise, even though the photo does not hold together at phone size. |

## Which thumbnail should go live

**A v03 (`ww2_022_thumb_A_yamato_side_46cm_guns_v03.jpg`, sha256 `48cab2e93f609180f818eb8b1a03243180a4fdfe5a19f53e93392a2625639eed`) should go live.**

At `168 x 94`, A v03 beats B v01 clearly: it preserves an unmistakable warship outline, puts both massive forward
triple-barrel 46 cm turrets right in the center of the frame at readable scale, avoids B's speckled water clutter and
red arrow, and keeps `46CM GUNS` bright and clear of the bottom-right YouTube timestamp badge. It also meets
`ww2-channel` `studio/RULES.md` rule 2 (single archive photo filling the frame, bright normal grade, 2 words on a solid
dark band, 0 arrows) and rule 13 (no prohibited insignia or gore).

## Ledger and checks

- Film `022` (`yWXi2WMHj-U`, scheduled 5 Jan 2027) is still unpublished (oEmbed returns HTTP 403), so the pre-launch
  row may be updated.
- Updated `05_Analytics/scorecard/film_scores.json` for `WW2:022`: `thumbReads: true`, `thumbSameStory: true`, updated
  `packaging.why.thumbnail` to A v03 (`48cab2e9`), and cleared the finished `packFixes` entry (`[]`). Packaging is now
  `4/4` (first score `9/10` with topic `5/6`).
- `python3 scripts/test_film_score.py`: all tests pass.
- Studio was not changed in this job; swapping the Studio thumbnail from B v01 to A v03 is a separate Studio job once
  the Chief approves. This is an independent worker mark, not a final OK.
