# J6108 — v02 rebuild of Jupiter (020) and Andromeda (019) thumbnail Bs

17 December 2026 · Maker: Gemini (`gemini`, Mac mini) · Executing: `jobs/reviews/J5819/DECISION_J6103.md` (PR #2035)

**Status: built and saved to NAS (`J6108_v02/`). Independent review `J6109` and non-maker Chief exact-file PASS required. No self-PASS, no Studio mutation, no test started, no retitle, no description edit, £0 cash spend, 0 AI generation spend.**

## Exact deliverables (verified directly from NAS)

| Film | Video | File on NAS | SHA-256 | Bytes | `thumb_preview.py --score` |
|---|---|---|---|---:|---|
| 020 Jupiter | `-jmMROGoZCM` | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/020_What-Would-You-See-If-You-Fell-Into-Jupiter/08_Thumbnails/repackage_2026-12/J6108_v02/020_jupiter_B_J6108_v02.jpg` | `ec5c7a256b6aa0614207e5fde757534be11947a58bc6eb6a66653c83c376ecde` | 240,163 | **PASS** (`saturation=136.7`, `near_black=6%`) |
| 019 Andromeda | `ojk-dfOpAmw` | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/019_Andromeda-Milky-Way-Collision/08_Thumbnails/repackage_2026-12/J6108_v02/019_andromeda_B_J6108_v02.jpg` | `fee26c5fd4f6fce69cc899a13c0ce6ac05616a2ab6076a1580bad1e06af52aad` | 322,029 | **PASS** (`saturation=180.4`, `near_black=7%`) |

### 168×94 comparison sheets with duration badges (Fresh Live A | Rejected v01 | New v02)

Copied into both NAS `J6108_v02/` directories:
- `comparison_168_badge.png` (actual 168×94 tiles with `9:54` and `10:21` duration badges): SHA-256 `86bb29a2e00361436f8230dd266c59a3b00e135d73fb9b53631d2e0dfbe7a889` (`160,025` bytes)
- `comparison_168_badge_x3.png` (3× nearest-neighbour inspection copy): SHA-256 `f9d5ba86ed0868b8bd5b44dae48942d778ec27d662315674fcacdfc1285b2e9d` (`230,418` bytes)
- Individual `thumb_preview.py` gate sheets: `jupiter_gate_v02.jpg` (`f9b92ed0...071`) and `andromeda_gate_v02.jpg` (`f09daa23...e10`).

## Fresh live Studio read (read-only, 17 Dec 2026)

Reused the existing Studio tab on CDP port 9223 (`scripts/cdp_tabs.py::reuse_page`); zero Studio edits or test clicks:
- **`-jmMROGoZCM`** (read `2026-12-17T19:03:11Z`, screenshot `-jmMROGoZCM_studio.png` `4bccab2c...bbf`):
  - Live title unchanged: **Why You Can't Stand On Jupiter**
  - Runtime: **9:54**
  - Live A unchanged (`NO FLOOR?`): freshly downloaded `maxresdefault.jpg` → `-jmMROGoZCM_live.jpg` (`b224055115892542042c0faf39a399bef5d7e9a790393c8d31836d95c4f5b816`, `123,299` B).
  - Test state: no running test (`View test report` button from prior finished experiment).
- **`ojk-dfOpAmw`** (read `2026-12-17T19:03:22Z`, screenshot `ojk-dfOpAmw_studio.png` `9656b062...e09`):
  - Live title unchanged: **What Happens During the Milky Way Andromeda Collision?**
  - Runtime: **10:21**
  - Live A unchanged (`THIS IS ANDROMEDA`): freshly downloaded `maxresdefault.jpg` → `ojk-dfOpAmw_live.jpg` (`0235611ad8245af815b0e777c01069a188530793c22e3ed5cb2ad3600fd60b90`, `251,249` B — byte-identical to 15 Dec read).
  - Test state: no running test (`View test report` button from prior finished experiment).

## How every J6103 requirement was met

### 020 Jupiter (`-jmMROGoZCM`)
- **Whole Jupiter disk larger than v01 & matching live A:** Uses pure US Government public-domain Voyager 2 / USGS whole-disk plate **`PIA00343`** (`NASA/JPL/USGS`), graded cleanly without blowing out equatorial cloud zones, sized to **636×638 px** (`box=(502, 21, 1138, 659)` — completely unclipped, +49% disk area over v01's 539×506, and matching live A's bold disk scale).
- **Duration badge clearance:** Disk sits completely clear of the bottom-right `9:54` duration badge corner.
- **High-contrast probe-under-parachute silhouette:** Drawn in-house (`build.py::draw_galileo_probe_parachute`) as a crisp 5-gore parachute canopy, shroud lines, and conical Galileo descent probe capsule with heavy dark outline and subtle warm rim glow, angled `+36°` descending rightward directly into Jupiter's cloud limb so it reads unmistakably as a space probe at 168×94.
- **Copy:** **`GALILEO'S LAST MINUTES`** (`GALILEO'S` yellow `#ffe600`, `LAST MINUTES` white), 3 words, 2 lines, top-left clear space (`line1=(28,30,539,108)`, `line2=(28,126,529,184)`) completely off Jupiter. Removed `"1995 PROBE"`, `"Illustration • not to scale"`, and all multi-line credit text (zero fine-print clutter on the image).

### 019 Andromeda (`ojk-dfOpAmw`)
- **Distinct concept (J6103 option a):** **Earth night-sky horizon with a huge Andromeda** (matching Script Master v03 VISUAL MUST lines 12 & 52 and chapter `4:17 When the Night Sky Rewrites`). Completely distinct from live A (`THIS IS ANDROMEDA` + PIA15416), T031 (`STARS RARELY HIT` + PIA15416), and rejected v01 (`STARS RARELY HIT` + PIA15416 + GALEX).
- **Plate:** Uses pure NASA/JPL-Caltech Spitzer infrared plate **`PIA26276`** (*The Infrared Face of the Andromeda Galaxy*, 2024 release, `4038×1743`), colour-graded to a luminous icy-cyan core and warm amber-gold spiral arms and screen-blended hugely across a twilight-indigo night sky. **No `PIA15416`**, **no GALEX inset**, and **no spacecraft beside the galaxy**.
- **Scale/perspective cue & badge clearance:** Multi-layer silhouetted Earth mountain peaks and evergreen pine treeline along the lower horizon (`build.py::make_fractal_ridge`) give immediate human-viewer Earth-horizon scale without fake spacecraft scale. The bottom-right `10:21` duration badge sits cleanly over the dark foreground mountain slope, clear of Andromeda and all text.
- **Copy:** **`NIGHT SKY REWRITES`** (`NIGHT SKY` white, `REWRITES` yellow `#ffe600`), 3 words in a single bold top band (`y=22..102`) completely clear of the galaxy. (`EARTH SURVIVES?` not used.)

## Rights and licence check (`SOURCES.json`)

Both photographic plates were verified directly on `science.nasa.gov/photojournal/` and `images-api.nasa.gov` and carry **zero third-party contributors or copyrights**:
1. **`PIA00343.jpg`** (`ee5c9758...0e66`) — `https://photojournal.jpl.nasa.gov/catalog/PIA00343` → `https://science.nasa.gov/photojournal/jupiter/` — Credits: **`NASA/JPL/USGS`** (US Federal Government Public Domain; zero ESA/university/third-party attribution required in the YouTube description, which this job is forbidden to edit).
2. **`PIA26276.jpg`** (`1b3a0e5d...7b2`) — `https://photojournal.jpl.nasa.gov/catalog/PIA26276` → `https://science.nasa.gov/photojournal/the-infrared-face-of-the-andromeda-galaxy/` — Credits: **`NASA/JPL-Caltech`** (US Government / NASA JPL-Caltech Public Domain; zero third-party contributors such as T. Hallas, A. Mellinger, or R. Gendler).
3. **Probe-under-parachute silhouette & Earth mountain/treeline horizon:** 100% original in-house procedural code graphics in `jobs/reviews/J6108/build.py` (zero AI generation, zero third-party copyright, £0 spend).

## Proposed `THUMB_LEDGER.json` replacement rows

This PR updates proposed rows **`T060`** (020 Jupiter) and **`T061`** (019 Andromeda) in `05_Analytics/tests/THUMB_LEDGER.json` to replace the rejected J5818 v01 proposals with these exact J6108 v02 NAS paths and SHA-256s (`status: "proposed"`, `maker: "gemini"`, `started: null`, `result: null`). No test has been started.

## Next

- Independent non-maker review runs in **`J6109`** (reviewer must not be `gemini`, the J6108 maker).
- No self-merge or self-PASS by `gemini`. Only after `J6109` and a non-maker Chief exact-file PASS may a separate Studio job arm thumbnail-only tests against fresh live A.
