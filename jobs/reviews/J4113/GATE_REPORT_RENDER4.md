# Gate report: `034_short03_frozen_fossil_v01.mp4` (J4113)

- sha256 `1d742fb0c412d12214b199944ab836b4378a82dcb1076c0b40bcbafd5b942754`
- 713 frames, 23.767 s, AAC -14.1 LUFS / -2.1 dBTP

## gate_shorts_open.py (rc=0)
```text
PASS  034_short03_frozen_fossil_v01.mp4  dur=23.77s  audio=-16.9dB  motion=18.07  f0diff=4.45  cut1=2.5s  vo_onset=0.06s  tail_gap=0.61s  vo_src=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/034_short03_frozen_fossil_v01_stem_vo.wav  dhash=88e8880c84a08201  visor=0.0
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.431/0.51/0.568  detail top/centre/bottom=16.06/5.16/5.95  spread top/bottom=33.07/15.44
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.452/0.533/0.642  detail top/centre/bottom=15.96/5.24/6.58  spread top/bottom=32.92/16.68
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.483/0.593/0.685  detail top/centre/bottom=16.07/5.85/6.93  spread top/bottom=32.34/17.46
   full-bleed whole Short  0/24 frames padded at one a second, 0/48 at two a second  padded stretches: none  no end card named in meta
   warn  duration 23.77s outside 16.0–19.0s band
   sheet /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/034_short03_frozen_fossil_v01_open_sheet.jpg
```

## picture_qa.py (rc=1)
```text
FAIL   0:23 row R09 File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: reuse: same stretch as 0:01 (give it a new stretch, or a new render)
picture QA FAIL: 1 of 9 cuts fail, 0 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/picture_qa_v01/PICTURE_QA.md, /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/picture_qa_v01/picture_qa_review.jpg
```

## polish_gate.py (rc=0)
```text
R01     1.2s File_Video_-_Nasa_s_New_Hori ok
 R02     3.6s PIA20291.jpg                 ok
 R03     6.7s code_graphic_034_short3_r03_ ok
 R04    10.1s code_graphic_034_short3_r04_ ok
 R05    12.8s code_graphic_034_short3_r05_ ok
 R06    15.5s PIA18033.jpg                 ok
 R07    18.4s PIA19842.jpg                 ok
 R08    21.5s PIA20726.jpg                 ok
 R09    23.5s File_Video_-_Nasa_s_New_Hori WARN low detail: luma std 15.0 < 18.0; low detail: edge density 0.0061 < film p5 0.0156
polish gate PASS: 0 of 9 rows failed, 1 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/polish_gate_v01.json
```

## music_gate.py (rc=1)
```text
FAIL reused: sounds like pluto_score_bed_v01.mp3 (1.0)
WARN reused: couldn't read saturn_long_vo_v02_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read jupiter-vo.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read jupiter-music.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read friday_black_dwarf_short_vo_v01_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v02_LISTEN.m4a to compare (OSError); download it or pass --others
WARN reused: couldn't read monday_saturn_short_vo_v02_how_long.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03_tightened.m4a to compare (OSError); download it or pass --others
WARN reused: couldn't read monday_saturn_short_vo_v01_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03b_tightened_LOCK.m4a to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03b_tightened_LOCK.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v01_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read monday_saturn_short_vo_v02_how_long.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03_tightened.wav to compare (OSError); download it or pass --others
music gate FAIL: pluto_score_bed_v01.mp3, 646.9 s, about 66.7 BPM, brief Pace: 64-74 BPM
```

## sfx_kit.py level (rc=0)
```text
SFX level PASS: VO -19.5 LUFS, SFX -41.5 LUFS, 4 hits
```

## thumb_preview.py short (rc=0)
```text
/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/034_short03_frozen_fossil_v01_cover_preview.jpg
```
