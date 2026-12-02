# J4324: 027 E1 Short A Earth v02 (J4316 FIX), build pack

Built by claudecode on 1 Dec 2026, under `jobs/reviews/J4316/CHIEF_RULING.md` (Acting Chief `gemini`, verdict FIX). £0. No YouTube writes. `v01` is untouched on the NAS. Parked for the Chief's Short PASS. Ben watches the finished cut.

## Files (NAS)

`02_Video-Projects/027_What-If-Earth-Stopped-Spinning/10_Shorts/e1_mon04_earth_slowing/06_Final-Exports/027_e1_earth_slowing_v02.*`: the cut, frame 0, cover, both previews, open sheet, review sheet, words, cuts/pool/meta/summary JSON, stems and every gate's output.

Repo: `_assemble_027_e1_earth_v02.py` (a copy of v01 with the five fixes) and `_tides_9x16_v02.py` (the new tides graphic).
Render scratch on the Mini, outside the repo: `~/_desk/J4324/code/tides_9x16.mp4`. EPIC and the stills are reused from `~/_desk/J4316/{epic,pool}`.

## What is carried over from v01 unchanged (PASSed in the J4316 ruling)

- **VO** `e1_earth_vo_v01.wav`, reused verbatim (SHA-256 `9124e7c069b776b138281e34880b9e2cd164f59b6d2636005098612f1f010b1c`, `src_in` 267.535 s, 18.185 s, three 0.28 s sentence gaps). J4316 ruling §1.1: the Acting Chief's blind listen on every join **PASSED** (via `audio_input`): a clean attack on "Earth", no clipped breaths, no lost word tails, no clicks.
- **E1 Gate 2 at 1.225 s is ACCEPTED** (J4316 ruling §1.2: a +25 ms Chief tolerance to keep the clean onset on locked long VO). Measurements: acoustic VO onset ~0.01 s, words.json onset 0.085 s, noun "Earth" ends 0.305 s, surprise "slowing down" ends 1.225 s.
- Mix: own 027 bed `earth-spin_score_take2_straight_v01j.wav` (~80 BPM), house SFX `kit_v01` (5 hits), the same levels and the same 18.967 s length.
- Shots: S01 EPIC open, S02 Moon, S03 Bay of Fundy tide in, S05 ISS flats, S07 EPIC return, S08 loop. Also unchanged: the `EARTH` label from 0.0 s, the cover (`EARTH` / `SLOWING DOWN?`), the draft title and the 66% caption cap.

## The five v02 fixes

| # | Ruling item | v02 |
|---|---|---|
| F1 | Wrong parent long title | Title card (9.0–14.0 s) and end card (18.2 s on) now show the exact live title of `6bbbvfCx6zY`: `What If Earth Stopped Spinning?` / `(It's Already Slowing Down)`. `parent_long_title` in meta and summary is the same. |
| F2 | Flat-disc Moon, banded backdrop | `_tides_9x16_v02.py`: the Moon is the real Apollo 11 `as11-44-6667.jpg` (NASA PD), cropped to the disc, circular alpha mask with an anti-aliased limb and soft limb shading. The backdrop is a lifted navy with a linear gradient (no radial bands), a faint dashed 0.5-unit grid, a dense starfield and static grain. 027's `code_graphics.py` is untouched. |
| F3 | Cut 1 at 2.767 s | Cut 1 (S01→S02) and `HOOK_END` are at **2.600 s** (frame 78). The VO is untouched. 10 ms RMS of the VO: −34.4 dB at 2.55 s, −35.3 dB at 2.58 s, **−38.5 dB at 2.60 s**. words.json ends "now." at 2.625 s, so the assembler's split-word guard allows this one cut, by name, per F3. |
| F4 | Corner credits on a Short | No `make_credit()` overlays at all. The attribution is below and in the description. |
| F5 | Teach overlay 7 words, over the boats | `MOON BRAKES` / `EARTH'S SPIN` (4 words), yellow outlined house type inside the 16:9 band, on S02_moon only, **2.70–4.85 s** with 0.30 s fades. It doesn't cross a cut, sits clear of the captions, is never on the boats, and stays out of 0–2 s and 9–14 s. It is the only on-screen overlay. |

## Credits (description)

- DSCOVR EPIC whole-Earth images, 21 Jun 2025: NASA (public domain). https://epic.gsfc.nasa.gov/
- Full Moon, Apollo 11 `AS11-44-6667`: NASA (public domain). Also used in the tides graphic.
- Tidal flats from the ISS, `ISS026-E-5121`: NASA (public domain).
- "Bay of Fundy - Tide In" by Dylan Kereluk, CC BY 2.0, via Wikimedia Commons. https://commons.wikimedia.org/wiki/File:Bay_of_Fundy_-_Tide_In.jpg
- Tides graphic: Orbit With Ben (code), with the Blue Marble Earth texture (NASA).
- Sources: Stephenson, Morrison & Hohenkerk (2016), *Proc. R. Soc. A* 472:20160404 (+1.78 ± 0.03 ms per century; `027/01_Script/SOURCES.md` row 14).

## E1 gates

| Gate | v02 |
|---|---|
| 1 Frame 0 / label | EPIC spin full-bleed from 0.0 s, `EARTH` from 0.0 s to 2.600 s |
| 2 Noun / surprise | "Earth" 0.305 s; "slowing down" 1.225 s (ACCEPTED, J4316 ruling §1.2) |
| 3 Silence 0–6 s | sentence gaps 0.28 s (VO unchanged) |
| 4 Cut 1 | **2.600 s** (`cut1_s` 2.6, `<= 2.60`); cut 2 4.933 s; max shot 3.300 s |
| Length / tail | 18.967 s; last word 18.125 s; tail 0.842 s |
| Audio | VO -17.3, bed -35.6, SFX -45.9 LUFS (5 hits); AAC -14.1 LUFS / -2.2 dBTP |

## Machine gates (final render; the full output is on the NAS next to the cut)

- gate_shorts_open `--air-date 2027-01-04`: **PASS** (`cut1=2.6s tail_gap=0.84s`, 0/38 frames padded). **No** `12-13s (mirror)` warn.
- thumb_preview short, frame 0: **PASS** (saturation 41.3, near-black 9%). Cover: **PASS** (saturation 57.2, near-black 10%).
- sfx_kit level: **PASS** (VO -17.3 LUFS, SFX -45.9 LUFS, 5 hits).
- music_gate: **PASS** (about 80.0 BPM, brief 76–88).
- polish_gate: **PASS** (0/8 failed). The tides rows S04 and S06 are `ok` with no `low detail` warn. One warn moved to S05 (the ISS photo, edge 0.0535, unchanged since v01): polish_gate's edge floor is the film's own 5th percentile, so the least detailed row of any cut always gets this warn. v01 had the same photo at the same edge density.
- picture_qa: **PASS** (0/8 cuts fail).
- First v02 render (not shipped): polish_gate and picture_qa FAILed `split panel: vertical seam` on the tides rows, because the explainer grid's solid full-height lines read as seams. The grid is now dashed and faint, with a denser starfield (polish_gate.seams() returns none; edge density 0.066 on the probe frames).

## Frames inspected (full res)

0.0, 2.6, 3.8, 5.8, 7.9, 10.7, 12.6, 13.6, 16.6, 18.6 s (`~/_desk/J4324/inspect10.jpg` on the Mini). There are no corner credits on any of them. The teach overlay shows only on the Moon (3.8 s). The title card (10.7, 12.6, 13.6 s) and the end card (18.6 s) carry the live title, wrapped on two lines inside the band. The tides graphic (7.9 and 12.6 s) shows the real Moon disc over a grid and starfield.

## Cut

`/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/027_What-If-Earth-Stopped-Spinning/10_Shorts/e1_mon04_earth_slowing/06_Final-Exports/027_e1_earth_slowing_v02.mp4`, SHA-256 `302edfac58d03e9eec12cbd58d232f4f15677bcc852e1cf78067b46d583ac45a`. Also on the NAS: `_open_sheet.jpg`, `_review_10shots.jpg`, `_cover_preview.jpg`, `_frame0_preview.jpg`.

## Open for the Chief

- Short PASS (or FIX). I can't hear audio. The VO, bed and SFX are the v01 stems, byte-identical (VO SHA above) and placed the same way, apart from the teach tick SFX, which moved with the overlay from 2.90 s to 2.70 s.
- PR #1541 (v01) stays open and unmerged. This branch is built on top of it, so its v01 files are in this PR's diff too.
