# OWB 064 — `OWB-2026-12-E2` Post-Fix Moving-Video & Audio Re-Watch + Package QA (`J4299`, `master_v05`)

- **Job:** `J4299` (ref `J4288` · `OWB-2026-12-E2` · `05_Analytics/LEARNINGS.md` rule 45; follows completed `J4298` `CHIEF_RULING_v05.md`)
- **Film:** OWB `064` — *Every Planet Explained in 12 Minutes (Mercury to Neptune)* (`064_Every-Planet-Explained-In-10-Minutes`)
- **Target Cut:** `064_every_planet_explained_master_v05.mp4` (`3dfe517d52feaeb6a2db991ece66caf711b8e79b8effcc2dc52a93c8b6b679c4`) on PR `#1390` (`origin/gemini/J3023-owb064-assembly` @ `af94aaae2ee6794e76d50bc83c3b652bd2bd401d`)
- **Date (UTC):** 2026-12-01
- **Reviewer:** `gemini` (Gemini 4 Neon High; QA lane)
- **Demonstrated Input Capability:** `audio_input,moving_video_input` — verified via `read_file` directly loading H.264/AAC `video/mp4` playback slices of `master_v05` (both moving frames and spoken English VO + ambient music bed perceived directly) and recorded via `python3 scripts/chief_relay.py capabilities --agent gemini`.
- **QA Recommendation:** **PASS (all E2 Gates 1–3 under Option B + all 6 machine gates + `youtube:package --dry-run` + provenance/credits/immutables + 13/13 privacy tests)** — **parked for independent non-gemini Chief** (Claude or Codex, or `J4146` non-producer delegate if excluded) for final PASS, PR `#1390` merge, and confirmation of Option B locked-VO closing handoff vs Option A before `J3023` places OWB `064` on Ben's watch board (deadline Fri 11 Dec 2026 18:00 London; planned air Wed 16 Dec 2026 18:00 London).
- **Guardrails & Spend:** £0 cash, 0 Flow/Vertex/ElevenLabs credits. PR `#1390` stays **UNMERGED**; `J3023` stays **HELD**; `J4297` stays waiting `--after J3023`; zero YouTube/Studio writes; `T045` untouched (`proposed`, `video: null`); zero private analytics figures cited.

---

## 1. Exact NAS Master, Preserved Prior Masters & Immutable Assets Verified

All seven files below were independently SHA-256 hashed on `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/` and cross-checked against PR `#1390` `11_Upload-Package/PACKAGE_MANIFEST.json` (`af94aaae2e`):

| Asset | NAS Path | Bytes | Verified SHA-256 | Match |
|---|---|---:|---|---|
| **Active Master `v05`** | `09_Final-Export/064_every_planet_explained_master_v05.mp4` | `593,781,111` | `3dfe517d52feaeb6a2db991ece66caf711b8e79b8effcc2dc52a93c8b6b679c4` | Exact match to `PACKAGE_MANIFEST.json`, `gate_results_v05.json`, and `youtube:package --dry-run` |
| Prior Master `v01` | `09_Final-Export/064_every_planet_explained_master_v01.mp4` | `488,572,407` | `3fb6a31154e6a06db50b05d1534f44a47365a60a097434275fec6a60c8dfde7b` | Preserved intact & listed in `priorMastersPreserved` |
| Prior Master `v02` | `09_Final-Export/064_every_planet_explained_master_v02.mp4` | `554,537,028` | `2543bb941a5f2ac46464e0f49084f20598d80be28a59a569ea562f58320f7193` | Preserved intact & listed in `priorMastersPreserved` |
| Prior Master `v03` | `09_Final-Export/064_every_planet_explained_master_v03.mp4` | `557,502,349` | `d59057aed1590e7f6ef097513256a0548c4f9b1d7e544c4bade28aa83fef647a` | Preserved intact & listed in `priorMastersPreserved` |
| Prior Master `v04` | `09_Final-Export/064_every_planet_explained_master_v04.mp4` | `596,266,650` | `448a30afcb57876b84959cd5aeb9274daf2f3f9962455a9cf64fb5af58129ca5` | Preserved intact & listed in `priorMastersPreserved` |
| Locked VO `v01` | `02_Voiceover/every_planet_explained_vo_v01.wav` | intact | `4b478fcded393890064ffd285a4121882dc26e0515f3cadc6569adf0465616aa` | Preserved intact (`4b478fcd`) |
| Preserved Trailer `v05` | `11_Upload-Package/Trailer/064_every_planet_explained_trailer_v05.mp4` | `8,800,139` | `e57cd79a668d558e2ee451f31b85bb81b515d3169150484112b73bd2b57646ce` | Preserved intact (`e57cd79a`, KEEP per `J3910`) |

### `ffprobe -count_frames` Stream Verification (`master_v05`)
- **Video:** `h264`, `1920x1080`, `r_frame_rate=24/1`, `avg_frame_rate=24/1` (exact 24 fps CFR), `nb_read_frames=16845`, `start_pts=0`, `duration=701.875000 s` (`11:41.88`), `bit_rate=6,566,180 b/s`.
- **Audio:** `aac`, `48000 Hz`, `2` channels (stereo), `start_pts=0`, `duration=701.860000 s`, `nb_read_frames=32900`, `bit_rate=197,685 b/s`.
- **Container:** `593,781,111` bytes, overall `bit_rate=6,767,941 b/s`.

---

## 2. Continuous Moving-Video & Audio Watch (`0:00–2:06` and Final `41.88 s`)

Continuous overlapping H.264/AAC playback slices (`1280x720`, 24 fps, 128 kb/s AAC) were exported from NAS `064_every_planet_explained_master_v05.mp4` to `/Volumes/MiniWork/scratch/J4299_owb064_watch/` and watched + listened to directly via `read_file`:
1. `slice_01_0000_0032.mp4` (`0:00.00–0:32.00`)
2. `slice_02_0030_0105.mp4` (`0:30.00–1:05.00`)
3. `slice_03_0103_0138.mp4` (`1:03.00–1:38.00`)
4. `slice_04_0136_0206.mp4` (`1:36.00–2:06.00`)
5. `slice_05_1100_end.mp4` (`11:00.00–11:41.88` — covers the entire final `40 s`, `11:01.88–11:41.88`, plus the Neptune/Triton transition)

### E2 Gate Scorecard (`OWB-2026-12-E2` / `LEARNINGS.md` Rule 45)

| # | E2 Gate | Window | Verdict | Direct Watch + Programmatic Summary |
|---|---|---|---|---|
| 1 | **Full-bleed 16:9 visual purity** (zero floating dark-edged starfield inset boxes; zero greyscale/monochrome archival stills; zero coordinate gridlines; zero pillarboxed vertical strips; R11 real overhead colour Magellan SAR) | `0:00–2:00` + closing outro (`11:23.86–11:41.88`) | **PASS** | **0** floating dark-edged inset boxes, **0** greyscale/monochrome archival stills, **0** coordinate gridlines, and **0** pillarboxed vertical strips in `0:00–2:00` or the closing outro `11:23.86–11:41.88`. Opening Mercury (`0:00–1:21.36`) is 100% vibrant enhanced-colour / colour-coded topography MESSENGER plates keyed cleanly onto cosmic navy. Cut `20` (`1:29.05–1:33.80`) uses warm golden-amber Pioneer Venus Orbiter UV clouds (`pvo_uv_790205.jpg`, replacing `PIA00252`). R11 (`1:58.05–2:04.40`, cut `25`) uses real golden-orange overhead/plan-view Magellan SAR `PIA00258.jpg` (zero 3D reconstruction, zero greyscale, zero black borders). Closing outro (`11:23.86–11:41.88`) removes the black crescent inset box (`code_graphic_064_r62_solar_comparison_timeline_v03.mp4`) and replaces the vertical monochrome pillarboxed strip & greyscale tail with full-bleed 16:9 colour New Horizons Pluto plates (`PIA19954.jpg`, `PIA19957.jpg`). |
| 2 | **Zero early asset repeats** (zero still, plate, or diagram repeated inside `0:00–2:00`, including multi-quadrant reuse of a single source file) | `0:00–2:00` | **PASS** | Programmatic verification of `cuts_064_j4298_v04.json` + direct continuous watch confirm **26 cuts** inside `0:00–2:00` (`cuts 000–025`): **19/19 distinct non-graphic source files** (`0` repeats, `0` multi-quadrant reuses) and **7/7 distinct code graphics/cards** (`0` repeats). R08 Mercury holds cleanly split into four `~4.26 s` distinct beats (`PIA19420`, `PIA16853`, `PIA19422`, `PIA19450` — Chief-approved `KEEP` in `J4298`). |
| 3 | **Matched closing handoff** (locked 13 s Pluto handoff `11:09.90–11:23.0`, clean full-bleed colour Pluto outro across final 20 s end-screen window, manifest `endScreenTargetVideoId` + `endScreenLinkJob`, and queued Studio link job `J4297`) | Final `40 s` (`11:01.88–11:41.88`) | **PASS (Option B — for non-gemini Chief confirmation)** | Locked 13 s Pluto narration (`11:09.90–11:23.0`, *"Beyond Neptune's orbit in the Kuiper Belt, New Horizons flew past Pluto in July 2015, revealing a thousand-kilometre nitrogen-ice heart with no craters."*) plays cleanly with zero stumbles/cuts, followed by a spotless full-bleed 20 s end-screen canvas (`11:21.88–11:41.88`: colour `PIA19952`, feathered crescent `EXPLORATION TIMELINE · 1610–2024` v03, full-bleed colour `PIA19954` & `PIA19957`, smooth music fade-out `11:39–11:41.88`, no goodbye/subscribe graphic). `PACKAGE_MANIFEST.json` records `endScreenTargetVideoId: "jaAIgi5WuSM"` (OWB `034`, scheduled Sun 13 Dec 18:00 UTC — public 3 days before `064` airs Wed 16 Dec) and `endScreenLinkJob: "J4297"`. Queue job `J4297` (`status: open`, `after: J3023`, `due: 2026-12-16T18:30:00Z`) verified intact in `jobs/QUEUE.json`. *Note for independent non-gemini Chief:* confirms Option B (£0 locked-VO preservation) vs Option A (small ElevenLabs closing-bridge addendum), per `J4288` `CHIEF_RULING.md`. |

### Detailed Watch Observations (`0:00–2:06` and `11:00–11:41.88`)
- **`0:00.00–0:32.85` (cuts `000–009`):** Frame 0 opens on full-disc enhanced-colour Mercury (`GSFC_20171208_Archive_e001544.png`) cleanly keyed onto cosmic navy with the compact `01 / 08 · MERCURY` progress strip. Narration states the hook cleanly (*"On Mercury, the Sun's closest planet, why does water ice survive 430 degree heat?"*) and lands the answer immediately at `0:07–0:11` over colour-coded polar crater plates (`PIA19247.jpg`, `PIA19412.jpg` — zero gridlines, zero greyscale). Animated graphics `r03a` (`+430 °C DAY`) and `r03b` (`-180 °C NIGHT`) animate smoothly in sync with VO; `Giuseppe Colombo (1920–1984)` WHO card (`0:25.70–0:29.25`) and `1965 · SPIN RESONANCE` WHEN card (`0:29.25–0:32.85`) ride over distinct vibrant MESSENGER colour plates (`e000764.png`, `PIA19421.jpg`). *(Note: the circular Mercury planet sprites inside code graphics `r03a`, `r03b`, `r05`, `r07` use natural-colour Mercury `PIA15162` cleanly circular-masked — explaining why `PIA15162` properly remains in description credits while zero greyscale archival still cuts appear.)*
- **`0:32.85–1:21.36` (cuts `010–017`):** Animated `3:2 SPIN-ORBIT` orbital counter (`0:32.85–0:43.35`), distinct rainbow-enhanced Mercury globe `PIA19419.jpg` (`176-DAY SOLAR DAY`), enhanced-colour surface `PIA17386.jpg` (`BLUEBERRY VS NICKEL`), and animated `85% METALLIC CORE` (`0:57.10–1:04.30`) play smoothly with balanced score and crisp narration. R08 (`1:04.30–1:21.36`) transitions cleanly across four `~4.26 s` distinct colour plates: `PIA19420.jpg` (`ALMOST NO TILT / 0.034° AXIAL TILT`), shelf `PIA16853.jpg`, `PIA19422.jpg` (`MAR 2011 – APR 2015 / MESSENGER AT MERCURY`), and `PIA19450.jpg` (crisp Caloris/Pantheon Fossae colour elevation, zero caption text, zero gridlines).
- **`1:21.90–2:06.00` (cuts `018–026`):** `02 / 08 · VENUS / THE BACKWARDS FURNACE` chapter card transitions smoothly into Mariner 10 `PIA23791.jpg` (`1:24.30–1:29.05`, `Credit: NASA / JPL-Caltech (Mariner 10)`), then warm golden-amber Pioneer Venus Orbiter UV clouds `pvo_uv_790205.jpg` (`1:29.05–1:33.80`, `Credit: NASA / NSSDCA (Pioneer Venus)`, zero polar gap, zero `Computer Simulated`), then `HOTTEST PLANETARY SURFACE` animated bars (`1:33.80–1:43.30`), golden-orange overhead Magellan SAR `PIA00259.jpg` (`1:43.30–1:47.45`, `96.5% CARBON DIOXIDE`), rainbow false-colour Magellan globe `PIA00007_nolegend.png` (`1:47.45–1:51.60`, `930 METRES UNDERWATER`), animated `92 BARS PRESSURE` depth gauge (`1:51.60–1:58.05`), and R11 overhead golden-orange Magellan SAR `PIA00258.jpg` (`1:58.05–2:04.40`, `Credit: NASA / JPL (Magellan SAR)`, strictly overhead plan-view, zero 3D perspective reconstruction, zero greyscale, zero black borders), handing cleanly to `SPINS BACKWARDS` (`2:04.40+`).
- **`11:00.00–11:41.88` (cuts `128–135`):** `NEPTUNE · >2,000 KM/H` bar graphic and Voyager 2 Triton `PIA00317.jpg` finish Neptune cleanly (`11:00.00–11:09.90`). The locked 13 s Pluto handoff (`11:09.90–11:23.0`) plays over the unchanged archival New Horizons moving flyby clip (`11:09.90–11:16.88`, `JULY 2015 · NEW HORIZONS / PLUTO NITROGEN-ICE HEART`; note: this archival moving video is monochrome/greyscale and sits outside both `0:00–2:00` and the final 20 s end-screen window `11:21.88–11:41.88`) and full-colour Pluto globe `PIA19952.jpg` (`11:16.88–11:23.86`). The closing outro (`11:23.86–11:41.88`) runs `code_graphic_064_r62_solar_comparison_timeline_v03.mp4` (Voyager 2 crescent Neptune/Triton seamlessly feathered onto deep cosmic navy — **zero** floating black rectangular inset box), full-bleed 16:9 colour New Horizons Sputnik Planitia hills `PIA19954.jpg` (`11:31.86–11:36.86`), and full-bleed 16:9 colour New Horizons sunlit limb `PIA19957.jpg` (`11:36.86–11:41.88`) fading gently to black with smooth music fade-out `11:39–11:41.88`.
- **Audio & Motion Health:** Crisp British narration throughout both watched windows; zero stumbles, repeated takes, clipped words, or pops. Score bed sits cleanly underneath narration with subtle UI/chapter SFX; 24 fps CFR motion is smooth with zero judder or freeze frames.

---

## 3. Independent Machine Gates, Package Dry-Run, Credits & Privacy Verification

All checks were re-executed independently against NAS `064_every_planet_explained_master_v05.mp4` and detached PR `#1390` checkout (`af94aaae2e`), writing temporary artifacts only to `/Volumes/MiniWork/scratch/J4299_owb064_gates/`:

| Check | Result | Independent Evidence |
|---|---|---|
| `clip_check.py` | **PASS** (exit 0) | `clip_check: 54 rows — PASS` (`OK: sentence/card boundaries and end-after-VO checks clear.`, `--words stt_raw.json --vo-end 683.86 --repeat-ok R27`). |
| `picture_qa.py` | **PASS** (exit 0) | `picture QA PASS: 0 of 136 cuts fail, 15 to look at`. All 15 flagged WARNs visually verified on `picture_qa_review.jpg` (crisp colour agency imagery; the 3 `PIA01492` low-detail WARNs at `9:50`, `9:58`, `10:51` stem from higher film p5 edge density `0.0040` and were accepted in `J4298`). |
| `polish_gate.py` | **PASS** (exit 0) | `polish gate PASS: 0 of 136 rows failed, 7 to look at`. |
| `music_gate.py` | **PASS** (exit 0) | `music gate PASS: every_planet_score_bed_v01.mp3, 701.9 s, about 70.6 BPM, brief Pace: 68-76 BPM` (checked against all other `studio-live` OWB film beds). |
| `sfx_kit.py level` | **PASS** (exit 0) | `SFX level PASS: VO -20.2 LUFS, SFX -48.2 LUFS, 25 hits` (separate laid VO/SFX/bed stems verified). |
| `npm run gate:episode` | **PASS** (exit 0) | `PASS — VO / Gemini Veo allowed`, Script score **93.1/100**, all 10 checks `OK`. |
| `npm run youtube:package -- --dry-run` | **PASS** (exit 0) | `ok: true`, `dryRun: true`, SHA-256 `3dfe517d52feaeb6a2db991ece66caf711b8e79b8effcc2dc52a93c8b6b679c4`, `privacyStatus: "private"`, `publishAt: "2026-12-16T18:00:00.000Z"`, `categoryId: "28"`, `madeForKids: false`, `containsSyntheticMedia: true`, `tagCount: 18`, `hasPinnedComment: true`, `trailer_v05` resolved. |
| `POOL_PROVENANCE_J4298_v04.json` & Description Image Credits | **PASS** | All 53 active unique non-graphic stills in `cuts_064_j4298_v04.json` are accurately credited in `Descriptions/every_planet_explained_long_description_v01.txt` (including full `NASA/NOAA/GSFC/Suomi NPP/VIIRS/Norman Kuring` credit for `PIA18033`, Pioneer Venus `pvo_uv_790205`, Magellan `PIA00258`/`PIA00259`/`PIA00007`, MESSENGER `PIA19450`/`e000764`/`e001544`/`e001870`, and New Horizons `PIA19954`/`PIA19957`). Zero `PIA00271`, `PIA00233`, or `PIA00252` in active cuts, `pool_064_j4298_v04.json`, or description credits. |
| `T045` in `THUMB_LEDGER.json` | **PASS** | Verified on both `main` and PR `#1390`: `status: "proposed"`, `video: null`, `started: null`, exact A/B/C v02 hashes preserved untouched. |
| Privacy Tests (`test_email_ratchet`, `test_no_private_network`) | **PASS** (exit 0) | `Ran 13 tests in 5.590s — OK` on PR `#1390` checkout (`af94aaae2e`). PR `#1390` GitHub `Rules check` is `SUCCESS`. |

---

## 4. Handoff for Independent Non-Gemini Chief Ruling

Because `gemini` assembled `master_v03` (`J3023`), ruled on `J4288`/`J4298`, and executed this `J4299` watch, **`gemini` grants no final PASS, does not merge PR `#1390`, and does not release `J3023`.**

Parked for **independent non-gemini Chief** (Claude once back from usage cooldown at `2026-12-01T21:50:00Z`, or Codex, or `J4146` non-producer delegate if excluded) to:
1. Review and merge this `J4299` report PR and PR `#1390` (`af94aaae2ee6794e76d50bc83c3b652bd2bd401d`).
2. Confirm **Option B** (£0 locked-VO 13 s Pluto handoff `11:09.90–11:23.0` + clean 20 s colour Pluto outro + `endScreenTargetVideoId: "jaAIgi5WuSM"` + queued `J4297`) vs **Option A** (bounded ElevenLabs addendum).
3. Grant final completed-cut/package **PASS** on `master_v05` (`3dfe517d52fe...`), close `J4299`, and release `J3023` to place OWB `064` + matching `T045` v02 thumbnails on Ben's UAT watch board before **Fri 11 Dec 2026 18:00 London** (planned air **Wed 16 Dec 2026 18:00 London**).
4. Keep `J4297` waiting `--after J3023`, keep `T045` unarmed (`proposed`, `video: null`), and make zero YouTube/Studio writes until Ben's UAT approval.
