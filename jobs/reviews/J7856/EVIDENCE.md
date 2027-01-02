# J7856: Field Order History channel totals and per-film watch hours, 2 Jan 2027

Gemini covering. Read only, GBP 0, no public changes. Checked configured CDP port 9224 first (saw channel id `UCXp7HkBIl1LgaznXuZHJyRg`; did not touch account or settings) and port 9223 (`UC_esArsDKd3GJvOkeO0DUog`; untouched), then reused the existing Studio tab on CDP port 9222 (`studio-9222.lock` held); channel id `UCu94mInMFosxu3W0H6jlI6Q` (Field Order History) verified on every Analytics page visited. Analytics pages only; no video opened or played; no account switch, sign-in or settings save.

## Channel totals (Overview, period Lifetime)
- Lifetime (`18 Nov 2026 – 31 Dec 2026` as Studio shows via Overview → More → Lifetime), read `2027-01-02T06:47:28Z`:
  - **Total subscribers:** `7` (real-time Total subscribers card on Overview `7`; Lifetime period Subscribers card also `+7`)
  - **Watch time (hours):** `266.3` (+0.0 vs 1 Jan's `266.3` in J7677; Overview Lifetime chart stops at `31 Dec 2026` while per-film Since published includes 1–2 Jan watch time below)
  - Overview Lifetime views `2.7k`, 48-hour views `11`.

## Per-film watch time (hours) and views (14 of 14 public videos read)
- Collected via `scripts/film_hours_read.py` (12 of 14 on first pass at `2027-01-02T06:45:50Z`, then immediate retry of `ZCnSldSJzME` and `qfc6EBStOfo` via `film_hours_read._read_window` at `2027-01-02T06:46:10Z`; zero fallback to lagged channel table needed), using exact `EXTERNAL_WATCH_TIME` ms / 3,600,000 to 4 decimals and exact `EXTERNAL_VIEWS`; Shorts included (sum of 14 films = `267.0914` h, `+0.7670` h vs 1 Jan's `266.3244` h):
  - `SgOLz79Yc6E` (The Rubber Tanks Built to Fool Germany): **0.0113 h**, **3 views**
  - `K3N5lNolnPs` (Liberty Ships): **25.6051 h**, **600 views** (+0.0009 h, +2 views vs 1 Jan J7677)
  - `vmGsNriZV4g` (Hobart's Funnies): **1.5695 h**, **21 views** (+0.4158 h, +2 views vs 1 Jan J7677)
  - `-wX7mzNM4DY` (Dambusters): **3.5804 h**, **43 views**
  - `YR4Hbvg5-iw` (Stuka): **91.4463 h**, **494 views**
  - `9YeKm3e2xto` (Mosquito): **58.9602 h**, **226 views**
  - `FY9D-R2ORPo` (Higgins Boat): **64.9861 h**, **267 views**
  - `aW1cF9DPcY8` (St Nazaire Raid): **1.399 h**, **23 views**
  - `54sAav3iMQw` (Mark 14 Torpedoes): **0.0401 h**, **2 views**
  - `RqYjADxvJy8` (B-29): **1.6167 h**, **21 views**
  - `ZCnSldSJzME` (Short — WW2 U-Boats): **3.8847 h**, **793 views**
  - `NoQQqrW2meM` (Short — Mulberry Harbours): **0.5025 h**, **86 views**
  - `qfc6EBStOfo` (Battle of the Atlantic): **6.8393 h**, **95 views** (+0.3503 h, +1 view vs 1 Jan J7677)
  - `ek9F61FVYqY` (Mulberry Harbours): **6.6502 h**, **52 views**

## Import and verification
- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/` (`studio_read.json`, `film_hours.json`, `board.json`; `READS.md` rebuilt with no diff).
- Raw screenshot, DOM text, and collected JSON saved locally in `~/_desk/J7856` (`overview_lifetime_real.png`, `overview_lifetime_real.txt`, `film_hours_collected.json`).
