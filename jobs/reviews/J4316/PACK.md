# J4316: 027 E1 Short A Earth (Mon 4 Jan 2027): build pack

Built by claudecode, 1 Dec 2026, from the J4310 cut plan (`jobs/reviews/J4293/E1_JAN4_JAN9_CUT_PLANS.md`, PR #1538) under `CHIEF_RULING.md`. £0. No YouTube writes. Parked for Chief review; Ben watches the finished cut.

## Files (NAS)

`02_Video-Projects/027_What-If-Earth-Stopped-Spinning/10_Shorts/e1_mon04_earth_slowing/`

- `06_Final-Exports/027_e1_earth_slowing_v01.mp4`: the cut, plus frame 0, cover, 8-shot sheet, open sheet, words, SRT, cuts/pool JSON, stems and every gate's output
- `e1_earth_vo_v01.wav` + `words.json` + `vo_cut_report_v01.json`: the Short VO and its words, cut by `_cut_vo_e1_v01.py`
- `_assemble_027_e1_earth_v01.py`: the assembler, copied from the J4306 032 flying_28x v03 assembler (PR #1536)
- `_tides_9x16_v01.py`: renders the long film's `tides` code graphic at 1080x1920 (same code, taller frame)

Render scratch (Mini, not the repo): `~/_desk/J4316/epic` (EPIC frames + spin), `~/_desk/J4316/pool` (stills), `~/_desk/J4316/code` (tides graphic).

## Pack fields

| Field | Value |
|---|---|
| Title (draft, one question) | Is Earth slowing down right now? |
| Film | 027 (related long `6bbbvfCx6zY`, "Earth Is Losing Its Spin (And the Moon Is Taking It)") |
| E1 cohort | yes |
| Air | Mon 4 Jan 2027 (`AIR_DATE` 2027-01-04) |
| Label | `EARTH` from 0.0 s to cut 1 (2.77 s) |
| Credit | NASA (EPIC, Apollo 11 `as11-44-6667`, ISS `iss026e005121`); Bay of Fundy photo Dylan Kereluk, CC BY 2.0 (Commons); tides graphic CGI. All on screen as corner credits |
| Teach overlay | 2.90–6.40 s: `THE MOON'S PULL IS / BRAKING EARTH'S SPIN`. Line 2 of the plan (`Days grow ~1.8 ms longer per century`) is **not** used: no facts check was run |
| Length | 18.967 s (569 frames); last word 18.12 s; tail 0.85 s |
| Gate 2 measurement | noun `Earth` ends 0.305 s; surprise `slowing down` ends **1.225 s** (limit 1.20 s). See below |
| Gate 3 | sentence gaps closed to 0.28 s (ruling 1); largest silence in 0–6 s is 0.29 s (inside line 1) |

## Shots

| t (s) | Picture | Line |
|---|---|---|
| 0.000–2.767 | DSCOVR EPIC spin 21 Jun 2025 from 0.0 s, no fade, no title. Disc scaled to fill 9:16 (limb at the corners) | Earth is slowing down already, right now. |
| 2.767–4.933 | Moon, Apollo 11 `as11-44-6667`, tight crop (surface fills the frame) | The moon pulls on our oceans |
| 4.933–6.567 | Bay of Fundy, tide in | and raises the tides. |
| 6.567–9.167 | Tides code graphic (bulge leads the Moon), native 9:16 | As Earth turns beneath those tides, |
| 9.167–12.200 | ISS photo of tidal flats `iss026e005121` | the water drags a little against the seabed, |
| 12.200–14.900 | Tides graphic, later stretch (11 s on) | like a hand resting on a spinning wheel. |
| 14.900–18.967 | EPIC spin, end of the day (16.9 s on); runs out on the day's last frames, which loop to frame 0 | Every day, a tiny amount of spin is lost. |

Title card 9–14 s, end card from 18.2 s (as the J4306 house assembler).

## Differences from the J4310 plan (Chief, please rule)

1. **Gate 2: 1.225 s, not 1.18 s.** The plan's 1.18 s used an in-point of 267.58 s. The 10 ms RMS envelope shows the "E" of "Earth" starts at 267.54 s, so 267.58 cuts off its attack (a clipped word). The cleanest in-point is 267.535 s, which puts the end of "down" at 1.225 s. It is 0.025 s over the 1.20 s limit. The options are: accept it, or cut at 267.58 and lose the attack (a clipped join, which ruling 1 forbids). Speeding up the line would mean re-timing locked VO. I have not done either.
2. **Cut 1 at 2.767 s, not 2.58 s.** With the clean in-point, "now." ends at 2.62 s, so a cut at 2.58 s would fall inside the word. 2.767 s is in the gap and is under the 3.0 s gate.
3. **Frame 0 is not the full disc.** A full disc on black fails gate_shorts_open's full-bleed rule (tested: 8/8 frames "blur-pad"). Scaled up so Earth fills 9:16, it passes. The limb shows at the corners.
4. **Picture at 2.9–14.9 s.** The plan's "tide graphic / ocean plates" were not on disk: the long film's pool and `code_out_v06` are gone from studio-live and the NAS archive. I re-fetched the stills from their pool_v01*.json URLs (NASA PD, Commons CC BY 2.0) and re-rendered the tides graphic from `code_graphics.py`.
5. **No listen.** This session cannot hear audio (capabilities recorded: none). The joins were checked by RMS only: all four cut edges sit in silence (< −58 dB), and the in-points moved 30–80 ms earlier than words.json because three onsets were clipped. Ruling 1's blind listen on every join is still owed, by a worker with audio input or by Ben's watch.

## Gates (final render)

gate_shorts_open PASS (air date 2027-01-04, compared against the Shorts registry ±14 days; one warn: a mirror-looking frame at 12–13 s on the symmetric tides graphic, 1/37 frames). thumb_preview frame 0 + cover PASS. sfx_kit level PASS. music_gate PASS. polish_gate PASS (one warn: low detail on the tides graphic). picture_qa PASS. Full output is in `06_Final-Exports`.
