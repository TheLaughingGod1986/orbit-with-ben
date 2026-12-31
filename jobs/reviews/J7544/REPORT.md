# J7544: Sound level audit of every finished film waiting to go out (all channels)

- **Job:** `J7544` (specialist worker `gemini` on Mac mini; read-only audit; `GBP 0`; no video modified, nothing uploaded or rescheduled)
- **Date / time measured:** 31 December 2026, `10:46Z–10:58Z` (London = UTC)
- **Authority & rules:** `jobs/reviews/J6996/CHIEF_RULING.md`, `05_Analytics/scorecard/README.md`, `scripts/sfx_kit.py mix` (orbit-with-ben `main`: PASS requires integrated loudness within `-16.0` to `-13.0 LUFS` and true peak `<= -1.0 dBTP`)
- **Measurement order:** Ball turret (`WW2:028`, `bYbwBevNCek`) and Betelgeuse (`OWB:029`, `abbYNWegm8M`) measured first, followed by the remaining seven films.

## Summary

- **8 of 9 PASS** (`WW2:028`, `OWB:029`, `WW2:022`, `WW2:026`, `WW2:024`, `WW2:025`, `HOS:013`, `HOS:011`): integrated loudness ranges from **`-14.1` to `-15.4 LUFS`** and true peaks range from **`-1.1` to `-1.8 dBTP`**. None of the nine waiting films has the `-19` to `-20 LUFS` quiet-mix fault found on HOS 128, HOS 136, and HOS 137 in `J6996`.
- **1 of 9 FAIL (`sfx_kit.py mix` exit 1): `WW2:019` P-38 (`QiNeRPm4tsI`, cut `v02b`)** — integrated loudness **`-15.4 LUFS`** (inside `-16.0` to `-13.0 LUFS`), **true peak `-0.8 dBTP`** (`FAIL peak: -0.8 dBTP is over -1`, exceeding the `-1.0 dBTP` ceiling by `0.2 dB`). See the dedicated FAIL section below.
- **`HOS:013` Evolution (`bJkyjRru668`) timing note:** Measured at `10:53Z` on 31 December 2026 (~7 hours before its `2026-12-31T18:00:00Z` / 18:00 London go-public time), while still Private. Its `measured.loudness` (`-14.3`) is included in this PR because the film has not launched yet; **if this PR is merged after 18:00 London on 31 December 2026, drop the `HOS:013` line in `film_scores.json`** so no row is changed after launch.

## Measurements (exact uploaded / watch-page files)

| # | Film | Video ID / Watch state | Air time (UTC / London) | Exact file (NAS `studio-live`) | SHA-256 | Integrated LUFS | True peak (dBTP) | `sfx_kit.py mix` |
|---|---|---|---|---|---|---|---|---|
| 1 | `WW2:028` Ball turret (`v03`) | `bYbwBevNCek` (Private, scheduled) | `2027-01-02T17:00:00Z` (Sat 2 Jan 17:00) | `/Volumes/data/studio-live/ww2/02_Video-Projects/028_B-17-Ball-Turret-Gunner/07_Edit/J7268-cut-v03/ball_turret_cut_v03.mp4` | `ab784f829fb463867ba1335c44a1d3411b4283c3a34b12d624a5704e76152404` | `-14.3` | `-1.7` | **PASS** |
| 2 | `OWB:029` Betelgeuse (`v04b`) | `abbYNWegm8M` (Private, scheduled) | `2027-01-06T18:00:00Z` (Wed 6 Jan 18:00) | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/09_Final-Export/J7270_v04b/029_Betelgeuse_full_rough_v04b.mp4` | `9a6eb3e01cc32ef44eff40a08f751fb92ba26af33f42e26f39324ee22f4578f4` | `-14.1` | `-1.2` | **PASS** |
| 3 | `WW2:022` Yamato (`v03b`) | `B_5aWvJpdrQ` (Private, scheduled) | `2027-01-05T17:00:00Z` (Tue 5 Jan 17:00) | `/Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/07_Edit/J7266-cut-v03b/yamato_cut_v03b.mp4` | `e7e03266bad7d511ad59163a4a507d0824d41a381a367a9e1f37bb3dd3a926ab` | `-15.4` | `-1.6` | **PASS** |
| 4 | `WW2:019` P-38 (`v02b`) | `QiNeRPm4tsI` (Private, **unscheduled**) | `null` (held through `2027-01-06T14:20:00Z`; earliest free slot `2027-01-12T17:00:00Z`) | `/Volumes/data/studio-live/ww2/02_Video-Projects/019_P38-Lightning-Twin-Booms-Compressibility-Dive/07_Edit/J6717-cut-v02b/p38_cut_captions_v02.mp4` | `ad736d50a12e2ce3bd2a0e4dcfde990095dafd9063be1d7913da32b2ac7d17a2` | `-15.4` | **`-0.8`** | **FAIL** (`peak: -0.8 dBTP is over -1`) |
| 5 | `WW2:026` Zero (`v03`) | Ben's watch page (`J7502`, not uploaded) | Target `2027-01-12T17:00:00Z` (watch due Fri 8 Jan 18:00) | `/Volumes/data/studio-live/ww2/02_Video-Projects/026_Akutan-Zero-Captured-Fighter/07_Edit/cut_v03_lossless/026_akutan_zero_cut_v03.mp4` | `d08b08e62876e25f2b281479b7779949615d38a48d9dba160af35e920e82721e` | `-14.2` | `-1.2` | **PASS** |
| 6 | `WW2:024` P-39 (`v09`) | `hOJWYgeuKvY` (Private, scheduled) | `2027-01-16T17:00:00Z` (Sat 16 Jan 17:00) | `/Volumes/data/studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/04_Edit/J7483_mix_v09_verified_g/p39_mix_v09.mp4` | `ac4823dcd324f82e983f0ce4640f408822c5f16e5f24cdc8d3f0ebd1204ab1f7` | `-14.5` | `-1.8` | **PASS** |
| 7 | `WW2:025` Typhoon (`v08`) | Ben's watch page (`J7486`, not uploaded) | Target `2027-01-19T17:00:00Z` (watch due Fri 15 Jan 18:00) | `/Volumes/data/studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7485-cut-v08/hawker_typhoon_cut_v08.mp4` | `c59a57b5f75ded8efb85afa7e34b7437747f64c8c955b73afd214505aacae462` | `-14.4` | `-1.4` | **PASS** |
| 8 | `HOS:013` Evolution (`cut_v02`; ledger row `v03f`) | `bJkyjRru668` (Private, scheduled) | `2026-12-31T18:00:00Z` (Thu 31 Dec 18:00) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Master-Cut/cut_v02/hos_013_cut_v02.mp4` | `64eaed393789f0b49eafd63ffef52e13f3d1da64d73605b0b6b07aa828d67201` | `-14.3` | `-1.1` | **PASS** |
| 9 | `HOS:011` Anesthesia (`master_v05`) | `8IbWOGqRPDA` (Private, scheduled) | `2027-02-11T18:00:00Z` (Thu 11 Feb 18:00) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4644_assembly_v01/master_v05/hos011_master_v05_CANDIDATE.mp4` | `cb0543d998bd9d0d6983ef4c247a835252b596bd1f5015bfe94e44979fead334` | `-14.2` | `-1.4` | **PASS** |

*Provenance check:* Every SHA-256 above was freshly computed on the NAS file and matched byte-for-byte against its respective upload readback / manifest / watch handoff (`J7309_UPLOAD_AND_SWAP_READBACK_v03.json`, `UPLOADS.json` / `J7310_UPLOAD_AND_SWAP_READBACK_v04b.json`, `J7308_UPLOAD_AND_SWAP_READBACK_v03b.json`, `PACKAGE_UPLOAD_RESULT_2026-12-25T12-13-46-872Z.json`, `J7501_HANDOFF.md`, `J7495_UPLOAD_READBACK_v09.json`, `J7485_HANDOFF_v08.md`, `POST_UPLOAD_RECORD_v01.json`, and `PACKAGE_MANIFEST.json` / `CAPTIONS_ALIGNMENT_J7508.json`).

*Note on `HOS:013` cut label:* The `film_scores.json` row carries historical label `"cut": "v03f"` (the shot-list plan revision); the actual Ben-approved, uploaded Private master for `bJkyjRru668` is `08_Master-Cut/cut_v02/hos_013_cut_v02.mp4` (`64eaed39...`). Per instructions, nothing in `film_scores.json` was changed except adding `measured.loudness`.

## FAIL detail: `WW2:019` P-38 Lightning (`QiNeRPm4tsI`, cut `v02b`)

- **Exact output of `python3 scripts/sfx_kit.py mix`:**
  ```text
  Mix level FAIL: -15.4 LUFS, true peak -0.8 dBTP
  FAIL peak: -0.8 dBTP is over -1
  ```
- **Nature of the failure:** Integrated loudness (`-15.4 LUFS`) is **within** the `-16.0` to `-13.0 LUFS` band (so `scripts/film_score.py` marks `measured.loudness: -15.4` as `loud enough`), unlike the `-19.1` to `-20.2 LUFS` HOS cuts in `J6996`. The only failure is the true peak ceiling: **`-0.8 dBTP` exceeds `-1.0 dBTP` by `0.2 dB`**.
- **Time before it airs:** **Currently unscheduled (`publishAt: null`, Private).** Today (`2026-12-31T08:35:17Z`, `J7521`), `QiNeRPm4tsI` was unscheduled from `2027-01-02T17:00:00Z` under Elected Chief Codex's `J7032` RED lane hold (DroneScapes `NPglYNd6weU`, 610k subs, blocking through `2027-01-06T14:20:00Z`). The earliest free Field Order History Tue/Sat slot after the hold expires is **Tue 12 January 2027 17:00 London** (~12 days 6 hours away; currently provisionally pencilled for `WW2:026` Zero) or **Tue 19 January 2027 17:00 London** (~19 days 6 hours away; provisionally pencilled for `WW2:025` Typhoon), conditional on a fresh complete lane check after `2027-01-06T14:20:00Z`. There is no imminent launch deadline.
- **What a fresh Private upload would involve (if Chief elects to fix rather than waive the +0.2 dB peak overshoot):**
  1. **Audio-only pass (`GBP 0`, zero picture re-encode):** Stream-copy the existing video (`-c:v copy`) from `p38_cut_captions_v02.mp4` (`ad736d50...`) and apply a gentle gain + true-peak limiter (`-1.0 dBTP` ceiling, optionally bringing integrated loudness from `-15.4` to ~`-14.3 LUFS` with true peak `<= -1.2 dBTP`), keeping narration, music, timing, and captions untouched. Verify `sfx_kit.py mix` PASS, video stream MD5 parity, and clean decode. Per `J6996/CHIEF_RULING.md` point 2, Chief can record Ben's existing `v02b` OK (`#7971046830`, 22 Dec 2026) against both file hashes since nothing seen or heard is altered beyond peak/volume limiting.
  2. **Fresh Private YouTube upload (Field Order History, `UCu94mInMFosxu3W0H6jlI6Q`):** Because YouTube cannot swap the media file on an existing video ID, upload the ~268 MB remuxed MP4 via `youtube:package` as a new Private video (`publishAt: null` until a slot is cleared) and leave `QiNeRPm4tsI` retired Private with `publishAt: null` (never delete it). Carry across the exact live packaging verified in `J7521_UNSCHEDULE_READBACK.json` / `PACKAGE_MANIFEST_v02b.json`:
     - Title: `The Fighter Built Too Fast for Its Own Controls` (or any Chief-approved title change from `J7521_HOOK_OPTIONS.md`)
     - Description: `DESCRIPTION_v03.txt` (3,735 chars)
     - 10 tags, category `27`, `en-GB` / `en-GB`, `containsSyntheticMedia=true`, Not Made for Kids
     - Single launch Thumbnail B (`019_J6204_B_locked_dive_v01.jpg`, SHA-256 `fd1e8e18...`, no Test & Compare)
     - Standard `en-GB` captions (`ww2_019_en-GB_v02b.srt`, SHA-256 `fa412bc6...`)
     - Playlist `PLPPi-oWEDYtA`
  3. **Studio CDP (`9222`) finishing & read-back:** Confirm HD + SD processed, AI/Altered content = Yes, Not Made for Kids, 0 copyright claims; recreate the End screen at `17:28:21–17:48:21` (Subscribe + `9YeKm3e2xto` De Havilland Mosquito + Best for viewer, per `J7480`) and the Info card at `15:47:11` (after checking the live card target on `QiNeRPm4tsI` on reload); hard-reload verify.
  4. **Social / Buffer impact:** **None.** `J7521_UNSCHEDULE_READBACK.json` verified `0` Buffer or Meta social posts exist for `QiNeRPm4tsI` (FOH Facebook post `J7116` is gated until Public).
  5. **Records & downstream jobs:** Update `ww2` `status.json`, `PACKAGE_MANIFEST_v02b.json`, and downstream job IDs (`J6217` pinned comment, `J6218` 48h read, `J7033`/`J7116`/`J7143`/`J7404–J7407`) to the new video ID once scheduled. Estimated worker effort: ~15–20 minutes, `GBP 0`.

## Changes made in this PR

1. Added `jobs/reviews/J7544/REPORT.md` (this report).
2. Added `measured.loudness` (1 decimal place, exact integrated LUFS from `sfx_kit.py mix`) to the 9 film rows in `05_Analytics/scorecard/film_scores.json` (`WW2:028`, `OWB:029`, `WW2:022`, `WW2:019`, `WW2:026`, `WW2:024`, `WW2:025`, `HOS:013`, `HOS:011`), changing nothing else in the file.
