# OWB 064 — `OWB-2026-12-E2` Pre-UAT Moving-Video & Audio Visual-Purity Gate (`J4288`)

- **Job:** `J4288` (ref `J4274` · `OWB-2026-12-E2` · `05_Analytics/LEARNINGS.md` rule 45)
- **Film:** OWB `064` — *Every Planet Explained in 12 Minutes (Mercury to Neptune)* (`064_Every-Planet-Explained-In-10-Minutes`)
- **Date (UTC):** 2026-12-01
- **Reviewer:** `gemini` (Gemini 4 Neon High; independent Chief ruling requested below because `gemini` also assembled `J3023` `master_v03`)
- **Demonstrated Input Capability:** `audio_input,moving_video_input` — verified at session start via `read_file` directly loading `video/mp4` (`probe_00_08.mp4`) and `audio/mpeg` (`probe_00_08.mp3`) and recorded with `python3 scripts/chief_relay.py capabilities --agent gemini`.
- **Overall Verdict:** **FAIL** — UAT handoff remains blocked pending independent Chief ruling and targeted remediation before Ben's UAT watch (due Fri 11 Dec 2026 18:00 London; air Wed 16 Dec 2026 18:00 London).
- **Spend / Guardrails:** £0 cash, 0 credits. `J3023` holds untouched; PR `#1390` unmerged; no UAT release, no YouTube upload/schedule/privacy change, `T045` untouched (`proposed`, `video: null`); zero private `J4269` metrics cited.

---

## 1. Exact Master File & Package Verified

| Field | Value |
|---|---|
| NAS path | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/09_Final-Export/064_every_planet_explained_master_v03.mp4` |
| Size | `557,502,349` bytes |
| Duration | `701.875000 s` (`11:41.88`) |
| Video stream | H.264 High (`avc1`), `1920x1080`, `24/1` CFR (`16,845` frames, `start_pts=0`), `6,152.7 kb/s` |
| Audio stream | AAC LC (`mp4a`), `48,000 Hz`, stereo, `701.860 s`, `197.7 kb/s` |
| SHA-256 | `d59057aed1590e7f6ef097513256a0548c4f9b1d7e544c4bade28aa83fef647a` |
| PR `#1390` match | Exact match to `PACKAGE_MANIFEST.json` on `origin/gemini/J3023-owb064-assembly` (`04efcac19a7e1491e9972fd9bc8b35a2322f6f35`, OPEN; built from `v02` shot list/cuts under `J3023`; `master_v01` and `master_v02` preserved alongside) |

### Watch & Listen Coverage
Continuous moving-video + audio playback was reviewed via `read_file` across five contiguous slices exported to `/Volumes/MiniWork/scratch/J4288/` (`960x540` 24 fps H.264 + 128 kb/s AAC):
1. `0:00.00–0:30.00` (`seg1_0000_0030.mp4`)
2. `0:30.00–1:00.00` (`seg2_0030_0100.mp4`)
3. `1:00.00–1:30.00` (`seg3_0100_0130.mp4`)
4. `1:30.00–2:00.00` (`seg4_0130_0200.mp4`)
5. `11:00.00–11:41.88` (`seg5_1100_1142.mp4` — covers the full final `40 s`, `11:01.88–11:41.88`)

Cut indices and source filenames below were cross-checked against `cuts_064_j3023_v02.json` on PR `#1390`.

---

## 2. Gate Scorecard (`OWB-2026-12-E2`)

| # | E2 Gate | Window | Verdict | Summary |
|---|---|---|---|---|
| 1 | **Full-bleed 16:9 visual purity** (zero floating dark-edged starfield inset boxes; zero greyscale/monochrome archival stills) | `0:00–2:00` | **FAIL** | **0** floating dark-edged inset boxes inside `0:00–2:00` (pass on insets), but **5** monochrome/greyscale archival stills appear inside `0:00–2:00` (`PIA15162`, `PIA16523` with polar gridlines, `PIA19411`, `PIA11364`, and `PIA00215`). *(Additional out-of-window defects noted in `11:23.86–11:36.86`.)* |
| 2 | **Zero early asset repeats** (no still, plate, or diagram repeated inside opening two minutes) | `0:00–2:00` | **FAIL** | **5 exact identical-plate repeats** (`PIA17386`, `PIA15162`, `PIA19411`, `PIA16853`, `pvo_uv_790205`) plus **1 multi-quadrant source-file reuse** (`PIA11364`) inside `0:00–2:00`. |
| 3 | **Matched closing handoff** (explicit 10–15 s spoken bridge matched to an already-public OWB video/playlist or an already-queued publish-day Studio link job before UAT sign-off) | Final `40 s` (`11:01.88–11:41.88`) | **FAIL** | Narration delivers a 13 s factual Pluto epilogue (`11:09.90–11:23.0`) with **no explicit viewer bridge**, followed by **18.9 s of music-only outro** (`11:23.0–11:41.88`). No end-screen target is specified in `PACKAGE_MANIFEST.json`, and **no publish-day Studio link job is queued** (despite natural target OWB `034` `jaAIgi5WuSM` airing Sun 13 Dec 18:00 UTC, 3 days before `064`). |

---

## 3. Detailed Timestamped Findings

### Gate 1 — Full-Bleed 16:9 Visual Purity (`0:00–2:00`): **FAIL**

- **Floating dark-edged starfield inset boxes (`0:00–2:00`): PASS (0 found).** All circular planet globes in `0:00–2:00` (`PIA15162`, `PIA11364`, `PIA16853`, `PIA23791`, `pvo_uv_790205`) are cleanly keyed/composited onto full-bleed dark cosmic navy starfields without visible dark rectangular box edges.
- **Greyscale / monochrome archival stills (`0:00–2:00`): FAIL.** The following monochrome/greyscale archival plates appear inside the opening two minutes:

| Timestamp | Cut(s) / Row | Asset | Observed on moving-video watch |
|---|---|---|---|
| `0:00.00–0:03.50` (and repeat `0:43.35–0:49.90`) | `000` (R01a), `011–012` (R05) | `PIA15162.jpg` | Monochrome greyscale MESSENGER full-disc Mercury mosaic over cosmic navy starfield (frame 0 opening globe). |
| `0:07.10–0:11.45` | `002–003` (R02a) | `PIA16523.jpg` | Monochrome greyscale MESSENGER north-polar mosaic with **white latitude/longitude coordinate gridlines** and small yellow radar-bright markers against a flat black top sky. Reads as a greyscale textbook diagram. |
| `0:18.80–0:22.10` (and repeat `1:04.30–1:12.83`) | `006` (R03a), `016–017` (R08) | `PIA19411.jpg` | Monochrome greyscale MESSENGER north-polar mosaic with small yellow radar-bright ice markers against flat black space. |
| `0:25.70–0:29.25` (and `0:49.90–0:57.10`) | `008` (R04a), `013–014` (R06) | `PIA11364.jpg` | Near-monochrome / greyscale MESSENGER gibbous Mercury quadrant crops (`008` warm-grey; `013–014` cool-grey). |
| `1:58.05–2:04.40` (enters window at `1:58.05–2:00.00`) | `027` (R11) | `PIA00215.jpg` | **Pure monochrome greyscale** Magellan Synthetic Aperture Radar (SAR) archival still of Venus Alpha Regio pancake domes. |

> **Rule interaction note (`J3883` lock on `PIA00215.jpg`):** `J3883` explicitly mandated `PIA00215.jpg` (`46dc965a...`) at `118.05–124.40 s` to replace an earlier reconstruction. Because `J3883` and `OWB-2026-12-E2` pull in opposite directions on `1:58.05–2:00.00`, an independent Chief ruling is needed on whether to (a) replace `PIA00215.jpg` with a real NASA Magellan colour-coded radar altimetry/false-colour Venus surface plate (e.g., golden-orange Magellan SAR mosaic), or (b) grant a bounded radar-imagery exception for R11 while replacing the greyscale Mercury plates (`PIA15162`, `PIA16523` grid, `PIA19411`, `PIA11364`) with MESSENGER enhanced-colour views.

### Gate 2 — Zero Early Asset Repeats (`0:00–2:00`): **FAIL**

`picture_qa` passed `master_v03` only because its channel-wide ceiling allows up to 2 appearances per still across the full film. Under `OWB-2026-12-E2` (zero still/plate/diagram repeats inside `0:00–2:00`), **5 exact identical plates repeat inside the opening two minutes**, plus 1 multi-quadrant source-file reuse:

| # | Asset | First appearance (`0:00–2:00`) | Repeat appearance (`0:00–2:00`) | Gap | Notes |
|---|---|---|---|---|---|
| 1 | `PIA17386.jpg` (MESSENGER enhanced-colour surface) | `0:03.50–0:07.10` (cut `001`, R01a) | **`0:11.45–0:15.00`** (cut `004`, R03a) | **4.35 s** | Identical crop `[200,240,3896,1808]` returns almost immediately. |
| 2 | `PIA15162.jpg` (MESSENGER greyscale full-disc globe) | `0:00.00–0:03.50` (cut `000`, R01a) | **`0:43.35–0:49.90`** (cuts `011–012`, R05) | **39.85 s** | Exact opening globe repeated back-to-back (`wide` then `tight` + `176-DAY SOLAR DAY` pill). |
| 3 | `PIA19411.jpg` (MESSENGER north-polar yellow craters) | `0:18.80–0:22.10` (cut `006`, R03a) | **`1:04.30–1:12.83`** (cuts `016–017`, R08) | **42.20 s** | Exact polar mosaic returns for 8.53 s (`wide` then `tight` + `ALMOST NO TILT` card). |
| 4 | `PIA16853.jpg` (MESSENGER enhanced-colour full-disc globe) | `0:29.25–0:32.85` (cut `009`, R04a) | **`1:12.83–1:21.36`** (cuts `018–019`, R08) | **39.98 s** | Exact full-disc colour globe returns for 8.53 s (`1965 · SPIN RESONANCE` → `MAR 2011 – APR 2015`). |
| 5 | `pvo_uv_790205.jpg` (Pioneer Venus Orbiter UV clouds globe) | `1:29.05–1:33.80` (cut `022`, R09) | **`1:43.30–1:51.60`** (cuts `024–025`, R10) | **9.50 s** | Exact UV Venus globe returns right after the greenhouse bar graphic for 8.30 s. |
| *(6)* | `PIA11364.jpg` (MESSENGER 2×2 quad source file) | `0:25.70–0:29.25` (cut `008`, R04a, top-right `[960,40,1890,970]`) | **`0:49.90–0:57.10`** (cuts `013–014`, R06, bottom-left & bottom-right crops) | 20.65 s | Distinct quadrant crops from the same source file; cuts `013` and `014` read visually near-identical back-to-back. |

### Gate 3 — Matched Closing Handoff (Final `40 s`, `11:01.88–11:41.88`): **FAIL**

Continuous audio + video review of `11:00.00–11:41.88`:
- **`11:00.00–11:09.90` (cuts `130–131`, R48):** Finishes Neptune/Triton (*"...of Cyclone Olivia's record gust, while backwards-orbiting Triton fires icy geysers over eight kilometres high."*) over the Neptune wind bar graphic and Voyager 2 Triton (`PIA00317.jpg`).
- **`11:09.90–11:23.0` (cuts `132–134`, R49):** Delivers a 13 s factual Pluto epilogue (*"Beyond Neptune's orbit in the Kuiper Belt, New Horizons flew past Pluto in July 2015, revealing a thousand-kilometre nitrogen-ice heart with no craters."*) over greyscale New Horizons Pluto flyby footage (`11:09.90–11:16.88`) and colour Pluto globe `PIA19952.jpg` (`11:16.88–11:23.86`). **Narration ends permanently at ~`11:23.0`.**
- **`11:23.0–11:41.88` (cuts `135–137`, R50–R51 — final ~18.9 s):** **Music-only outro; ZERO spoken closing bridge.** No line invites the viewer to watch the next OWB film or playlist.
- **Additional visual defects observed in the final 20 s end-screen window (`11:23.86–11:41.88`):**
  - `11:23.86–11:31.86` (cut `135`, `code_graphic_064_r62_solar_comparison_timeline.mp4`): embeds a **floating hard-edged black rectangular inset box** (Voyager 2 crescent Neptune/Triton) on the left over the blue starfield, right in the YouTube end-screen overlay zone.
  - `11:31.86–11:36.86` (cut `136`, `File_Sputnik_Planum_floating_hills_-_unannotated.jpg.jpg`): displays a **vertical monochrome greyscale inset strip** floating over a grey feathered blur, followed by greyscale New Horizons terrain (`11:36.86–11:41.88`, cut `137`) fading to black.
- **Missing Studio end-screen target & publish-day link job:**
  - `PACKAGE_MANIFEST.json`, description, and pinned comment on PR `#1390` contain no end-screen target video or playlist ID.
  - `jobs/QUEUE.json` has **no queued publish-day Studio end-screen link job** for OWB `064`.
  - **Natural matched target (already scheduled before air):** OWB `034` — `jaAIgi5WuSM` (*"Why Does Pluto Have a Heart? (And Why It Has Zero Craters)"*), scheduled **`2026-12-13T18:00:00Z`** (public 3 days before OWB `064` airs Wed 16 Dec 2026 18:00 London), directly continuing the exact closing Pluto line.
  - **Already-public-today fallback targets (if an already-public-right-now target is required):** `VBaYRPp85Sw` (*What Happened to Venus?*), `-jmMROGoZCM` (*Why You Can't Stand On Jupiter*), `55AEQwvs36g` (*How Long Do Saturn's Rings Have Left?*), or `Js6EQJ8qDi8` (*Could a Robot Survive on Mars? (One Lasted 14 Years)*).

### Audio & Motion Health (`0:00–2:00` and `11:00–11:41.88`)
- **Voiceover:** Clean, crisp narration throughout both watched windows; zero stumbles, zero clipped words, zero repeated takes, zero audio glitches. Opening hook finishes cleanly at ~`0:06.5` and concrete answer lands immediately at `0:07–0:11`.
- **Music & SFX:** Balanced calm ambient score underneath narration; clean subtle swells/chimes on graphics and the `02 / 08 · VENUS` chapter card (`1:22`); smooth music fade-out `11:39–11:41.88`.
- **Motion / CFR:** Smooth 24 fps movement and bar/orbit animations; zero judder or frame freezes.

---

## 4. Required Fixes Before Ben's UAT Watch (`J3023` Remediation Checklist)

Because `gemini` assembled `master_v03` (`J3023`) and executed this `J4288` watch, **an independent Chief** (e.g., Claude once available) should review this PR and rule on the remediation scope below before `J3023` renders `master_v04` (still preserving `v01`/`v02`/`v03`):

1. **Eliminate all 5 identical-plate repeats + `PIA11364` reuse in `0:00–2:00` (£0):**
   - Replace the 5 repeated slots (`0:11.45–0:15.00` `PIA17386`, `0:43.35–0:49.90` `PIA15162`, `1:04.30–1:12.83` `PIA19411`, `1:12.83–1:21.36` `PIA16853`, `1:43.30–1:51.60` `pvo_uv_790205`) and `0:49.90–0:57.10` (`PIA11364`) with distinct, verified free NASA/MESSENGER enhanced-colour Mercury surface/basin/crater plates (e.g., Caloris Basin, Rembrandt, Debussy/Kuiper rays, MDIS enhanced-colour mosaics) and distinct Venus spacecraft plates (e.g., Akatsuki UV/IR, Mariner 10 UV/true-colour, Venera 13 `Venera13_surface.jpg` already on shelf).
2. **Eliminate greyscale/monochrome archival stills in `0:00–2:00` (£0):**
   - Replace `PIA16523.jpg` (`0:07.10–0:11.45`, monochrome with white lat/lon gridlines) and `PIA19411.jpg` (`0:18.80–0:22.10` / `1:04.30–1:12.83`) with colour-mapped MESSENGER polar illumination/topography or enhanced-colour Mercury plates (no coordinate gridlines).
   - Swap `PIA15162.jpg` (`0:00.00–0:03.50`, frame 0) and `PIA11364.jpg` (`0:25.70–0:29.25`) to distinct MESSENGER enhanced-colour globes (or confirm a Chief exception if one natural-colour Mercury globe is kept).
   - **Chief ruling needed on `1:58.05–2:04.40` (R11, `PIA00215.jpg`):** either relax `J3883`'s `PIA00215` hash lock in favour of a real NASA Magellan golden-orange colour-coded SAR mosaic (preferred for E2 visual purity), or grant an explicit bounded radar-data exception for R11.
3. **Clean up closing visual purity (`11:23.86–11:36.86`, £0):**
   - Remove the floating black rectangular crescent-Neptune box inside `code_graphic_064_r62_solar_comparison_timeline.mp4` (`11:23.86–11:31.86`) by feathering/keying it seamlessly onto the cosmic navy backdrop (or replacing with a full-bleed Voyager 2 crescent/colour Pluto plate).
   - Replace the vertical monochrome `File_Sputnik_Planum_floating_hills_-_unannotated.jpg.jpg` inset strip (`11:31.86–11:36.86`) with full-bleed 16:9 colour New Horizons Pluto imagery (`PIA19952` / colour Sputnik Planitia).
4. **Satisfy Gate 3 — Matched closing handoff (`11:01.88–11:41.88`):**
   - **Mandatory package/queue fix (£0):** Record `endScreenTargetVideoId: "jaAIgi5WuSM"` (OWB `034` *Why Does Pluto Have a Heart? (And Why It Has Zero Craters)*, scheduled Sun 13 Dec 18:00 UTC — public 3 days before `064` airs Wed 16 Dec) in `PACKAGE_MANIFEST.json`, and queue a publish-day Studio end-screen link job before UAT sign-off.
   - **Chief ruling needed on spoken closing bridge (`11:23–11:38`):** Because VO v01 (`4b478fcd`) is currently locked and `J3023` is £0/no-new-VO, Chief must choose between:
     - **Option A (strict E2 compliance, tiny bounded ElevenLabs addendum):** Authorise a 1-sentence (~10–14 s, ~25–30 words, ~180 characters) ElevenLabs `eleven_v3` spoken closing bridge appended cleanly after `11:23` pointing directly to the Pluto heart video (`jaAIgi5WuSM`), gated with `vo_check.py`/Scribe v2 and mixed into `master_v04`; **or**
     - **Option B (£0, locked-VO waiver):** Keep the locked 13 s Pluto epilogue (`11:09.90–11:23.0`) as the topical lead-in without new VO, pair it with an on-screen visual bridge in `11:23–11:41` + the mandatory queued publish-day Studio end-screen link job to `jaAIgi5WuSM`, and record that bounded waiver under `OWB-2026-12-E2`.
5. **Re-run standard gates + E2 re-watch on `master_v04`:** Re-run `picture_qa`, `polish_gate`, `music_gate`, `sfx_kit level`, `clip_check`, `gate:episode`, and a quick `0:00–2:00` + final-40s moving-video/audio E2 recheck before Ben's Fri 11 Dec 18:00 London watch.
