# J7329: Field Order History channel totals and per-film watch hours, 29 Dec 2026

Gemini covering. Read only, GBP 0, no public changes. Checked configured CDP port 9224 first (saw channel id `UCXp7HkBIl1LgaznXuZHJyRg`; did not touch account or settings) and port 9223 (`UC_esArsDKd3GJvOkeO0DUog`; untouched), then reused the existing Studio tab on CDP port 9222 (`studio-9222.lock` held); channel id `UCu94mInMFosxu3W0H6jlI6Q` (Field Order History) verified on every Analytics page visited. Analytics pages only; no video opened or played; no account switch, sign-in or settings save.

## Channel totals (Overview, period Lifetime)
- Lifetime (`18 Nov 2026 – 27 Dec 2026` as Studio shows), read `2026-12-29T06:53:43Z`:
  - **Total subscribers:** `7` (real-time Total subscribers card on Overview `7`; Lifetime period Subscribers card also `+7`)
  - **Watch time (hours):** `263.9` (+3.6 vs 28 Dec's `260.3` in J7294)
  - Overview Lifetime views `2.6k`, 48-hour views `85`.

## Per-film watch time (hours) and views (13 of 13 public videos read)
- Collected via `scripts/film_hours_read.py` (each public video's own Analytics > Advanced mode > Since published, exact `EXTERNAL_WATCH_TIME` ms / 3,600,000 to 4 decimals and exact `EXTERNAL_VIEWS`; Shorts included; no fallback to lagged channel table needed), completed `2026-12-29T06:54:43Z`:
  - `K3N5lNolnPs` (Liberty Ships): **25.4895 h**, **572 views**
  - `vmGsNriZV4g` (Hobart's Funnies): **1.1537 h**, **19 views**
  - `-wX7mzNM4DY` (Dambusters): **3.2832 h**, **37 views**
  - `YR4Hbvg5-iw` (Stuka): **91.3146 h**, **491 views**
  - `9YeKm3e2xto` (Mosquito): **58.9602 h**, **226 views**
  - `FY9D-R2ORPo` (Higgins Boat): **64.9861 h**, **267 views**
  - `aW1cF9DPcY8` (St Nazaire Raid): **1.3981 h**, **22 views**
  - `54sAav3iMQw` (Mark 14 Torpedoes): **0.0401 h**, **2 views**
  - `RqYjADxvJy8` (B-29): **1.6167 h**, **21 views**
  - `ZCnSldSJzME` (Short — WW2 U-Boats): **3.8847 h**, **793 views**
  - `NoQQqrW2meM` (Short — Mulberry Harbours): **0.5025 h**, **86 views**
  - `qfc6EBStOfo` (Battle of the Atlantic): **6.4839 h**, **89 views**
  - `ek9F61FVYqY` (Mulberry Harbours): **6.6502 h**, **52 views**

## Import and verification
- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/` (`studio_read.json`, `film_hours.json`, `board.json`, `READS.md`).
- Raw screenshot, DOM text, and collected film hours saved in `~/_desk/J7329` (`overview_lifetime_real.png/.txt`, `film_hours_collected.json`).
