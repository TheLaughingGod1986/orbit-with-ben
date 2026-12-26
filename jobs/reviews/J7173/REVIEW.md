# J7173: WW2 024 P-39 — non-maker visual sign-off on D4_zeros_above v02b

Reviewer: `claudecode` (not the maker; `gemini` built the fix in J7172). Scope: `D4_zeros_above.png` only. Records: ww2 PR #687 (branch `gemini/J7172-024-d4-fix`). Follows the J7169 FIX (OWB PR #2323).

## Verdict: **KEEP**

## Files checked
- NAS `studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/03_Picture/harvest_v01/diagrams_v02/D4_zeros_above.png`: 1920x1080, 60,275 B, sha256 `4980c2cbb4b7c16a03412ddaea4994a4463c30573606e3f90d83ae7d534547db`. Matches the brief and PR #687's manifest.
- NAS `contact_sheet_diagrams_v02.jpg`: 224,402 B, sha256 `9980fe6ea5e92b1da5ef138737389519931d4be60d267c8181ded99a5e6fba59`. Matches.

## 1. Climb path sits on the P-39 and stops at the cap: PASS
- I viewed the image full size. The dashed path is at x≈882, straight above the P-39 canopy (canopy x≈865-910). Pixel read down column 882: the canopy top is at y≈674, and the dashes run y≈534-662, so the path starts about 10 px above the canopy.
- The dashes stop at y≈534, just under the red cap T-bar (y≈516-530, x≈805-960). That leaves a gap of about 4 px, so the path stops dead at the cap. The bar sits on the dashed ceiling line at y≈522.
- J7169's fault (the path floating about 340 px right of the plane) is gone. Now you can see straight away whose climb is capped.

## 2. X / `Zeros above` / `Cannot climb`: PASS
- The red `X` spans y≈456-502 and x≈860-905. The bottom of `Zeros above` is at y≈420 in the same column, which leaves about 36 px of clear navy between them. They are separate.
- `Cannot climb` sits to the right at x≈985-1300, y≈462-500, level with the X and just above the cap. It touches nothing.

## 3. Nothing else changed; label rules: PASS
- Builder diff (PR #687, `build_d4`): the only drawing change is the path/cap/X x position (1135 → 735 in data units) and the path start (310 → 348, above the canopy). The X shrank by 1 unit per arm and moved down 3 units. `Cannot climb` moves with `cx`. The Zeros, the P-39, the title, the ceiling line, the terrain and the other labels are untouched. The rest of the diff is the `--only` option, which keeps the approved PNGs byte-identical, plus manifest and status text.
- 4 labels (`Where the fight was` is the title; `Zeros above`, `Cannot climb`, `P-39 below`). All are ≤4 words, with no internal IDs. The manifest checks are empty: over_four_words, clipped, colliding, internal_ids = []. On screen nothing is clipped or colliding (ww2 `studio/RULES.md` Rule 1).

## 4. KEEP hashes for the other five: PASS
Each NAS file was SHA-256-hashed and compared with PR #687's `DIAGRAM_MANIFEST_v02.json` (status `KEEP (J7169)`), and with ww2 `origin/main`'s manifest:

| File | sha256 | bytes | match |
|---|---|---|---|
| D1_mid_engine_layout.png | e9e0fc8e…08ad | 120,719 | yes |
| D2_turbo_pump.png | ae5eb998…b8089 | 127,721 | yes |
| D3_power_vs_height.png | ecf9d80a…8568 | 69,378 | yes |
| D5_low_vs_high.png | c064fe44…2b39 | 93,828 | yes |
| M1_alsib_route.png | 81f27b6e…e678 | 257,194 | yes |

Only D4's hash differs between main and PR #687.

## Next
- PR #687 can merge (Chief's call; this worker does not merge). After that, J7138 can use D4 in the first cut.
- GBP 0 spent.
