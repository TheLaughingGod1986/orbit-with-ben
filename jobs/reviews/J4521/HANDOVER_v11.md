# J4521: 064 Short 4 Uranus sideways v11 (Claude Code, 3 December 2026)

Candidate only: no PASS, UAT release, upload, schedule or live-file change. £0, held assets and recorded words, no generation. Built under the J4400 FIX ruling.

**NAS:** `064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short04_uranus_sideways/06_Final-Exports/v11/` (v08-v10 untouched). `sha256_manifest_v11.txt`: 64 of 64 match after copy.
**Master:** `064_short04_uranus_sideways_v11.mp4`, SHA-256 `b24a11ed2be4487955d7d42733f9d60543e4080397a73f0f0c65e38a2283d1fb`, 23.583 s, 566 frames, 1080x1920, 24 fps, -14.1 LUFS, -2.2 dBTP.

## The five points

1. **Comparison replaces R03 (4.0-8.0 s), the sole teaching graphic, text-free.** Four `PIA18033` Earths glide in one after another and line up across Uranus (`weic2310a`). Ratio 51,118 km / 12,756 km = 4.007, both from the claims pack. Same pixels per km for both bodies: Uranus's equator is the vertical axis in this image, 764 px at half-maximum limb, so each Earth is 190.7 source px. Earth row height sits inside the 656-1264 px band. Uranus is shown at 1.00x native or below. It ends 1.0 s before the 9-14 s title.
   *Open point:* the row is laid along the 748 px horizontal disc, so it overhangs the limb about 1% on each side. The drawn scale is the exact equatorial one.
2. **R06 tilt graphic removed.** Now unannotated `weic2310a`, orientation unchanged; two framings (cut at 14.0 s as the title leaves).
3. **VO.** The 0.44 s silence is 0.21 s. Every other internal silence of 0.12 s or more is now 0.12-0.21 s (table below). Cuts fall inside silences; speech coverage is 100% in all 10 windows; the 46 spoken words, including "possibly", are identical to v10. Captions, cuts and SFX were rebuilt; the parent title stays at 9-14 s by rule.
4. **Opener.** Light sweep replaced by a soft shadow that crosses the disc at about 0.04-0.46 s. It only darkens. 16% pull-out in the first second kept. Highlight headroom on R01/R10: pixels >=250 stay 1.6-2.4% over the frames measured (0-48), hook lettering included (v10 reached 14.3%). Loop: last frame v frame 0 mean difference 2.3/255.
5. **Records.** Scale figures below are measured against native originals and match `cuts.json`. R02 recentred on the whole ring ellipse. Both `PIA01488` shots replaced (`PIA18182`, `PIA02963`).

## Rows (native enlargement)

| Row | Time | Source | Scale |
|---|---|---|---:|
| R01 | 0.000-2.208 | weic2332a_hires | 2.34x |
| R02 | 2.208-4.000 | PIA02963_borderless | 1.18x |
| R03 | 4.000-8.000 | own graphic: weic2310a + PIA18033 | 1.00x |
| R04 | 8.000-9.000 | PIA18182 | 1.16x |
| R05 | 9.000-12.250 | PIA18033 | 0.25x |
| R06 | 12.250-14.000 | weic2310a | 1.09x |
| R07 | 14.000-16.083 | weic2310a, closer | 1.39x |
| R08 | 16.083-18.333 | PIA18033 | 0.29x |
| R09 | 18.333-21.667 | PIA02963_borderless | 1.19x |
| R10 | 21.667-23.583 | weic2332a_hires | 2.34x |

## E1 audit (`v11/E1_AUDIT.json`)

Cut 1 2.208 s (limit 2.8), cut 2 4.000 s (4.8), longest shot 4.0 s, first word 0.06 s, VO onset 0.049 s, spoken "sideways" 1.38 s (1.5), sentence-1 internal pause 0.14 s (0.15), tail 0.69 s (1.2), payoff starts at 78%. Frame 0 near-black 0.0%. No CTA, meta-promise or end card.
Silences at -45 dBFS: 2.13-2.25 (0.12), 4.55-4.76 (0.21), 8.87-9.04 (0.17), 12.05-12.24 (0.19), 15.94-16.13 (0.19), 18.21-18.40 (0.19), 20.38-20.58 (0.20).

## Gates

All seven exit 0, unmodified: open, picture, polish, sfx, music, decode, cover. Warnings: R01/R10 upscaled 2.34x; R07 low detail (edge density 0.0074 v 0.0087); duration outside the gate's 16-19 s advisory band; music gate could not read some old reference VO files.
Two earlier renders of this version were rejected and not delivered: the first failed picture and polish on three rows (R06 and R09 push jitter, R08 near-black); the second passed but cut off Uranus's right limb in R07.

## For the reviewer

Judge stills at full size (NAS `full_frame_*.png`), especially 0003-0012 (shadow), 0108-0190 (comparison), 0205 (PIA18182 is a plain disc for 1.0 s), 0360 (R07 softness). 46 words is below the 55-65 house range, carried from the locked v08 clauses. I inspected stills and measurements only; I did not hear audio or watch motion.

## Source hashes

- `PIA18182.jpg` `3dcc83114f1a25caa1ae1a1436830fffaa15a3e429666dbf4c68bcf035e8932b`
- `weic2332a_hires.jpg` `b241901c2754e811c0706480c17e6ea8899cd1cf9698ee2ac389c6c3d1ee320e`
- `weic2310a_unannotated.png` `e5f7a1a0e10a6e6c769b40ecbb2f4dd78ea2ada65f2e96efd69c113ea29f52a7`
- `PIA18033.jpg` `872e1a5317ac31612a766ef6dfa7e774e2d10509b1e564b38e3aa384d6b0bf19`
- `PIA02963_borderless.jpg` `c4ca9704656909a4215f441fc4a2ede1c2dad043addefd2f949bf89e8aa407a0`
