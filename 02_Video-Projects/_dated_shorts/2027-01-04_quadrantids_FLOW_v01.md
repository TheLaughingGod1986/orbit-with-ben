# Quadrantids dated Short: Flow shots for GAP A (s01) and GAP C (s05), v01

J6433, Claude Code (claudecode) on the Mac mini, 19 Dec 2026. Follows the J6431 footage ruling (`2027-01-04_quadrantids_FOOTAGE_v01.md`, PR #2130).
**Status: PENDING non-maker review / Chief KEEP. Nothing here is a KEEP; nothing is assembled.**

## Route, model and credits

- Flow on CDP :9222 (reuse_page on the existing Flow tab; no new tab, Chrome not closed).
- **Model: Veo 3.1 - Lite, standard priority, 9:16, 6 s, x1, 720p.** Lower Priority was **not available**: the live Dec-2026 `/video` model menu lists only `Omni 1.2 Flash` and `Veo 3.1 - Lite`, with no Lower Priority entry. The settings panel read "Generating will use 5 credits", so the brief's fallback (standard Lite at 5 credits a take) applied. No Omni, Nano Banana, AI Studio or Vertex.
- **Takes: 2 of the 4 allowed** (one per shot). **Credits: 10 of the 20 cap**, £0 cash.
- Live Flow balance (Account menu on 9222): **9,980 before → 9,975 after s01 → 9,970 after s05**. Each debit was exactly 5. Both charges are posted in the shared Flow accounting (`~/_desk/state/flow/shared`, reservation `OWB_QUADRANTIDS_J6433`, cap 20, still active for any t02 retake) and exported to `05_Analytics/ai_spend/ledger.jsonl`.
- **Runner note.** The brief named `04_Audio/tools/orbit_flow_veo_ui.py --scenery-only ...`, but that CLI cannot generate. `generate_clip()` refuses to run without a shared-accounting `create_guard`, and the CLI never passes one. The CLI also starts its own Playwright profile instead of using 9222. On top of that, Flow now opens a full-screen agent chat ("Use the new Flow agent" is on), and the runner's dropdown selectors no longer match it. I generated through a small guarded driver instead: `~/_desk/J6433/scripts/take.py` plus `fetch.py` on the Mini. It uses `/video` direct-prompting mode and the shared Flow writer lock, reserves the cap, and records the intent before clicking Create. Before Create it reads back the exact settings pill `Veo 3.1 - Lite · 9:16 · 6s · x1` and the price, and it never clicks anything on the home page or in Settings. Flow chat outputs show a poster card and no `<video>` element until clicked, so `fetch.py` clicks the card and downloads the video source.

## Prompts (verbatim from the brief's shot specs)

Both are in `~/_desk/J6433/prompts.json`. s01 is the full s01 spec. s05 is the s05 spec with "Different composition and horizon from s01:" and "so the hard cut back to s01 frame 0 loops smoothly" removed, because Veo would read them as scene text.

## Files (NAS: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/03_Picture/flow_v01/`)

| Shot | File | SHA-256 |
|---|---|---|
| s01 raw (Flow download, 1 AAC stream) | `J6433_s01_gapA_quadrantids_open_t01_raw.mp4` | `19913403518ed16861a5dfecc876e651d0ce45fbd8d45d47008f206d1ec02a3d` |
| s01 silent master (`-map 0:v:0 -c:v copy -an`) | `J6433_s01_gapA_quadrantids_open_t01_silent.mp4` | `125434d17c50bf5fb5145d3a3772913edafa4ae506425c778272f83fcf806a57` |
| s05 raw (1 AAC stream) | `J6433_s05_gapC_winter_sky_ne_t01_raw.mp4` | `d70e77a515192ae459abbd54eed1c7659043498d0e00e16ca47ed69ce4879120` |
| s05 silent master | `J6433_s05_gapC_winter_sky_ne_t01_silent.mp4` | `3e547c8b81434aa39dec0fd134eeb88c8e70dc32691dee44a49552e3465ed6f5` |

Both clips are native 720x1280 (9:16) at 24 fps, 144 frames, 6.000 s. Each shot also has a contact sheet (`*_contact_0-6s.jpg`, frames at 0-6 s), polish-gate output (`*_polish_gate.json`, one row per second, no jitter) and a summary (`*_post.json`). s01 also has the phone proofs `*_frame0_168px.png` and `*_frame0_168px_caption.png`. Audio is stripped from the masters; Flow's "Return silent videos" is on, but the raw files still carry an audio stream.

## Checks (measured; picture judged from stills only, no motion review claimed)

**s01 (GAP A, frame 0)**: a dark blue starfield over a low snowy ridge in roughly the bottom 15% of the frame, with two meteor streaks already visible on frame 0. Between 1 and 3 s they lengthen into bright streaks with blue heads; one at the top right leaves a wavy "smoke" trail by 2-3 s, which the reviewer should judge. A Milky Way band is faint on the right. No Moon, people, buildings or text.
- 168 px phone proof: both streaks are readable on frame 0. A bold "HOURS, NOT DAYS" mock caption at 33% of the height sits between the two streaks without covering either.
- polish_gate per second: 0.5, 1.5 and 2.5 s **ok**; 3.5 s WARN (low detail); 4.5 s **FAIL** (noise); 5.5 s **FAIL** (near-black: mean 26.9, p95 47). After about 3.5 s the meteors fade and the sky darkens.
- **Proposed trim: 0.00-3.00 s** (meets the ≥2.6 s requirement, meteors on frame 0, gate ok through 2.5 s). Do not use anything after about 3.2 s.

**s05 (GAP C, payoff/loop)**: a snow-laden pine treeline against a deep starfield with a strong Milky Way. A single clean meteor enters at the top right at about 1 s and moves slowly down and left until 6 s. No Moon, people, text or Orbit. The composition and horizon differ from s01.
- Deviation from the spec: the trees fill about the lower 30% of the frame, not 18%. I saw no upward tilt in the stills; motion needs a reviewer who can view video.
- polish_gate per second: 0.5-4.5 s **ok**; 5.5 s WARN (edge density 0.215 vs p5 0.2156). Gate PASS.
- **Proposed trim: 1.00-5.40 s** (4.4 s = 3.74 s for 14.5-18.24 plus a ≤0.6 s tail; the meteor is visible throughout). Both clips are dark blue starfields, so the hard cut from the s05 tail to s01 frame 0 should match in palette.

## For the description

"Pictures: AI-generated meteor sky scenes alongside Wikimedia Commons meteor footage and NASA imagery". YouTube altered-content disclosure: **ON**.

## Next

Non-maker review / Chief KEEP of both takes, with motion judged by an agent that can actually view video. If either is refused, there is room for one t02 per shot (5 credits each, still inside the 20 cap): `J6433_SUBMIT=1 python3 ~/_desk/J6433/scripts/take.py submit <shot> t02`, then `fetch.py <shot> t02 <balance_before>`.
