# Packaging Panel Decision — HOS 013 Darwin v02 Upload Package (`J6723`)

- **Date:** 2026-12-22
- **Job:** `J6723` (`macbook-2`; ordinary worker panel synthesis — **the Chief's PASS stands on this `DECISION.md`**; ordinary worker synthesis does not issue Chief PASS, merge PRs, reopen `J6719`, or touch YouTube; £0 spend)
- **Refs:** Parent `J6719` (blocked upload job), HOS PR `#1241` (`codex/J6719-hos013-package`, all 6 CI checks green), `J6319` (Ben OK on `HOS:013` cut `v02`, `2026-12-22T17:40:52Z`), `J6308` & `J6390` (Chief thumbnail rulings, HOS PR `#1218` merged `01fbfcb2`), panel jobs `J6720`, `J6721`, `J6722`, follow-up listing job **`J6732`**
- **Scope constraint (`J6723` brief):** New description review; **preserve the Ben-approved title and J6390 thumbnails**; no upload until Chief PASS on this decision.
- **Package files inspected (NAS `J6719_review_r2`, verified byte-identical to HOS PR `#1241` head `18a187ab`):**
  - `PACKAGE_MANIFEST.json`: `sha256=d3ddad8a7855a726f903f463dc6e351788a7aa4749d240bfb6c0dbb01e0db432`
  - `Descriptions/darwin_long_description_v02.txt`: `sha256=d7cd9e8b448768f54368fb32ff3089af23d79d47cc7970866993454972716c59`
  - `Tags/darwin_long_tags_v02.txt`: `sha256=17664fa001f9ccb35371d4e0b2ce4fe4f854ef3c2da091106d1e704fb1baba7a`
  - Launch Arm A (`hos_013_thumb_A_break_the_seal_v02.jpg`): `sha256=008d49fd3dad0a1bd184f4917776bd8d9c6ad51cc70721b016cfa86960c2c53b`
  - Test & Compare Arm B (`hos_013_thumb_C_dont_open_it_v02.jpg`): `sha256=8a2f60eaf5b46f3a7604c4433d9ab2b4c8f5bd54a9fc153ba6a44ae40842b344`
  - Direct visual inspection (`image_input` via `read_file`): `hos_013_thumbs_v02_preview_AC.jpg` and `hos_013_thumbs_v02_badge_835_168_AC.jpg` (confirming Arm A's wax-sealed envelope and upper-left serif lettering read cleanly at 168×94 with the `8:35` badge corner clear, and Arm A dominates Arm C at phone size). No audio listening or moving-video review was performed or needed for this metadata decision.

## Critiques Weighed & Independence Record

All three panel seats landed on 2026-12-22:

1. **Codex (`codex.md`, `J6720`):** Committed on **HOS `main`** commit `8a045cdbc4cb392fabcf5104404c14e704e75b8b` (`05_Analytics/tests/panels/hos-013-v02-upload-package/codex.md`, `sha256=fb75ddcb71e280445bd399fc6da4acf8826c6af8ce3227cf24478e6e12c7aa2a`; note: committed to the HOS repo rather than `orbit-with-ben`, read verbatim from HOS `8a045cdb`).
   - *Independence note:* `codex` also authored `J6719` / HOS PR `#1241` (`darwin_long_description_v02.txt` and `darwin_long_tags_v02.txt`). `codex.md` is weighed as one voice, while the two non-makers of PR `#1241` (`gemini.md` and `cursor.md`) carry primary independent weight on description and tags. All three critics independently converged on the same description and chapter `1:15` changes anyway.
2. **Gemini (`gemini.md`, `J6721`):** Committed on `orbit-with-ben` `main` `466b19826a` (`sha256=3149e9ce9a271a78ab12fc8bad3566d470afb4765c75c4407ca3879c87349a4f`). Fully independent non-maker of both `J6719` and `J6389`.
3. **Cursor seat covered by Claude Code (`cursor.md`, `J6722`):** Committed on `orbit-with-ben` `main` `4c55c10b7c` (`sha256=438c33303defe60aa074f84c1d971d40beebf0d6fec6b537782313122eb518f6`). Independent non-maker of `J6719`'s description and tags; note `claudecode` built the `J6389` v02 thumbnails (which were independently approved by Codex Chief in `J6390`).
4. **Chief review routing note:** Because `codex` authored `J6719` / HOS PR `#1241`, an independent non-maker Chief (`claude` when available, or delegated `gemini`) should review and pass this `DECISION.md` PR and the follow-up HOS package PR before `J6719` is reopened.

---

## Summary Table

| Item | Codex (`J6720`) | Gemini (`J6721`) | Cursor / Claude Code (`J6722`) | Consensus & Decision |
|---|---|---|---|---|
| **1. Title**<br>`Evolution: The Letter That Forced Darwin to Publish` (51 chars) | **8/10 — KEEP** | **8/10 — KEEP** | **7/10 — Rewrite** (*The Letter That Nearly Stole Darwin's Discovery*) | **KEEP** (`2 of 3` KEEP + hard Ben-approved title lock in `J6723`/`J6319`/`J6390`). |
| **2. Thumbnails at 168×94**<br>Launch Arm A (`BREAK / THE SEAL?`, `v02`) & T&C Arm B (`DON'T / OPEN IT`, `v02`) | **8/10 — KEEP A/C** (logs `20 YEARS HIDDEN` only as a future post-launch hypothesis) | **7/10 — Change copy** (`HIDDEN 20 YEARS` on Arm A art; notes C v02 weaker at 168×94) | **7/10 — Change copy** (`BEATEN TO IT?` on Arm A art) | **KEEP approved J6390 pair for launch** (hard retention constraint in `J6723` + prior independent Chief PASS `J6390`; no single pre-upload rewrite consensus). Log `HIDDEN / 20 YEARS` as top post-launch challenger hypothesis below. |
| **3. Title + thumbnail together** | **8/10 — KEEP** | **7/10 — Change thumb copy** | **6/10 — Change pair** | **KEEP for launch** under `J6723` retention lock; post-launch secrecy-stakes challenger logged below. |
| **4. First 30 seconds / script hook** | **7/10 (script text only)** — flags `"By the end of this film…"` meta-promise; keep approved cut/VO | **N/A (7/10 script text only)** — flags same 0:08–0:18 meta-promise; keep locked VO | **N/A** (not in scope) | **KEEP Ben-approved `hos_013_cut_v02.mp4` and locked VO untouched.** Log Part 01 meta-promise fix as a forward craft lesson for future HOS scripts before lock. |
| **5a. Description first line (opener)** | **7/10 — CHANGE** (sentence 2 spoils what Wallace wrote & is clause-heavy; `evolution` not in sentence 1) | **7/10 — CHANGE** (`evolution` at char 139 & `natural selection` at char 152 sit at/past snippet cutoff; mild spoiler; comma-heavy sentence 2) | **7/10 — CHANGE** (290-char opener puts stakes past the ~150-char search snippet cutoff) | **CHANGE (`3 of 3` unanimous).** Tighten to 2 sentences: put June 1858, Wallace, Charles Darwin, `evolution`, `natural selection`, and stakes inside the first **130 characters**, without spoiling Wallace's essay. |
| **5b. Chapters (`1:15` label & others)** | **7/10 — CHANGE `1:15`** (`Darwin's birds without labels`; keep rest) | **7/10 — CHANGE `1:15`** (`Darwin's unlabelled Galápagos finches`) and `2:50` (`1 of 3` only) | **7/10 — CHANGE `1:15`** (`The finches Darwin got wrong`; keep rest) | **CHANGE `1:15` only (`3 of 3` unanimous):** `1:15 Darwin's unlabelled Galápagos finches`. **KEEP** `0:00`, `2:50`, `4:33`, `6:03`, `7:27` and exact `cut_v02` timestamps (`2:50` change was `1 of 3`). |
| **6. Tags & other description blocks** | Keep 8 tags, Watch Next, question, Sources, credits, disclosure, hashtags | Keep structure; optional extra tags + clean stale VO timestamps in manifest `note` | Keep tags, Watch Next, Sources, credits, disclosure, hashtags | **KEEP** 8 tags (`rules.ts` `TAGS_MAX = 8`; adding tags would trigger a `tags.count` warning) and all remaining description blocks verbatim. Clean stale VO chapter timestamps in `PACKAGE_MANIFEST.json`'s `note` during `J6732`. |

---

## Detailed Decisions (`keep` / `change`) With Exact Text

### 1. Title — **KEEP**

```text
Evolution: The Letter That Forced Darwin to Publish
```

- `51` characters (under the 60-char soft cap), starts with primary neighbour term `evolution`, approved by Ben (`J6319`), passed in `J6308`/`J6390`, and scored `8/10 KEEP` by `2 of 3` critics (`codex.md`, `gemini.md`). Preserved verbatim.

### 2. Thumbnails & `THUMB_LEDGER.json` — **KEEP for launch (no pre-upload `thumb` build)**

- **Arm A (launch / default):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails/Selected/hos_013_thumb_A_break_the_seal_v02.jpg` (`sha256=008d49fd3dad0a1bd184f4917776bd8d9c6ad51cc70721b016cfa86960c2c53b`, `BREAK / THE SEAL?`)
- **Arm B (Test & Compare B):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails/Selected/hos_013_thumb_C_dont_open_it_v02.jpg` (`sha256=8a2f60eaf5b46f3a7604c4433d9ab2b4c8f5bd54a9fc153ba6a44ae40842b344`, `DON'T / OPEN IT`)
- **Why no new `thumb` job before upload:**
  1. Both `J6723` (*"new description review, approved title and J6390 thumbnails retained ... Preserve Ben-approved title and J6390 thumbnails"*) and `J6390` (independent Codex Chief PASS on both `v02` masters and all 9/9 NAS hashes, HOS PR `#1218` merged `01fbfcb2`) lock this exact two-arm launch pair.
  2. `codex.md` scored Arm A `8/10` (`KEEP`) and explicitly noted its copy idea is a post-launch hypothesis only, not permission to reopen the approved A/C test.
- **`THUMB_LEDGER.json`:** No row is added in `J6723` because HOS 013 has no YouTube video ID yet. Per `AGENTS.md` and `J6390`, the row for A `v02` (maker `claudecode`) vs C `v02` (maker `claudecode`) is logged in `05_Analytics/tests/THUMB_LEDGER.json` when `J6719` actually uploads and arms the Test & Compare in Studio.
- **Post-launch challenger hypothesis logged for Chief:** All three critics independently noted that `BREAK THE SEAL?` echoes `"The Letter"` without naming the 20-year secrecy / priority threat; Codex (`20 YEARS HIDDEN`) and Gemini (`HIDDEN 20 YEARS`, cream `HIDDEN` / gold `20 YEARS`) converged on the same 3-word secrecy hook over the approved Arm A wax-sealed envelope plate. If the approved A `v02` vs C `v02` launch test finishes or underperforms on CTR, **`HIDDEN / 20 YEARS`** (0-credit text recomposition on the approved Arm A plate, cream `HIDDEN`, gold `20 YEARS`) is the top challenger to queue as a `thumb` job for Codex. *(If the elected Chief explicitly elects to override the `J6723` retention constraint before launch, Chief may queue that `thumb` build directly.)*

### 3. Approved Cut (`v02`) and Locked VO (`v03a`) — **KEEP**

- Keep `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Master-Cut/cut_v02/hos_013_cut_v02.mp4` (`sha256=64eaed393789f0b49eafd63ffef52e13f3d1da64d73605b0b6b07aa828d67201`) and locked VO `hos_013_vo_v03a` completely unchanged.
- **Forward craft lesson (future HOS scripts before lock only):** Both critics who inspected `darwin_script_master_v02.md` (`codex.md` and `gemini.md`) flagged `"By the end of this film, you'll know how a few unlabelled birds, eight years of barnacles, and one letter…"` as a textbook meta-promise that burns ~10 seconds before naming Wallace's letter. On future HOS long scripts before lock, state the concrete inciting turn directly instead of listing a syllabus of what the viewer will learn.

### 4. Description — **CHANGE (`3 of 3` unanimous on opener + chapter `1:15`)**

- **Why:**
  1. **Opener (`3 of 3` agree):** In `darwin_long_description_v02.txt`, `evolution` starts at character 139 and `natural selection` at character 152 (at or beyond YouTube's ~140–150-character search snippet cutoff), the 20-year stakes fall after the cutoff, sentence 2 spoils what Wallace wrote (`"independently reached the same idea"`), and sentence 2 is comma-heavy.
  2. **Exact new opener verification:**
     - Sentence 1 (`130` chars): `In June 1858, a letter from Alfred Russel Wallace put Charles Darwin's unpublished work on evolution by natural selection at risk.` — puts the dated scene, Wallace, Darwin, all three `neighbours.phrases` (`charles darwin`, `evolution`, `natural selection`), and the stakes inside **130 characters** without spoiling what Wallace wrote.
     - Sentence 2 (`108` chars): `After about twenty years of private work, the question of who would get the credit was suddenly on the line.` — keeps `"about twenty years"` (`FACT_NOTES_v02.md` row #2: 1838→1858) and priority/credit framing (`GEMINI_FACT_CHECK.md`; row #20 `DCP-LETT-2285` `"forestalled"` / `"all my originality... will be smashed"`), with no unsourced place names (`Kent` remains omitted) and no publishing-race misframing.
  3. **Chapter `1:15` (`3 of 3` agree):** All three critics flagged `1:15 Darwin's Galápagos finches (unlabelled by island)` as a parenthetical/production-note label. `1:15 Darwin's unlabelled Galápagos finches` (Gemini's exact rewrite) removes the brackets, reads cleanly as a story beat, preserves the searchable phrase `Darwin's Galápagos finches`, and stays faithful to `FACT_NOTES_v02.md` row #4 and `GEMINI_FACT_CHECK.md` (unlike `"forgot to label"`).
  4. **All other chapters & blocks (`2 of 3` KEEP):** Keep `0:00`, `2:50 The engine and the barnacles` (only `1 of 3` asked to rename `2:50`), `4:33`, `6:03`, `7:27` with exact floored `cut_v02` timestamps, and keep `Watch next:`, comment question, 6 `Sources:` lines, `Image credits:`, AI/facts disclosure, and 3 hashtags verbatim from `v02`.

- **Exact full new description text (for `Descriptions/darwin_long_description_v03.txt` or updated HOS PR `#1241`):**

```text
In June 1858, a letter from Alfred Russel Wallace put Charles Darwin's unpublished work on evolution by natural selection at risk. After about twenty years of private work, the question of who would get the credit was suddenly on the line.

Watch next:
The Willow Tree That Was Made of Air — https://youtu.be/VbPubYd6Fbs
How Was the First Vaccine Made? (And Why It's Named After a Cow) — https://youtu.be/ETynHpIYLeY

Chapters
0:00 The twenty-year secret
1:15 Darwin's unlabelled Galápagos finches
2:50 The engine and the barnacles
4:33 Wallace's fever letter
6:03 The night nobody noticed
7:27 The missing piece

Would you have published early, or waited until you had more evidence?

Sources:
Charles Darwin (1837–1838; 1845; 1958 edition), Notebooks B and D, Journal of Researches and Autobiography — the tree, finches, natural selection, essay and barnacles.
Charles Darwin (1844–1858), letters to Emma Darwin, Hooker and Lyell, Darwin Correspondence Project — publication instructions for his 1844 essay and the arrival of Wallace's letter.
Charles Darwin and Alfred Russel Wallace (1858), On the Tendency of Species to form Varieties; Thomas Bell (1859), Linnean Society presidential address — the joint reading and its reception.
Charles Darwin (1859; 1869), On the Origin of Species; Alfred Russel Wallace (1853; 1869; 1889; 1905), A Narrative of Travels on the Amazon and Rio Negro, The Malay Archipelago, Darwinism and My Life — publication, travels, the fever insight and Wallace's account of the reading.
Fleeming Jenkin (1867), review of The Origin of Species — the blending-inheritance objection.
Gregor Mendel (1866), Versuche über Pflanzen-Hybriden — inherited traits in pea plants.

Image credits:
Public-domain archive scans and portraits via Wikimedia Commons: Darwin's notebook tree (Cambridge University Library), Gould's finches, period title pages and Mendel's paper; portraits of Darwin, Wallace, Gould, Malthus, Emma Darwin, Lyell, Hooker, Jenkin, Mendel and Spencer. Full collection and file provenance is retained in the production records.

Pictures: AI-generated 3D scenes, with public-domain archive images credited above. Facts: claims are checked against primary sources, including those listed above.

#Evolution #CharlesDarwin #HistoryOfScience
```

### 5. Tags & Manifest Hygiene — **KEEP tags; clean stale manifest note**

- **Tags (`Tags/darwin_long_tags_v02.txt`):** **KEEP** all 8 existing tags verbatim (`evolution`, `natural selection`, `charles darwin`, `alfred russel wallace`, `origin of species`, `galapagos finches`, `history of science`, `theory of evolution`). HOS `07_Content-Ops/src/lib/hos-contract/rules.ts` enforces `TAGS_MIN = 5`, `TAGS_MAX = 8`; adding tags beyond 8 would trigger a `tags.count` lint warning.
- **`PACKAGE_MANIFEST.json` `note` hygiene (in `J6732`):** Remove the stale VO-only chapter timestamps sentence (`Chapters timed to hos_013_vo_v03a (0:00, 1:15, 2:51, 4:36, 6:06, 7:28).`) so `note` records only the authoritative floored `cut_v02` chapter starts (`0, 75.12, 170.92, 273.52, 363.16, 447.66 s`).

---

## Not Adopted (Minority / Out of Scope), for the Record

- **Title rewrites** (`The Letter That Nearly Stole Darwin's Discovery`, `Darwin's 20-Year Secret and the Letter That Exposed It`): `1 of 3` only (`cursor.md`) and outside the `J6723` Ben-approved title retention lock.
- **Pre-upload thumbnail rebuilds** (`BEATEN TO IT?`, `HIDDEN 20 YEARS`, `20 YEARS HIDDEN`, biological seal/finch remint): outside the `J6723` J6390 retention lock; `HIDDEN / 20 YEARS` logged above as the top post-launch challenger hypothesis.
- **Chapter `2:50` rename** (`Natural selection and eight years of barnacles`): `1 of 3` only (`gemini.md`).
- **Extra tags beyond 8** (`darwin and wallace`, `how did darwin discover evolution`): `1 of 3` only (`gemini.md`) and would trip HOS `rules.ts` `TAGS_MAX = 8`.

---

## Follow-Up Sequence & `J6719` Hold

- **Queued listing follow-up job:** **`J6732`** (`--kind listing`, `--repo hos`, `--film 013`, `--stage upload`, `--needs mini`, `--after J6723`, £0 spend). Precondition: waits for independent non-maker Chief PASS & merge of this `macbook/J6723` `DECISION.md` PR first, then applies the exact new description text above (and manifest `note` cleanup), runs `check_all.sh 013`, `lint:package --film 013`, and `youtube:package --dry-run`, and opens/updates the HOS PR for non-maker Chief merge.
- **No Studio job queued now:** `J6719` already holds the upload/schedule task (`Private`, `2026-12-31T18:00:00.000Z`) and remains blocked (not reopened by `macbook-2`).
- **Release sequence:**
  1. Independent non-maker Chief reviews and merges this `macbook/J6723` PR (Chief PASS on `DECISION.md`).
  2. `J6732` applies the exact description + `1:15` chapter update and manifest `note` cleanup, passes all HOS checks and `youtube:package --dry-run`, and submits the updated HOS PR.
  3. Independent non-maker Chief merges the HOS package PR and reopens `J6719` to execute the Private upload + `2026-12-31T18:00:00.000Z` schedule and arm the approved J6390 A `v02` vs C `v02` Test & Compare (adding its row to `THUMB_LEDGER.json` at arming).
