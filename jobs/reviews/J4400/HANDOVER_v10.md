# J4400: 064 Short 4 Uranus sideways v10 — held-assets 4–8 s repair (Gemini covering, 3 Dec 2026)

Worker assembly repair under the J4501 Chief re-plan (held, verified assets only; GBP 0; no Flow, no generation, no retry). **Candidate only: no PASS, no UAT release, no upload, no scheduling, no Buffer or live-file change.**

## Summary

- **Deliverable on NAS (beside untouched `v08` and `v09`):**
  `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short04_uranus_sideways/06_Final-Exports/v10/`
- **SHA-256 verification:** `47/47` files verified (`0` mismatches); manifest recorded at `jobs/reviews/J4400/v10/sha256_manifest_v10.txt` and on the NAS.
- **Candidate master:** `064_short04_uranus_sideways_v10.mp4`, SHA-256 `1367b4a81ba79ca37026dc667646814593f37314acd97039dbf265c948e98459`, `25.833 s` (`620` frames @ `24 fps`, `1080×1920`).
- **Own code graphic:** `code_graphic_064_short04_r06_tilt_v10.mp4`, SHA-256 `64ba6cba85bc48669ca18824b08ba2481fab87f6d67f1b2a28b76386f57acce5`.
- **Loudness & audio parity:** `ebur128` integrated `-14.1 LUFS`, LRA `3.1 LU`, peak `-2.1 dBFS`. VO (`0e9974a6d41d…`), bed (`cd0ecb3836d9…`), and SFX (`4b042b26ad89…`) stems are byte-identical to `v08`/`v09`, preserving all locked spoken clauses verbatim (including `"possibly"`).
- **Seven independent unmodified gates:** `open=0`, `picture=0`, `polish=0`, `sfx=0`, `music=0`, `decode=0`, `cover=0` (`jobs/reviews/J4400/v10/gate_results.json`).

## Candidate table across J4400 v10 takes (held moving Earth footage for 4.0–8.0 s)

| Take | Worker | R03 source (4.0–8.0 s) | Outcome |
|---|---|---|---|
| 1 | `claudecode` | `plate_031_r31_dscovr_epic_earth_v01.mp4` | Rejected: jumps ~30°/frame (median frame diff 44/255), would strobe. |
| 2 | `claudecode` | `plate_031_r21_earth_limb_v01.mp4` (full height) | Rejected: `gate_shorts_open` FAIL (flat sky band read as blur-pad on 4/26 samples). |
| 3 | `claudecode` | `plate_031_r21_earth_limb_v01.mp4` (826 px crop, 2.32×) | Rejected: `picture_qa` and `polish_gate` FAIL on R03 (`split panel: horizontal gutter at 0.635`). |
| 4 | `gemini` | `plate_031_r26_iss_clouds_v01.mp4` (full-height centre crop `607.5×1080 → 1080×1920`, 1.78× plate upscale, native motion, zero zoom) | **Delivered as `v10`:** all 7 gates exit `0`; smooth orbital motion (median diff `7.77`, min `6.79`, p95 `10.79`); `0.0%` near-black; bottom-left 16:9 NASA credit cropped out cleanly. |

## Explicit E1 & rule audit

| Row | Time (s) | Dur (s) | Asset | Spoken words | Upscale (plate) | Rule check |
|---|---:|---:|---|---|---:|---|
| R01 | 0.000–2.333 | 2.333 | `weic2332a_hires.jpg` | *"Why does Uranus roll sideways?"* | 2.34× | Keeps v09 opener fix: frame 0 near-black `0.0%` (`<=30%`, `mean_luma=175.5`), 16% pull-out in 1.0 s + light sweep visible by 0.5 s; first cut at `2.333 s` (`<2.8 s`); `dhash=71c667c7c763cef1`, `near_opens=[]`. |
| R02 | 2.333–4.000 | 1.667 | `PIA02963_borderless.jpg` | *"Uranus is four times wider"* | 1.56× | Second cut at `4.000 s` (`<4.8 s`); real NASA/ESA Uranus with sideways rings. |
| R03 | 4.000–8.000 | 4.000 | `plate_031_r26_iss_clouds_v01.mp4` | *"than Earth, a softball beside a nickel, on an 84-Earth-year"* | 1.78× | **Replaces static crop-zoom in 4–8 s:** real NASA ISS HDEV orbital Earth video, native continuous motion, zero crop-zoom, full-bleed 9:16, no corner credit. |
| R04 | 8.000–9.458 | 1.458 | `PIA01488.jpg` | *"...84-Earth-year orbit."* | 1.18× | Clean transition back to Uranus (`<=4.0 s`). |
| R05 | 9.458–13.083 | 3.625 | `PIA18033.jpg` | *"While Earth tilts 23.4 degrees,"* | 1.04× | Single Earth globe shot under promoted parent-title window (`9–14 s`, max line width 756 px = 85% right edge). |
| R06 | 13.083–17.083 | 4.000 | `code_graphic_064_short04_r06_tilt_v10.mp4` (`weic2310a_unannotated.png`) | *"Uranus tips 97.77 degrees,"* | 1.00× | **Single permitted overlay** (one-overlay rule kept): animated `0°` dashed reference, `97.77 DEGREES` header at `y=470`, clockwise yellow arc & axis over Uranus + visible sideways rings. |
| R07 | 17.083–20.000 | 2.917 | `PIA18033.jpg` | *"more than four times Earth's tilt,"* | 1.20× | Earth comparison shot (`<=4.0 s`). |
| R08 | 20.000–24.000 | 4.000 | `PIA01488.jpg` | *"possibly from an ancient collision, rolling sideways..."* | 1.04× | Preserves locked `"possibly"` clause (`<=4.0 s`). |
| R09 | 24.000–25.833 | 1.833 | `weic2332a_hires.jpg` | *"...and spinning backwards"* | 2.34× | Loop return back to exact frame-0 opener geometry (`1.02 → 1.00`), full-frame film grain (`noise=alls=4:allf=t`). |

## Verified source provenance & hashes

- `weic2332a_hires.jpg` (ESA/Webb Uranus): `b241901c2754e811c0706480c17e6ea8899cd1cf9698ee2ac389c6c3d1ee320e`
- `PIA02963_borderless.jpg` (NASA/JPL/Keck Uranus): `c4ca9704656909a4215f441fc4a2ede1c2dad043addefd2f949bf89e8aa407a0`
- `plate_031_r26_iss_clouds_v01.mp4` (held 031 1920×1080 plate): `221b4b9b24d3208b3063cee0c37cd984af620f811bbdb7023aba1fa1bd2dba93`
  - Upstream NASA original: `hdev_earth_views_iss_2019` (`Earth Views from the International Space Station~orig.mp4`, NASA HQ High Definition Earth Viewing experiment on ISS Columbus module, public-domain NASA; held in 031 at `svs_moving_v01/originals/hdev_earth_views_orig.mp4`, SHA-256 `184b9ebaf6624b219455b0d4a72967e05d3e6cebc034ac8036fcc0198a17a8ef`, cut `31.0–36.96 s`).
- `PIA01488.jpg` (NASA/JPL Voyager 2 Uranus): `9c49e13d8da1c052f8bda283a4df0d2a054840b03bb175c90454d2049d80a86b`
- `PIA18033.jpg` (NASA Blue Marble Earth): `872e1a5317ac31612a766ef6dfa7e774e2d10509b1e564b38e3aa384d6b0bf19`
- `weic2310a_unannotated.png` (ESA/Webb Uranus, base plate for R06 tilt graphic): `e5f7a1a0e10a6e6c769b40ecbb2f4dd78ea2ada65f2e96efd69c113ea29f52a7`

## Full-size stills inspected & open caveats for independent review

Inspected full-size `1080×1920` stills (`full_frame_0000.png`, `full_frame_0024.png`, `full_frame_0144.png`, `full_frame_0360.png`, `full_frame_0600.png`) plus `contact_sheet.jpg` (all retained in the NAS `v10/` pack). Disclosed openly for the independent picture reviewer and Chief:

1. **Upstream HDEV resolution:** `plate_031_r26_iss_clouds_v01.mp4` is `1920×1080` (`1.78×` plate upscale, zero sharpness warning in `picture_qa`), but its upstream NASA HDEV source `hdev_earth_views_orig.mp4` is `1280×720` (`2.67×` end-to-end upscale). Same held plate used in OWB 031 Short 1 (`_assemble_031_short1_v02.py`). Reviewer should judge `full_frame_0108.png`, `full_frame_0144.png`, `full_frame_0180.png` by eye for sharpness and Earth-cloud readability under the *"than Earth, a softball beside a nickel"* clause.
2. **Carried opener/tail warnings from v09:** `picture_qa` warns `2.34×` upscale on `R01` and `R09` (`<= 2.35×`), and `polish_gate` warns `low detail` on `R09` (`0.0103 < 0.0107`). `R01`'s light sweep lifts the polar cap highlight near white around `1.0–2.3 s`.
3. **SFX hit timing:** Audio stems are byte-identical to `v08`/`v09` (`SFX level PASS`), so the `4.21 s` / `16.1 s` hits are carried unchanged from `v08`.
4. **No motion or audio perception claimed:** This run verified stills, automated gates, frame-difference statistics, loudness, and hashes only. Ben's watch remains the actual watch/listen.

## Next step

Independent non-producer picture review of `v10` (stills + gates + E1 compliance + upstream 720p HDEV sharpness judgement), followed by Chief ruling.
