# Gate report: `034_short05_pluto_reclassify_v03.mp4` (J5302, worker claudecode)

- File: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/034_short05_pluto_reclassify_v03.mp4`
- sha256 `b1e1c80ccbbf8edc88327ca16e969804bfffd8a5ecb739401fe1ba505e5497e5`
- Gate commands as v01/v02 (J4931 helper list), thresholds unmodified; picture_qa adds only the J5301 --terminal-loop declaration (enrolled 034_short05_pluto_reclassify_v03). Run 1 (bed path from a worktree + no loop declaration) kept as GATE_REPORT_v03_run1_invocation_errors.md.

## 1. gate_shorts_open.py (rc=0)
```text
PASS  034_short05_pluto_reclassify_v03.mp4  dur=23.67s  audio=-16.6dB  motion=21.05  f0diff=3.76  cut1=2.47s  vo_onset=0.07s  tail_gap=0.73s  vo_src=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/034_short05_pluto_reclassify_v03_stem_vo.wav  dhash=fbf2bd9bb8935ae3  visor=0.0
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.435/0.615/0.717  detail top/centre/bottom=17.04/7.52/8.18  spread top/bottom=35.03/16.72
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.353/0.542/0.741  detail top/centre/bottom=16.17/6.59/8.66  spread top/bottom=34.07/16.67
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.25/0.485/0.737  detail top/centre/bottom=15.11/5.99/8.72  spread top/bottom=32.93/16.28
   full-bleed whole Short  0/24 frames padded at one a second, 0/48 at two a second  padded stretches: none  no end card named in meta
   warn  duration 23.67s outside 16.0–19.0s band
   sheet /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/034_short05_pluto_reclassify_v03_open_sheet.jpg
```

## 2. picture_qa.py (rc=1)
```text
FAIL   0:05 row R02b /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/harvest_v01/matched/File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: low detail: luma std 12.71 < 13.44 and edge density 0.0103 < 0.0259 (absolute floor)
WARN   0:04 row R02 /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/harvest_v01/matched/File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: low detail: luma std 13.55 < 18.0
WARN   0:14 row R05 /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/harvest_v01/matched/File_Reworked_composite_image_of_Arrokoth_rotated.png.png: kind of picture: 'Arrokoth, a Kuiper Belt object (New Horizons composite)' (composite), look at it full size
WARN   0:23 row R08 /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/07_Edit-Project/harvest_v01/matched/File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm: terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion; low detail: edge density 0.0031 < film p5 0.0060
picture QA FAIL: 1 of 9 cuts fail, 3 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/picture_qa_v03/PICTURE_QA.md, /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/picture_qa_v03/picture_qa_review.jpg
```

## 3. polish_gate.py (rc=1)
```text
R01     1.2s /Volumes/data/studio-live/or ok
 R02     3.6s /Volumes/data/studio-live/or WARN low detail: luma std 13.55 < 18.0
R02b     5.1s /Volumes/data/studio-live/or FAIL low detail: luma std 12.71 < 13.44 and edge density 0.0103 < 0.0259 (absolute floor)
 R03     7.4s /Volumes/data/studio-live/or ok
 R04    10.8s /Volumes/data/studio-live/or ok
 R05    14.1s /Volumes/data/studio-live/or ok
 R06    17.8s /Volumes/data/studio-live/or ok
 R07    21.3s /Volumes/data/studio-live/or ok
 R08    23.4s /Volumes/data/studio-live/or WARN low detail: edge density 0.0031 < film p5 0.0060
polish gate FAIL: 1 of 9 rows failed, 2 to look at -> /Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/polish_gate_v03.json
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
/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/034_short05_pluto_reclassify_v03_cover_preview.jpg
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
  "path": "/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short05_pluto_reclassify/06_Final-Exports/v03/034_short05_pluto_reclassify_v03.mp4"
}
```

Overall: FAIL rcs=[0, 1, 1, 0, 0, 0, 0]

