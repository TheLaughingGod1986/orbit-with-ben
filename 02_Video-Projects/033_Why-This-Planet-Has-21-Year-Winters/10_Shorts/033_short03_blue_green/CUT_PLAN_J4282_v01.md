# 033 Uranus Short 3: timing and overlay plan (J4282 step 2, Claude Code, 1 Dec 2026)

Follows `SELECTION_J4282_v01.md`. Source `02_Voiceover/uranus_vo_v01.wav` (NAS film folder, SHA-256 `3d73576e…f460`), word times from `stt/uranus_vo_v01/stt_raw.json`. All slices cut in silence gaps the STT shows (no split words). Nothing re-voiced, no spend.

## VO slices -> Short timeline (25 fps)

| Slice | Source window (s) | Short window (s) | Words |
|---|---|---|---|
| lead | silence | 0.00-0.06 | |
| S030 | 294.28-296.38 | 0.06-2.16 | What gives Uranus its blue-green color? |
| join | silence 0.18 | 2.16-2.34 | |
| S031 | 297.14-311.66 | 2.34-16.86 | Its atmosphere is about eighty-two point five percent hydrogen ... reflects blue-green light back out. |
| join | silence 0.18 | 16.86-17.04 | |
| S033 | 315.98-325.32 | 17.04-26.38 | Uranus' atmosphere drops to a minimum temperature of 49 Kelvin, minus two hundred and twenty-four point two degrees Celsius. |
| tail | silence | 26.38-26.88 | (loop back to frame 0) |

Total 26.88 s = 672 frames. 57 words. Short time t for S031 = 2.34 + (src - 297.14); for S033 = 17.04 + (src - 315.98).

Key word times on the Short timeline:
- "two point three percent methane gas" 304.54-306.80 -> **9.74-12.00 s**
- "helium," ends 303.84 -> 9.04 s
- "absorbs red sunlight" 307.36-308.76 -> 12.56-13.96 s
- "reflects blue-green light back out." 309.24-311.66 -> 14.44-16.86 s
- "49 Kelvin," 319.32-320.50 -> 20.38-21.56 s
- "minus two hundred and twenty-four point two degrees Celsius." 321.06-325.32 -> 22.12-26.38 s

Candidate cut points (STT silences, Short time): 2.16-2.34 (slice join), 6.24-6.64 (after "hydrogen"), 9.04-9.54 (after "helium,"), 11.48-11.58 (after "methane"), 12.00-12.40 (after "gas"), 13.96-14.32 (after "sunlight"), 16.86-17.04 (slice join), 20.16-20.38 (before "49"), 21.56-22.12 (after "Kelvin,"), 24.26-24.60 (after "twenty-four"). The S031 stretch 2.34-6.24 has no gap of 0.1 s or more, so cut 2 either lands at 6.24 or the 2.34-6.24 shot carries a push-in to stay under the 4.0 s max shot.

## Overlays (RULES "Teach on screen": one overlay, never 0-2 s, never over the 9-14 s title, inside the 16:9 band)

- **Frame 0 / hook caption 0.00-2.00 s:** `2.3% **METHANE**` over Uranus's moving cyan disc (not the short01/short02/ZpEA8stoSPA opening plate).
- **Title 9.00-13.50 s:** the long's exact title, *Why Knocked-Sideways Uranus Has 21-Year Winters* (status.json), per the brief.
- **Clash found:** the selection planned the teach overlay `2.3% METHANE` "while 031 says it", but "two point three percent methane" lands at 9.74-12.00 s, inside the title window. So the single teach overlay moves to the temperature line: **`49 K = −224 °C`** (4 labels or fewer), **20.38-24.50 s**, while "49 Kelvin, minus two hundred and twenty-four..." is spoken. The methane number is carried by the hook caption at 0-2 s instead, which the line then pays off at 9.7 s.
- **End / loop 26.38-26.88 s:** return to the frame-0 picture, moving, so the Short loops.

## Length rule note for Chief

The brief and RULES line 86 say 22-27 s; `gate_shorts_open.py` warns outside 16.0-19.0 s (Ben, 19 Nov 2026, RULES line 189) and hard-fails only at 40 s. This cut follows the brief (26.88 s), so expect a duration WARN, not a FAIL.

## Next (steps 3-5)

Picture: adapt `_assemble_033_short2_v02.py` (same NAS paths, bleed module, SFX kit, `shorts_encode_args`) to `_assemble_033_short3_v01.py` with the slices and overlays above and a blue-green / methane plate list from `harvest_J2299_v01` (Hubble/JWST/Voyager cyan globes not used in the first 2 s of short01/short02). Work dir on `/Volumes/MiniWork/scratch/` (main disk has 1.3 GB free). Then render, cover, contact sheet, `gate_shorts_open.py check`.

Not built, not gated, not approved.
