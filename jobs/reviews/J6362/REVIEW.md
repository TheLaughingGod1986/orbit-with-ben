# J6362 — Independent Non-Maker Review: HOS 137 Arm C v03 (`SAVED BY / MOULD`)

- **Date:** 2026-12-18 UTC
- **Film:** History of Science `137_Accidental-Inventions-That-Changed-The-World`
- **Build reviewed:** `J6361` — HOS PR `#1216` (`j6361-hos137-thumb-c-v03`, head `1f7a63cf01434eefaf737f60e52564b5a66f207d`, OPEN, MERGEABLE, 6/6 CI green)
- **Maker:** `claudecode` (`claude` model family)
- **Independent reviewer:** `gemini` (`gemini` model family — different model family; did not generate `plate05`, compose `C v03`, build sheets, or open PR `#1216`). Rerouted from `codex` (down on weekly usage limit until `2026-12-21T23:05Z`, past `J6362` due `2026-12-20T18:00:00Z`) to `gemini` (`gemini-agy`, next UP on `kind: review`).
- **Demonstrated input capability:** `image_input` via `read_file` directly rendering all 7 JPEG assets listed below (`chief_relay.py capabilities` recorded). No `audio_input` or `moving_video_input` claimed.
- **Spend:** £0 cash, 0 Flow credits (`9980 -> 9980`, `totalCreditsUsed: 0`, no Vertex).
- **Overall recommendation:** **KEEP** (parked for separate non-maker elected Chief acceptance; no final PASS, no merge of HOS PR `#1216`, no upload/Studio/title/script/VO changes, and no Ben ask).

---

## Overall Verdict: **KEEP**

`C v03` (**`SAVED BY`** cream / **`MOULD`** gold, `sha256 cec6a9b595023cdc78ff3aa17d7337be4975a4ce6c5c7a85b15c75315a71a75e`) cleanly resolves every defect that caused Chief FIX on `C v02` (`J6262`, closed PR `#1199`):
1. Accurate to locked `FACT_NOTES_v02.md` Rows 16–20 and script line 13 (`"life-saving mould"`), with natural English phrasing and zero overclaim.
2. Zero frame-edge clipping on either the hero Petri dish or the Explorer (`§2.7`).
3. Fresh, unmistakable Fleming Petri-dish silhouette and palette visually distinct from retained launch arm `B v01` (`WRONG / RESISTOR`) and Test & Compare B arm `A v02` (`CRACKED / GLASS`) (`§2.9`).
4. Crisp 2-line cream/gold serif lettering in a clean dark upper-left band, fully readable at `168×94` phone size and completely clear of the hero object, Explorer, and bottom-right duration-badge corner (`1060..1264, 610..704`).
5. Matches the live HOS `001–004` painted 3D family, preserves all prior NAS files and `THUMBS_INDEX_v02.json` untouched, and carries complete 0-credit Flow provenance.

---

## Per-Check Verdicts (HOS `studio/RULES.md` + `THUMBNAIL_AND_TITLE_RULES.md` §2 & §2.B)

| # | Check | Rule | Verdict | Evidence from direct visual inspection & files |
|---|---|---|---|---|
| 1 | Every object fully in frame | `§2.7` | **PASS** | Inspected `Selected/hos_137_thumb_C_saved_by_mould_v03.jpg` (`1280×720`) and raw `_assets_v01/hos_137_thumb_C_saved_by_mould_plate05.jpg` (`1280×720`). The entire glass Petri dish (`heroBox [540, 85, 1240, 610]`) sits cleanly inside all four edges with intact rim and wooden bench margin on top, right, and bottom. The Explorer (`explorerBox [170, 310, 375, 705]`) is fully in frame from hair crown to both boot soles and full brown leather satchel. Zero clipping (confirming rejection of `plate03` and `plate04`). |
| 2 | Duration-badge corner clear (`1060..1264, 610..704`) | `§2.7` / `§2.B.2` | **PASS** | Inspected `v03.jpg` and `hos_137_thumbs_J6361_badge_168_ABC_provisional.jpg` (full size and `168×94` with provisional `8:30` badge). The `1060..1264, 610..704` box falls strictly on shadowed dark wooden bench planks below/right of the curved dish rim; neither the Petri dish rim, mould halo, Explorer, nor lettering enters the badge zone (`clearOfBadge: true`). |
| 3 | Zero AI text in plate | `§2.6` | **PASS** | Inspected raw `plate05.jpg` and composed `v03.jpg` full-frame: zero letters, numbers, bottle labels, scribbles, or watermarks anywhere on the Petri dish, bench, Explorer, or dark background lab shelves. All text (`SAVED BY / MOULD`) is code-composed serif lettering (`_compose_hos_137_thumb_C_v03.py`). |
| 4 | 2-line legibility at `168×94` & lettering band | `§2.4` / `§2.B.2 BAND` / `§2.B.3 PHONE` | **PASS** | Inspected `hos_137_thumb_C_saved_by_mould_v03_preview.jpg`, `hos_137_thumbs_J6361_preview_ABC.jpg`, and `badge_168_ABC_provisional.jpg`. `SAVED BY` (cream, 90 px, `[70, 64, 493, 146]`) over `MOULD` (gold punch word, 118 px, `[68, 152, 497, 258]`) with dark outline/shadow and subtle gold flourishes (`y=40..279`) sits cleanly in the dark upper-left wall/bench band (`clearOfHero: true`, `clearOfExplorer: true`, zero overlap with dish `x≥540` or Explorer `y≥310`). Both lines read crisply at `168×94` with high contrast. **`BAND: PASS` · `PHONE: PASS`.** |
| 5 | No title word repeated | `§2.5` | **PASS** | Locked Title A: *Accidental Inventions: 5 Mistakes That Worked*; Locked Title B: *5 Accidental Inventions That Changed the World* (`11_Upload-Package/PACKAGE_MANIFEST.json`). Cover words `SAVED BY / MOULD` repeat zero words from either title and use channel-standard British English (`en-GB`, matching script line 13 `"life-saving mould"`). |
| 6 | Fact accuracy & concrete hook | `§2.6` / `§2.B.1 HOOK` | **PASS** | Checked against `01_Script/FACT_NOTES_v02.md` Rows 16–20 and `01_Script/accidental_inventions_script_master_v02.md` lines 13 & 91–111. Row 16 (NobelPrize.org Fleming bio; 3 Sept 1928, St Mary's Hospital) backs the open glass dish of golden-cream *Staphylococcus* colonies with one fuzzy blue-green *Penicillium* mould colony ringed by a clear bacteria-free halo. Rows 19–20 (`PMC5403050`, NobelPrize.org 1945) back penicillin saving treated infected mice (May 1940), Oxford human clinical trials (Feb 1941), and the 1945 Nobel Prize. `SAVED BY / MOULD` faithfully echoes script line 13 (`"life-saving mould"`) and names the concrete object with a clear curiosity gap (no vague teaser, no overclaim). **`HOOK: PASS`.** |
| 7 | Visually distinct from `B v01` and `A v02` | `§2.9` | **PASS** | Inspected `hos_137_thumbs_J6361_preview_ABC.jpg`, `family_ABC.jpg`, and `badge_168_ABC_provisional.jpg`. All three arms depict distinct inventions, silhouettes, and focal accents at `168×94`: **B v01** (`WRONG / RESISTOR`, launch/default) = horizontal striped resistor + dark green oscilloscope screen; **A v02** (`CRACKED / GLASS`, Test & Compare B) = glowing spiderwebbed glass flask + bright yellow sticky note + woven bin; **C v03** (`SAVED BY / MOULD`, third arm) = top-three-quarter circular glass Petri dish with central blue-green mould colony and luminous clear halo on warm wood planks. |
| 8 | HOS family match vs live `001–004` | `§2.1–2.4`, `§2.8` | **PASS** | Inspected `hos_137_thumb_C_saved_by_mould_v03_style.jpg` and `hos_137_thumbs_J6361_family_ABC.jpg` beside live `001` (Germs), `002` (Periodic Table), `003` (X-rays), and `004` (Atom). Warm golden period lab palette, painted 3D cartoon lighting, single giant hero object (~2/3 frame right), on-model small Explorer in lower left (teal coat, round gold glasses, brown satchel, looking up in wonder), and matching cream-and-gold serif lettering with gold scrolls sit squarely inside the live HOS family. |
| 9 | Provenance, spend, preservation & PR `#1216` hygiene | `AGENTS.md` / `J6361` brief | **PASS** | All 20 NAS file hashes verified exact against `THUMBS_INDEX_v03.json` and `FLOW_MINT_LOG_J6361_v03.json`; all 7 committed JSON/Python files in PR `#1216` are byte-identical to NAS; `plate03/04/05.create.json` each confirm `"prices": ["Generating will use 0 credits"]`, `9980 -> 9980`, `ultra: true`, Flow Nano Banana 2.1 `16:9 x1 High`; preserved originals (`A v02` `0c0158e4…`, `B v01` `2bc9326b…`, `C v02` `d0f68d32…`, `THUMBS_INDEX_v02.json` `eea9295d…`) untouched; zero media files in PR `#1216`; zero personal home-path leaks in diff; `status.json` keeps `thumbnails` as `doing` (`underway: false`) and touches no other stage; 6/6 CI checks green on PR `#1216`. |

---

## Verified NAS Asset & Provenance Hashes

NAS directory: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail/`

| File | Verified SHA-256 | Size (bytes) | Visual inspection |
|---|---|---:|---|
| `Selected/hos_137_thumb_C_saved_by_mould_v03.jpg` | `cec6a9b595023cdc78ff3aa17d7337be4975a4ce6c5c7a85b15c75315a71a75e` | 260,829 | `read_file` (`1280×720`) |
| `_assets_v01/hos_137_thumb_C_saved_by_mould_plate05.jpg` | `bd30b7ca01f7394a78bffa333e2b58c7af51b414e0967dd694896713e4b698a8` | 237,442 | `read_file` (`1280×720`) |
| `_assets_v01/hos_137_thumb_C_saved_by_mould_plate05.png` | `98bbc924573d72057eb4f138e544948078dffed823b1bf64537058d936121807` | 1,025,329 | Verified (`1376×768`) |
| `_assets_v01/hos_137_thumb_C_saved_by_mould_plate05.create.json` | `05701410173aba14dba155a154b21884e9b7720823957308f4a2483d54c5e312` | 632 | `0 credits`, `9980->9980` |
| `Selected/hos_137_thumb_C_saved_by_mould_v03_preview.jpg` | `4eb7b841246678e7f8c8608fa2a224488e3d409675fc102f7b8c2e5fc478985e` | 98,911 | `read_file` |
| `Selected/hos_137_thumb_C_saved_by_mould_v03_style.jpg` | `7cfd4f3992ec82d4f44cef27571c99714dd48bbf8e03e32d7aa4040205fb9d7e` | 166,031 | `read_file` |
| `Selected/hos_137_thumbs_J6361_preview_ABC.jpg` | `6991743a5fb133291352f9789508de3efd4e518ab89c9d12d46fdb07e92ef6cc` | 284,773 | `read_file` |
| `Selected/hos_137_thumbs_J6361_family_ABC.jpg` | `b546fe60724cc6ed745f2aeb988efdf600536c195637858a031846acc9e7fb9a` | 218,818 | `read_file` |
| `Selected/hos_137_thumbs_J6361_badge_168_ABC_provisional.jpg` | `7afa57f972369af37599075349011a9b28ce05cc52acb0d3992aec13cb79522a` | 207,590 | `read_file` |
| `Selected/hos_137_thumb_B_wrong_resistor_v01.jpg` (preserved) | `2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82` | 203,610 | Intact |
| `Selected/hos_137_thumb_A_cracked_glass_v02.jpg` (preserved) | `0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546` | 254,150 | Intact |
| `Selected/hos_137_thumb_C_resistor_started_heart_v02.jpg` (preserved) | `d0f68d321a926030ef5d62216c6ce75bf2d39ce708d87c02cdd552a614d1cba6` | 208,071 | Intact |
| `THUMBS_INDEX_v02.json` (preserved) | `eea9295d35d5599ef77704c10f65e22f0d0e10aae2d164f89b28d3d42dd258d2` | — | Intact (NAS & HOS `main`) |

---

## Minor Non-Blocking Notes

1. **Internal badge contact-sheet header overlap (cosmetic only):** On `Selected/hos_137_thumbs_J6361_badge_168_ABC_provisional.jpg`, the top header text above Panel 1 (`B v01 launch: WRONG / RESISTOR + 8:30 badge (provisional)`) slightly touches the start of Panel 2's header text (`A v02 test B: ...`). This affects only the internal review sheet header, not the `1280×720` thumbnail master or any `168×94` tile, and does not warrant a FIX.
2. **Legacy v02 attachment-clear helper hazard noted in PR `#1216`:** `claudecode` documented that the inherited v02 Flow attachment-clear helper matched `"delete"` icons on Flow's home page (all 10 dialogs escaped, 0 projects deleted) and hardened `_mint_hos_137_thumb_C_flow_v03.py` to stay inside `/project/` and never match `"delete"`. Chief may optionally queue a small low-priority cleanup to apply the same guard to any shared Flow mint helper, without blocking HOS 137.

---

## Next Step (Parked for Non-Maker Elected Chief)

- **Recommendation:** Separate non-maker elected Chief (e.g., `claude` on return after `2026-12-18T14:41:00Z`) reviews this `REVIEW.md` PR and HOS PR `#1216`, rules **PASS / ACCEPT** on `C v03 SAVED BY / MOULD` (`cec6a9b5…`) as the third Test & Compare arm alongside `B v01` (launch/default) and `A v02` (test B), merges HOS PR `#1216` and this OWB review PR, and closes `J6362`.
- **Untouched / Preserved:** No final PASS granted here; HOS PR `#1216` left open and unmerged; no YouTube upload, Studio test, title, script, description, or VO change; existing long-VO (`J6247` / PR `#1197`), picture-commission (`generation_authorized: false`), and Ben final-watch holds remain intact; nothing asked of Ben.
