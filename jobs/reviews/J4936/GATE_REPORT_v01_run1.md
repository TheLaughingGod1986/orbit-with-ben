# Gate report: `034_short05_pluto_reclassify_v01.mp4` (J4936)

- File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01.mp4`
- sha256 `6e9944b68de7f3c72234ddfb03c928e4e47ef48ee115ce10840ab6261bcf5e41`
- 710 frames, 23.667 s, AAC -14.1 LUFS / -2.0 dBTP
- Frame-0 E1 audit: subject=100.0% (>=60%), empty_sky=0.0% (<=30%), 1s_enlargement=None% (>=15%), max_upscale=1.78x (<=2.00x)

## 1. gate_shorts_open.py (rc=0)
```text
PASS  034_short05_pluto_reclassify_v01.mp4  dur=23.67s  audio=-16.6dB  motion=22.89  f0diff=4.09  cut1=2.47s  vo_onset=0.07s  tail_gap=0.73s  vo_src=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01_stem_vo.wav  dhash=fff6b99bb8935af3  visor=0.0
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.469/0.635/0.751  detail top/centre/bottom=17.4/8.23/9.12  spread top/bottom=35.88/18.34
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.393/0.572/0.774  detail top/centre/bottom=16.8/7.38/9.69  spread top/bottom=34.79/18.25
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.273/0.523/0.768  detail top/centre/bottom=15.43/6.74/9.76  spread top/bottom=33.4/17.88
   full-bleed whole Short  0/24 frames padded at one a second, 0/48 at two a second  padded stretches: none  no end card named in meta
   warn  duration 23.67s outside 16.0–19.0s band
   sheet /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01_open_sheet.jpg
```

## 2. picture_qa.py (rc=1)
```text
FAIL   0:23 row R08 File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: reuse: same stretch as 0:01 (give it a new stretch, or a new render)
WARN   0:04 row R02 File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: low detail: luma std 14.18 < 18.0
WARN   0:14 row R05 File_Reworked_composite_image_of_Arrokoth_rotated.png.png: kind of picture: 'Arrokoth, a Kuiper Belt object (New Horizons composite)' (composite), look at it full size
picture QA FAIL: 1 of 8 cuts fail, 2 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/picture_qa_v01/PICTURE_QA.md, /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/picture_qa_v01/picture_qa_review.jpg
```

## 3. polish_gate.py (rc=0)
```text
R01     1.2s File_Video_-_Nasa_s_New_Hori ok
 R02     3.6s File_Video_-_Nasa_s_New_Hori WARN low detail: luma std 14.18 < 18.0
 R03     6.6s code_graphic_034_short5_r03_ ok
 R04    10.3s PIA01492.jpg                 ok
 R05    14.1s File_Reworked_composite_imag ok
 R06    17.8s PIA19952.jpg                 ok
 R07    21.3s PIA20198.jpg                 ok
 R08    23.4s File_Video_-_Nasa_s_New_Hori WARN low detail: edge density 0.0135 < film p5 0.0153
polish gate PASS: 0 of 8 rows failed, 2 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/polish_gate_v01.json
```

## 4. music_gate.py (rc=0)
```text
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
music gate PASS: pluto_score_bed_v01.mp3, 646.9 s, about 66.7 BPM, brief Pace: 64-74 BPM
```

## 5. sfx_kit.py level (rc=0)
```text
SFX level PASS: VO -21.1 LUFS, SFX -43.1 LUFS, 1 hits
```

## 6. thumb_preview.py short (rc=0)
```text
/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01_cover_preview.jpg
```

## 7. orbit_cfr_delivery.assess_file (rc=0)
```json
{
  "ok": true,
  "variable_frame_rate": false,
  "videotoolbox": false,
  "r_frame_rate": "30/1",
  "avg_frame_rate": "30/1",
  "pix_fmt": "yuv420p",
  "encoder": "Lavc63.1.101 libx264",
  "width": 1080,
  "height": 1920,
  "vertical": true,
  "delivery_fps": "30",
  "has_audio": true,
  "audio_codec": "aac",
  "audio_rate": 48000,
  "audio_channels": 2,
  "video_duration": 23.666667,
  "audio_duration": 23.666667,
  "errors": [],
  "warnings": [],
  "path": "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/034_short05_pluto_reclassify_v01.mp4"
}
```

