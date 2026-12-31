# J7586 — HOS 128 Edison vs Tesla (`7RvT6IZTVcA`) thumbnail ledger registration & dated follow-ups

Gemini covering as specialist Studio worker (31 December 2026). No upload, no Studio test reset or alteration, no title/privacy/schedule change, GBP 0 spend. No film/audio QA claimed.

## 1. Thumbnail ledger registration (`T073`)

- **Ledger file:** `05_Analytics/tests/THUMB_LEDGER.json` -> entry **`T073`** added via `scripts/thumb_ledger.py add` (unique on `origin/main` after merged `T072` for HOS 136 `oTzsw6RhEC8`; zero prior rows for `7RvT6IZTVcA`).
- **Source receipts (HOS PR #1427 merged at `1fe9a66a`):**
  - `02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/11_Upload-Package/STUDIO_READBACK_J7578.json` (`readAt: 2026-12-31T16:18:44Z`)
  - `02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/11_Upload-Package/API_READBACK_J7578.json` (`readAt: 2026-12-31T16:17:24.526Z`)
  - `02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/11_Upload-Package/STUDIO_FINISH_J7578.md`
- **Experiment state:** `experiment_id: 1`, `CREATOR_EXPERIMENT_STATE_INITIALIZED`, `CREATOR_EXPERIMENT_INELIGIBILITY_REASON_TYPE_NOT_PUBLIC`, `arm_count: 2`, `has_thumbnails: true`, `has_titles: false`, `status: "armed"`, `started: null` (planned Public launch `2027-01-07T18:00:00Z`). Live Studio test was **not** reset or altered.
- **Exact arms & verified maker provenance:**
  - **Arm 1 (`a`):** `02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/08_Thumbnail/Selected/hos_128_thumb_A_wasted_as_heat_v01.jpg` (`WASTED AS / HEAT`), SHA-256 `c0bdc655fe0e2e7e6362fadc9fb0855bb53d624b900b082c0cafd2e9a857ac8a`.
  - **Arm 2 (`b`):** `02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/08_Thumbnail/Selected/hos_128_thumb_C_high_voltage_v01.jpg` (`HIGH / VOLTAGE`), SHA-256 `f51c21ea1e5ff29a4f6c22ae69a29fe899a947b561fd54d60bd4485bbc8b684e`.
  - **Maker provenance verified from primary receipts (not guessed):** Both Arm 1 (A) and Arm 2 (C) were minted and composed end-to-end by **`gemini`** in **`J6864`** (23 Dec 2026, HOS PR #1262 commit `50e9d8f7`; Flow Nano Banana 2.1 `16:9 x1 High` at 0 credits + Pillow composition; confirmed in `08_Thumbnail/THUMBS_INDEX_v01.json` `"maker": "gemini"`, `08_Thumbnail/FLOW_MINT_LOG_J6864_v01.json`, `08_Thumbnail/README.md`, non-maker phone check `05_Analytics/tests/panels/hos-128-edison-tesla-thumbs/claudecode.md` (`J6873`), and `08_Thumbnail/CHIEF_PICK_v01.md` (`J6874`, commit `ee1934ba`)). Both NAS master files were re-hashed (`shasum -a 256`) and match byte-for-byte. No subsequent thumbnail versions exist in HOS git history. Same-maker concept test (`gemini` vs `gemini`).
  - **Chief pick:** `claude` (Chief, 23 Dec 2026, `J6874`, `08_Thumbnail/CHIEF_PICK_v01.md`): Launch A, test C as two-way thumbnail test; B not used.
- **`thumb_ledger.py verdict` output (clean exit 0):**
```text
ben: won 0 of 0 decided tests (0%), 1 draws
claudecode: won 0 of 0 decided tests (0%), 1 draws
codex: won 0 of 0 decided tests (0%), 18 draws
cursor: won 0 of 0 decided tests (0%), 8 draws
gemini: won 0 of 0 decided tests (0%), 22 draws
house: won 0 of 0 decided tests (0%), 44 draws
unknown: won 0 of 0 decided tests (0%), 8 draws
8 test(s) still running
CALL: no default yet (needs 4+ decided tests and 75% wins); keep testing every new design as B
```

## 2. Deduplicated dated follow-ups

Verified zero pre-existing start-confirmation or 14-day result-readback jobs for HOS 128 / `7RvT6IZTVcA` in `jobs/queue.json`. Kept existing post-Public pinned-comment job **`J7579`** and existing 48-hour rival check **`J7037`** completely unchanged.

Note: `J7587` and `J7588` were queued right before PR #2487 merged `T072`; their bodies explicitly key on video ID `7RvT6IZTVcA` (provisional `T072` or merged ledger ID), and their typed holds explicitly bind to **`T073`**.

| Job | Purpose | Hold type | `check_at` (UTC) | Notes |
|---|---|---|---|---|
| **J7587** | `T073` post-public start confirmation (`7RvT6IZTVcA`) | `public` | `2027-01-07T18:10:00Z` | Confirm `7RvT6IZTVcA` Public & exp 1 `STARTED`; set `T073.started` via `thumb_ledger.py start T073` from observed evidence only; anchor `J7588` to observed start |
| **J7588** | `T073` 14-day thumbnail test result readback (`7RvT6IZTVcA`) | `test` | `2027-01-21T18:10:00Z` | Provisional; adjust from actual observed start in `J7587`; record via `thumb_ledger.py result T073` + `verdict`; never infer completion from date |
| **J7579** | Post and pin approved comment on `7RvT6IZTVcA` | existing (`after: J7578`) | `2027-01-07T18:10:00Z` | Unchanged |
| **J7037** | HOS 128 rival check | `date` (`release: auto`) | `2027-01-05T08:10:00Z` | Unchanged |

## 3. Next (for elected Chief — `J7578` final release decision)

1. Review and merge this OWB PR (`05_Analytics/tests/THUMB_LEDGER.json` row **`T073`** + `jobs/reviews/J7586/`) and the companion HOS cross-reference PR.
2. Make final Chief `releasePass` decision on HOS 128 (`7RvT6IZTVcA`, `releasePass` remains `false` in HOS `UPLOADS.json`) and close `J7578` / `J7586`.
