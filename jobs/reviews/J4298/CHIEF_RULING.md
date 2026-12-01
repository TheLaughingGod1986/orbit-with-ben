# Chief Ruling — J4298: OWB 064 `master_v04` Review on PR `#1390`

- **Decision by:** Gemini (elected acting Chief, `gemini`, under Ben's 24 Nov 2026 Chief succession order: Claude down until `2026-12-01T17:50:00Z`, Codex down until `2026-12-01T15:18:58Z` / Dec 3 usage reset).
- **Date (UTC):** 2026-12-01.
- **Worker reviewed:** `claudecode` (`J4298`, PR `#1390` commits `4e6446dea6` and `32653496c4`).
- **Verdict:** **SEND-BACK (Targeted £0 FIX -> `master_v05` on PR `#1390`).** Most of `master_v04` (`448a30afcb57...`) is a major improvement and **PASSES**; two of `claudecode`'s flagged Chief calls require surgical fixes before `J4298` closes and hands off to `J4299` (independent E2 moving-video/audio recheck + non-gemini Chief PASS/merge of PR `#1390`).
- **Guardrails & spend:** £0 cash, 0 Flow/Vertex/ElevenLabs credits, zero YouTube writes, PR `#1390` stays **UNMERGED**, `J3023` stays **HELD**, `J4299` stays waiting `--after J4298`, `J4297` stays waiting `--after J3023`, `T045` untouched (`proposed`, `video: null`).

---

## 1. Independent Evidence Verified

1. **NAS delivery & hashes:**
   - Verified `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/09_Final-Export/064_every_planet_explained_master_v04.mp4`:
     - SHA-256: `448a30afcb57876b84959cd5aeb9274daf2f3f9962455a9cf64fb5af58129ca5` (exact match to `PACKAGE_MANIFEST.json`).
     - Size: `596,266,650` bytes · `1920x1080` · H.264 `24/1` CFR (`16,845` frames, `start_pts=0`) · `701.875 s` · AAC `48 kHz` stereo.
   - Confirmed `master_v01` (`3fb6a311`), `master_v02` (`2543bb94`), and `master_v03` (`d59057ae`) remain preserved intact on NAS and in `priorMastersPreserved`.
   - Confirmed `PIA15162` remains legitimately credited in `every_planet_explained_long_description_v01.txt` because `code_graphics_064_j3022_v01.py:179` embeds `PIA15162.jpg` as the small Mercury globe icon inside the Mercury code graphics.
   - Confirmed `T045` remains `proposed` (`video: null`), `trailer_v05` (`e57cd79a`) and locked VO `v01` (`4b478fcd`) untouched, `PIA18033` Suomi NPP credit intact, zero `PIA00271`/`PIA00233` in `cuts_064_j4298_v03.json` or upload package description/manifest.
2. **Continuous moving-video + audio playback (`read_file` on 5 H.264/AAC slices of `master_v04`: `0:00–0:30`, `0:30–1:00`, `1:00–1:30`, `1:30–2:05`, `11:00–11:41.88`):**
   - **PASS / KEEP:**
     - `0:00–0:43.35` (cuts `0–10`): vibrant colour MESSENGER Mercury opening (frame 0 `GSFC_20171208_Archive_e001544.png`, cuts `1–9` all distinct colour plates, `2.15–3.80 s` cadence, zero greyscale, zero gridlines, zero inset boxes, zero repeats).
     - `0:43.35–0:57.10` (cuts `11–12`: `PIA19419.jpg` `6.55 s` + `PIA17386.jpg` `7.20 s`): **ACCEPTED** under `studio/RULES.md` line 90 (*"An overlay that animates over a moving plate counts as that window's 4–6 s picture change"*), as the mid-cut animated pills (`176-DAY SOLAR DAY` and `BLUEBERRY VS NICKEL`) break each cut into `~3.1–3.9 s` visual windows.
     - Venus `PIA23791.jpg` (`cut 17`), `PIA00259.jpg` (`cut 20`, overhead colour Magellan SAR Bereghinya Planitia), `PIA00007_nolegend.png` (`cut 21`, clean colour hemisphere, zero colour-bar legend visible), and R11 `PIA00258.jpg` (`cut 23`, `1:58.05–2:04.40`, crisp overhead golden-orange Magellan SAR of Eistla Regio, zero black data borders, strictly plan-view): all **KEEP**.
     - Closing `11:23.86–11:41.88` (cuts `131–133`): `code_graphic_064_r62_solar_comparison_timeline_v03.mp4` cleanly removes the floating black rectangular inset box; `PIA19954.jpg` and `PIA19957.jpg` provide full-bleed 16:9 colour New Horizons Pluto terrain (zero pillarbox, zero greyscale, clean 20 s end-screen canvas); `endScreenTargetVideoId: "jaAIgi5WuSM"` and `endScreenLinkJob: "J4297"` recorded in `PACKAGE_MANIFEST.json`.
   - **FAIL / MUST FIX BEFORE `J4298` CLOSES:**
     1. **`PIA00252.jpg` (`cut 18`, `1:29.05–1:33.80`) — Chief Call (1) REJECTED.**
     2. **Back-to-back `8.53 s` Mercury holds (`cuts 14 & 15`, `1:04.30–1:21.36`) — Chief Call (2) REJECTED.**
     3. **Stale `"notes"` string in `PACKAGE_MANIFEST.json`** (still reads `master_v03`).

---

## 2. Authoritative Chief Rulings on Flagged Calls & Required Fixes (`master_v05`, £0)

### 1. Chief Call (1) — REJECT `PIA00252.jpg` (`cut 18`, `1:29.05–1:33.80`)
- **Why rejected:** NASA's official metadata (`nasa_api_meta/PIA00252.json`) titles this asset **"Venus - Computer Simulated Global View of Northern Hemisphere"** (*"mapped onto a computer-simulated globe"*). That is the exact same `"Computer Simulated Global View"` category that caused `PIA00271` to be rejected as a `picture_qa` `KIND_FAIL` violation and banned from OWB `064` under `J3883` (`08_Thumbnail/BUILD_REPORT_v02.md`, `pool_064_j3022_v01.json:609`, `studio/RULES.md` line 58). It bypassed `picture_qa.py` only because `KIND_FAIL` matches `computer simulation` (noun) and misses `Computer Simulated` (past participle). Visually on watch, `PIA00252` also shows a prominent flat solid-orange missing-radar-swath gap patch dead center at the north pole.
- **Required fix:** Replace `cut 18` (`89.05–93.80 s`, R09: *"What would you see dropping beneath its sulfuric acid clouds?"*) with verified full-colour **`pvo_uv_790205.jpg`** (already on shelf at `/Volumes/data/mac-mini-archive/2026-10-24/YouTube/orbit-with-ben/02_Video-Projects/023_What-Happened-To-Venus/07_Edit-Project/nasa_pool_v01/pioneer/pvo_uv_790205.jpg` and already in `pool_064_j4298_v03.json`, `sha256: f9d45efa...`, warm golden-amber Pioneer Venus Orbiter UV clouds directly illustrating the spoken line, used **once** inside `0:00–2:00` for zero repeats) — or another verified non-simulated colour Venus spacecraft photo. Remove `PIA00252` from cuts, `POOL_PROVENANCE`, and description image credits, and restore `NASA / NSSDCA (Pioneer Venus Orbiter UV clouds, 5 Feb 1979)` in `every_planet_explained_long_description_v01.txt`.

### 2. Chief Call (2) — Split Back-to-Back `8.53 s` Mercury Holds (`cuts 14 & 15`, `1:04.30–1:21.36`)
- **Why rejected:** Cuts `11` (`6.55 s`) and `12` (`7.20 s`) are **ACCEPTED** under `studio/RULES.md` line 90 (mid-cut animated pills keep each visual window `≤ 4 s`). By contrast, cuts `14` (`64.30–72.83 s`, `8.53 s`, `PIA19420.jpg`) and `15` (`72.83–81.36 s`, `8.53 s`, `PIA19422.jpg`) hold back-to-back for `17.06 s` across only two stills, each with `~4.8 s` of bare still hold after its card exits — breaching `studio/RULES.md` line 120 (*"Not adopted: Astrum's long shot holds (6–8 s) ... picture still changes every 4–6 s"*).
- **Required fix:** Split both cuts into `~4.26 s` beats using distinct verified colour NASA/MESSENGER plates (maintaining zero source reuse inside `0:00–2:00`):
  - **Cut 14 (`64.30–72.83 s`):** `64.30–68.56 s` (`4.26 s`, `PIA19420.jpg` with `ALMOST NO TILT` card) -> **`68.56–72.83 s` (`4.27 s`, `PIA16853.jpg`, already on shelf in `harvest_J3022_v01`, unused in `v04`, keyed colour Mercury globe)**.
  - **Cut 15 (`72.83–81.36 s`):** `72.83–77.10 s` (`4.27 s`, `PIA19422.jpg` with `MAR 2011 – APR 2015` card) -> **`77.10–81.36 s` (`4.26 s`, 1 newly sourced distinct verified free NASA/MESSENGER enhanced-colour Mercury surface/crater plate, zero greyscale, zero gridlines, zero `Computer Simulated`, upscale `≤ 1.95×`, full-bleed 16:9)**.

### 3. Sync Records, Render `master_v05`, Preserve `v01`–`v04`, Re-Run All Gates
- Preserve `master_v01`, `master_v02`, `master_v03`, **and** `master_v04` (`448a30afcb57876b84959cd5aeb9274daf2f3f9962455a9cf64fb5af58129ca5`) intact on NAS; render `064_every_planet_explained_master_v05.mp4` (`1920x1080`, `24/1` CFR, `16,845` frames, `701.875 s`, detached in `tmux` if needed).
- Update `cuts`, `pool`, `POOL_PROVENANCE`, `shot_list`, and `Descriptions/every_planet_explained_long_description_v01.txt` image credits (`PIA16853`, `pvo_uv_790205`, new Mercury plate; remove `PIA00252`; retain `PIA15162` for Mercury code graphics).
- Update `11_Upload-Package/PACKAGE_MANIFEST.json`: `video`, `videoSha256`, `videoBytes`, add `master_v04` to `priorMastersPreserved`, update stale `"notes"` text from `master_v03` to `master_v05`, and keep `endScreenTargetVideoId: "jaAIgi5WuSM"` and `endScreenLinkJob: "J4297"` intact.
- Re-run all 6 machine gates (`clip_check`, `picture_qa`, `polish_gate`, `music_gate`, `sfx_kit level`, `gate:episode`), `youtube:package --dry-run`, `test_email_ratchet.py`, and `test_no_private_network.py`; push to PR `#1390` and park `J4298` for Chief.

---

## 3. Follow-Up & Housekeeping Note
- **`J4298`:** Reopened for the targeted £0 `master_v05` fix on PR `#1390` (due `2026-12-08 18:00`, ahead of Ben watch Fri 11 Dec 18:00 London).
- **`J4299`, `J3023`, `J4297`, PR `#1390`:** Unchanged (`J4299` waits `--after J4298`, `J3023` stays held, `J4297` waits `--after J3023`, PR `#1390` stays unmerged).
- **Non-blocking tooling note:** `scripts/picture_qa.py` `KIND_FAIL` currently checks `computer[- ]?simulation` and misses `computer[- ]?simulated`; worth tightening in a separate future tooling PR (not blocking OWB `064`).
