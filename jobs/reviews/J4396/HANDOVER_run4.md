# J4396 run 4 (Claude Code covering, 2 Dec 2026)

v07 (Codex, tmux J4396-v07) finished: open/sfx/music/decode/cover PASS, picture + polish FAIL on R01 "push jitter: 2.0 px off trend".

Cause, reproduced on a 2.5 s R01-only probe (`v08/jitter_probe.py`): any horizontal pan on the smooth PIA02963 Uranus plate makes polish_gate's centre-patch phase correlation noisy (pan 20 px/s: 0.54 px; 70 px/s: 2.04 px; screen-linear pan: worse). A centred zoom with the light sweep measures 0.23 px (limit 0.35).

v08 = v07 minus the opener pan line. Keeps the 1.95 tight opening/loop crop (the sky-share FIX) and the 0.12/s zoom (upscale 2.27x, under 2.35).

Result: all seven gates PASS (gate_results.json). Warnings only: R01 upscaled 2.27x may look soft; R03 low detail vs film p5 (relative warn); sfx reuse check could not read some old audio files. Frame-0 near-black share 41.2% (v06) -> 35.7% (v08); open gate frame0_diff 2.19, first cut 2.5 s. Duration 25.833 s.

NAS copy (hash-verified, 40 files, sha256_manifest_v08.txt): studio-live .../064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short04_uranus_sideways/06_Final-Exports/v08/ . MP4 sha256 13d77f01...b9fa.

Not done (by the brief): no PASS, UAT, upload or spend. Parked for Chief: Short PASS. No hearing or motion perception claimed; gates and stills only.
