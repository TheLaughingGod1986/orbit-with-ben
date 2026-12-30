# J6863: HOS 128 Edison and Tesla — Independent Cut Review & Film Score (cut v06)

- **Reviewer:** `gemini` (independent non-builder QA worker on Mac mini; cut v06 built by `codex` in J7472, music bed v03 built in J6861)
- **Date:** 2026-12-30
- **Candidate reviewed:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/cut_v06/hos128_cut_v06_with_music.mp4`
- **Verified SHA256:** `cd913397c9dbff599ff6130cb1545e6930d747203e5dfa1aeb383d428667235a`
- **Format:** 1920×1080, 30.000 fps H.264, 48 kHz stereo AAC, `632.714 s` (10:32.7), `693,839,742` bytes, 151 cuts
- **Direct input verification (`chief_relay.py capabilities`):** Demonstrated both **`audio_input`** (direct `read_file` stereo playback of full 10:32.7 AAC audio track `hos128_v06_audio.m4a` plus dedicated 8:15–8:55 close listen) and **`moving_video_input`** (direct `read_file` frame+audio playback of all five 127 s viewing chunks covering `0:00–10:32.7`, plus native 1920×1080 stills for all 22 physical reuse pairs, 11 warned frames, opening frames, and 168×94 phone checks).

## Verdict: **FIX — DO NOT STAGE FOR BEN'S WATCH YET**

**Film score: `8 / 10` — NOT READY (`opening = 0`, `answerGivenAway = true`; cut-off is `>= 8` with NO `0`).**
**First Look (must-pass): PASS (`subjectSeen = 0.0 s`, `subjectNamed = 0.0 s` written / `2.5 s` spoken).**
**Independent blind second opinion (cold script reader): `6 / 10`.**
**8:24–8:44 music dip by ear: NO DIP NEEDED (voice completely clear).**
**Two new v06 backgrounds (`P2:02d` and `N2:SAFETYa`): BOTH FAIL visual repeat check (clearly noticeable repeats in full-size stills and moving video).**

Two independent blockers stop v06 from going onto Ben's watch page:
1. **Opening answer given away (`opening = 0`, film score NOT READY):** At `0:06.5–0:14.2`, Ben's narration directly answers the title question (*"Because transformers lift alternating current to cross whole cities — and that physics sparked the battle that wired your home"*) while `P1:02a` (`0:07.1–0:11.9`) displays **`TRANSFORMERS LIFT AC`** on screen. Under Ben's 23 Dec / Chief's 27 Dec rule (*"a long cut after 27 Dec 2026 does not say or show that answer before 1:00"*; same rule that held HOS 136 and HOS 137), `answerGivenAway = true` forces `opening = 0`, which fails the `>= 8 with no 0` gate.
2. **Both new J7472 backgrounds are clearly noticeable repeats:** Verified at 100% native 1920×1080 stills and in moving video playback, both `P2:02d` (`1:54.6–1:59.6`, repeating `P2:04a` 38 s later at `2:37.2`) and `N2:SAFETYa` (`1:59.6–2:05.2`, repeating `P2:09a` 90 s later at `3:34.6`) expose bright, unmistakable hero footage across 60–70% of the screen that a viewer clearly notices returning. Chief's 30 Dec ruling pre-authorises up to two 8 s Flow Veo Lite takes (four tries max, Flow credits only) for these two backgrounds.

---

## 1. Full-Size Audit of All 22 Physical Reuse Pairs (`PHYSICAL_REUSE_AUDIT_J7472.json`)

Every one of the 22 findings was inspected at 100% native 1920×1080 pixels (paired full-resolution frames) and verified in moving video playback, starting with the two new J7472 backgrounds.

### The Two New v06 Backgrounds (FAIL — Both Clearly Noticeable Repeats)

| # | Flagged / First Use | Source | Times | Would a viewer notice? | Full-size & motion observation |
|---|---|---|---|---|---|
| **04** | `P2:02d` vs `P2:04a` | `P2_04a` | `1:54.6–1:59.6` vs `2:37.2–2:40.8` (38 s gap) | **YES — REPEAT (FIX)** | Unlike darkened archive backdrops, `P2:02d` is full brightness with the `HEAT LOST` box covering only the right ~38% of the frame, leaving **three giant glowing Edison bulbs on the wooden plank wall with porcelain insulators and switches** completely bright and prominent across the left ~60% of the screen. 38 seconds later, `P2:04a` cuts straight back to that exact wall of five glowing bulbs full-frame. Clearly noticed in both stills and motion. |
| **07** | `N2:SAFETYa` vs `P2:09a` | `P2_09a` | `1:59.6–2:05.2` vs `3:34.6–3:36.7` (90 s gap) | **YES — REPEAT (FIX)** | The narrow portrait Broadway etching covers only ~30% of frame width. The remaining ~70% shows a bright snowy Victorian street with a horse-drawn carriage (left) and the unmistakable **father in black top hat & red scarf with a small child peering into a glowing shop window** (right). 90 seconds later, `P2:09a` returns full-frame to that exact snowy street and exact father+child at the window. Clearly noticed in both stills and motion (and visually jarring behind an 1890 Broadway NYC wires etching). |

### The 20 Inherited Archive-Backdrop Pairs (Accepted under Chief's 30 Dec Ruling)

| # | Rows | Gap / Adjacency | Noticeable? | Full-size observation |
|---|---|---|---|---|
| 01 | `P1:04b` (`0:33.5`) → `P1:05a` (`0:44.2`) | Non-adjacent (5.6 s) | Mildly in margins | Darkened behind Edison portrait, but Edison's hand on switch + two suited men on right remain visible on edges. Accepted under Chief ruling. |
| 02 | `P1:04a` (`0:28.9`) → `P1:06` (`0:51.3`) | Non-adjacent (17.8 s) | No | Wide Pearl Street engraving + timeline obscures ~70% of heavily darkened office; unnoticeable. |
| 03 | `P1:05b` (`0:47.7`) → `P1:07c` (`1:03.8`) | Non-adjacent (12.6 s) | No | Near-black darkened backdrop around Holborn Viaduct engraving; unnoticeable. |
| 05 | `P2:05a` (`2:44.9`) → `P2:05b` (`2:49.6`) | Adjacent (0 s) | No (continuous room) | Westinghouse portrait card clears to reveal the dockside wagon directly behind it. |
| 06 | `P2:06` (`2:53.5`) → `P2:07a` (`2:56.4`) | Adjacent (0 s) | No (continuous room) | Stanley portrait clears to reveal Great Barrington rubber mill directly behind it. |
| 08 | `P3:03a` (`3:58.3`) → `P3:03b` (`4:04.1`) | Adjacent (0 s) | No (continuous room) | Tesla portrait clears to reveal rainy 1884 NY street with Tesla walking directly behind it. |
| 09 | `P3:06` (`4:46.0`) → `P3:07` (`4:50.4`) | Adjacent (0 s) | No (continuous room) | Lecture hall darkened behind Ferraris portrait card immediately after full-frame shot. |
| 10 | `P3:05a` (`4:16.1`) → `P3:09a` (`4:58.6`) | Non-adjacent (37.4 s) | No | Darkened coil bench behind bright white Tesla patent + timeline; eye locked on patent. |
| 11 | `P3:09b` (`5:03.1`) → `P3:09c` (`5:08.0`) | Adjacent (0 s) | No (continuous room) | Darkened workshop behind Westinghouse portrait immediately after full-frame motor shot. |
| 12 | `P4:02a` (`5:37.1`) → `P4:02b` (`5:40.4`) | Adjacent (0 s) | No (continuous room) | Edison 1889 photo clears to reveal lamplit patent book directly behind it. |
| 13 | `P4:04a` (`5:45.9`) → `P4:04d` (`5:57.3`) | Non-adjacent (6.6 s) | Mildly in margins | Press worker and lightning sheets visible darkened on margins around 1888 blizzard photo; same scene. Accepted under Chief ruling. |
| 14 | `P4:05a` (`6:01.4`) → `P4:05b` (`6:06.9`) | Adjacent (0 s) | No (continuous room) | Harold Brown portrait clears to reveal lecture-hall arc demo directly behind it. |
| 15 | `P4:06a` (`6:11.3`) → `P4:06b` (`6:14.1`) | Adjacent (0 s) | No (continuous room) | West Orange lab photo sits over the same lab shot immediately after full-frame shot. |
| 16 | `P4:07a` (`6:17.6`) → `P4:07b` (`6:20.9`) | Adjacent (0 s) | No (continuous room) | Albany Capitol photo clears to reveal warehouse generator crate directly behind it. |
| 17 | `P5:02a` (`7:08.4`) → `P5:02b` (`7:12.5`) | Adjacent (0 s) | No (continuous room) | Electrical Building print clears to reveal drafting desk and envelopes directly behind it. |
| 18 | `P5:04a` (`7:49.8`) → `P5:04b` (`7:52.8`) | Adjacent (0 s) | No (continuous room) | Continuous White City dusk reveal. *(Minor composition blemish noted, not a repeat: in `P5:04a`, the archive card edge bisects half of the Explorer's face.)* |
| 19 | `P5:04c` (`7:56.8`) → `P5:05` (`7:59.0`) | Adjacent (0 s) | No (continuous room) | Fair photo clears cleanly to reveal Tesla demonstrating the polyphase motor directly behind it. |
| 20 | `P5:06a` (`8:04.1`) → `P5:06b` (`8:09.5`) | Adjacent (0 s) | No (continuous room) | Niagara Falls photo overlays the hydropower valley shot immediately after full-frame shot. |
| 21 | `P5:06e` (`8:23.5`) → `P5:06f` (`8:26.9`) | Adjacent (0 s) | No (continuous room) | Adams Power Plant archive photo clears to reveal turbine shaft directly behind it. |
| 22 | `P6:02b` (`9:10.3`) → `N6:NEXTa` (`10:13.6`) | Non-adjacent (58.9 s) | Mildly in margins | Golden dusk steel pylons return behind vertical 1901 Buffalo Electric Tower photo (bright right side). Accepted under Chief's 30 Dec ruling ("nothing else is reopened"). |

---

## 2. Full-Runtime Watch & Listen (`0:00–10:32.7`) and 8:24–8:44 Music Dip Decision

- **8:24–8:44 music dip decision (by ear): NO DIP NEEDED.**
  - Directly listened to `8:15–8:55` (and full `0:00–10:32.7`) of `hos128_v06_audio.m4a` and `view_03`/`view_04`.
  - Over *"On the 26th of August, 1895, the Adams Power Plant began delivering local power. Then on the 15th of November, 1896, Niagara began long-distance transmission, 22 miles to Buffalo, New York — more than 20 times Edison's original reach"*, the warm strings and soft wordless choir swell cleanly underneath Ben's narration. Every word and number is crisp, intelligible, and well-separated from the bed. Dipping the music here is unnecessary and would flatten the film's emotional climax.
- **Full-runtime audio check:**
  - Clean British narration throughout (`-19.1 LUFS`, `-2.8 dBTP`, SFX `-48.1 LUFS`, 13 hits); zero VO stumbles, zero pops/clicks, Part 6's old repeated sentence is cleanly gone, all five chapter card crossfades (`1:38`, `3:47`, `5:27`, `7:07`, `8:51`) and the closing fade (`10:29–10:32.7`) sound natural.
- **All 11 warned stills (`WARNINGS_SUMMARY.json`), labels, credits, captions, joins:**
  - **11 warned frames:** Inspected all 11 at full detail. Nine (`P1:07b`, `N1:DC_DROPa`, `P2:02a`, `N2:INDUCTIONa/b`, `P2:08a/b`, `P3:05b`, `N3:ROTATINGa`) are clean brown-parchment animated house diagrams sampled mid-build; `P6:03c` (9:27) is a warm shallow-DOF close-up of the white phone charger before the AC→DC schematic animates in; `N2:SAFETYa` etching itself is sharp and properly credited (*Book of Old New York (1913), via Wikimedia Commons*), with only its repeated snowy street backdrop failing reuse.
  - **Cut timing / joins (`cut_verify_v06.json`):** 150 cuts, 149 clear, 0 drifted onto speech (`P2:02a` 5-frame lead occurs in `-180 dB` / `-103.5 dB` silence). Visual joins reviewed across all 5 viewing chunks are clean.
  - **Opening label blemish (`P1:01a`, `0:00–0:03.8`):** The glowing blue arc briefly passes behind the left edge of `WHY AC WON` (and `WHY AC WON` + `TRANSFORMERS LIFT AC` should be fixed together with the opening answer trim below).
  - **Archive credits & teach cards:** All archive images carry bottom-left white Didot italic credits; one label at a time held across the cut; WHO/WHEN/DATA/FACT/timeline markers present and synced to narration.
  - **Captions & upload package reminder (non-blocking for Ben's watch, required before upload):** No final `.srt` caption file exists for v06 yet, and `11_Upload-Package/Descriptions/edison_tesla_long_description_v02.txt` still has five `[M:SS]` chapter placeholders (`PACKAGE_MANIFEST.json` `stillNeeded`). Generate the en-GB `.srt` and lock chapter times + `masterSha256` from the passing `v07` cut.

---

## 3. Film Score, Opening Must-Pass (`firstLook`), Packaging, and Second Opinion

### First Look (Must-Pass, `<= 3 s` / `<= 10 s`) — **PASS**
- **Title:** `Why Do We Use AC Instead of DC? (Edison vs Tesla)`
- **`subjectSeen`: `0.0 s`** (`<= 3 s` PASS) — Verified on native 1920×1080 and 168×94 phone frames (`0.0 s`, `1.0 s`, `3.0 s`): modern wall socket plugged into a bright blue-gold pulsing electric current running out the window to an overhead transformer pole is immediately legible at 168×94.
- **`subjectNamed`: `0.0 s` written / `2.5 s` spoken** (`<= 10 s` PASS) — `AC` appears on screen at `0:00.0` (`WHY AC WON`, to become `AC VS DC` in v07), and narration speaks *"alternating current"* at `0:02.5` and *"Edison's direct current"* by `0:05.3`.

### Film Score (`05_Analytics/scorecard/film_scores.json`, `scripts/film_score.py`) — **`8 / 10` (`NOT READY / FIX FIRST`, `opening = 0`)**

| Check | Measured | Points | Basis |
|---|---|---|---|
| **Opening** | `storyStarts: 0.0`, **`answerGivenAway: true`** | **0 / 2** | Title question and wall socket open at `0:00`, but sentence 2 (`0:06.5–0:14.2`) explicitly answers the title (*"Because transformers lift alternating current to cross whole cities..."*) and `P1:02a` (`0:07.1–0:11.9`) shows `TRANSFORMERS LIFT AC` on screen before `1:00`. |
| **Question held** | `questionAsked: true`, `answeredAt: 525` s | **2 / 2** | Title question *"Why does every wall socket use alternating current instead of Edison's direct current?"* (`0:00–0:05.3`) is only fully settled (transformers + Tesla polyphase motor + commercial victory at Chicago 1893 & Niagara's 22-mile transmission to Buffalo) at `8:45` (`525 s`, `83.0%` of `632.7 s`), closing with the modern AC/DC synthesis at `10:13` (`96.9%`). *(Note: core transformer physics lands early around `2:28`; cold script reader flagged middle compression.)* |
| **Someone to follow** | `followed: "all through"` | **2 / 2** | The AC vs DC grid battle and Edison vs Westinghouse/Tesla stakes run continuously from the `0:00` wall socket through Parts 1–6 to `10:13` (*"found room for both"*). *(Note: individual-person focus shifts across acts and Tesla is absent during Part 4.)* |
| **Planted and paid off** | 4 concrete payoffs | **2 / 2** | (1) Wall socket AC vs DC (`0:00` → `8:52`); (2) DC inside your phone twist (`0:22` → `9:25`); (3) Pearl Street's <1-mile DC reach (`1:00` → `8:35` Niagara 22-mile bar); (4) Deadly high-voltage risks (`0:19` → `1:59` safety catch & `5:45–6:22` Blizzard/Brown/Kemmler). |
| **Pictures** | `longestPicture: 7.54` s | **2 / 2** | Longest single cut is `P5:02c` (`7.54 s`, `<= 12 s`); 149 of 151 cuts are `<= 5.98 s` (`P4:04b` is `6.58 s`). |
| **TOTAL** | | **8 / 10** | **FIX FIRST** (`ready: false` because `opening = 0`, even though total is 8/10). |

### Packaging Score (checked on live title + Chief-picked launch thumb A `WASTED AS HEAT`) — **`4 / 4`**
- **Title (`2 / 2`):** `Why Do We Use AC Instead of DC? (Edison vs Tesla)` — `titlePlain: true`, `titleHook: true`.
- **Thumbnail (`2 / 2`):** Launch arm A `hos_128_thumb_A_wasted_as_heat_v01.jpg` verified at 168×94 (`thumbReads: true`, `thumbSameStory: true`): crisp cream/gold serif lettering (`WASTED AS HEAT`), Explorer at lower-left, glowing overheated copper conductors + brass transformer clear at phone size and matched to the title story.

### Independent Second Opinion (Cold Script Reader) — **`6 / 10`**
- **Reader:** Fresh isolated `research` subagent (`c7ba2bd3-1bc7-4a0d-9c98-118f3ef30918`) reading **only** `01_Script/edison_tesla_ac_dc_script_master_v03.md`, with zero knowledge of views, cuts, or our marks.
- **Mark:** **`6 / 10`** (2 points below our `8/10`; per `scorecard/README.md`, trust the lower mark and examine its named fix).
- **Summary:** Praised the crisp physics (square-law heat loss, roundabout analogy for Tesla's rotating field), causal end-of-section questions, and phone-charger/HVDC payoff. Flagged two drags: (a) answering the literal title question up front lowers mid-film tension, and (b) Parts 2–5 compress many exact calendar dates/specs while Edison vs Tesla's personal rivalry recedes during the middle acts.
- **Actionable takeaway without re-voicing:** Fixing `answerGivenAway` in the opening (`0:06.5–0:15.5`) directly removes the premature answer spoiler without touching locked VO elsewhere.

---

## 4. Exact Bounded Fixes for `v07` (Single Clean Round, Zero New Narration)

1. **Fix `opening = 0` (`answerGivenAway: true`) with a zero-narration whole-sentence trim:**
   - Cut the spoken answer sentence at `0:06.5–0:15.5` (*"Because transformers lift alternating current to cross whole cities — and that physics sparked the battle that wired your home."*) and remove `P1:02a` (`TRANSFORMERS LIFT AC`) / `P1:02b`, splicing cleanly in the silence between `0:06.0` and `0:16.2` so the opening question (*"Why does every wall socket use alternating current instead of Edison's direct current?"*) hands straight into *"At stake were vast fortunes in copper, deadly high-voltage risks, and the surprise twist that still puts direct current inside your phone today."* Adjust the first ~16 s music bed smoothly with no gap.
   - Replace `WHY AC WON` on `P1:01a` (`0:00–0:03.8`) with **`AC VS DC`** (positioned clear of the glowing blue arc) so no spoiler word appears before `1:00` while preserving `subjectSeen = 0.0 s` and `subjectNamed = 0.0 s`.
   - Expected result: `opening: 0 → 2`, film score **`10 / 10` (no 0s, READY)**.
2. **Replace the two noticeable new backgrounds (`P2:02d` and `N2:SAFETYa`) under Chief's 30 Dec authorisation (up to 2 takes of 8 s in Flow Veo Lite; 4 tries max, Flow credits only):**
   - **`P2:02d`** (currently `114.633–119.567 s`, shifts ~`-9.6 s` after opening trim): mint 1 unique 8 s Flow Veo Lite warm 3D Victorian workshop copper wire/coils/heat background plate (no wall of five Edison bulbs; keep the `HEAT LOST` animated comparison box).
   - **`N2:SAFETYa`** (currently `119.567–125.167 s`, shifts ~`-9.6 s` after opening trim): mint 1 unique 8 s Flow Veo Lite 1880s Manhattan brick street/lamp/overhead-pole dusk backdrop (no snowy Great Barrington street or father+child; keep the approved uncropped Broadway wires etching `3f0ffbca…` and bottom-left Didot credit).
3. **Keep everything else untouched:**
   - **No 8:24–8:44 music dip** (verified clear by ear).
   - **No rework of the 20 inherited archive backdrops** (accepted by Chief's 30 Dec ruling).
   - **Re-check on `v07`:** Verify only the opening splice + two replaced background spans, rerun `picture_qa`, `polish_gate`, `music_gate`, `sfx_kit level`, `cut_verify`, update `film_scores.json` (`v07` → `10/10 ready`), and stage on Ben's watch page (`jobs.py awaits`, card `HOS:128`, due Mon 4 Jan 12:00 London, airs Thu 7 Jan 18:00 London).
