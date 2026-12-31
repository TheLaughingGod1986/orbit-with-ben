# J7489: HOS 128 Edison and Tesla — Independent Re-Check, Parity Proof, Film Score & Watch-Page Staging (`cut v08`)

- **Reviewer:** `gemini` (independent non-builder QA worker on Mac mini; cut `v08` built by `codex` in `J7515` / HOS PR `#1414`)
- **Date:** 2026-12-31 · **Spend:** GBP 0
- **Candidate reviewed:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/cut_v08/hos128_cut_v08_with_music.mp4`
- **Independently verified NAS SHA-256:** `bfafd6c49ee71f7b7995ae17ec095757fcf771bb7ada58b5f300353afcd978bd` (`8,748,967,941` bytes; exact match to `IDENTITY_v08.json` and local SSD copy)
- **Format:** `1920×1080`, `30 fps` CFR H.264 `High 4:4:4 Predictive` (`yuv420p` lossless for pixel identity across untouched frames; `watch_phone_copy.py` produces a `1280×720` H.264 `High` `yuv420p` `+faststart` phone copy for Ben's browser player), AAC LC 48 kHz stereo (`622.714 s`, `10:22.7`, `18,681` frames, `149` cuts)
- **Demonstrated direct inputs (`chief_relay.py capabilities`):** `audio_input,moving_video_input` via `read_file` (`VideoOptions ContentLayers=[frames,audio]`) on independently extracted `v08` clips covering `0:00–0:08` (`seg_000_008.mp4`, `2 fps` high res + audio), `1:28–2:21` (`seg_088_141.mp4`, `1 fps` in two halves `0–27 s` & `27–53 s` + audio), and `1:44–1:56` (`seg_104_116.mp4`, `2 fps` high res + audio), plus independent native `1920×1080` and `168×94` stills (`frame_001_5.png`, `frame_001_5_phone.png`, `opening.png`, `opening_phone.png`, `heat.png`, `wires.png`).

## Verdict (`v08`): **PASS — `10 / 10 ready` (no `0`s, First Look PASS) — STAGED ON BEN'S WATCH PAGE & PLAYBACK VERIFIED**

Per Chief Claude's 31 Dec `04:44Z` instruction (*"8 or more with no 0 goes on Ben's watch page as already written (card HOS:128, due Monday 4 January 12:00 London, airs Thursday 7 January 18:00 London), and check it plays"*):

1. **Direct watch & listen of `0:00–0:06` (`seg_000_008.mp4` + `frame_001_5.png` / `frame_001_5_phone.png`) — PASS.**
   - `P1:01a` (`0:00–0:03.8`): `AC VS DC` now sits cleanly at `(1460, 910)` on the dark walnut panelling lower-right, completely off both the illuminated white wall socket and the pulsing blue electric arc, fading in and out cleanly and remaining crisp at `168×94` phone size.
   - `0:06.33` splice: completely seamless by ear and eye (`"...instead of Edison's direct current? [natural breath] At stake were vast..."`), zero clicks, pops, or clipped syllables. First Look PASS (`subjectSeen: 0.0 s`, `subjectNamed: 0.0 s`).
2. **Direct watch & listen of `1:28–2:20` (`seg_088_141.mp4` + `seg_104_116.mp4`) — PASS.**
   - `P2:02d` (`1:44.64–1:49.57`, `148` frames): `HEAT LOST` translucent box (`1× voltage` vs `10× voltage`, `Same power`) sits cleanly on the right over moving 3D Victorian dusk rooftop `P1_02a_lite8s_t01_silent.mp4` (`c2463e58`), with gleaming copper coils and glowing overhead wires clear on the left. Camera glides smoothly across the full shot with zero freeze while the `10× voltage` bar shrinks in exact sync with *"one hundredth the wasted heat"*.
   - `N2:SAFETYa` (`1:49.57–1:55.15`, `168` frames): uncropped Broadway wires etching in its gold/walnut frame + crisp Didot bottom-left credit (*Book of Old New York (1913), via Wikimedia Commons*) floats over moving 3D dusk Victorian cobblestone street `P1_02b_lite8s_t01_silent.mp4` (`8fa030ce`). Continuous smooth street camera glide with zero freeze, zero floating stick-poles, and zero `0.867` horizontal gutter.
   - Completely eliminates `v07`'s `15.32 s` 3-drawing wall (`P2:02c` → `P2:02d` → `N2:SAFETYa`) and restores natural 3D-world rhythm into `N2:SAFETYb` (`STEP UP, STEP DOWN`), `N2:INDUCTIONa–d`, and `P2:03a` (`Budapest, 1885`).
3. **Independent untouched-frame & audio parity proof (`v08` vs `v07`) — PASS.**
   - Computed full `18,681`-frame video MD5s independently via `ffmpeg -map 0:v:0 -f framemd5` on NAS `v07` (`d4064ae4`) vs SHA-256-verified `v08` (`bfafd6c4`):
     - **`18,252 / 18,252` untouched frames BIT-IDENTICAL (`0` mismatches).**
     - **`429` differing frames strictly inside the two edited windows:** frames `0..112` (`0.000–3.767 s`, `P1:01a` label move) and frames `3139..3454` (`104.633–115.167 s`, `P2:02d` & `N2:SAFETYa` moving backdrops).
     - **`0` frame differences anywhere outside `0:00–0:06` and `1:28–2:20`.**
   - Audio stream packet hash (`ffmpeg -map 0:a:0 -c copy -f hash -hash sha256`): **`b83a8029e816d05af30f6fb3119df9f498424cc84329cea732eb5a4ef71a88c6`** — byte-identical to `v07`.
4. **Machine gates & zero-waiver confirmation — PASS.**
   - Verified `cut_v08/evidence/GATE_EXIT_CODES.json`, logs, and `git diff origin/main..origin/codex/J7515-v08` (HOS PR `#1414`):
     - `picture_qa`: **PASS** (`0` of `149` cuts fail, `10` inherited low-detail warns)
     - `polish_gate`: **PASS** (`0` of `149` rows fail, `10` inherited warns; `P2:02d heat_overlay_moving_v08` = `ok`, `N2:SAFETYa archive_moving_v08` = `ok`)
     - `music_gate`: **PASS** (`632.7 s` bed / `622.7 s` cut, ~75.0 BPM, brief `Pace: 62-78 BPM`)
     - `sfx_kit level`: **PASS** (`VO -19.5 LUFS`, `SFX -48.3 LUFS`, `12` hits)
     - `cut_verify`: **PASS** (`18,681` frames, `148` boundaries, `147` clear, `0` drifted onto speech)
     - `ffmpeg` full decode: **PASS** (exit `0`) · `check_all.sh 128`: **ALL CHECKS PASS**
     - **Zero new waivers / zero changes to `reviewed-ok`** (HOS PR `#1414` touches no waiver files; `PICTURE_QA.md` lists only the `9` previously-approved rulings from Dec 24 / Dec 30).
5. **Film score (`05_Analytics/scorecard/film_scores.json`) — `10 / 10 ready`.**
   - Updated the one `HOS:128` row to `cut: "v08"` (`fixes: []`, `opening=2 question=2 people=2 payoff=2 pictures=2`, First Look PASS `0.0 s / 0.0 s`, packaging `4/4`, blind second opinion `6/10`; both `v06` and `v07` preserved unmodified under `previous`).
   - Verified with `python3 scripts/film_score.py` and `python3 -m unittest scripts/test_film_score.py` (`17/17 OK`).
6. **Ben's watch page & live playback check — VERIFIED.**
   - Armed `jobs.py awaits J7489` (card `HOS:128`, type `long`, version `v08`, due **Monday 4 January 2027 12:00 London**, airs **Thursday 7 January 2027 18:00 London**, fallback: HOS 011 Anesthesia `v05` approved standby).
   - Built and uploaded the `720p` R2 watch copy via `scripts/watch_phone_copy.py` (watch id `hos-j7489-v08-0edd65571e0baa523957`, registered in `~/.config/studio-kanban/watch_uploads.json` under the exact NAS path).
   - Live playback check on the signed `/api/watch?v=hos-j7489-v08-0edd65571e0baa523957` stream returned **`HTTP/2 302` → `HTTP/1.1 206 Partial Content`**, `Content-Type: video/mp4`, `98,223,423` bytes (`Accept-Ranges: bytes`), and live `ffprobe` confirmed playable `1280×720` H.264 `High` `yuv420p` + `AAC LC 48000 Hz stereo`, exact duration **`622.714 s`**.
- **Next for Chief:** Merge HOS PR `#1414` (`v08` records) and this OWB PR (`REVIEW.md` + `film_scores.json` `v08`). No worker approval, merge, upload, or spend performed.

---

# Prior Record — J7489: HOS 128 Edison and Tesla — Independent Spot Re-Check & Film Score (`cut v07`)

- **Reviewer:** `gemini` (independent non-builder QA worker on Mac mini; cut `v07` built by `codex` in J7488)
- **Date:** 2026-12-31
- **Candidate reviewed:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/cut_v07/hos128_cut_v07_with_music.mp4`
- **Verified SHA-256:** `d4064ae4b3f2133086ce9ddafe07d9c3a4d19d070cf6722a0c888c275038a465`
- **Format:** 1920×1080, 30 fps CFR H.264, 48 kHz stereo AAC, `622.714 s` (`10:22.7`), `672,242,368` bytes, 149 cuts
- **Demonstrated direct inputs (`chief_relay.py capabilities`):** `audio_input,moving_video_input` via `read_file` (`VideoOptions ContentLayers=[frames,audio]`) on lossless-extracted v07 segments covering `0:00–1:05` (`1 fps` + `0:04–0:12` at `2 fps` high res), `1:25–2:25` (`1 fps` + `1:48–2:00` at `2 fps` high res), `8:40–8:44` (`2 fps`), plus full-resolution 1920×1080 and 168×94 stills (`frame_112_36.png`, `v07_01_5.png`, `v07_01_5_phone.png`, `opening_final.jpg`, `heat_v07.jpg`, `wires_v07.jpg`) and motion review of unused `KEEP` clips `P1_02a`, `P1_02b`, and `N6_AC_WAVEd`.

## Verdict: **HOLD / PARK FOR CHIEF — DO NOT STAGE `v07` FOR BEN'S WATCH YET**

- **Film score (`05_Analytics/scorecard/film_scores.json`):** **`10 / 10`** (no 0s, First Look PASS `0.0 s` / `0.0 s`; opening spoiler cleanly fixed, `opening: 0 → 2`; packaging `4 / 4`; prior `v06` entry preserved verbatim under `previous`).
- **Why `v07` is parked instead of staged on Ben's watch page:**
  1. **Chief item 1 (`1:52`, `N2:SAFETYa`, `split panel: horizontal gutter at 0.867`) — NOT an etching/frame border, so NOT added to `reviewed-ok`; `picture_qa` and `polish_gate` remain FAIL.**
  2. **Chief item 2 (`1:28–2:20` viewer watch) — FAILS as a long flat-brown run of drawings (`1:39.83–1:55.15`, `15.32 s` unbroken across 3 back-to-back flat-brown 2D drawings, directly breaching HOS `studio/RULES.md` *"Never two full-frame teach graphics back to back: a moving plate comes between them"*).**
  3. **First label placement (`P1:01a`, `0:00–0:03.8`) — `AC VS DC` sits directly on top of the bright white wall socket** (the hero object), washing out `VS DC` at 168×94 phone size.
- **Zero-spend (`£0`, 0 Flow credits) surgical fix for `v08`:** Cutting the opening answer sentence in `v07` freed **two already-approved (`KEEP`) 3D cartoon Flow clips of this exact film (`P1_02a` and `P1_02b`) that are not used anywhere else in `v07`**. Dropping them behind `P2:02d` and `N2:SAFETYa` (plus nudging `AC VS DC` to lower-right dark wood panelling) resolves all three faults cleanly with zero new generation and zero audio/caption changes.

---

## 1. Chief Item 1 — The `1:52` Flag (`N2:SAFETYa`, `archive_wires_house_v07`, `horizontal gutter at 0.867`)

- **Inspected:** Native 1920×1080 frame extracted from `hos128_cut_v07_with_music.mp4` at exact `polish_gate` sample timestamp `t = 112.36 s` (`frame_112_36.png`, SHA-256 `b178d2b3f9bc6545d861941697132700d8357d0433f96af4034e2fe92afff81f`), `wires_v07.jpg`, `wires_v07.mp4` (`2 fps` high res), and `seg_108_120.mp4` (`1:48–2:00`, `2 fps` high res + audio).
- **Exact pixel measurement:**
  - Framed Broadway etching gold border ends at `y ≈ 862 px` (`0.798`); its drop shadow ends at `y ≈ 873 px` (`0.808`).
  - The four drawn 2D vertical stick-poles (`build_v07_j7488.py` line 62: `d.line((x, 160, x, 930), fill=(140,103,63), width=12)` at `x = 120, 440, 1480, 1800`) terminate abruptly in mid-air at **`y = 930 px` (`0.861`)**.
  - The bottom-left Didot credit text (*Book of Old New York (1913), via Wikimedia Commons*) begins at `y ≈ 975 px` (`0.903`).
  - That leaves a flat, featureless horizontal brown band across the entire 1920-px width at **`y = 931–974 px` (`0.862–0.902`)** sandwiched between the floating pole ends/etching above and the credit text below, which `polish_gate.py` (`seams()`, lines 70–79) flags as `horizontal gutter at 0.867` (`y = 936 px`).
- **Ruling under Chief's 31 Dec instruction:** Because the line at `0.867` is **not** the bottom edge of the framed print or part of the etching — and visually four floating 2D stick-poles ending abruptly in mid-air on a plain brown gradient look like an unfinished drawing rather than a 3D backdrop — **`archive_wires_house_v07` was NOT added to `reviewed-ok`**, and `picture_qa` / `polish_gate` remain FAIL.

---

## 2. Chief Item 2 — Viewer Watch `1:28–2:20` (and Unused Approved Clips)

Watched `1:25–2:25` (`seg_085_145.mp4`, `1 fps` + audio) and `1:48–2:00` (`seg_108_120.mp4`, `2 fps` high res + audio) as a viewer.

### Shot-by-Shot Timeline (`1:28.35–2:22.03`)

| Time | Row | Dur | Visual Type | Viewer Impression |
|---|---|---|---|---|
| `1:28.35–1:29.85` | `P2:01` | 1.50 s | Brown chapter card | *Part Two: The Trick That Shrank the Wire* |
| `1:29.85–1:33.95` | `P2:02a` | 4.10 s | Brown 2D teach drawing | `POWER = VOLTAGE × CURRENT` |
| `1:33.95–1:39.83` | `P2:02b` | 5.88 s | 3D Flow clip | Glowing hot copper wire clamped in workshop |
| **`1:39.83–1:44.64`** | **`P2:02c`** | **4.81 s** | **Brown 2D teach drawing** | `BEFORE / AFTER — 10× VOLTAGE, 1/10 CURRENT` |
| **`1:44.64–1:49.57`** | **`P2:02d`** | **4.93 s** | **NEW Brown 2D house drawing (`code_graphic_heat_v07`)** | Flat 2D copper coils + `HEAT LOST` box on identical flat brown backdrop (**back-to-back full-frame teach graphics — breaches HOS `studio/RULES.md`**) |
| **`1:49.57–1:55.15`** | **`N2:SAFETYa`** | **5.58 s** | **NEW Brown 2D house drawing (`archive_wires_house_v07`)** | Framed Broadway etching over 4 floating 2D stick-poles on identical flat brown backdrop |
| `1:55.15–2:00.99` | `N2:SAFETYb` | 5.84 s | 3D Flow clip | Brass box outside wooden door & warm lamp window (`STEP UP, STEP DOWN`) |
| `2:00.99–2:08.02` | `N2:INDUCTIONa–b` | 7.03 s | Brown 2D teach drawing | `DC` flat line → `AC` sine wave |
| `2:08.02–2:12.65` | `N2:INDUCTIONc` | 4.63 s | 3D Flow clip | Toroidal copper ring glowing on workshop bench |
| `2:12.65–2:18.25` | `N2:INDUCTIONd` | 5.60 s | Diagram over 3D toroidal ring | `CHANGING FIELD, NEW VOLTAGE` |
| `2:18.25–2:22.03` | `P2:03a` | 3.78 s | 3D Flow clip | Budapest 1885 workshop |

- **Verdict on `1:28–2:20`:** **Yes — it clearly reads as one long run of flat-brown 2D drawings.**
  - **`1:39.83–1:55.15` (`15.32 s` unbroken):** Three consecutive flat-brown 2D house drawings (`P2:02c` → `P2:02d` → `N2:SAFETYa`) run back-to-back with zero 3D cartoon footage between them.
  - **`P2:02c` → `P2:02d`** puts two full-frame teach graphics back-to-back, directly violating HOS `studio/RULES.md` (*Teach on screen* & *Polish pass* #3: *"Never two full-frame teach graphics back to back: a moving plate comes between them"*).
  - Across `1:28.35–2:08.02` (`39.67 s`), **`27.95 s` (`70.5%`)** is flat brown 2D cards/drawings, visibly dropping the film out of its 3D cartoon world right as the narration introduces the dramatic safety catch.

### Approved (`KEEP`) Clips of HOS 128 Not Used Anywhere Else in `v07`

Verified against `CUTS_v07_J7488.json` (149 rows), `PHYSICAL_REUSE_v07.json` (127 used `.mp4` files), `CLIP_DECISIONS_v02.json`, and direct moving-video inspection:

1. **`04_Generated-Clips/clips_v01/P1_02b_lite8s_t01_silent.mp4`** — **BEST MATCH behind the Broadway etching (`N2:SAFETYa`, `1:49.57–1:55.15`)**
   - `CLIP_DECISIONS_v02.json`: `P1:02b` = **`KEEP`** (`8.0 s`, `longest_freeze_s: 0.0`, `max_frame_diff: 9.88`), SHA-256 `8fa030ce6296a24b7456d8a0f7917002ea45a78c1669b437006dbba08934d0a0`.
   - Freed when `v07` cut the opening answer sentence; **0 uses anywhere in `v07`** (foreground or backdrop).
   - **Visual content (watched directly):** Warm 3D cartoon dusk Victorian cobblestone street of brick/stone terraced houses whose windows light up warmly one by one. Darkened behind the unchanged uncropped Broadway wires etching + exact Didot credit, it matches *"The catch was safety. You cannot feed thousands of volts straight into a house lamp"*, removes the `0.867` horizontal gutter completely, introduces zero reuse, and restores the 3D period world.
2. **`04_Generated-Clips/clips_v01/P1_02a_lite8s_t01_silent.mp4`** — **BEST MATCH behind `HEAT LOST` (`P2:02d`, `1:44.64–1:49.57`)**
   - `CLIP_DECISIONS_v02.json`: `P1:02a` = **`KEEP`** (`8.0 s`, `longest_freeze_s: 0.0`, `max_frame_diff: 9.70`), SHA-256 `c2463e58ce5a01a8ea94d55dbe2acb1dbe614ca92f3aaa1435ae78aa63a92a4b`.
   - Freed when `v07` cut the opening answer sentence; **0 uses anywhere in `v07`** (foreground or backdrop).
   - **Visual content (watched directly):** Warm 3D cartoon Victorian dusk rooftop with gleaming copper coils on the left (`x ≈ 100–650`) and thin glowing overhead wires stretching down the dusk street. Placing `P1_02a` behind the existing `HEAT LOST` comparison box on the right (`x = 1120–1860`) keeps the copper coils/wires clearly visible on the left 58% of the frame, eliminates the forbidden back-to-back `P2:02c`→`P2:02d` full-frame diagram wall, and pairs cleanly with `P1_02b` on `N2:SAFETYa` so `1:44.64–2:00.99` (`16.35 s`) has three distinct moving 3D period scenes in sequence! *(Note for Chief: `P1_02a` shows a rooftop iron-and-copper coil box on the left ~16 s before `N2:INDUCTION` introduces transformers at `2:01`; if Chief prefers zero rooftop coil box before `2:01`, `P1_02a` can still be used darkened behind `N2:SAFETYa` or `P2:02d` can wait for 1 Flow Veo Lite wire shot once Flow settings recover, while `P1_02b` fixes `N2:SAFETYa` immediately.)*
3. *(Also unused `KEEP`: `04_Generated-Clips/clips_v01/N6_AC_WAVEd_lite8s_t01_silent.mp4`, SHA-256 `1d7f4fa373414201d7ec0cabb547e15625225e4232a59c089965fd54b9060305` — modern kitchen lamp with steel transmission pylons outside the window; visually modern so not recommended for 1880s Part 2.)*

---

## 3. Chief Item 3 — Remaining Checks on `v07`

- **Join near `0:06` (watched and listened directly on `seg_004_012.mp4`, `2 fps` high res + stereo audio):** **PASS.** Splice at `0:06.33` (`...instead of Edison's direct current? [0.73 s natural breath] At stake were vast fortunes in copper...`) is seamless — zero clicks, pops, clipped syllables, or music hiccup across the `0.6 s` equal-gain bed crossfade.
- **Nothing says or shows why AC won before `1:00` (watched and listened directly across full `0:00–1:05`):** **PASS.** `0:00–1:00` covers the wall-socket question, stakes (copper, deadly high-voltage risks, phone DC twist), Pearl Street 1882 & Holborn Viaduct, `~400 LAMPS / ~85 CUSTOMERS`, `110 V DC / 1/4 SQUARE MILE`, and workmen digging cobbles for 80,000 ft of copper. Zero mention or graphic of transformers or why AC won (`answerGivenAway: false`, `opening = 2 / 2`).
- **First label (`P1:01a`, `0:00–0:03.8`, `AC VS DC`):** **FIX PLACEMENT.** Wording (`AC VS DC`) removes the spoiler word cleanly and keeps `subjectSeen = 0.0 s` / `subjectNamed = 0.0 s`. However, inspected at native 1920×1080 (`v07_01_5.png`) and 168×94 (`v07_01_5_phone.png`), placing it at `(320, 885)` puts **`AC VS DC` directly over the bright illuminated white wall socket** (the hero object!), washing out `VS DC` at phone size and breaching HOS `studio/RULES.md` (*"The text stays off the hero object"*).
  - **Exact 1-line fix in `v08`:** move `(320, 885)` → `(1460, 910)` (dark walnut lower-right panelling, completely clear of both wall socket and blue electric arc).
- **House checks on exact `d4064ae4` file:**
  - `music_gate`: **PASS** (`622.7 s`, ~75.0 BPM, brief `Pace: 62-78 BPM`)
  - `sfx_kit level`: **PASS** (`VO -19.5 LUFS`, `SFX -48.3 LUFS`, 12 hits)
  - `cut_verify`: **PASS** (`18,681` frames, 148 boundaries, 147 clear, 0 drifted onto speech)
  - `ffmpeg` full decode: **PASS** (exit 0)
  - `check_all.sh 128`: **PASS**
  - `picture_qa` / `polish_gate`: **FAIL** (1 fail: `N2:SAFETYa` `horizontal gutter at 0.867`; 10 inherited `low detail` warns on animated diagrams / shallow-DOF charger).
- **Running order, captions (`11_Upload-Package/Captions/hos128_cut_v07.en-GB.srt`, 156 cues), and chapter times (`edison_tesla_long_description_v03.txt`):** **PASS.** All 5 chapter timestamps (`1:28`, `3:36`, `5:17`, `6:56`, `8:40`) match `CHAPTERS_v07.json` (`88.352`, `216.652`, `317.032`, `416.852`, `520.984`) and surrounding SRT cues; audiovisual spot-checks at `1:28` (`seg_085_145.mp4`) and `8:40` (`chap6.mp4`) confirm exact voice/card/caption sync after the 10 s opening trim.

---

## 4. Exact Bounded Repair List for `v08` (Zero Spend, Zero New Narration, Same `622.714 s` Runtime)

1. **`N2:SAFETYa` (`1:49.57–1:55.15`, `5.58 s`):** Replace the 2D stick-pole drawing behind the unchanged uncropped Broadway etching & exact Didot credit with unused `KEEP` clip **`04_Generated-Clips/clips_v01/P1_02b_lite8s_t01_silent.mp4`** (darkened smoothly behind the etching; eliminates the `0.867` horizontal gutter and 3-drawing wall).
2. **`P2:02d` (`1:44.64–1:49.57`, `4.93 s`):** Replace the 2D flat-brown copper-coil drawing behind the `HEAT LOST` comparison box with unused `KEEP` clip **`04_Generated-Clips/clips_v01/P1_02a_lite8s_t01_silent.mp4`** (keeps copper coils/overhead wire visible on left, `HEAT LOST` card on right; eliminates the back-to-back `P2:02c`→`P2:02d` full-frame teach-graphic breach).
3. **`P1:01a` (`0:00–0:03.8`):** Shift `AC VS DC` from `(320, 885)` (over the white wall socket) to `(1460, 910)` (dark walnut lower-right panelling, clear of both socket and blue arc, sharp at 168×94).
4. **Preserve everything else unchanged** (`vo_v07.wav`, `sfx_v07.wav`, `bed_v07_laid.wav`, `0:06.33` splice, `hos128_cut_v07.en-GB.srt`, `edison_tesla_long_description_v03.txt`), rerun `picture_qa`, `polish_gate`, `music_gate`, `sfx_kit level`, `cut_verify`, `ffmpeg` decode, and `check_all.sh 128` (all must PASS), then spot-check `0:00–0:04` and `1:39–2:01` and stage on Ben's watch page well ahead of the Monday 4 Jan 12:00 London due date (HOS 011 Anesthesia `v05` remains approved standby for Thu 7 Jan if needed by Sunday evening).
