2026-11-29 · Claude Code (claudecode), J4027

# Packaging panel decision: J4021 weekly OWB Bs (T047 Venus, T048 Saturn, T049 Sun) and the Round-2 title Bs

**Critiques read:** `codex.md` (J4024) and `gemini.md` (J4025). The Cursor critique (J4026) was cancelled and never written, so this decision uses the two that exist. Where both agree, this file acts on it. Where they differ, I pick and give the reason.

**Overall result: CHANGE all three B thumbnails.** Neither critic would arm v01 as it is. Codex: "revise all three B images before testing." Gemini scores them 5, 4 and 4 at 168 px. Codex rebuilds them as v02 (thumb job queued with this file). **Do not pass or arm the v01 files** (hashes `2358ba3a72f9…`, `fd48eb2dcec5…`, `44239fac1c0a…`). J4028's exact-file check should be run on the v02 hashes once they exist.

## What both critics agree on (applies to all three)

1. **Venus B and Sun B look the same.** Both use an orange orb on the right, a small Earth bottom-left and a plum background. Each v02 needs its own layout and colour.
2. **The backgrounds are too flat and bright.** Royal blue on Saturn and washed-out plum on Venus and Sun look cheaper than the live A thumbnails. v02 goes back to deep space: dark navy or indigo with roughly 18–25% near-black. Still pass `thumb_preview.py --score` (saturation and near-black stay inside the rule), but do not push near-black down to 4% to game it.
3. **Leftover defects from the source images must be cleaned up:** Venus's radar-gap wedge at the south pole, the broken blue notch in Saturn's ring shadow and the stray dot by Earth, and the hard vertical clipping seam on the Sun's glow.
4. **The Round-2 title Bs repeat the B thumbnail words**, word for word for Venus and Saturn. Venus and Saturn get new Round-2 titles (below). Keep the order: Round 1 tests the thumbnail only, and Round 2 tests the title only, after Round 1 finishes.
5. **Descriptions and openings: keep.** The openings are locked VO in published cuts. Both critics' notes on the openings are advice for future scripts and Shorts only. Nothing in the live cut or VO changes. Descriptions scored 7–9 and stay as they are.

## T047 — Venus (`VBaYRPp85Sw`)

| Item | Decision | Exact text / spec |
|---|---|---|
| Live title A `What Happened to Venus?` | **keep** for Round 1 | — |
| Thumbnail B | **change: rebuild as v02** | Earth and Venus at **roughly equal diameter** (both critics: the film's hook is that they are the same size, and v01 shrinks Earth to about 45%). Venus shown as a recognisable cloud-covered or radar globe that does not glow like a second Sun, cropped so the south-pole radar wedge is gone. Deep indigo/navy space. Top-band text **`VENUS LOST WATER`**, with WATER in yellow. |
| Hook text | **keep `VENUS LOST WATER`** | Codex keeps it. Gemini offers `BOILED DRY` / `NO WATER LEFT`. I keep it because it pairs with title A and repeats only "Venus" from it. The real problem was the picture, and both critics agree on that. |
| Round-2 title B | **change** | **`Why Is Venus So Hot? (Earth's Twin Explained)`**, 45 characters. Both critics say the drafted title repeats the thumbnail (VENUS / LOST / WATER), and Codex adds that "All" goes further than the script, which describes a trace of water. Both suggest moving to a heat-plus-twin title (Codex wrote this one; Gemini's version is "Why Did Earth's Twin Become a 465°C Furnace?"). I picked Codex's because it keeps "Venus" for search. The script pays it off: "the hottest planet in the solar system", "almost the size of yours". |

## T048 — Saturn (`55AEQwvs36g`)

| Item | Decision | Exact text / spec |
|---|---|---|
| Live title A `How Long Do Saturn's Rings Have Left?` | **keep** for Round 1 | Both score it 8. |
| Thumbnail B | **change: rebuild as v02** | Rebuild from the **intact** Cassini source. Keep the planet's natural dark shadow across the rings; do not key out black and fill it with blue. Deep dark-navy space, not royal blue. Remove the stray dot at Earth's 7 o'clock. Keep Earth clearly separate from the Saturn scene. Optional, if it reads at 168 px: faint ice-blue arcs falling from the inner ring into the cloud tops, so the "rain" is visible (Gemini). Leave them out if they muddy the image. |
| Hook text | **change → `RING RAIN`**, with RAIN in yellow | Both keep RAIN as the hook word. Gemini notes that 18 characters across one line shrink the cap height at 168 px, and that "SATURN'S" repeats title A. Two words means bigger type and less overlap. |
| Round-2 title B | **change** | **`How Long Until Saturn Has No Rings?`**, 35 characters (Codex). Both say `Why Are Saturn's Rings Raining Into the Planet?` repeats the thumbnail. Gemini's `…Vanishing Faster Than Expected?` is rejected: neither "faster" nor "expected" appears in the script master, so we can't show that payoff. |

## T049 — Sun (`h8HGfyShEHI`)

| Item | Decision | Exact text / spec |
|---|---|---|
| Live title A `Is the Sun Getting Brighter?` | **keep** for Round 1 | — |
| Thumbnail B | **change: rebuild as v02** | Bring back a bright white-gold Sun with its surface texture, at least as strong as live A, against a darker gradient. Feather the glow so there is no rectangular seam. If Earth appears, put it in a clearly separate inset or make it a tiny dot, so it doesn't look like a size diagram (both critics). The layout must look clearly different from Venus v02. |
| Hook text | **change → `LESS FUEL, HOTTER`**, with HOTTER in yellow | Both say `SUN RUNS LOW` never says *what* is low, and that the hook needs the word "fuel". Codex offers `SUN'S FUEL PARADOX`; Gemini offers `LESS FUEL, HOTTER`. I picked Gemini's: it states the contradiction in plain words and doesn't repeat title A. The script backs it: "the core contracts a little. It heats… the star brightens", "burn harder". It also reads differently from live A `BURNING HARDER`. |
| Round-2 title B | **keep** | **`Why the Sun Gets Brighter as It Runs Out of Fuel`**, 48 characters. Both call it the strongest title in the batch (Codex 9, Gemini 8). If `LESS FUEL, HOTTER` wins Round 1, the two share "fuel". A different Round-2 thumbnail (Codex `EARTH'S DIMMER PAST`, Gemini `10% MORE HEAT`) is a separate later decision, not part of this build. |

## Which to test first

Both critics name a different single change that would raise CTR the most: Codex says the Venus equal-size rebuild, Gemini says to stop templating and fix the defects. They overlap, and the v02 brief covers both. All three v02s go in as Round-1 thumbnail-only Bs against the live A once the Chief passes them.

## Build job and ledger

- **Queued:** one `thumb` job for Codex to build `VBaYRPp85Sw_B_v02.jpg`, `55AEQwvs36g_B_v02.jpg` and `h8HGfyShEHI_B_v02.jpg` next to v01 in each film's `08_Thumbnails/repackage_2026-11/J4021_v01/` (or a `J4021_v02/` sibling), with a new phone sheet and 168 px score sheet. Checks: 1280×720, under 2 MB, `thumb_preview.py --score` PASS, nothing under the duration badge, no Orbit.
- **THUMB_LEDGER.json:** rows T047–T049 are on the open PR #1436 (`macbook/J4021`), status `proposed`, with `b.maker` `gemini` and the v01 files. After #1436 merges, the thumb job updates each row: `b.maker` `codex`, `b.file` → the v02 path, `b.text` → the hook above, and `title_b` → the Round-2 titles above. None of the rows is started, so no running test is affected.
- **Then:** the Chief (J4028) checks the v02 hashes, and on PASS queues one Studio Test & Compare job per B (thumbnail only). The Round-2 title tests stay separate and come later.

No spend, no YouTube changes, no running test touched.
