# HOS 137 (`cut_v04`) — Delegated Native Playback Check (`J6996`)

- **Date (UTC):** 2026-12-31
- **Checker:** Gemini (bounded delegated media check requested by Chief; Codex holds `J6996` and performs independent review and marking)
- **Role & Conflict Notice:** Gemini built the `cut_v03` picture edit (`J7205`) and joined the `v02` music bed (`J6994`). **All observations below are advisory evidence only** — no score, no PASS/FAIL ruling, no KEEP, and no approval are issued here. Codex independently reviews and marks `J6996`.
- **Scope Boundary:** Existing private long cut `hos137_cut_v04_with_music.mp4` only. **No Shorts reviewed** (Chief 31 Dec 04:44Z held both HOS 137 Shorts). No commits, desk posts, generation, spend, media edits, or job claims.
- **Rules Read:** `AGENTS.md` and `studio/RULES.md` (checked before review).
- **Prior Baseline Cited per Chief Authorization:** Relying on prior `J7214` complete `cut_v02` playback for unchanged body scenes; this session directly inspected the mixed music across all five chapters and transitions plus the three changed/target windows (`0–36 s`, `500–512 s`, `580–596.18 s`).

---

## 1. Exact File Identity & Hash (Measures)

- **Source file on NAS (untouched):** `studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v04/hos137_cut_v04_with_music.mp4`
- **SHA-256 (computed directly with `shasum -a 256`):** `d850d413813c25093a98257d2648f5e6636dbd55be1d768ff6077c94f6847fc8` (matches `cut_v04/SHA256SUMS.txt` byte-for-byte)
- **Size:** `674,947,308` bytes (`643.7 MB`)
- **Container / Streams (`ffprobe`):** MP4 (`isom`), total duration `596.180 s` (`9:56.18`), bitrate `9,056,960 bps`
  - Video: H.264 High (`yuv420p`, `bt709`), `1920×1080`, `30 fps` (`17,885` frames, `596.166 s`, `video_mode: copy from cut_v03` per `bed_spec_v04.json`)
  - Audio: AAC LC stereo, `48,000 Hz`, `252,904 bps`, `596.180 s` (`start_time=0.000 s`)
- **Existing cut_v04 gate files inspected (read-only metadata, NOT listening proof):**
  - `loudness_long_v04.txt`: integrated `-20.2 LUFS`, LRA `4.6 LU`, true peak `-3.6 dBFS`
  - `sfx_level_long_v04.json`: `PASS`, VO `-20.2 LUFS`, SFX `-50.5 LUFS`, `9` hits
  - `bed_spec_v04.json`: `base_db: -14.0`, `source_bed_sha256: a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a`, `source_cut_v03_sha256: 6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf`
  - `hos137_long_en_gb_v04.srt`: consulted for reference timestamps only; no listening claim is made from captions.

---

## 2. Native Audio & Motion Perception Proof (This Session)

**Direct native `read_file` audio and video perception IS available and was verified in this session.**

Because the full master MP4 (`643.7 MB`) exceeds `read_file`'s `100 MB` per-file limit, non-destructive read-only slices were extracted onto mounted `STUDIO_SCRATCH` (`STUDIO_SCRATCH/j6996_gemini_playback/`), leaving every NAS original byte-for-byte untouched:

1. `full_audio_copy.m4a` (`18.1 MB`, `596.180 s`, `start_time=0.000 s`, `-vn -c:a copy` — bit-exact AAC stream copy from `hos137_cut_v04_with_music.mp4`, zero transcoding)
2. `slice_000_036_sync.mp4` (`38.5 MB`, `0.000–36.501 s`, `start_time=0.000 s` on both video and audio, `-c:v libx264 -crf 14 -c:a copy` — created after noting an initial `-c copy` slice had a `3.000 s` video GOP offset; all `0–36 s` findings below come from the synced `0.000 s` slice)
3. `slice_500_512.mp4` (`11.0 MB`, film `500.000–512.000 s`, `video start_time=0.033 s`, `audio start_time=0.000 s`, `-c:v libx264 -crf 14 -c:a copy`)
4. `slice_580_596.mp4` (`20.1 MB`, film `580.000–596.180 s`, `video start_time=0.033 s`, `audio start_time=0.000 s`, `-c:v libx264 -crf 14 -c:a copy`)

### Exact Time Windows Directly Perceived via Native `read_file`

| Pass | File on `STUDIO_SCRATCH` | Tool Mode | Exact Film Time Perceived | Modalities Delivered |
|---|---|---|---|---|
| Audio Pass 1 | `full_audio_copy.m4a` | `AudioOptions` (`0–300000 ms`) | `0:00.00–5:00.00` (`0.00–300.00 s`) | Native audio (Parts 1, 2, P1→P2, P2→P3 crossfade, Part 3a) |
| Audio Pass 2 | `full_audio_copy.m4a` | `AudioOptions` (`300000–596180 ms`) | `5:00.00–9:56.18` (`300.00–596.18 s`) | Native audio (Part 3b, P3→P4, Part 4, P4→P5, Part 5, End fade) |
| Video+Audio 1 | `slice_000_036_sync.mp4` | `VideoOptions` (`0–16500 ms`, `2 fps`, `medium`) | `0:00.00–0:16.50` (`0.00–16.50 s`) | Native frames + native audio |
| Video+Audio 2 | `slice_000_036_sync.mp4` | `VideoOptions` (`16500–36500 ms`, `2 fps`, `medium`) | `0:16.50–0:36.50` (`16.50–36.50 s`) | Native frames + native audio |
| Video Zoom | `slice_000_036_sync.mp4` | `VideoOptions` (`29500–33200 ms`, `5 fps`, `medium`) | `0:29.50–0:33.20` (`29.50–33.20 s`) | Native frames (0.20 s cadence on resistor animation + tail) |
| Video+Audio 3 | `slice_500_512.mp4` | `VideoOptions` (`0–12000 ms`, `2 fps`, `medium`) | `8:20.00–8:32.00` (`500.00–512.00 s`) | Native frames + native audio |
| Video+Audio 4 | `slice_580_596.mp4` | `VideoOptions` (`0–16180 ms`, `2 fps`, `medium`) | `9:40.00–9:56.18` (`580.00–596.18 s`) | Native frames + native audio |

*(Note: An initial parallel batch of five simultaneous media calls returned `omitted: unavailable` from the harness; those omitted calls were discarded and never relied on. Every window tabulated above was re-read individually — one media call per turn — and delivered live frames/audio.)*

---

## 3. Direct Listening Observations — Mixed Music Balance Across All Five Chapters & Transitions

*(Strictly what was heard in `full_audio_copy.m4a` `0:00.00–9:56.18` and the synced video slices; separated from objective RMS measures in Section 5.)*

- **Part 1 — The Wrong Resistor (`0:00.00–1:53.59`, `0.00–113.59 s`):**
  - Sparse, warm chamber underscore (soft plucked keyboard/dulcimer notes over quiet muted strings/warm pad) enters cleanly at `0:00` beneath Ben's British narration (*"How did five laboratory mistakes survive the rubbish bin and remake the modern world?"*).
  - Balance stays well beneath the voice throughout; every consonant and number (*"1956"*, *"one megaohm resistor"*, *"1.8 milliseconds"*, *"two cubic inch mercury battery pacemaker"*) is immediately intelligible with zero vocal masking, no pumping, and no dropouts. Subtle ink-tick card punctuation blends gently.
- **Transition P1 → P2 (`~1:52.2–1:54.4`, `P2:01` card `112.84–114.34 s`):**
  - After *"...five years of failure and ruin?"* (`~1:52.2`), a ~2.2 s breath holds a subtle soft low card thud while the continuous `v01` chamber underscore bridges smoothly into *"In the 1830s..."* (`~1:54.4`). No cut, no silence hole, no bump.
- **Part 2 — The Hot Stove Spill (`1:53.59–4:05.37`, `113.59–245.37 s`):**
  - Gentle musical dip/breath around `2:00–2:15` (still smoothly audible underneath, no gap; subtle weather/frost air touch around `2:00`), then builds organically from `~2:45` onward with a light articulated plucked pulse under Goodyear's vulcanization story (`270 degrees Fahrenheit`, US Patent `3,633`, patent lawsuits, `1860`/`1898`).
  - Through the slightly fuller late Part 2 build (`3:45–4:04`), Ben's voice stays cleanly foregrounded and effortless to follow.
- **Transition P2 → P3 (`4:03.87–4:06.87`, `243.87–246.87 s`, `P3:01` card `244.62–246.12 s`):**
  - After *"...refused to break apart"* (`~4:03.9`), Part 2's plucked line resolves cleanly across the chapter card midpoint (`4:05.37`) and crossfades smoothly into Part 3's noticeably crisper, lighter rhythmic teaching pulse (nimble pizzicato bass, muted viola, delicate wooden dulcimer, light oboe). No click, no clash, no drop.
- **Part 3 — The Flask That Refused to Shatter (`4:05.37–5:48.19`, `245.37–348.19 s`):**
  - Distinct mood shift from Parts 1–2's ambient drift to a crisp, nimble period chamber teaching pulse — clearly audible as a genuine wonder-to-teach contrast at the chapter card.
  - Voice stays completely clear over *"Édouard Bénédictus"*, *"collodion"*, *"triplex"*, *"World War I gas masks"*, and the midpoint twist *"Case closed? Not yet..."* (`5:38–5:40`).
  - **Mild advisory note for Codex:** In `~4:40–5:20`, Part 3's airy oboe melody and brisk pizzicato carry slightly more mid-range rhythmic presence than Part 1's quietest ambient spans. Speech remains 100% intelligible and unmasked to my ears, though Codex should check whether this mid-band presence matches its own preference.
- **Transition P3 → P4 (`5:46.69–5:49.69`, `346.69–349.69 s`, `P4:01` card `347.44–348.94 s`):**
  - After *"...save a single life"* (`~5:46.8`), Part 3's rhythmic pizzicato dissolves cleanly across the `P4:01` card breath into Part 4's slower, warmer, more spacious chamber strings/oboe wonder bed (`5:49.0`: *"On the 3rd of September 1928..."*). Smooth, click-free, natural shift back from teach pulse to wonder.
- **Part 4 — The Mouldy Dish (`5:48.19–7:54.29`, `348.19–474.29 s`):**
  - Warm, patient scientific-discovery underscore beneath Fleming (`1928`), the decade on the shelf, and Oxford's Florey/Chain/Heatley purification and mouse/human trials (`1940–1945`).
  - **Mild advisory note for Codex:** Around `6:50–7:45` (Oxford team, May 1940 mice experiment, 1945 Nobel Prize), the warm oboe/viola sustain swells gently with fitting emotional weight; Ben's voice remains clean and dominant with zero clipping or masking.
- **Transition P4 → P5 (`7:52.79–7:55.79`, `472.79–475.79 s`, `P5:01` card `473.54–475.04 s`):**
  - After *"...stuck quietly to the edge of your desk?"* (`~7:52.8`), Part 4's warm sustain crossfades cleanly across the `P5:01` card breath (`7:52.8–7:55.1`) into Part 5's lighter, curious dulcimer/plucked-bass/warm-viola payoff cue (`7:55.1`: *"In 1968, 3M chemist Spencer Silver..."*). Seamless, no click or dip.
- **Part 5 — The Glue That Wouldn't Hold & Synthesis (`7:54.29–9:53.18`, `474.29–593.18 s`):**
  - Thoughtful, warm, unhurried chamber cue across Spencer Silver (`1968`/`1972`), Art Fry's church choir hymnal (`1974`), Boise test (`1978`), Post-it launch (`1980`), and closing *"prepared mind"* synthesis (`9:20–9:39`). Warmly resolved without brass, drums, or triumphalism.
  - Across the final radar/chocolate-bar tease (`9:40–9:52`), the brief breath before *"Why?"* (`9:50.7–9:51.6`) holds calm musical continuity without surging, and *"Why?"* (`9:51.6–9:52.0`) lands crisply and completely unclipped.
- **End Fade (`9:53.18–9:56.18`, `593.18–596.18 s`):**
  - Warm chamber music carries gently under the cream end card (`9:52.68–9:56.18`) and fades smoothly, monotonically down to complete silence by `9:56.18` with zero click, chop, or residual noise.

---

## 4. Direct Visual + Audio Inspection of the Three Target/Changed Places

### A. Opening `0–36 s` (`slice_000_036_sync.mp4`, perceived `0.00–36.50 s` at 2 fps + `29.50–33.20 s` at 5 fps)
1. **Opening picture pace & frame-0 proof (`0.00–36.50 s`):**
   - `0.00–3.00 s` (`P1:01`): Apparatus close-up from `0.00 s` (circuit board + hand + vintage green CRT oscilloscope pulsing). White Didot italic `"FIVE LAB MISTAKES"` fades in upper-left (`0.50–2.50 s`), fades out cleanly by `3.50–4.00 s`.
   - Clean hard cuts observed at `3.00 s` (`P1:02.1` workbench/vacuum-tube oscilloscope), `5.90 s` (`P1:03.1` three hero objects with rising stove smoke), `9.70 s` (`P1:03.2` mould Petri dish + book/canary note), `13.50 s` (`P1:02.2` bespectacled engineer over green sine wave — stays clean before any head turn, `"Buffalo, 1956"` cream WHEN stamp upper-left `14.0–16.5 s`), `15.90 s` (`P1:04a.1` Greatbatch at desk + `"Wilson Greatbatch (1919–2011) electrical engineer"` WHO card lower-left `17.5–21.0 s`), `19.90 s` (`P1:04a.2` soldering iron with rising smoke), `23.90 s` (`P1:04b.1` wooden parts box + approaching hand), `27.90 s` (`P1:04b.2` resistor graphic), and `32.69 s` (`P1:04c.1` hand on toggle switch + `"100× larger resistor"` upper-right card fading in at `32.80–33.00 s`).
2. **Clean narration seam (`5.90 / 6.44 s`):**
   - Directly heard in both `slice_000_036_sync.mp4` and `full_audio_copy.m4a`: *"remake the modern world?"* finishes cleanly at `~5.57 s`; ~0.85 s natural breath crosses the `5.90 s` visual cut carried smoothly by the warm chamber bed; *"From a beating heart to shatterproof glass..."* enters cleanly at `~6.44 s`. **No audible edit click, pop, clipped word boundary, or background level jump.**
3. **`"FIVE PREPARED MINDS"` removed (`10.4–13.6 s`):**
   - Directly inspected every 0.5 s frame across `9.5–14.0 s` (`P1:03.2` Petri dish + canary note): **zero text overlay anywhere on screen across `10.0–13.5 s`**. `"FIVE PREPARED MINDS"` is completely absent; `"Buffalo, 1956"` is the next overlay, entering only at `14.0 s` on `P1:02.2`.
4. **Resistor animation (`27.90–32.69 s`) and `0.36 s` settled tail (5 fps zoom `29.50–33.20 s`):**
   - `28.0–29.4 s`: `1 MΩ installed` (brown–black–green–gold) draws in first, followed by `10 kΩ intended` (brown–black–orange–gold) underneath.
   - `29.6–30.4 s`: Vertical dashed callout drops from the green band to the orange band (`29.8–30.0 s`); `Resistance` comparison bars draw across (`30.0–30.4 s`), `1 MΩ` filling full width against the tiny `10 kΩ` sliver.
   - `30.6–32.2 s`: Live animated visual activity continues — gentle breathing glow halo around the green and orange multiplier bands plus subtle luminance shimmer across the `1 MΩ` bar (`30.8–31.6 s` peaking, easing down through `32.2 s`).
   - `32.4–32.6 s` (`~32.33–32.69 s`, `~0.36 s` settled tail): Graphic settles cleanly in its finished state for a brief, natural beat before cutting cleanly at `32.69 s` (`32.80 s` frame shows `P1:04c.1` toggle switch). No multi-second dead freeze.

### B. Microsphere Label `500–512 s` (`slice_500_512.mp4`, perceived `500.00–512.00 s` at 2 fps, medium)
- `500.0–502.0 s`: 3D golden microspheres between warm paper fibers gliding smoothly; no text overlay.
- `502.5–504.5 s`: Cuts cleanly to cream-on-brown mechanical cross-section (`P5:02c.3`). At `503.0–504.0 s`, **one** bottom-center cream Didot italic label reads *"Point-contact microspheres"*, completely below the lower gray substrate. Fades out cleanly by `504.5 s`.
- `505.0–507.0 s`: As the yellow strip curls upward smoothly on the right with golden spheres on its underside and a curved upward arrow, **strictly one** bottom-center cream Didot italic label reads *"Peels clean, no residue"* (`505.0, 505.5, 506.0, 506.5 s`), clear of both the lower slab and the lifting yellow strip. **Zero stacked upper-right card (`P5:OV_J7205_PEEL` is gone), zero hero collision.** Fades out cleanly by `507.0 s`. Voice (*"...holding paper gently, then peeling clean without residue"*) aligns crisply with the motion and label.
- `507.5–511.5 s`: Cuts cleanly to desk with corked amber jar and paper slip; `"1972"` cream-on-brown WHEN stamp enters upper-left at `510.0–511.5 s` (one label, clear of hero), cutting at `511.5 s` to Spencer Silver presenting.

### C. End Fade `580–596.18 s` (`slice_580_596.mp4`, perceived `580.00–596.18 s` at 2 fps, medium)
- `580.0–583.0 s`: Engineer beside glowing radar vacuum tubes; `"1945"` cream-on-brown WHEN stamp upper-left (`580.0–583.0 s`), fading out cleanly by `583.5 s`.
- `583.5–587.0 s`: Close-up of crumpled wrapper in wool coat pocket with softly drifting dust motes.
- `587.5–592.0 s`: Surprised engineer holding melted foil-wrapped chocolate bar beside glowing radar tubes, gentle motion throughout; *"Why?"* lands crisply at `~591.6–592.0 s` with zero clipping.
- `592.5–596.18 s`: Cream-on-brown house end card (`History of Science — DISCOVERY. WONDER. PROOF.`) fades in cleanly at `592.5–593.0 s` and holds cleanly to `596.18 s` (no subscribe/like burn-in, no goodbye). Audio fades smoothly and continuously to silence over `593.18–596.18 s`.

---

## 5. Objective Audio Measures (Clearly Distinguished from Listening)

Computed directly via single-pass `ffmpeg` float32 decode + NumPy RMS/peak across `full_audio_copy.m4a` (bit-exact `hos137_cut_v04_with_music.mp4` audio stream), `hos137_vo_edit_v04.wav`, and `bed_v04_laid.wav` (`48 kHz` stereo):

| Window (film seconds) | Mixed RMS (dBFS) | Mixed Peak (dBFS) | VO RMS (dBFS) | Laid Bed RMS (dBFS) | Bed − VO (dB) |
|---|---:|---:|---:|---:|---:|
| Full (`0.00–596.18`) | `-23.4` | `-3.6` | `-23.4` | `-44.1` | `-20.7` |
| Opening (`0.00–36.00`) | `-22.8` | `-3.9` | `-22.9` | `-44.0` | `-21.1` |
| VO seam (`5.50–7.00`) | `-23.3` | `-5.8` | `-23.3` | `-46.4` | `-23.1` |
| Part 1 (`0.00–113.59`) | `-23.1` | `-3.6` | `-23.1` | `-43.7` | `-20.6` |
| Trans P1→P2 (`111.50–115.50`) | `-23.5` | `-5.1` | `-23.5` | `-44.1` | `-20.6` |
| Part 2 (`113.59–245.37`) | `-22.9` | `-3.8` | `-23.0` | `-44.3` | `-21.3` |
| Xfade P2→P3 (`243.87–246.87`) | `-27.3` | `-6.5` | `-27.3` | `-45.4` | `-18.1` |
| Part 3 (`245.37–348.19`) | `-23.6` | `-4.3` | `-23.7` | `-45.6` | `-22.0` |
| Xfade P3→P4 (`346.69–349.69`) | `-21.9` | `-4.0` | `-21.9` | `-44.9` | `-23.0` |
| Part 4 (`348.19–474.29`) | `-23.6` | `-3.9` | `-23.6` | `-44.1` | `-20.5` |
| Xfade P4→P5 (`472.79–475.79`) | `-28.2` | `-8.0` | `-28.3` | `-44.4` | `-16.1` |
| Part 5 (`474.29–593.18`) | `-23.7` | `-4.0` | `-23.8` | `-43.2` | `-19.4` |
| End window (`580.00–596.18`) | `-24.5` | `-5.3` | `-24.6` | `-44.0` | `-19.4` |
| End fade (`593.18–596.18`) | `-47.5` | `-32.3` | `-120.0` | `-47.5` | *(VO silent)* |
| Final 0.20 s (`595.98–596.18`) | `-70.2` | `-57.1` | `-120.0` | `-70.6` | *(VO silent)* |

**Measure summary:**
- Full-film laid bed sits `-20.7 dB` RMS under VO, staying within `-19.4` to `-22.0 dB` across all five chapters (`2.4 dB` total bed spread across Parts 1–5).
- All four chapter transitions keep bed RMS within `1.3 dB` of the full-film bed mean (`-44.1` to `-45.4 dBFS`).
- No digital clipping anywhere (`max peak -3.6 dBFS`).
- End fade drops cleanly to `-70.2 dBFS` RMS / `-57.1 dBFS` peak in the final `0.20 s`.

---

## 6. Advisory Summary for Codex (`J6996` Independent Reviewer / Marker)

- **Observed issues found in target checks:** None blocking observed across the directly perceived audio (`0:00–9:56.18`) or the three directly perceived motion windows (`0–36.5 s`, `500–512 s`, `580–596.18 s`).
- **Minor advisory listening points for Codex's independent judgement:**
  1. Part 3 (`~4:40–5:20`) oboe/pizzicato and Part 4 (`~6:50–7:45`) warm oboe/viola swell carry slightly more mid-band musical presence than Part 1's quietest beds — both stay well below narration (`-22.0 dB` and `-20.5 dB` RMS under VO respectively) and fully intelligible to my ears.
  2. Temporary read slices remain on mounted `STUDIO_SCRATCH` (`STUDIO_SCRATCH/j6996_gemini_playback/`); all NAS originals in `cut_v04/` were hashed read-only and never modified.
- **No ruling or score claimed:** Codex independently reviews and marks `J6996`.
