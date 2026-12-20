# J6454: FOH 014 Dambusters (`-wX7mzNM4DY`) thumbnails E1 (`60 FEET HIGH`) and E2 (`IT BOUNCED`)

Built by `gemini` (fallback worker on `thumb` kind while Codex is out of usage) for Chief ruling `jobs/reviews/J6454/CHIEF_RULING.md`. £0 cash / 0 credits. No Studio change; live A and Options B/C were never modified.

## Built files (NAS `08_Thumbs/J6454_v01/`, 1280×720 JPEG q96)

Root: `/Volumes/data/studio-live/ww2/02_Video-Projects/014_Dambusters-Bouncing-Bomb-Operation-Chastise/08_Thumbs/J6454_v01/`

| Arm | File | Band text | Dimensions | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| **E1** | `014_J6454_E1_60_feet_high_v01.jpg` | `60 FEET HIGH` | 1280×720 | 315,908 | `a7361763179c5ea0b4bfa307923b66d9ff1f242669d578bc31ceffbb64e353e1` |
| **E2** | `014_J6454_E2_it_bounced_v01.jpg` | `IT BOUNCED` | 1280×720 | 314,271 | `25e00bbe7fa00e5f389de126b112cd9227e727cebca4d2d3c0fea51f4a1f7f6c` |
| E1 preview | `E1_60_feet_high_168.jpg` (also committed here) | `60 FEET HIGH` | 168×94 | 6,697 | `7d3ddeb67198f67526749e9b3341969372d9cf7921daea09dc02a3866ecb0382` |
| E2 preview | `E2_it_bounced_168.jpg` (also committed here) | `IT BOUNCED` | 168×94 | 6,640 | `e4a072243364b2520316ff198d89a53cf33daa31dfe231a5848bd06a56f43e2c` |
| Comparison sheet | `comparison_168x94_2229_v01.jpg` (also committed here) | 8 tiles @ 168×94 + `22:29` badge | 762×336 | 107,418 | `85c53d291f9bff84bf048c9ee03b7e263df6a5dd6305467a3e7371b199a65d69` |
| `thumb_preview.py` E1 | `thumb_preview_E1.jpg` | 168×94 + 360×202 (2×) | 1128×452 | 77,709 | `cf41ff518c177ce00ef5695c6edd60bbca84e60617145d85e73a5534b962880b` |
| `thumb_preview.py` E2 | `thumb_preview_E2.jpg` | 168×94 + 360×202 (2×) | 1128×452 | 77,413 | `399aa9539bd5757c06c6c22af1d79e566c7e8fa39816bdc67098f3c99b7cc5fd` |

### Untouched prior options (verified byte-identical to `J6256` manifest)

- **A (live):** `08_Thumbs/J5432_v01/014_J5432_A_v01.jpg` — SHA-256 `79efa88ea53aab9dcb82873218f9f4affe9636084fb362df25a8129601d59fbb` (untouched).
- **B (J5432 alt):** `08_Thumbs/J5432_v01/014_J5432_B_v01.jpg` — SHA-256 `bb9c34fa1df1c1082117eeeec006d0d270dbc9bf69378b58f8ab5ad0243021fe` (untouched).
- **C (J6256 as built):** `08_Thumbs/J6256_v01/014_J6256_C_v01.jpg` — SHA-256 `ec0263c46610dc87aa28e94288ae5137d2dfe37bfeebf67052bdba0285617290` (untouched).

## Archive source & credit

- **Photograph:** Official Air Ministry wartime trial film frame, May 1943 — `IWM FLM 2340` (daylight Reculver trial showing a low-level 617 Squadron Lancaster dropping a practice Upkeep cylinder over flat sea; never presented as night-of-16-May operational footage).
- **Wikimedia Commons record:** https://commons.wikimedia.org/wiki/File:Royal_Air_Force_Bomber_Command,_1942-1945._IWMFLM2340.jpg (`PD-UKGov`, expired UK Crown copyright).
- **Verified local master:** `/Volumes/data/studio-live/ww2/02_Video-Projects/014_Dambusters-Bouncing-Bomb-Operation-Chastise/03_Picture/archive_j5504/commons-08_fa491842ea71.jpg` (`2006×1772`, SHA-256 `fa491842ea716e5ac80d9716510f9ea01ed7d023413d27625f8d7b21761ebf67`, exact match to `ww2` `08_Thumbs/SOURCES_J6256.md` and `03_Picture/ARCHIVE_PROVENANCE.md`).
- **Description credit if picked:** `Air Ministry official wartime trial photograph / Imperial War Museums FLM 2340 (Reculver trials, May 1943, expired UK Crown copyright / public domain); cropped and adjusted for the thumbnail.`

## Crop & grade recipe (`build.py`)

- **Crop box:** `[291, 148, 1796, 837]` (`1505×689` px -> `1280×586` px photo area below the `134` px band; tighter than Option C's `[160, 80, 1890, 872]` = `1730×792`).
  - **Scale factor:** `0.8505×` (downscale; well under the `2.35×` maximum).
  - **Lancaster span:** full wingtip-to-wingtip (`x=382..1708`, `1326` px) covers **88.1%** of the frame width (dark fuselage/wing core `1290` px = **85.7%**) — within the 85–90% target.
  - **Horizon & drum placement:** sea horizon (`y=641` in source) lands at `y=553` px on the `1280×720` canvas (`76.8%` down total height). The falling Upkeep drum (`x=1027..1133`, `y=649..719` in source) lands at `x=626..716`, `y=560..620` on the `1280×720` canvas — **426 px clear below** the top `#15191d` band (`y=0..134`) and **≥259 px clear left** of the bottom-right `22:29` duration badge (`168×94` mobile badge footprint `x≈975..1250`, `y≈575..690`; desktop badge `x=1115..1264`, `y=650..706`).
- **Global grade:** strictly global tonal transform (no local masks, no colourising, nothing added, removed, or reshaped):
  - Linear levels: black point `44`, white point `240`
  - Global gamma: `0.94`
  - Global contrast: `1.38`
  - Resize: Lanczos `1280×586`
  - Mild sharpening: `1.35`
  - Measured photo luminance: bright sky mean `250.8`, sea mean `196.7` (horizon contrast step `54.2` luma points vs `30.8` raw), crisp dark plane silhouette and dark cylindrical drum while retaining cockpit canopy and tail flash detail.
- **House band:** solid `#15191d` (`y=0..134`), centered `#fff1c8` Impact `104` px (`E1` bbox `[377, 24, 903, 110]`, `E2` bbox `[399, 24, 881, 110]`), matching live A and Option C.

## Rule 2 check (`ww2/studio/RULES.md`)

- One real archive photo filling most of the frame at 168 px: **yes** (IWM FLM 2340 fills `1280×586` below the band).
- Normal bright grade, no colourising, nothing added/removed/reshaped: **yes**.
- 0–3 words on the house solid dark band (`#15191d`, `#fff1c8` Impact): **yes** (`60 FEET HIGH` = 3 words; `IT BOUNCED` = 2 words).
- No arrow: **yes** (`arrow=None`).
- No title words (`Engineer`, `Tested`, `Dam-Busting`, `Bomb`, `Children's`, `Marbles`): **yes**.
- Upscale ≤ 2.35×: **yes** (`0.8505×` downscale).

## `thumb_preview.py --score` results

Command run from `orbit-with-ben`:
`python3 00_Brand/Channel-Setup/tools/thumb_preview.py long <file> --out <sheet> --score`

| Thumbnail | Mean HSV sat | Near-black (`<26`) | Default (`--house owb`, sat ≥ 100) | `--house hos` (near-black ≤ 30% only) |
|---|---:|---:|---|---|
| **E1 (`60 FEET HIGH`)** | `12.5` | **25%** | `FAIL saturation 12 < 100` (exit 1) | **PASS** |
| **E2 (`IT BOUNCED`)** | `12.5` | **25%** | `FAIL saturation 13 < 100` (exit 1) | **PASS** |
| A live (`IT BOUNCED`, ref) | `12.5` | 26% | `FAIL saturation 13 < 100` | PASS |
| C as built (`60 FEET HIGH`, ref) | `12.5` | 22% | `FAIL saturation 12 < 100` | PASS |
| `WOODEN BOAT` (`015`, live ref) | `7.8` | 28% | `FAIL saturation 8 < 100` | PASS |
| `NO GUNS` (`006`, live ref) | `75.5` | 20% | `FAIL saturation 76 < 100` | PASS |
| `6-G DIVE` (`018`, live ref) | `17.1` | 34% | `FAIL near-black 34% + sat` | FAIL near-black |
| `4 TONS` (`005`, live ref) | `12.6` | 15% | `FAIL saturation 13 < 100` | PASS |

The OWB colour saturation floor (`100`) does not apply to Field Order History black-and-white archive photography (consistent with `J6348` and `J6349`). Both E1 and E2 pass the near-black ≤ 30% limit at **25%**.

## 168×94 Comparison Sheet (`comparison_168x94_2229_v01.jpg`)

Row 1: `A (live)`, `C (as built)`, `E1 (60 FEET HIGH)`, `E2 (IT BOUNCED)`.
Row 2 (live FOH channel thumbnails, exact live files verified from readbacks):
- `WOODEN BOAT` (`015` Higgins Boat, `ww2_015_thumb_D1_wooden_boat_v01.jpg`, SHA-256 `6b069d36683e06bd27fe33e5a4b7f65252ce5a63bad61515059900b5525daef7`)
- `NO GUNS` (`006` Mosquito, `ww2_006_thumb_C_v01.jpg`, SHA-256 `d4ead8d61b23770b9587136f0dcb2c825ccdd4ea7b90908bbbf34f46013ce88c`)
- `6-G DIVE` (`018` Stuka, `ww2_018_thumb_C_6g_dive_v01.jpg`, SHA-256 `a851788d05319f0cadc23254311b540c02cd689f997b9be71aa691aa2b43af60`)
- `4 TONS` (`005` St Nazaire, `ww2_005_thumb_E_4_tons_v02.jpg`, SHA-256 `01e524aadfb4124fafb59af822de0b28a5bb52012b00858380c0afc05214ebde`)

Every tile is rendered at exact 168×94 px with a `22:29` duration badge in the bottom-right corner.

## Next

- **J6455:** Non-producer Chief `claude` (00:41 sweep) reviews `comparison_168x94_2229_v01.jpg`, `E1_60_feet_high_168.jpg`, `E2_it_bounced_168.jpg`, and this `BUILD.md`, picks `E1`, `E2`, or `C`, merges this PR, and releases **J6456** (single swap before 08:00Z Sun 20 Dec).
