# 033 Short 4 v05: Miranda cliff, long-title card set to the live title (J6391)

Built by claudecode on the Mini, 19 Dec 2026, per the Chief ruling in J6391 (from J6384). £0, no upload, v04 untouched.

- **Live long title** (Data API `snippet.title`, oASsmqZfWU4, 2026-12-19T00:59Z, private, publishAt 2026-12-27T18:00Z): `Uranus Facts: What Knocked This Planet Onto Its Side?`
- **Master (NAS):** `10_Shorts/033_short04_miranda_cliff_v05.mp4` and `10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v05/`; mp4 sha256 `ddd9ae38cfdb422c387df07ca82dfd98db60c98fa78fa0f3ac6b3ba5b66e7b98`
- **Builder:** `_assemble_033_short4_v05.py` = v04 builder with only STEM/out dir, `AIR_DATE = 2027-01-18`, `LONG_TITLE`, `TITLE_ROWS` and `END_ROWS` changed. The M05 graphic is reused byte-for-byte from the NAS (sha256 `f00f5226…`, checked) instead of re-rendered.

## What changed and what did not

- 9.00-12.35 s card: `Uranus Facts: / What Knocked This / Planet Onto Its Side?` (58 px, widest row 682 px).
- **24.32-24.80 s end card:** v04 also printed the old long title there (`END_ROWS`, above "Full film on the channel"). Changed to the same live title so the cut never shows the old title. Flagged for the Chief: the ruling named only the 9.00-12.35 s card.
- Same footage, words, captions, SFX and bed: audio stream md5 identical to v04 (`2d1de9bc…`); words.json byte-identical; frame0 and cover jpg byte-identical to v04 (cover sha `9c27b13a…`). Video PSNR v04→v05: 59.7 dB at 0-8.9 s, 55.9 dB at 12.45-24.3 s (re-encode only); 24.1 dB in the title window and 26.5 dB on the end card (the text change).
- en-GB SRT: `Captions/033_short04_miranda_cliff_v05_en-GB.srt`, same cues as v04 (VO only; the words did not change).

## Gates (one render, all pass)

```
PASS  033_short04_miranda_cliff_v05.mp4  dur=24.8s  audio=-16.9dB  motion=11.52  f0diff=1.9  cut1=2.12s  vo_onset=0.11s  tail_gap=0.51s  dhash=0f17959250af4907  visor=0.0
   warn  duration 24.80s outside 16.0–19.0s band   (as v04: locked 3-sentence stretch)
   full-bleed 0.00/0.25/0.50 s fills the frame; whole Short 0/25 and 0/50 frames padded; end card judged apart
PASS  frame0.jpg  saturation=43.4  near_black=1%
PASS  cover.jpg   saturation=60.8  near_black=2%
SFX level PASS: VO -16.5 LUFS, SFX -38.4 LUFS, 5 hits
music gate PASS: uranus_score_bed_v01.mp3, about 70.6 BPM, brief Pace 66-76 BPM
polish gate PASS: 0 of 9 rows failed, 1 to look at (M08 low detail, as v04)
picture QA PASS: 0 of 9 cuts fail, 4 to look at (mosaic kind M01/M03/M06, M08 low detail, as v04)
GATE RCS (open --air-date 2027-01-18, sfx, music, polish, picture_qa): [0, 0, 0, 0, 0]
```

Audio: VO -16.5, bed -35.0, SFX -38.4, AAC -14.0 LUFS / -2.2 dBTP (as v04).

## Package

`07_Upload-Package/PACKAGE_MANIFEST.json` → v05: video/masterSha256/captionsFile/thumbnail point at v05; line 1 of the description names `Uranus Facts: What Knocked This Planet Onto Its Side?`; schedule `2027-01-18T11:30:00.000Z`. The J6384 `titleCardWaiver` is replaced by a `titleCardNote` citing this ruling.

Next: Chief swap call on Ben's OK'd v04 → v05, then J6384 uploads v05 Private for 2027-01-18T11:30Z.
