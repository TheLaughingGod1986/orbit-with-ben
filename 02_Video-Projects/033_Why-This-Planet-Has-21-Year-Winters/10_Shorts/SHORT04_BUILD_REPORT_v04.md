# 033 Short 4 v04: Miranda ten-minute cliff (J6366, FIX of v03 per J6365 Chief ruling)

Built by claudecode on the Mini, 18 Dec 2026. No spend, no upload, no OWB UAT staging (waits for Chief Short PASS).

- Master (NAS): `10_Shorts/033_short04_miranda_cliff_v04.mp4` and `10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v04/`
- mp4 sha256 `6c770730da692e7a5cbb0246f9a4ee3ba3a318e570c17bef169b9f2e8bd99aae`; locked VO sha256 `3d73576e0c20be9030546db7bc71ea0107602d5e5fbdde37cba28c7d5b43f460` (unchanged stretch 533.25-540.95, 552.42-560.10, 560.85-569.55)
- Duration 24.8 s, 62 words, last word 24.294 s, end card 24.32 s
- Audio: {"vo_lufs": -16.5, "bed_lufs": -35.0, "sfx_lufs": -38.4, "mix_lufs": -15.2, "aac_lufs": -14.0, "aac_tp_dbtp": -2.2}
- Long title on screen 9.00-12.35 s: "Uranus Facts: Why This Planet Has 21-Year Winters"
- Teach-on-screen: one object only, native 1080x1920 scale bars `code_graphic_033_short04_canyon_depth.mp4` 12.42-15.60 s (labels GRAND CANYON / MIRANDA · 12x, all above y 900; captions start y 1300; bars at most 720 px wide so no bar edge reads as a full-width seam). No "10-MIN FALL" pill. Graphic on NAS `04_Generated-Clips/J6366_code_graphics_v01/`, sha256 `f00f5226138e34f2155706cbaa8309cdc883d2b3529c9b4f0c3346b5de584426`.

## Ruling items

1. M05: new native 9:16 graphic, cut on the sentence breath at 15.60 s, title out at 12.35 s, single overlay. Done.
2. Grading: no `_bleed_033_v02` call anywhere. Plates get only the C1 soft-knee `lift_navy_floor`; stars appear only where dark pixels connect to the plate border (flood fill), so craters and cliff shadows stay rock. PIA00042's cut left limb sits off frame; PIA01354 (cut by its own top/bottom edges, cannot fill 9:16 under 2.35x) is dropped, so no oval cutouts. Clean generated star field (no JWST texture).
3. Every shot <= 3.82 s (longest M02 3.82 s), cut 1 at 2.12 s, all cuts on word gaps.
4. Builder `_assemble_033_short4_v04.py`; `title.joined` = joined TITLE_ROWS; short3 leftovers removed; outputs to NAS only.

## Cuts

| Row | In-out (s) | Len | Source | Upscale |
|---|---|---|---|---|
| M01 | 0.00-2.12 | 2.12 | PIA01490.jpg | 1.62 |
| M02 | 2.12-5.94 | 3.82 | PIA00042.jpg | 1.8 |
| M03 | 5.94-9.70 | 3.76 | PIA18185.jpg | 1.82 |
| M04 | 9.70-12.42 | 2.72 | PIA00141.jpg | 2.0 |
| M05 | 12.42-15.60 | 3.18 | code_graphic_033_short04_canyon_depth.mp4 | 1.0 |
| M06 | 15.60-19.30 | 3.70 | PIA01490.jpg | 1.98 |
| M07 | 19.30-21.50 | 2.20 | PIA00044.jpg | 1.98 |
| M08 | 21.50-24.32 | 2.82 | PIA00044.jpg | 1.99 |
| M01_loop | 24.32-24.80 | 0.48 | frame0_hold_033_short04_miranda_cliff.png | 1.0 |

PIA01490 appears twice as a still (whole disc at 0 s, a closer crop at 15.6 s; picture_qa limit 2). PIA00044 is one run of two crops (scarp field, then the cliff face).

## Gates (render 4)

```
PASS  033_short04_miranda_cliff_v04.mp4  dur=24.8s  audio=-16.9dB  motion=11.52  f0diff=1.9  cut1=2.12s  vo_onset=0.11s  tail_gap=0.51s  vo_src=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v04/033_short04_miranda_cliff_v04_vo.wav  dhash=0f17959250af4907  visor=0.0
   warn  duration 24.80s outside 16.0–19.0s band
PASS  033_short04_miranda_cliff_v04_frame0.jpg  saturation=43.4  near_black=1%
PASS  033_short04_miranda_cliff_v04_cover.jpg  saturation=60.8  near_black=2%
SFX level PASS: VO -16.5 LUFS, SFX -38.4 LUFS, 5 hits
music gate PASS: uranus_score_bed_v01.mp3, 629.4 s, about 70.6 BPM, brief Pace: 66-76 BPM
 M01     1.1s PIA01490.jpg                 ok
 M02     4.0s PIA00042.jpg                 ok
 M03     7.8s PIA18185.jpg                 ok
 M04    11.1s PIA00141.jpg                 ok
 M05    14.0s code_graphic_033_short04_can ok
 M06    17.4s PIA01490.jpg                 ok
 M07    20.4s PIA00044.jpg                 ok
 M08    22.9s PIA00044.jpg                 WARN low detail: edge density 0.0126 < film p5 0.0126
polish gate PASS: 0 of 9 rows failed, 1 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v04/033_short04_miranda_cliff_v04_polish_gate.json
WARN   0:01 row M01 PIA01490.jpg: kind of picture: 'Voyager 2 south polar mosaic of Miranda (frame 0)' (mosaic), look at it full size
WARN   0:08 row M03 PIA18185.jpg: kind of picture: 'Voyager 2 Miranda icy face mosaic' (mosaic), look at it full size
WARN   0:17 row M06 PIA01490.jpg: kind of picture: 'Voyager 2 south polar mosaic of Miranda (frame 0)' (mosaic), look at it full size
WARN   0:23 row M08 PIA00044.jpg: low detail: edge density 0.0126 < film p5 0.0126
picture QA PASS: 0 of 9 cuts fail, 4 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v04/033_short04_miranda_cliff_v04_picture_qa/PICTURE_QA.md, /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v04/033_short04_miranda_cliff_v04_picture_qa/picture_qa_review.jpg
GATE RCS (open, sfx, music, polish, picture_qa): [0, 0, 0, 0, 0]
```

Gate return codes: {"gate_shorts_open_rc": 0, "thumb_preview_frame0_rc": 0, "thumb_preview_cover_rc": 0, "sfx_level_rc": 0, "music_gate_rc": 0, "polish_gate_rc": 0, "picture_qa_rc": 0}

Looked at: review_11shots sheet (no starfield inside Miranda, no box or oval edges, graphic labels whole), frame0, cover. WARNs for the reviewer: mosaic kind on M01/M03/M06, M08 low detail (Voyager 1986 frame at 1.99x), duration outside the 16-19 s band (locked 3-sentence stretch, 24.8 s, as v03).

Run 2 note (claudecode): render 3 failed polish/picture_qa only on M05 ("horizontal seam at 0.435": the full-width cyan bar's lower edge ran across >90% of the frame width). Bars are now at most 720 px wide; render 4 passes every gate. For the reviewer's eye: M02 holds a small, off-centre colour disc of Miranda (PIA00042 left limb kept out of frame on purpose) over clean space, and M04's lower edge has a soft falloff where the plate ends.
