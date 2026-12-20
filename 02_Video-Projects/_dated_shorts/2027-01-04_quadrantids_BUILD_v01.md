# Quadrantids Short — v01 build checkpoint, J6439

Codex covering, 20 December 2026. **2/5 steps complete; no full cut, no final PASS, no Ben watch yet.** Original J6439 remains unfinished on a source dependency. This report records a resumable checkpoint, not a delivery or approval.

## Inputs and timing

Resume the existing five-step plan. Step1 was completed by claudecode; this run completed step2, the two unique code graphics. J6452's Chief-locked SCRIPT_v03 and J6435's KEEP of J6453 take `quadrantids_vo_v03_t04` supersede the original 46-word script and v01 VO references in J6439's brief. Keep the exact approved audio without padding, splicing or speeding. Measured answer starts12.00s, final word ends16.74s, WAV ends16.96s. CFR30 delivery rounding must preserve answer>=70% and tail<=0.6s.

Shot plan for assembly: s01 0–2.80 (KEEP trim hard cap3.0); replacement s02 2.80–6.70; s03 6.70–10.00; real NASA s03b 10.00–12.00; unlabelled s04 12.00–13.9667; KEEP s05 from13.9667 to delivery end (source inside1.00–5.00, onscreen<=4.0). Keep the single DATA bar in s03 at7.62–10.00; put the title on s03b at10.05–11.35 (1.30s), preserving0.65s clearance before the12.00s answer. Every shot stays<=4s; NASA moving bridge separates code graphics.

Slot remains31 December11:30London, fallback29 December only if the live31December slot is taken. Ben watch due29December; no upload/schedule permission from this checkpoint.

## Completed graphics

Reproducible renderer: `quadrantids_build_v01/code_graphics.py` (Python with numpy/Pillow; the Mini's existing `~/_desk/venvs/owb-cg/bin/python`). Run with `--sbdb <saved JSON> --out <scratch graphics>`. No network or spend in the renderer. It writes full1080x1920 CFR30 distinct per-row clips plus full/390px/168px previews and input/output hashes.

- `s03_scale_v01.mp4`:99frames/3.30s; orthographic NASA Blue Marble, geographically placed London/Paris markers, moving dot synced to7.62–9.88s, single animated yellow `344 KM IN 8.5 S` DATA bar within centre band. Checked London–Paris great-circle distance343.56km/40.4km/s=8.50s. Full-frame source texture mapping's maximum enlargement2.327x, below2.35x. Phone-size stills inspected; no motion/audio-perception claim.
- `s04_orbit_v01.mp4`:59frames/1.9667s; unlabelled thin-stream encounter with real NASA Blue Marble Earth and cropped real SDO Sun texture. Exact JPL SBDB orbit44, epochJD2461200.5, fetched20Dec2026: a3.122961104823023AU,e0.6186585375003572,i70.87465483893259deg,node283.0012178849225deg,peri171.3388539494404deg. Saved response and validation live in `quadrantids_build_v01/evidence/`.
- Geometry caveat: the parent asteroid has q1.190914555AU and does **not** intersect Earth's1AU orbit. The picture is a local **dust-stream** schematic at1AU using the parent descending-node tangent orientation, never a falsely intersecting parent ellipse or a calculated dust trajectory. Body sizes and playback time are illustrative. Independent QA must check this explanation and the actual composite.
- Both clips fully decoded and frame counts/dimensions verified. `s03_polish.json` and `s04_polish.json`: **polish gate PASS:0 of1 rows failed,0 to look at**. This is a tool result, not self-KEEP or cut PASS. Initial rectangular DATA panel triggered a seam; it was removed in favour of type and an underline, then re-rendered and rechecked.

## Actual blocker: specified s02 source fails hard polish

Bautsch CC0 `Perseiden.Echtzeit.2020-08-12.webm`, source2.20–6.10, crop608x1080 at766,0 to1080x1920. Real meteor peaks around source5.67–5.90 and is visible in extracted168px/390px stills. This does not prove moving-video perception.

Two global grading trials, both failed (no local repainting, fake streaks or gate changes):

| Trial | Grade | Hard failures |
|---|---|---|
| Clean lift | eq brightness0.065,gamma1.2,contrast1.08; noise4 | std4.51,edge0.004; mean25.18,p95=28:low detail/near-black |
| Strong white-point lift | RGB whitepoint0.20; noise4 | std9.03,edge0.0127; mean14.04,p95=18; coarse std4.39,edge0.0258:low detail/near-black/noise |

Strong lift reveals compression artefacts. Do not use either failing trial in the cut, fake brighter stars, waive a gate or restart the spent J6431 source search. The source is found but unsuitable under the required gate.

## Chief fallback decision and queued resolution

`chief_relay.py status` checked immediately before ruling/queueing: elected Chief Codex; Claude unavailable until09:41Z. Under AGENTS.md Missing footage fallback steps4–6, replace only this failing s02 source with a distinct generated meteor illustration, with no gate waiver. This is a source-selection ruling, not approval of Codex's own graphics or a final cut.

- **J6480:** bounded Flow Veo3.1-Lite replacement, native9:16,6s,x1; LowerPriority0credits if actually available, otherwise verified5credits/take; max2takes,total10Flow subscription credits,GBP0. Detailed prompt, live balance/price/reservation guards, separate job state/ledger and acceptance requirements are in its queue brief and NAS `s02_replacement_brief.md`. The known guarded Dec chat-UI driver is `~/_desk/J6433/scripts/take.py`; adapt into a separately budgeted job, never overwrite J6433.
- **J6481:** independent non-maker native-motion/phone KEEP after J6480, requires demonstrated moving_video_input. Producer cannot KEEP its own shot. J6439 resumes only after exact file/hash/trim KEEP is recorded and the Chief verifies its dependency hold.
- Packaging provenance adjustment after replacement: remove unused Bautsch/Commons credit; disclosure becomes `Pictures: AI-generated meteor sky scenes alongside NASA imagery. Facts: every number is checked against the sources listed above.` Preserve other credits/sources,9tags,social copy and containsSyntheticMedia:true. J6440 must check this correction in the independent final package review.

No generation or music/VO credit spent in this run; no YouTube, Studio or Buffer write. No Ben action is needed now.

## Saved assets and next work

Checksum-verified NAS checkpoint: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/07_Edit-Project/J6439_graphics_v01/`. Includes graphics/phone previews, hashes, SBDB response and failed-source proofs. No media in git.

Scratch `/Volumes/MiniWork/scratch/J6439-build/`; named isolated worktree `/Volumes/MiniWork/scratch/J6439-wt`, branch `codex/j6439-quadrantids-v01`. No detached render remains running. NAS scratch-offload was already running when invoked under the<20GB root-disk rule; do not start a duplicate. MiniWork has ample capacity.

After J6481 KEEP: assemble picture/sound (step3), own film-specific bed through generate_music_bed.py with Pace+NOT and live no-overage guards, house SFX, package/all hard gates(step4), then commit final report and hand off to already queued J6440(step5). Real NASA bridge/source/crop/credit stay as prior `03_Picture/s03b_nasa_v01/S03B_SOURCE.md`. Final media/stems/package/gates go to the specified NAS `09_Delivery/v01/` only when actually built. Never present this checkpoint as that final delivery.

---

## v01 assembly (claudecode, 20 Dec 2026, after J6481 KEEP)

Maker: claudecode. No self-PASS: this goes to the already-queued independent non-maker review **J6440**. No YouTube, Studio or Buffer write.

**Delivery (NAS, `SHA256SUMS.txt` 39 files, all OK):** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/09_Delivery/v01/`
- Master `owb_dated_2027_01_04_quadrantids_v01.mp4`: SHA256 `2a5e004334d4ca72a8a78c46b1fa7101d3e85aaf26530ceb0f0ed7c25866f75d`. 1080x1920, H.264 yuv420p bt709, 30 fps CFR, 509 frames = 16.967 s; AAC 256k 48 kHz.
- `stems/` (VO, SFX, music, mix WAV), `qa/` (every gate log + exits.txt), `build/` (builder `build_v01.py`, `run_gates.sh`, frame plan, music prompt, s03b source note), `contact_sheet_1fps.jpg`, `cuts.json`, `pool.json`, words + meta JSON, `11_Upload-Package/`.

**Picture (every shot 4.0 s or less, full-bleed, no bars, no back-to-back code graphics):**

| Row | Timeline | Source | Notes |
|---|---|---|---|
| s01 | 0.00–2.80 | J6433 KEEP Flow s01 (720x1280 → 1.5x) | moving meteors on frame 0; caption `HOURS, NOT DAYS` (HOURS `#FFE000`), 0.00–2.00 s, at y 794–869 px (gate hook band 8–48 % H), clear of the streaks through 1.8 s (checked on stills) |
| s02 | 2.80–6.70 | J6480 KEEP trim 0.00–3.90 s `_30fps` (sha `73653aba`) | as kept, no grade |
| s03 | 6.70–10.00 | Codex `s03_scale_v01.mp4` (99 f) | London–Paris scale on Blue Marble; the single DATA bar `344 KM IN 8.5 S` from 7.62 s |
| s03b | 10.00–12.00 | NASA JSC `jsc2023m000111` Earth in 4K, source 2540.5 s, crop 608x1080 x=506 → 1.776x | lift `eq=brightness=0.06:contrast=1.08:gamma=1.25`; separates s03 and s04 |
| s04 | 12.00–13.967 | Codex `s04_orbit_v01.mp4` (59 f) | 2003 EH1 stream crossing, SDO Sun + Blue Marble Earth; unlabelled |
| s05 | 13.967–16.967 | J6433 KEEP Flow s05 from 1.00 s (3.00 s) | hard cut back to s01 frame 0; no end card or CTA |

Grain `noise=alls=4:allf=t` over the whole cut before the final encode. No drawn title banner: the 9–14 s window holds no teaching overlay (DATA bar ends at 10.00 s).

**Sound:** VO v03 t04 (WAV sha `a7229045…`), untouched, from 0.00 s. Own music bed `05_Music/owb-quadrantids-short_score_bed_v01.mp3` (ElevenLabs music_v2, 20 s, Pace 100–108 BPM and a NOT list naming the standalone-Shorts bed; plan JSON beside it), loudnorm −37 LUFS and side-chained under the VO. House SFX kit: soft whoosh at 0.00 s (−16 dB), UI tick at 7.62 s on the DATA bar (−12 dB). No native video audio. Mix −14.1 LUFS integrated, true peak −2.2 dBTP.

**Spend:** music bed only, about 300 ElevenLabs subscription credits by the 900/min estimate (balance read 52,508 before and after; delta not yet posted), logged in `ai_spend` ledger. £0 cash. No Flow, Vertex or VO credit.

**Hard gates (all exit 0, logs in `qa/`):**
- `gate_shorts_open.py check --air-date 2026-12-31`: **PASS** (dur 16.97 s, vo_onset 0.13 s, tail 0.23 s, frame-0 hook text found). One warn: motion in the first second 5.7 < 10 (the Flow s01 sky moves slowly at frame 0; meteors are already streaking). The first run FAILed on hook text (caption then sat at 59–62 % H, below the gate's 8–48 % hook band) and true peak −1.4 dBTP; both fixed in this v01.
- `picture_qa.py`: PASS. `polish_gate.py`: PASS, 0 of 6 rows failed; one look-at: s04 low detail (edge density 0.0202 < film p5 0.0346), as expected for a 6-row film with one diagram.
- `music_gate.py`: PASS. `sfx_kit.py level`: PASS. Full decode with `-xerror`: clean.
- Timing (VO v03 t04 Scribe): total 16.967 s (16.0–19.0), last word "because" ends 16.74 s → tail 0.227 s (≤0.6), answer "Earth" at 12.00 s (≤13.0) = 70.73 % (≥70).
- `thumb_preview.py short` on the cover: PASS (near-black 4 %).

**Package (`09_Delivery/v01/11_Upload-Package/`):** `PACKAGE_MANIFEST.json` (master + cover SHA256, private, publishAt `2026-12-31T11:30:00Z` = 11:30 London, `containsSyntheticMedia: true`, not made for kids), `Titles/` (locked 44-char title), `Descriptions/` (locked §4 copy), `Tags/` (the 9 locked tags), `Social/` (hook, question, alt), cover `quadrantids_cover_v01.jpg` (`BLINK AND` white / `MISS IT` yellow on an s01 frame) and its phone preview. No on-screen credit labels.
- Description changes from the lock (both recorded in the manifest, and both the correction Codex set out above for J6440 to check): Credits line drops the Bautsch/Commons credit (s02 is now the J6480 Flow shot) and fills the bridge credit as `Earth at night from the ISS: NASA/JSC`; Pictures line becomes `Pictures: AI-generated meteor sky scenes alongside NASA imagery. Facts: every number is checked against the sources listed above.`

**For J6440 to look at hardest:** the s01 caption against the meteor head at 1.8–2.0 s; the s04 Sun reads as a fairly plain orange disc at phone size (it is the real SDO plate, tinted); the 2.80 s cut lands mid-phrase ("for hours, | not days"), because the frame plan was locked to the s02 KEEP length; the caption leaves at 2.0 s while "hours, not days" is spoken 2.10–3.34 s.
