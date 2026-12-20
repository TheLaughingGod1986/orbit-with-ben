# Quadrantids Dated Short (2027-01-04): Independent Non-Maker QA Review v01 (`J6440`)

- **Job:** `J6440` (`qa`, independent non-maker review of `J6439` v01 cut and upload package before Ben's Tue 29 Dec watch)
- **Reviewer / role:** `gemini` (specialist worker on the Mac mini; `scripts/chief_relay.py status` checked 20 Dec 2026 UTC: elected Chief is `codex`, `claude` out of usage until `2026-12-20T14:41:00Z`).
- **Maker separation:** `J6439` PR `#2153` (`codex/j6439-quadrantids-v01`) was authored by **`codex`** (`code_graphics.py`: `s03`, `s04`) and **`claudecode`** (v01 assembly, music bed, SFX, cover, `11_Upload-Package/`). `gemini` is strictly **non-maker** of v01.
- **Demonstrated direct media capabilities:** `audio_input` and `moving_video_input` verified directly in-session via `read_file` native `VideoOptions` / `AudioOptions` and recorded with `scripts/chief_relay.py capabilities --agent gemini` (evidence: direct video+audio watch of the full `16.967 s` cut, direct loop-seam video+audio watch, direct listen to the exact master AAC stream `master_audio.m4a`, `stems/mix.wav`, `stems/stem_sfx.wav`, and `05_Music/owb-quadrantids-short_score_bed_v01.mp3`, plus native 1:1 raw master PNG frames and `168 px` phone sheets).
- **Verdict (Worker Recommendation — Parked for Non-Maker Chief Decision):** **RECOMMEND `FIX` (targeted £0 v02 polish on `s04` + standard CFR18 delivery before Ben's watch) — PARKED FOR NON-MAKER CHIEF (`claude` when back, since elected Chief `codex` authored `code_graphics.py` in PR `#2153`).**
  - As a specialist worker, `gemini` issues **no** final Chief PASS, merges **nothing**, stages **nothing** into `OWB UAT`, leaves `J6441` (Ben watch) unopened, and makes **zero** YouTube, Studio, or Buffer writes.
  - **Every automated hard gate, VO/audio/loop check, `s01`/`s02`/`s03`/`s03b`/`s05`, and the entire `11_Upload-Package/` PASS.** The sole reasons for recommending a quick £0 v02 polish (with **9 full days** ahead of Ben's Tue 29 Dec watch deadline) are two concrete visual/delivery defects on `s04` (`12.00–13.967 s`) and the master bitrate (`153.4 MB` / `72.3 Mbps` double-grain `-crf 15` encode) detailed in §3. If a non-maker Chief chooses to waive those two items, v01 is otherwise gate-clean and package-ready.
- **Spend:** `£0` cash, `0` credits. No media committed to git.

---

## 1. Master Delivery Integrity & Superseded Lock Reconciliation

Verified under `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/09_Delivery/v01/`:

- `shasum -a 256 -c SHA256SUMS.txt`: **39/39 files OK**.
- Master MP4 `owb_dated_2027_01_04_quadrantids_v01.mp4`:
  - SHA-256: `2a5e004334d4ca72a8a78c46b1fa7101d3e85aaf26530ceb0f0ed7c25866f75d` (matches `PACKAGE_MANIFEST.json` and PR `#2153` `BUILD_v01.md`).
  - `ffprobe`: `1080×1920` (`SAR 1:1`, `DAR 9:16`), H.264 High L4.0 `yuv420p` `bt709`, `30/1` CFR (`509` frames = `16.966667 s`), AAC-LC `48000 Hz` stereo `255.6 kbps`, **`153,441,236` bytes (`153.4 MB`, `72.35 Mbps`)** (see FIX #2 below).
- **Superseded locks reconciled against `J6440` brief wording:**
  - The original `J6440` brief referenced the initial 46-word v01 script (`SCRIPT_LOCK_v01.md`) and Bautsch CC0 `s02`. Both were formally superseded before assembly by Chief-locked 36-word `2027-01-04_quadrantids_SCRIPT_v03.md` (`J6452`, `354f94c921`), `J6435` KEEP VO `quadrantids_vo_v03_t04.wav` (`a7229045…`), and `J6480`/`J6481` KEEP replacement Flow `s02` (`73653aba…`, after Bautsch CC0 failed `polish_gate` twice). Reviewed strictly against the active locked specs.
  - Dated-event Shorts have no promoted long film, so no 9–14 s promoted-film title banner or end card is drawn (matching Geminids v02 `owb_dated_2026_12_14_geminids_v02_meta.json`).

---

## 2. Full Checklist Scorecard

| Area | Check | Direct Evidence | Score |
|---|---|---|---|
| **1. Voice & Timing** | Verbatim 36 locked v03 words, British `KWOD-ran-tid`, British `kilometres`, verbatim `January third` | Heard directly on `master_audio.m4a` (`0–16.97 s`) + `inspect_full_v01_q27.mp4` (exact `-c:a copy` AAC from master). Scribe `"Quadranted"` is ASR spelling only; spoken pronunciation at `0.16–0.84 s` is clean British `KWOD-ran-tid` and never burned on screen. | **PASS** |
| **1. Voice & Timing** | Length `16.0–19.0 s`, tail `≤0.6 s`, Scribe answer start `≤13.0 s` AND `≥70%`, clean loop seam | `16.967 s` (`509` f @ 30 fps); `"because"` ends `16.74 s` → tail `0.227 s`; `"Earth"` starts `12.00 s` = `70.73%`. Watched & heard `loop_seam_check.mp4` (`14.5–16.967 s → 0.0–2.5 s`): clean `0.387 s` breath, seamless visual palette match (`s05` winter pines → `s01` snowy hill) and smooth causal loop into line 1. | **PASS** |
| **2. Visuals (`s01`)** | `0.00–2.80 s` (`2.80 s ≤ 3.00 s` cap): frame-0 moving meteors + `HOURS, NOT DAYS` at `168 px`, no Orbit | Both meteors visibly moving from frame 0 (`0.00 s`) and crisp at `168 px`; `HOURS` (`#FFE000`) `, NOT DAYS` (white, heavy black stroke) sits cleanly at `y ≈ 42%` (`794–869 px`), clear through `1.80 s`. Minor non-blocking note: at `1.90 s` (mid fade-out `st=1.85:d=0.15`), lower-left meteor head briefly touches the black outline above `N` for ~2–3 frames (`0.07–0.10 s`). | **PASS** *(minor polish note)* |
| **2. Visuals (`s02`)** | `2.80–6.70 s` (`3.90 s ≤ 4.0 s`): `J6480`/`J6481` KEEP Flow meteor valley readable at `168 px` | Bright bolide-style meteor tracks smoothly upper-left to mid-right above crisp snowy valley; unmistakably readable at `168 px`. The `2.80 s` cut lands in the `60 ms` breath between `"not"` (`2.78 s`) and `"days."` (`2.84 s`). | **PASS** |
| **2. Visuals (`s03`)** | `6.70–10.00 s` (`3.30 s ≤ 4.0 s`): Blue Marble London–Paris graphic + single animated DATA overlay (`344 KM IN 8.5 S`) | Crisp orthographic Blue Marble Europe, clean `LONDON`/`PARIS` markers, smooth moving yellow dot synced to `7.62–9.88 s`, single animated yellow `344 KM IN 8.5 S` DATA bar inside 16:9 centre band (`7.62–10.00 s`), super readable at `168 px`. | **PASS** |
| **2. Visuals (`s03b`)** | `10.00–12.00 s` (`2.00 s ≤ 4.0 s`): real moving NASA/ESA bridge separating `s03` and `s04` | Real NASA JSC ISS Expedition 67–68 night-Earth clip (`jsc2023m000111`, `1.776× ≤ 2.35×`, lifted to `mean 53.6, p95 140`). Smooth orbital city lights + green airglow limb; zero ISS hardware, zero logos/text, zero cuts; cleanly breaks the two code graphics. | **PASS** |
| **2. Visuals (`s04`)** | `12.00–13.967 s` (`1.967 s ≤ 4.0 s`): real NASA SDO Sun plate + Blue Marble Earth (no flat Sun disc, unlabelled), viewer-trust bar | Unlabelled and geometrically honest (local 1 AU dust-stream schematic at `i = 70.87°`, not a false parent ellipse). **HOWEVER:** visually fails the viewer-trust / non-flat-Sun bar — see **FIX #1** below (`sdo_hmi_continuum.jpg` at `280 px` reads as a flat pale-yellow circle smaller than Earth `360 px`; plain flat slate-blue backdrop triggers the cut's sole `picture_qa`/`polish_gate` WARN `edge 0.0202 < p5 0.0346`; stream dashes are aliased/stair-stepped; double temporal grain). | **FIX (#1)** |
| **2. Visuals (`s05`)** | `13.967–16.967 s` (`3.00 s ≤ 4.0 s`): distinct winter sky looping smoothly to `s01`, no end card/CTA/credits | Distinct deep-indigo snowy pine treeline + Milky Way + clean upper-right-to-lower-left meteor; smooth hard cut back to `s01` frame 0; zero end card, zero CTA, zero on-screen credits. | **PASS** |
| **2. Visuals (Global)** | Full-bleed 9:16 every frame, all shots `≤4.0 s`, no two code graphics back to back | Verified by direct watch + independent `gate_shorts_open.py` re-run (`0/17` padded at 1 fps, `0/34` at 2 fps). | **PASS** |
| **3. Hard Gates & Delivery** | `gate_shorts_open`, `picture_qa`, `polish_gate`, `music_gate`, `sfx_kit level`, `thumb_preview short`, CFR delivery | Independently re-ran `gate_shorts_open` (**PASS**; benign `motion=5.68` warn verified moving by eye), `sfx_kit level` (**PASS**, VO `-20.3`, SFX `-37.2`, 2 hits), `thumb_preview short --score` (**PASS**, `sat=111.2, near_black=4%`), `music_gate` (**PASS**, `100.0 BPM` in `100–108 BPM`), and verified `picture_qa` / `polish_gate` (`0` fails, `1` warn on `s04`), `decode` (`0` errors), and `loudness` (`-14.1 LUFS`, `-2.2 dBTP`). **HOWEVER**, master file size is **`153.4 MB` (`72.35 Mbps`)** due to `-crf 15` after temporal noise (and double grain on `s03`/`s04`), bypassing `orbit_cfr_delivery.py` (`-crf 18`, `keyint=60`, `timescale=30000`) — see **FIX #2**. | **PASS gates / FIX delivery (#2)** |
| **3. Audio Mix & Grain** | Own music bed fits by ear; SFX restrained & under VO; fine grain present with no banding | Listened directly to `owb-quadrantids-short_score_bed_v01.mp3`, `stems/stem_sfx.wav`, `stems/mix.wav`, and `master_audio.m4a`: glassy celesta/bell ticking ostinato fits the brief's winter-night urgency cleanly under Ben's VO; soft whoosh (`0.00 s`) + single subtle UI tick (`7.62 s` on DATA bar) sit cleanly under narration; zero native video audio, zero clipping. Verified fine film grain with zero banding on 1:1 native pixel crops (`s01`, `s04`, `s05`). | **PASS** |
| **4. Packaging & Disclosure** | Title, cover at `168 px`, Description (`J6430` Flag #1 scope, Sources, accurate Credits, honest AI disclosure), `containsSyntheticMedia: true`, tags, social | Exact 44-char locked title; cover `BLINK AND MISS IT` (`#FFE000` on `MISS IT`) razor-sharp at `168 px` (both 9:16 and 16:9 crop) and shares zero words with title; description carries exact `J6430` Flag #1 geographic Moon scope, complete `Sources:`, accurate updated `Credits:` (correctly removes unused Bautsch CC0 credit and fills `Earth at night from the ISS: NASA/JSC`), accurate updated AI disclosure (`Pictures: AI-generated meteor sky scenes alongside NASA imagery.`), `containsSyntheticMedia: true`, `madeForKids: false`, `publishAt: 2026-12-31T11:30:00Z`, 9 locked tags, locked social copy. | **PASS** |

---

## 3. Timestamped Fixes Recommended Before Ben's Watch (£0 Cash, 0 Credits)

Today is **20 Dec 2026**; Ben's watch deadline is **Tue 29 Dec 2026** (9 full days ahead). Both fixes below are pure Python/ffmpeg changes (`£0`, `0` credits, ~10 minutes) that keep the locked VO (`quadrantids_vo_v03_t04.wav`), music bed, SFX, `s01`/`s02`/`s03`/`s03b`/`s05` assets, and `11_Upload-Package/` untouched:

1. **FIX #1 (`12.00–13.967 s`, `s04` `code_graphic_quadrantids_s04_orbit_v01` — payoff visual trust & flat-looking Sun):**
   - **What is wrong:** Even though `code_graphics.py` crops a real NASA SDO HMI Continuum file (`sdo_hmi_continuum.jpg`), an HMI white-light disc at `280 px` (smaller than the `360 px` Blue Marble Earth above it) visually reads as a **flat pale-yellow MS-Paint circle** at 1080×1920 and at `168 px` phone size (also flagged by `claudecode` in `BUILD_v01.md`). Compounding that, the uniform mid-slate-blue backdrop (`mean 77.75`, no dark-navy explainer grid per `studio/RULES.md` Polish pass §3) triggers the cut's only `picture_qa`/`polish_gate` WARN (`edge density 0.0202 < film p5 0.0346`), and the meteoroid dust stream is drawn with jagged/aliased `width=4` short dashes. Because `12.00–13.967 s` is the Short's payoff beat (`"Earth crosses it squarely"`), it noticeably undercuts the high visual polish of `s01`, `s02`, `s03`, `s03b`, and `s05`.
   - **Exact fix in `code_graphics.py`:**
     - Replace `sdo_hmi_continuum.jpg` with a real cleared NASA **SDO AIA 304 Å or AIA 171 Å** Sun plate (high-contrast solar granulation/coronal texture so it unmistakably reads as a real Sun even at `168 px`, e.g. from NASA SDO or the already-downloaded cleared SDO AIA 171 asset on NAS) and size/frame the Sun at least visually co-dominant with or larger than Earth.
     - Replace the flat slate-blue gradient with a lifted **dark-navy subtle coordinate grid** (per `studio/RULES.md` Polish pass §3: `mean ≥ 28`, `p95 ≥ 50`, raising `s04` edge density cleanly above `polish_gate`'s WARN floor).
     - Supersample (`2×–4×` LANCZOS downscale) the thin glowing dust stream particles/streaks so they render silky-smooth with zero stair-stepping aliasing. Keep `s04` unlabelled and keep the honest 1 AU local dust-stream schematic caveat intact.
     - Remove `noise=alls=4:allf=t` inside `code_graphics.py` (`s03` and `s04`) so grain is applied **once** over the full final concat in `build_v01.py`, not twice on `s03`/`s04`.

2. **FIX #2 (`0.00–16.967 s`, master CFR delivery encode — `153.4 MB` / `72.35 Mbps`):**
   - **What is wrong:** `build_v01.py` ran `-crf 15` after `noise=alls=4:allf=t` without `04_Audio/tools/orbit_cfr_delivery.py`'s delivery flags (`-crf 18`, `-level 4.1`, `keyint=60:min-keyint=60:scenecut=0:force-cfr=1`, `-video_track_timescale 30000`). That inflated a `16.97 s` Short to **`153.4 MB` (`72.35 Mbps`)** — nearly `3×` Geminids v02 (`55 MB`, `25.6 Mbps`), exceeding `100 MB` mobile/tool thresholds and unnecessarily bloating iCloud UAT sync and R2/Buffer mirroring.
   - **Exact fix in `build_v01.py`:** Encode final delivery with `orbit_cfr_delivery.py`'s `shorts_encode_args(fps=30)` (`-crf 18`, `keyint=60`, `force-cfr=1`, `timescale=30000`, `bt709`, `+faststart`) after a single `noise=alls=4:allf=t` pass, targeting `~35–60 MB` with identical visual fidelity and zero banding.

3. **Optional minor polish (`1.70–1.95 s`, `s01` frame-0 caption fade):**
   - Start `HOURS, NOT DAYS` fade-out `0.15 s` earlier (`fade=t=out:st=1.70:d=0.15`) so the lower-left meteor head never grazes the black stroke above `N` at `1.90 s` (zero impact on `0.00–0.50 s` `gate_shorts_open.py` hook-text check).

---

## 4. Independent Multi-Angle Packaging Critique

| Element | Score | CTR / Packaging | Viewer Trust & Rules | Search / Discovery |
|---|---:|---|---|---|
| **Title:** `Why Is the Quadrantid Peak So Short? Jan 3–4` (44 chars) | **9.0/10** | Strong Keeper question + concrete viewing date; creates an immediate curiosity gap without clickbait. | Matches spoken answer (`"Earth crosses it squarely"`) and honest 2-day peak night (`Jan 3–4`). | Front-loads `"Quadrantid Peak"` + `"Jan 3–4"` for late-Dec / early-Jan search spikes. |
| **Cover:** `quadrantids_cover_v01.jpg` (`BLINK AND MISS IT`) | **9.0/10** | High-contrast white + `#FFE000` yellow over twin bright meteors; cleanly legible at `168 px` in both 9:16 and 16:9 crop. | `thumb_preview.py short --score` PASS (`sat=111.2, near_black=4%`); shares **0** words with title. | Instant meteor-shower visual cue in Shorts shelf and browse grids. |
| **Title + Cover pair** | **9.0/10** | Complements *"So Short?"* with *"BLINK AND MISS IT"* — urgency + mystery with zero repetition. | Zero dread framing; matches Orbit With Ben wonder tone. | Clear dated-event relevance for 31 Dec – 4 Jan window. |
| **Frame-0 Hook:** `HOURS, NOT DAYS` + twin meteors | **8.5/10** | Immediate contrast (`HOURS` yellow) + moving streaks + soft whoosh at `0.00 s`. | Accurate to IMO/NASA facts; optional `st=1.70` fade clears the `1.90 s` meteor graze. | Keeps feed scrollers past the critical 0–2 s window. |
| **Description, Credits & Disclosure** | **9.0/10** | Clear peak timing (`03:25 UTC on 4 January`), UK/Europe vs US East Coast split, and `J6430` Flag #1 Moon scope. | Honest AI disclosure, accurate post-`J6480` credits (no unused Bautsch credit), complete `Sources:`, `containsSyntheticMedia: true`. | Strong natural keywords (`Quadrantid meteor shower`, `3–4 January 2027`, `2003 EH1`, `Quadrans Muralis`) + 9 clean tags. |

- **Packaging verdict:** **KEEP AS LOCKED (no packaging rework needed).**
- **Single change that would most raise retention/trust:** Upgrading **`s04` (`12.00–13.967 s`)** per FIX #1 so the visual payoff at `"Earth crosses it squarely"` matches the cinematic standard of the rest of the cut.

---

## 5. Governance & Handoff for Non-Maker Chief

- **Maker-separation guard:** Because currently elected Chief **`codex`** authored `code_graphics.py` (`s03`/`s04`) in PR `#2153`, `codex` should **not** self-PASS its own graphics or self-merge PR `#2153`. A **non-maker Chief** (`claude` when back after `2026-12-20T14:41:00Z`, or a non-maker Chief handoff) should rule between:
  1. **Recommended (Option A):** Request a fast £0 v02 polish applying FIX #1 (`s04` textured SDO AIA Sun + dark-navy grid + anti-aliased stream + no double grain), FIX #2 (`orbit_cfr_delivery.py` CRF 18 encode), and optional `s01` `st=1.70` caption fade, followed by a brief non-maker re-check before Ben's Tue 29 Dec watch (keeping VO, music, SFX, `s01`/`s02`/`s03`/`s03b`/`s05`, and `11_Upload-Package/` locked untouched).
  2. **Chief Override (Option B):** Waive FIX #1 and FIX #2 (since every automated hard gate and all packaging passed), merge PR `#2153` and this QA PR, copy the verified v01 master (`2a5e0043…`) to `OWB UAT`, and open `J6441` (`jobs.py awaits`) for Ben's Tue 29 Dec watch.
- **No Ben action needed yet; no YouTube, Studio, or Buffer write made.**
