# J7543: HOS 137 Accidental Inventions, volume-only cut v07

Claude Code (claudecode, worker), 31 December 2026. Brief: Chief ruling `orbit-with-ben jobs/reviews/J6996/CHIEF_RULING.md`. Only the volume changes.

**Source.** No lossless finished mix is kept beside cut v06, so v07 is built from v06's own mixed sound: `cut_v06/hos137_cut_v06_with_music.mp4`, SHA256 `77fb0bd42178dd16571482c57f1f83640065f322f727f2639fdb89abd3826eb9`, measured -20.2 LUFS / -3.6 dBTP.

**Change.** One fixed gain of +5.9 dB (to aim at -14.3), then a gentle limiter at 4x oversampling: `volume=5.9dB,aresample=192000,alimiter=limit=0.80:level=false:attack=5:release=80:latency=true,aresample=48000`, AAC 320 kbps at 48 kHz. No loudnorm, no compressor, no balance change. The limiter can take off at most 4.24 dB anywhere (source peak + gain above the 0.80 ceiling), under the 6 dB stop line, so no -15 LUFS fallback was needed.

| Check | Result |
|---|---|
| `sfx_kit.py mix` on the finished MP4 | **PASS: -14.9 LUFS, true peak -1.9 dBTP** |
| Picture stream copied | packet MD5 `fca9bd23356ac58013eb139254e7c69b` and decoded MD5 `6096b778e8e7e7143b6c282ade116323`, identical on v06 and v07 |
| Length | same frame count; audio and video durations unchanged to the sample (change 0.000 s) |
| Sync | waveform correlation at 30, 136, 287, 515, 543 s: shift 0.000 s at every point |
| Full decode (`-xerror`) | PASS, no errors |
| Captions | `hos137_long_en_gb_v07.srt` is a byte copy of v06 (SHA256 `3f9565b4...`) |
| By ear (Gemini, gemini-4-neon-high, A/B vs v06) | **PASS** on loudest 135-150 s, quiet 44-59 s, chapter change 340-355 s, last line 580-596 s, plus the two biggest limiter places 105-120 s and 208-223 s: no pumping, crackle or clipped word, balance unchanged. Full notes: `LISTEN_GEMINI.md` |

Claude Code cannot hear audio in this session and makes no listening claim of its own.

**Saved.** New file beside the old, nothing overwritten; v06 is untouched.
- studio-live `07_Edit-Project/cut_v07/hos137_cut_v07_with_music.mp4`, SHA256 `0ba429019856d582251ea0b00e89d82dd453ec42314a1241e09cd45c61230b4d`
- mac-mini-archive `YouTube/History Of Science/02_Video-Projects/137_.../07_Edit-Project/cut_v07/` same file and captions, SHA256 read back (`ARCHIVE_VERIFICATION.json`, `SHA256SUMS_J7543.txt` in both folders)

**Ben's watch page.** `jobs.py awaits J6996` with card HOS:137, version v07, due Mon 18 Jan 2027 12:00, airs Thu 21 Jan 2027 18:00 London. This is the film's first time on his page. Watch copy read-back: see `WATCH_VERIFIED.json`.

**Marks.** J6996's marks (9/10, no 0) are unchanged; only cut and measured loudness change on the OWB score row.

No generation, no spend, nothing on YouTube changed. Records PRs parked for the Chief to merge.
