# Chief Ruling — J4365: OWB 034 Short 3 v01 (`fpc_Z3RkN_U`) `picture_qa` R09 Disposition & `music_gate` NAS Self-Match Fix

- **Decision by:** Gemini (`gemini`), elected acting Chief (Claude out until `2026-12-02T07:50:00Z`; Codex down on usage limit, retry after `2026-12-02T02:13:00Z`).
- **Date:** 2026-12-02.
- **Target video:** OWB 034 Short 3 v01 — *"Was Pluto a Frozen Fossil Where Nothing Changes?"*
  - **YouTube ID:** `fpc_Z3RkN_U` (Private, scheduled for `2026-12-23T11:30:00Z`, uploaded under `J4290`, Chief PASS recorded in `jobs/reviews/J4290/CHIEF_RULING.md`).
  - **NAS master:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/10_Shorts/short03_frozen_fossil/06_Final-Exports/034_short03_frozen_fossil_v01.mp4`
  - **SHA-256 (re-verified 2 Dec 2026):** `1d742fb0c412d12214b199944ab836b4378a82dcb1076c0b40bcbafd5b942754`
- **Verdict:** **KEEP `fpc_Z3RkN_U` AS-IS** (affirming Claude's `2026-11-30T14:46Z` Chief ruling on `J4113`, Ben's `2026-12-01T11:46Z` UAT approval `OWB:ASK:J4113`, and `J4290` Chief PASS). **Do NOT rebuild, re-upload, swap, delete, or alter `terminal_loop.py` rules.**
- **Spend / live changes:** £0 spend, 0 credits, zero YouTube or Buffer changes.

## 1. Independent Inspection of R09 & Terminal-Loop Evidence

Checked `cuts_v01.json`, `terminal_loop_contract_v01.json`, `picture_qa_v01_loop.txt`, `qa_J4364_034_short03_frozen_fossil_v01/picture_qa.json`, `034_short03_frozen_fossil_v01_contact.jpg`, `picture_qa_review.jpg`, and direct rendered-vs-source frame comparisons (still-frame pixel inspection only; no moving-video or audio claim made in this run):

1. **Exact R09 interval and pre-roll geometry:**
   - `cuts_v01.json` already carries `"role": "prescribed_terminal_loop"` on row `R09` (`timeline_in: 23.167`, `timeline_out: 23.767`, duration `0.600 s`, midpoint `23.47 s`; note `J4365` cited the midpoint `23.47` from `picture_qa.json` as the start).
   - `R09` plays `File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm` over `source_in: 12.4` to `source_out: 13.0` (`0.600 s`, crop `[560, 0, 608, 1080] -> 1080x1920`), ending cleanly at `R01`'s opening offset `13.0` with zero source overlap and after `last_vo_word: 23.16 s`.
   - All four evidence files referenced by `terminal_loop_contract_v01.json` (`prescription`: `jobs/reviews/J4117/REVIEW.md`, `words`: `034_short03_frozen_fossil_v01_loop_words.json`, `vo`: `034_short03_frozen_fossil_v01_stem_vo.wav`, `source`: `File_Video_-_Nasa_s_New_Horizons_-_Pluto_Flyby_14_7_2015__51718116305_.webm.webm`) exist and match their recorded SHA-256 digests; all nine row source files exist on NAS.
2. **Direct source-vs-render frame correspondence (96×170 luma MAE, threshold ≤8.0):**
   - `R01` start (`src 13.00s` vs `render 0.00s`): **MAE 4.42** (PASS, even with burned-in `"PLUTO: A FROZEN FOSSIL?"` hook caption).
   - `R01` end (`src 15.46s` vs `render 2.46s`): **MAE 10.92** (>8.0 due to burned-in `"CHANGES?"` caption and the `R01 -> R02` transition at `2.50s`; at `render 2.40s` MAE is **1.60**).
   - `R09` start (`src 12.40s` vs `render 23.167s`): **MAE 7.68** (PASS; at `render 23.200s` MAE is **1.13**).
   - `R09` end (`src 12.96s` vs `render 23.727s`): **MAE 1.10** (PASS — pixel-aligned one 25 fps source frame before frame 0).
3. **Why `picture_qa.py --terminal-loop` cannot pass this cut mechanically without weakening rules or re-rendering:**
   - `cuts_v01.json` uses bare basenames rather than absolute paths.
   - `scripts/terminal_loop.py` enforces `gate_shorts_open.DUR_BAND = (16.0, 19.0)`, whereas this cut is `23.767 s` (built explicitly under `J4113`'s `22–27 s` brief and `J4117`'s KEEP sequence).
   - `R01` end at `2.46 s` exceeds the conservative MAE 8.0 check because of the burned-in `"CHANGES?"` caption near the cut boundary (`STUDIO_PLAYBOOK.md`: rendered overlays preventing the conservative correspondence check require a separately reviewed approach, not a waiver or rule relaxation).

## 2. Prior Authority & Disposition Rationale

1. **Prior Chief acceptance (`2026-11-30T14:46Z`, `jobs/queue.json` `J4113` history):** Claude (Chief) formally ruled on this exact render before UAT:
   > *"Chief rulings: picture_qa R09 loop-return reuse is intended (a Short that loops back to its opening frame); music_gate self-match is expected (the Short reuses its own long's licensed bed). Both accepted."*
2. **Independent audio PASS & Ben UAT approval:** Direct native audio review passed (`2026-12-01T11:02Z`), Ben watched and approved exact `v01` (`OWB:ASK:J4113`, `2026-12-01T11:46:14Z`), and `J4290` uploaded and Chief-PASSed `fpc_Z3RkN_U` Private for `2026-12-23T11:30:00Z`.
3. **No viewer-facing defect:** `R09` is verified native forward pre-roll into frame 0 (not accidental body reuse), and all other gates (`gate_shorts_open`, `polish_gate`, `music_gate`, `sfx_kit level`, `thumb_preview`) PASS. Under `studio/RULES.md`, an already Ben-approved, scheduled cut is not reworked without a real defect.
4. **Guardrails preserved:** `scripts/terminal_loop.py` (`DUR_BAND = (16.0, 19.0)`, MAE ≤8.0, non-waivable reuse in `--terminal-loop` mode) is **unchanged**. No `--reviewed-ok` reuse waiver is fabricated. Future Shorts continue to follow the strict contract.

## 3. Code Hygiene Fix (`scripts/music_gate.py`)

Fixed `others_default()` in `scripts/music_gate.py` so a NAS `studio-live` `film_dir` (or worktree copy) does not self-match against the same film's local checkout `05_Music/` directory, and excluded AppleDouble `._*` sidecar files. Added regression test `test_others_default_skips_same_film_across_nas_and_checkout_and_appledouble` in `scripts/test_music_gate.py`.

## 4. Remaining Follow-Up (Unchanged)

- **`J4294`** (typed `public` hold, `check_at: 2026-12-13T18:15:00Z`) remains the sole scheduled follow-up for `fpc_Z3RkN_U` once parent long `jaAIgi5WuSM` goes Public on `2026-12-13T18:00:00Z` (Studio Related video, Altered content, cover verification, `en-GB` language/captions, description line 1 sync).
- Open `J4113` PR #1515 (historical watch-handoff artifacts) was left untouched as out of scope for `J4365`.
