# J7294: Field Order History channel totals and per-film watch hours, 28 Dec 2026

Gemini covering. Read only, GBP 0, no public changes. Checked configured CDP port 9224 first (saw channel id `UCXp7HkBIl1LgaznXuZHJyRg`; did not touch account or settings), then reused the existing Studio tab on CDP port 9222 (`studio-9222.lock` held); channel id `UCu94mInMFosxu3W0H6jlI6Q` (Field Order History) asserted on every Analytics page visited. Analytics pages only; no video opened or played; no account switch, sign-in or settings save.

## Channel totals (Overview, period Lifetime)
- Lifetime (`18 Nov 2026 – 26 Dec 2026` as Studio shows), read `2026-12-28T07:03:55Z`:
  - **Total subscribers:** `7` (real-time Total subscribers card on Overview; lagged Lifetime period Subscribers card through 26 Dec shows `+5`)
  - **Watch time (hours):** `260.3` (+24.5 vs 27 Dec's 235.8 in J7218)
  - Overview Lifetime views `2.5k` (Advanced mode Total `2,598`), 48-hour views `601`.

## Per-film watch time (hours) and views (13 of 13 public videos read)
- **Out 7 days or less (2 films, read from each video's own Analytics > Overview > Since published):**
  - `K3N5lNolnPs` (Liberty Ships, published 26 Dec 17:00Z, read `07:00:51Z`): **25.5 h**, **562 views** (vs lagged Advanced mode through 26 Dec: 22.8 h / 513 views)
  - `vmGsNriZV4g` (Hobart's Funnies, published 22 Dec 17:00Z, read `07:01:01Z`): **1.2 h**, **19 views** (vs lagged Advanced mode through 26 Dec: 0.6 h / 14 views)
- **Out >7 days (11 videos, Shorts included, read from Channel Analytics > Advanced mode > Content > Lifetime `18 Nov – 26 Dec 2026`, `07:01:10Z`):**
  - `YR4Hbvg5-iw` (Stuka): **90.0 h**, **484 views**
  - `FY9D-R2ORPo` (Higgins Boat): **65.0 h**, **264 views**
  - `9YeKm3e2xto` (Mosquito): **58.6 h**, **224 views**
  - `qfc6EBStOfo` (Battle of the Atlantic): **6.5 h**, **89 views**
  - `ek9F61FVYqY` (Mulberry Harbours): **6.4 h**, **52 views**
  - `ZCnSldSJzME` (Short — WW2 U-Boats): **3.9 h**, **793 views**
  - `-wX7mzNM4DY` (Dambusters): **2.9 h**, **34 views**
  - `RqYjADxvJy8` (B-29): **1.6 h**, **21 views**
  - `aW1cF9DPcY8` (St Nazaire Raid): **1.4 h**, **22 views**
  - `NoQQqrW2meM` (Short — Mulberry Harbours): **0.5 h**, **86 views**
  - `54sAav3iMQw` (Mark 14 Torpedoes): **0.0 h**, **2 views**

## Import and verification
- Imported via `07_Content-Ops/scripts/field-order-studio-import.ts` into `channels/ww2/05_Analytics/` (`studio_read.json`, `film_hours.json`, `board.json`, `READS.md`).
- Raw DOM dumps and screenshots saved in `~/_desk/J7294` (`overview_lifetime_real.png/.json`, `video_K3N5lNolnPs_since_published.png/.json`, `video_vmGsNriZV4g_since_published.png/.json`, `advanced_content_lifetime.png/.json`).
