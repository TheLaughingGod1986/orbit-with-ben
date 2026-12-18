# Gate report: `034_short05_pluto_reclassify_v05.mp4` (J5302, worker claudecode)

- File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05.mp4`
- sha256 `8533f8afc5b3516e26f13004e681de6b8d1eb97da959fff3bbe3120b25f507a8`
- Gate commands as v01/v02 (J4931 helper list), thresholds unmodified; picture_qa adds only the J6327 --terminal-loop declaration (enrolled 034_short05_pluto_reclassify_v05).

## 1. gate_shorts_open.py (rc=0)
```text
PASS  034_short05_pluto_reclassify_v05.mp4  dur=23.67s  audio=-16.6dB  motion=21.05  f0diff=3.76  cut1=2.47s  vo_onset=0.07s  tail_gap=0.73s  vo_src=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05_stem_vo.wav  dhash=fbf2bd9bb8935ae3  visor=0.0
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.435/0.615/0.717  detail top/centre/bottom=17.04/7.52/8.18  spread top/bottom=35.03/16.72
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.353/0.542/0.741  detail top/centre/bottom=16.17/6.59/8.66  spread top/bottom=34.07/16.67
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.25/0.485/0.737  detail top/centre/bottom=15.11/5.99/8.72  spread top/bottom=32.93/16.28
   full-bleed whole Short  0/24 frames padded at one a second, 0/48 at two a second  padded stretches: none  no end card named in meta
   warn  duration 23.67s outside 16.0–19.0s band
   sheet /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05_open_sheet.jpg
```

## 2. picture_qa.py (rc=0)
```text
WARN   0:14 row R05 /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/harvest_v01/matched/File_Reworked_composite_image_of_Arrokoth_rotated.png.png: kind of picture: 'Arrokoth, a Kuiper Belt object (New Horizons composite)' (composite), look at it full size
WARN   0:23 row R08 /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/harvest_v01/matched/File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion; low detail: edge density 0.0031 < film p5 0.0108
picture QA PASS: 0 of 8 cuts fail, 2 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/picture_qa_v05/PICTURE_QA.md, /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/picture_qa_v05/picture_qa_review.jpg
```

## 3. polish_gate.py (rc=0)
```text
R01     1.2s /Volumes/data/studio-live/or ok
 R02     3.6s /Volumes/data/studio-live/or ok
 R03     7.0s /Volumes/data/studio-live/or ok
 R04    10.8s /Volumes/data/studio-live/or ok
 R05    14.1s /Volumes/data/studio-live/or ok
 R06    17.8s /Volumes/data/studio-live/or ok
 R07    21.3s /Volumes/data/studio-live/or ok
 R08    23.4s /Volumes/data/studio-live/or WARN low detail: edge density 0.0031 < film p5 0.0108
polish gate PASS: 0 of 8 rows failed, 1 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/polish_gate_v05.json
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
/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05_cover_preview.jpg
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
  "path": "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v05/034_short05_pluto_reclassify_v05.mp4"
}
```

Overall: ALL 7 rc=0

