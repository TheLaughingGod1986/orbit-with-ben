# J7519: Field Order History channel totals and per-film watch hours, 31 Dec 2026

Gemini covering. Read only, GBP 0, no public changes. Checked configured CDP port 9224 first (saw channel id `UCXp7HkBIl1LgaznXuZHJyRg`; did not touch account or settings) and port 9223 (`UC_esArsDKd3GJvOkeO0DUog`; untouched), then reused the existing Studio tab on CDP port 9222 (`studio-9222.lock` held); channel id `UCu94mInMFosxu3W0H6jlI6Q` (Field Order History) verified on every Analytics page visited. Analytics pages only; no video opened or played; no account switch, sign-in or settings save.

## Channel totals (Overview, period Lifetime)
- Lifetime (`18 Nov 2026 – 29 Dec 2026` as Studio shows via Overview → More → Lifetime), read `2026-12-31T06:45:43Z`:
  - **Total subscribers:** `7` (real-time Total subscribers card on Overview `7`; Lifetime period Subscribers card also `+7`)
  - **Watch time (hours):** `266.0` (+0.2 vs 30 Dec's `265.8` in J7428)
  - Overview Lifetime views `2.7k`, 48-hour views `44`.

## Per-film watch time (hours) and views (14 of 14 public videos read)
- Collected via `scripts/film_hours_read.py` (13 videos in first pass at `2026-12-31T06:45:10Z`) plus direct video Analytics → Advanced mode → Since published retry on `54sAav3iMQw` (`2026-12-31T06:45:50Z`), using exact `EXTERNAL_WATCH_TIME` ms / 3,600,000 to 4 decimals and exact `EXTERNAL_VIEWS`; Shorts included; no fallback to lagged channel table needed:
  - `SgOLz79Yc6E` (The Rubber Tanks Built to Fool Germany): **0.0113 h**, **3 views** (+0.0000 h, +1 view vs 30 Dec J7428)
  - `K3N5lNolnPs` (Liberty Ships): **25.599 h**, **596 views** (-0.0430 h, -7 views vs 30 Dec J7428 — Studio view/watch-time audit adjustment; matches earlier 06:31Z automated read)
  - `vmGsNriZV4g` (Hobart's Funnies): **1.1537 h**, **19 views**
  - `-wX7mzNM4DY` (Dambusters): **3.5784 h**, **42 views** (+0.2952 h, +5 views vs 30 Dec J7428)
  - `YR4Hbvg5-iw` (Stuka): **91.4463 h**, **494 views** (+0.0054 h, +2 views vs 30 Dec J7428)
  - `9YeKm3e2xto` (Mosquito): **58.9602 h**, **226 views**
  - `FY9D-R2ORPo` (Higgins Boat): **64.9861 h**, **267 views**
  - `aW1cF9DPcY8` (St Nazaire Raid): **1.399 h**, **23 views** (+0.0009 h, +1 view vs 30 Dec J7428)
  - `54sAav3iMQw` (Mark 14 Torpedoes): **0.0401 h**, **2 views** (`144,400` ms verified via direct video Analytics retry after initial pass timeout)
  - `RqYjADxvJy8` (B-29): **1.6167 h**, **21 views**
  - `ZCnSldSJzME` (Short — WW2 U-Boats): **3.8847 h**, **793 views**
  - `NoQQqrW2meM` (Short — Mulberry Harbours): **0.5025 h**, **86 views**
  - `qfc6EBStOfo` (Battle of the Atlantic): **6.4855 h**, **91 views** (+0.0003 h, +1 view vs 30 Dec J7428)
  - `ek9F61FVYqY` (Mulberry Harbours): **6.6502 h**, **52 views**

## Import and verification
- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/` (`studio_read.json`, `film_hours.json`, `board.json`, `READS.md`).
- Raw screenshots, DOM text, and collected JSON responses saved locally in `~/_desk/J7519` (`overview_lifetime_real.png`, `overview_lifetime_real.txt`, `film_hours_collected.json`, `54sAav3iMQw_explore.png`, `54sAav3iMQw_captured.json`).
