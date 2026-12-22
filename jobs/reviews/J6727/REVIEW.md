# J6727 — History of Science Finished Unaired Shorts Inventory (Social-Only)

**Date:** 2026-12-22
**Agent:** `macbook`
**Policy basis:** Ben, 22 Dec 2026 (`AGENTS.md`, `STUDIO_PLAYBOOK.md` §12, commit `8511022d68`): History of Science Shorts are paused on YouTube and go to social only (Instagram, Facebook, TikTok via HOS Buffer/Meta), one a day at most at 11:30 London, each linking the full film on YouTube after that long is public. No new uploads performed here; zero spend.

## 1. Channel State Verified (`05_Analytics/hos/snapshots/2026-12-22.json`)

- **Total HOS videos on `@HistoryOfScienceYT` (`UCXp7HkBIl1LgaznXuZHJyRg`):** 87
  - **10 Public longs:** `001` (`_C92tIJCk8A`), `002` (`AL_-qlWko_g`), `003` (`frP_YrNShsU`), `004` (`GHZDsiH7L7A`), `005` (`wwcjcFfC-5M`), `006` (`VbPubYd6Fbs`), `007` (`ETynHpIYLeY`), `008` (`YqCWYlv_LCY`), `009` (`wiyfRnsTfTY`), `099` compilation (`uAomPaOBrM8`).
  - **47 Public Shorts** (most recent: `WRbU25M0joY` *What Is a Leyden Jar?*, 15 Dec 2026).
  - **30 Private Shorts** (`publishAt: null` on all 30 — **0 Shorts scheduled on YouTube today**).
- **Buffer ledger (`00_Brand/Channel-Setup/social/hos/BUFFER_POSTS.json`):** No active scheduled HOS Buffer posts after `WRbU25M0joY` (15 Dec 2026).

---

## 2. All Finished, Ben-OK'd HOS Shorts That Never Aired (4 Total)

Every Ben UAT approval across `jobs/queue.json`, `jobs/archive/queue_2026-{10,11,12}.json`, `history-of-science/00_Brand/Channel-Setup/audits/shorts_open_library/library.json`, `05_Analytics/hos/snapshots/2026-12-22.json`, and NAS `/Volumes/data/studio-live/History Of Science/02_Video-Projects/*/10_Shorts` was audited. Exactly **4** finished, Ben-OK'd HOS Shorts never aired on YouTube or social and represent ideas that never went public:

| # | YouTube ID (Private, `publishAt: null`) | Film / Cut | Title | Ben OK | NAS File & Verified SHA-256 | Parent Long & Public Status | Ready Now? | Proposed Social-Only Slot (11:30 London) |
|---|---|---|---|---|---|---|---|---|
| 1 | `sY0PSQFxjp8` | HOS 007 `s06` `v05` | What Is Variolation? | `HOS-J2230.3` / `J2957` (`2026-11-16T09:09:58Z`, HOS #180 `6912169020`) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/007_The-First-Vaccine/10_Shorts/J2230/hos_007_variolation_v05.mp4`<br>`c7ae95379e11a355916f2087ffb04efe81bf458069195b729ee280786b1ebbc2` (`14,728,037` B) | `ETynHpIYLeY` (*How Was the First Vaccine Made? (And Why It's Named After a Cow)*) — **PUBLIC** (`2026-11-12`) | **YES** (proposed in `SOCIAL_ONLY.json`) | **Thu 24 Dec 2026 11:30 London** (`2026-12-24T11:30:00Z`) |
| 2 | `jkUZpyO71lU` | HOS 007 `s07` `v06` | How Was Smallpox Eradicated? | `HOS-J2230.4` / `J2958` (`2026-11-16T11:11:11Z`, HOS #180 `6914782767`) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/007_The-First-Vaccine/10_Shorts/J2230/hos_007_eradication_v06.mp4`<br>`33696b704872db9586f067d6c1b0573e118f19496936c5335e1be664926e935f` (`14,583,462` B) | `ETynHpIYLeY` (*How Was the First Vaccine Made? (And Why It's Named After a Cow)*) — **PUBLIC** (`2026-11-12`) | **YES** (proposed in `SOCIAL_ONLY.json`) | **Fri 25 Dec 2026 11:30 London** (`2026-12-25T11:30:00Z`) |
| 3 | `mpK3D6S7WLk` | HOS 010 Short A `v01` (`J3512` / `J3611`) | What Killed the Dinosaurs? | `HOS:ASK:J2933.1` / `J3505` (`2026-11-16T11:10Z`) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/010_Alvarez-Clay-Line-Dinosaurs/10_Shorts/J2172/short_A/hos_010_short_A_v01.mp4`<br>`ea29e26487d6631416449c9adf712f51b1b9508db06b7b6c29edc4236970fe59` (`12,952,218` B) | HOS `010` (*What Killed the Dinosaurs Was Hidden in a Line of Clay*) — **NOT PUBLIC** (not uploaded yet; `status.json` air target `2027-02-04`) | **NO** (waits for HOS 010 long to go Public; not added to `SOCIAL_ONLY.json`) | Conditional: **11:30 London the day after HOS 010 long is Public** (e.g. `2027-02-05T11:30:00Z` if long airs Thu 4 Feb 2027 18:00 London) |
| 4 | `sMPlMuxK3YU` | HOS 010 Short C `v01` (`J3511` / `J3610`) | Are Birds Really Dinosaurs? | `HOS:ASK:J2933.2` / `J3505` (`2026-11-16T09:33Z`) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/010_Alvarez-Clay-Line-Dinosaurs/10_Shorts/J2172/short_C/hos_010_short_C_v01.mp4`<br>`698db62789e1e6884ae15797dc51083c39bbc0ee3c0cc1ecf83f92e2e87a0359` (`13,612,892` B) | HOS `010` (*What Killed the Dinosaurs Was Hidden in a Line of Clay*) — **NOT PUBLIC** (not uploaded yet; `status.json` air target `2027-02-04`) | **NO** (waits for HOS 010 long to go Public; not added to `SOCIAL_ONLY.json`) | Conditional: **11:30 London the day after Short A** (e.g. `2027-02-06T11:30:00Z` if long airs Thu 4 Feb 2027 18:00 London) |

---

## 3. Chief Review Notes on the Two Ready Shorts (`sY0PSQFxjp8`, `jkUZpyO71lU`)

1. **No technical or QA defects:** Both `hos_007_variolation_v05.mp4` and `hos_007_eradication_v06.mp4` passed all ship gates and passed the full reconciled `J3128` `music_gate` (`verdict: "PASS"`, `max_similarity: 0.5122`, 0 fails, 0 warns; `00_Brand/Channel-Setup/audits/qa_sweeps/j3128_music_reconciled/hos/hos_007_{variolation_v05,eradication_v06}_music_gate_j3128.json`).
2. **Why they never aired on YouTube (Rule 36 context):** Both were uploaded Private with full Studio setup (`ETynHpIYLeY` Related video, `en-GB` captions, `madeForKids: false`, `alteredContent: true`, frame-0 cover) and later unscheduled solely under the YouTube Shorts-feed rule 36 / R2 vaccine stop (`J3122` on 19 Nov for `jkUZpyO71lU`; `J3125`/`J3707` on 25 Nov for `sY0PSQFxjp8`, when its 3 scheduled Buffer posts were also cancelled before due date). Neither ever aired on YouTube or social, and neither idea went public (HOS 007's only public Shorts are Jenner `cLKDiYP55J8` and Vacca/Jesty `xgx2lYHhYZM`). Because YouTube Shorts are now paused and these go to **social only** (linking `ETynHpIYLeY`), the YouTube Shorts-feed gate does not apply; the Chief confirms at merge whether to run both on social.
3. **Accidental duplicate excluded:** `wkyGOKepjeQ` (*What Is Variolation?*, accidental second upload in `J2957`) stays Private, unscheduled, and unlisted.
4. **Proposed dates (`2026-12-24T11:30:00Z` and `2026-12-25T11:30:00Z`):** Both are 11:30 London (GMT = UTC in December), at most one per day, strictly after `ETynHpIYLeY` (Public 12 Nov), inside Buffer's 7-day window, and give the Chief time to merge without risking a past timestamp before the 07:05Z daily check. (Chief may move them earlier to 23–24 Dec if merging before 23 Dec 07:05Z.)
5. **SHA-256 verification added to `social/hos/UPLOADS.json`:** Both `sY0PSQFxjp8` and `jkUZpyO71lU` previously lacked a `sha256` field in `UPLOADS.json`. This PR adds the verified NAS hashes so `buffer-mirror.ts check --channel hos` validates exact file integrity via `validateShortSource`.
6. **Optional board housekeeping after merge:** `05_Analytics/kanban/video_overrides.json` currently lists `HOS:OK:J2957` and `HOS:OK:J2958` under `retired` (from YouTube rule 36); left untouched in this PR for the Chief to update if desired on merge.

## 4. Hold Confirmation for `J3610` and `J3611` (HOS 010 Dinosaur Shorts)

- **`J3610` (`sMPlMuxK3YU`) and `J3611` (`mpK3D6S7WLk`) MUST NOT schedule on YouTube.** Both already have Chief's 22 Dec Shorts-pause note on the queue and Private/unscheduled YouTube uploads with all private-only Studio finishing verified (`HOS PR #783`, `HOS PR #784`).
- Neither is added to `social/hos/SOCIAL_ONLY.json` yet because HOS 010's long film has no YouTube upload ID and is not public (`buffer-mirror` enforces the long-first rule and requires `long` in `UPLOADS.json`).
- Once HOS 010 long is uploaded and confirmed Public, set `long` on `mpK3D6S7WLk` and `sMPlMuxK3YU` in `00_Brand/Channel-Setup/social/hos/UPLOADS.json` and add one-per-day 11:30 London rows in `00_Brand/Channel-Setup/social/hos/SOCIAL_ONLY.json`.

---

## 5. Excluded Items Audited (Not Listed)

- **25 of 30 Private YouTube Shorts:** Superseded versions or upload duplicates of ideas that already went public (`Q06JznmpgyE`→`WFg4FpyoEkE`, `G0IcPkqhDCg`→`zNcWUK-9SzU`, `fgsR8yAHr5s`→`el30-mHiH-0`, `Sq_lV89VMUs`→`l8bxm9L3zl8`, `4WUs0beKn0A`→`xgx2lYHhYZM`, `-I_GHK-GcFs`→`cLKDiYP55J8`, `1-BZaFIMwYU`→`-3L6HzJ_d_4`, `-sa2t7dAtCk`→`xzKoHg0E0_U`, `PlihWC5uA2E`→`xHnIi9GqOsM`, `vEg_tLIm0Co`→`AMSriTQ-lcQ`, `5n7xFQRBUvI`→`BW_CFAX-mxc`, `mTY67qet7cM`/`KIWJRl0dzjw`→`PFj6172YU4Q`, `Pp5LmjsduI4`/`K0TQHg4XCHY`/`JI2ewIT1KSM`→`qW2OsD4mujc`, `x_3L_IdYgEc`/`6btaax7wp2E`→`Wvjd8g0CpzE`, `JyRjM-9Yc8g`/`DdggTdAzk84`→`pWySvZsneZg`, `1lszTrYRp-8`/`VZsUxmzGyyE`→`Rl2uZ-KOTl8`, `CUu8k38iAMc`→`zI_eD3vFWmE`, `kzDiVk4603s`→`nFQRWmpulTQ`, `93fPUG-hW0A`→`qOZgess30h0`). Never list an idea that already went public.
- **1 accidental duplicate:** `wkyGOKepjeQ` (duplicate upload of `sY0PSQFxjp8`).
- **NAS Shorts that were NEVER Ben-OK'd (excluded):**
  - `005`: `J3137/hos_005_s08_capillaries_v02.mp4` — failed open-gate and excluded in `J3137`; capillaries idea already public (`Wvjd8g0CpzE`).
  - `007`: `J4390/v03/hos_007_s06_james_phipps_v03.mp4` — shelved in `J4390` before Short PASS / Ben watch.
  - `009`: `J4292/v01/hos_009_s04_newtons_cannon_v01.mp4` — superseded by Halley's Comet `v02` (`FZTj5Pt8ae4`, public 11 Dec); never Ben-OK'd.
  - `009`: `J4773/v01/hos_009_s06_universal_gravity_v01.mp4` — `J4773` cancelled before selection lock / Ben watch.
  - `STANDALONE_SHORTS_TEST_2026-10` `s5_penzias_pigeons`, `s6_fleming_mould`, `s7_priestley_mint`, `s8_hales_blood` — Oct 2026 still-image standalone drafts; never Ben-OK'd, never uploaded to YouTube, and `s5`/`s6`/`s8` have no parent long (`s7` Priestley's mint already public as `ChbsigHD5_o`).
- **Upcoming HOS longs (`011`, `013`, `128`, `136`, `137`):** Scripts and/or VO exist; zero assembled or Ben-OK'd Short MP4s on NAS.
