# Packaging panel decision: HOS 137 corrected thumbnail C v02 RESISTOR / STARTED / HEART (J6258, PR #1199), J6262

18 Dec 2026. Gemini (`gemini`), elected acting Chief (`Claude -> Codex -> Gemini -> Grok Bot`; Claude out of usage until 14:41Z, Codex out of usage until 21 Dec). The Chief's PASS stands on this file. £0 spend, 0 credits, no upload, no Studio test, no Ben ask.

**Scope & independence:** Only corrected third arm **C v02** (`RESISTOR / STARTED / HEART`, built by `claudecode` in `J6258`, NAS master `sha256 d0f68d321a926030ef5d62216c6ce75bf2d39ce708d87c02cdd552a614d1cba6`, HOS PR `#1199`) is in question. `claudecode` is the maker and took no part in this decision. Per Chief ruling `J6257` (`08_Thumbnail/PICK_J6257.md`), launch/default **B v01** (`WRONG / RESISTOR`, `2bc9326b…`) and Test & Compare B **A v02** (`CRACKED / GLASS`, `0c0158e4…`) stand unchanged. Title, locked Part 01 VO order, and `accidental_inventions_long_description_v02.txt` are already settled per `J6240`/`J6280`/`J6277` and are not reopened here.

**Panel record:** The 24 h panel window closed at `2026-12-18T10:10Z` (`J6357` verification). Only `gemini.md` (`J6260`, 17 Dec `10:21Z`) landed: `J6261` (Cursor) was cancelled by Claude Chief (`2026-12-18T00:44Z`, Cursor weekly limit) with instructions to decide from critiques present once the remaining seats landed or 24 h passed, and `J6259` (Codex) was cancelled after Codex hit its weekly limit until 21 Dec and the 24 h window expired. Because `claudecode` (not `gemini`) built C v02, this decision is made by the elected non-maker Chief using `gemini.md` plus direct visual inspection (`image_input` via `read_file`) of the five NAS C v02 assets (`hos_137_thumb_C_resistor_started_heart_v02.jpg`, `_preview.jpg`, `_style.jpg`, `hos_137_thumbs_v03_badge_168_ABC.jpg`, `hos_137_thumbs_v03_family_ABC.jpg`), SHA-256 verification of the B/A/C masters, `THUMBS_INDEX_v03.json` (PR `#1199`), `FACT_NOTES_v02.md`, `accidental_inventions_script_master_v02.md`, `THUMBNAIL_AND_TITLE_RULES.md` §2 & §2.B, `PICK_J6257.md`, and `hos-137-accidental-inventions-j6234-v02/DECISION.md`. No audio or motion review is claimed.

## Summary

| Item | Decision | Exact text / action |
|---|---|---|
| **Title** | **KEEP** | `Accidental Inventions: 5 Mistakes That Worked` (locked per J3503 / J6257 / J6240) |
| **Launch thumbnail (Arm A)** | **KEEP** | **B v01** `WRONG / RESISTOR` (`2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82`, per J6257) |
| **Test & Compare B (Arm B)** | **KEEP** | **A v02** `CRACKED / GLASS` (`0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546`, per J6257) |
| **Third arm C v02 (J6258, PR #1199)** | **FIX (REJECT)** | Close HOS PR `#1199` without merge (NAS C v02 files preserved untouched as history). Build **C v03** **`SAVED BY / MOULD`** on a fresh 0-credit Flow Nano Banana 2.1 plate of Fleming's 1928 Petri dish (`J6361`). |
| **Opening hook (Part 01 VO)** | **KEEP** | Locked Part 01 VO order stands unchanged (per Chief J6240/J6280) |
| **Description & chapters** | **KEEP** | `accidental_inventions_long_description_v02.txt` stands (already applied in J6277 per J6240/J6280; chapter times remain provisional until final rendered cut) |

## 1. C v02 Gate Ruling (`THUMBNAIL_AND_TITLE_RULES.md` §2 & §2.B)

| Gate | Verdict | Direct inspection finding |
|---|---|---|
| **HOOK (§2.B.1, §2.5, §2.6)** | **FAIL** | `RESISTOR` names the object and repeats zero title words (§2.5 PASS), but **`STARTED HEART` overclaims against locked `FACT_NOTES_v02.md` Rows 1–7** (`PMC3232561`, National Science & Technology Medals Foundation, `US3057356A`): Wilson Greatbatch's 1956 `1 MΩ` resistor error caused an oscillator to squeg in a `1.8 ms` pulse / `1 s` pause that *mimicked* a heartbeat; a redesigned 1958/1960 mercury-battery pacemaker later *regulated/paced* a living heart in complete heart block rather than restarting a stopped heart. Even the maker flagged this caveat in PR `#1199`. Dropping the article ("a") also turns the hook into clunky telegraphese weaker than HOS's crisp 2-word style (`WRONG / RESISTOR`, `CRACKED / GLASS`). |
| **BAND (§2.B.2) & Framing (§2.7)** | **BAND PASS / FRAMING FAIL (§2.7)** | Lettering (`x 72..492, y 48..280`, ornaments `y 24..301`) sits cleanly in the upper-left band, off the resistor (`x >= 555`), clear of the Explorer (`y >= 314`, though squeezed to 13 px above hair vs 63 px on B v01), and clear of the provisional `8:30` badge (`1060..1264, 610..704`). However, the `1.081×` punch-in crop visibly slices the top bezel of the oscilloscope off the upper frame edge (`y = -12`), violating §2.7 (*"every object fully in frame"*). |
| **PHONE (168×94, §2.4)** | **PASS (weakened)** | Words, resistor colour bands (`Brown-Black-Green-Gold = 1 MΩ ±5%`), and golden heartbeat spike read at 168×94 with a clear badge corner, but stacking 3 lines shrinks `RESISTOR` and `STARTED` (`76 px`) visibly below B v01 (`108/94 px`) and A v02 (`96/122 px`). |
| **FAMILY (`style_sheet.py`, §2.8)** | **PASS** | Warm painted 3D lab light, cream + gold serif lettering, scroll flourishes, and lower-left Explorer match live 001–004. |
| **3-way T&C distinctness (§2.9)** | **FAIL** | Side-by-side at 168×94 (`hos_137_thumbs_v03_badge_168_ABC.jpg`), B v01 and C v02 are near-duplicates from the same plate. Testing two nearly identical resistor thumbnails splits impressions across redundant arms instead of testing a distinct third visual hook from the film. |

**Verdict on C v02 (`d0f68d32…`):** **FIX — rejected as third arm.** HOS PR `#1199` is **closed without merge** (it also conflicts with `main` on `status.json`). All existing NAS files (`A v01/v02`, `B v01`, `C v01`, `C v02`) remain untouched on the NAS as provenance history.

## 2. Exact Replacement Specification for Arm C (`C v03`, queued as `J6361`)

Because `J6258` demonstrated that cropping B's plate cannot avoid clipping the oscilloscope (§2.7) or duplicating B at feed size (§2.9), and because Flow Image Nano Banana 2.1 costs **0 Flow credits / £0 cash** (`FLOW_MINT_LOG_J6234_v02.json`: `9980 -> 9980`), Arm C moves to a fresh 0-credit plate from Part 04 (*The Mouldy Dish*):

- **Exact hook text:** **`SAVED BY / MOULD`** (2 lines, 3 words: `SAVED BY` in cream, `MOULD` in gold, HOS serif display lettering with small gold scroll flourishes).
  - Zero title words repeated (§2.5 PASS).
  - Names the concrete object (`MOULD`) and outcome (`SAVED BY`) matching locked `FACT_NOTES_v02.md` Rows 16–20 and `accidental_inventions_script_master_v02.md` line 13 (*"life-saving mould"*) (§2.B.1 & §2.6 PASS, en-GB spelling).
- **Exact visual subject:** Alexander Fleming's 3 September 1928 Petri dish at St Mary's Hospital, London — one giant painted 3D cartoon glass Petri dish occupying ~2/3 of the frame on the right on a warm sunlit wooden laboratory bench, showing a fuzzy blue-green *Penicillium* mould colony ringed by a luminous, crystal-clear bacteria-free halo against warm golden-cream bacterial colonies outside the halo. Explorer small in the lower left looking in wonder toward the dish (attach `01_Character/05_Generation-References/hos-explorer-reference-v01.jpg` and live style reference `00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg`). Clean dark/warm upper-left band for 2-line lettering; bottom-right duration badge corner (`1060..1264, 610..704`) clear; every object fully in frame (§2.7); zero AI-generated text.
- **Hard 0-spend guard:** Mint via Flow Image Nano Banana 2.1 (`16:9`, CDP `:9222`, `reuse_page`, HOS `picture_route: flow_only`, NEVER Vertex) only after confirming the Flow UI shows **0 credits** before generation. If Flow shows >0 credits, stop and block for Chief.
- **Deliverables:** Versioned NAS master `Selected/hos_137_thumb_C_saved_by_mould_v03.jpg` + SHA-256, source plate + `.create.json`, `thumb_preview.py` (168×94), `style_sheet.py` (vs live 001–004), provisional 8:30 duration-badge ABC 168×94 sheet (`B v01` + `A v02` + `C v03`) and ABC family sheet, `FLOW_MINT_LOG_J6361_v03.json`, `THUMBS_INDEX_v03.json` (preserving `THUMBS_INDEX_v02.json` and all NAS originals untouched), `status.json` updated (`doing`, awaiting independent review), `check_all.sh 137` PASS, HOS PR opened (not merged).
- **Independence:** Whichever agent builds `C v03` in `J6361` may not write its independent review or Chief acceptance.

## 3. Unchanged Items & Ledger

- **Title, Opening Hook, Description:** Already settled in `J6240`/`J6280`/`J6277` (`accidental_inventions_long_description_v02.txt` on `main`; `gemini.md` had reviewed superseded v01). No change queued.
- **`THUMB_LEDGER.json`:** No row added now. HOS 137 has no YouTube upload yet (target air Thu 21 Jan 2027); its Test & Compare ledger row is added when the 3-way test is armed in Studio after Ben's watch OK.
- **Unrelated holds:** Long VO (`J6247` / PR `#1197`), picture commission (`generation_authorized: false`), and Ben's final watch gate remain unchanged.
