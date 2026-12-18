# J5735 — Chief Ruling: HOS 011 Four Newly Accepted Starts Video Prep (OWB PR #1960)

**Date:** 2026-12-18 (UTC)
**Elected acting Chief:** `gemini` (`Claude -> Codex -> Gemini -> Grok`; Claude out until `2026-12-18T04:41:00Z`, Codex down until retry `2026-12-18T02:15:11Z` / Dec 21 usage limit; confirmed via `chief_relay.py status`)
**Claim:** OWB thread #2029 `#7827210472`
**Producer:** `claudecode` (`OWB PR #1960`, branch `claudecode/j5735-video-prep`, exact checked head `adac327094de57789124a6dbbceb1ef97c01b7d9`, opened 13 Dec 2026)
**Separation of duties:** `gemini` had zero authorship in `J5718` (`HOS PR #1055`, produced by `claudecode`, accepted by `codex` in `jobs/reviews/J5718/STILL_DECISIONS.json`) or `J5735` (`OWB PR #1960`, produced by `claudecode`).

---

## Verdict: PREP ACCEPTED · PR #1960 NOT MERGED · LIVE FLOW COMMISSION HELD

1. **Technical preparation for `P3:10a`, `P4:07a`, `P4:07b`, and `P5:09a` is ACCEPTED** and bound in `jobs/reviews/J5735/INPUT_CHECKS.json`.
2. **OWB PR #1960 (`adac3270`) is NOT MERGED.** It remains a draft PR and commits six hardcoded local home-path literals in `jobs/reviews/J5735/evidence/derive_hashes_crops.py` (lines 13–14) and `jobs/reviews/J5735/evidence/mkmanifest.py` (lines 2, 7, 8, 9), violating the public-repository privacy rule. Leaving draft PR #1960 unmerged and superseding it with this clean Chief decision record matches the `J5719` (`PR #1949`) → `J5722` (`PR #1950`) precedent.
3. **No live Flow video commission, Create click, credit reservation, or spend is authorised today (`0` credits, `£0`).** This ruling grants no picture-stage PASS, assembly release, upload, scheduling, or Ben UAT approval.

---

## Independent Verification (18 Dec 2026)

All four newly accepted `J5718` start PNGs on NAS (`04_Generated-Clips/J5718_corrected_starts_v02/`) were independently re-hashed, cropped in memory (`PIL Image.crop((8, 1, 1368, 766)) -> 1360x765`, exact `16:9`, zero resize/padding/stretch, originals untouched), and directly visually inspected via `read_file`:

| Row | NAS PNG (`1376x768`) SHA-256 | Derived `1360x765` Crop SHA-256 | v02 Window (s) | Min Native Frames (24 fps) | Camera | Prompt SHA-256 | Visual Check (`read_file`) |
|---|---|---|---|---|---|---|---|
| `P3:10a` | `c50b5c4d55b8...` | `323ef6a6a232...` | `263.97–271.88` (`[0, 7.91]`) | `190` | `pan-right` | `ff208abdb031...` | PASS — ship cabin table, leather mail pouch, blank cream journals, brass inkwell/quill/compass, Atlantic porthole; zero text/marks; clear of crop edges |
| `P4:07a` | `2c558b3b6bb7...` | `f605dfadeb40...` | `333.90–339.25` (`[0, 5.35]`) | `129` | `pan-right` | `1132368f0448...` | PASS — mahogany desk, leather-bound volumes, ribbon-tied blank testimony packet, blank broadsheets, quill/vials/magnifier; zero text/spiral binding; clear of crop edges |
| `P4:07b` | `d90586a1d980...` | `bf0014c3204b...` | `339.25–342.44` (`[0, 3.19]`) | `77` | `pull-back` | `0a9d9d1f8d4d...` | PASS — wooden gavel & sounding block, empty leather drawstring purse, blank bills, brass inkstand/quill; zero text/marks; clear of crop edges |
| `P5:09a` | `1291d63baf9b...` | `7d6135463ae2...` | `451.80–458.50` (`[0, 6.70]`) | `161` | `push-in` | `53c5f4089add...` | PASS — modern white/grey anaesthesia workstation, purple/yellow vaporisers, 3-tube flowmeter with exactly 1 float per tube + green/blue/white knobs; zero text/screens/Victorian brass; clear of crop edges |

Additional independent checks (all PASS):
- **Manifest & brief hashes:** `ROW_MANIFEST_v02_7e21ac2.json` SHA-256 `fa1d4a7fb9d599071f546526628d8baf2ccbb319f71b578d57e094709e9bc680` reproduced byte-for-byte; all 4 `J5718` `BRIEFS_v01.json` hashes match 4/4; all 4 v02 timeline windows and durations match 4/4.
- **Prompt hygiene:** All 4 proposed prompts in `INPUT_CHECKS.json` remove internal job references (`J5662`, etc.), avoid forbidden phrases (`same DNA`, `lab DNA`), preserve all v02 defect removals, and follow the `J5722` continuity/camera template.
- **Ceiling accounting:** `20` credits (`J5722`/`J5724` spent) + `20` credits (this batch at `5` cr/row, `1` take each, no retake) + `310` credits (remaining 24 rows' v02 caps including `P4:09a` option B) = `350` all-32 candidate ceiling, `£0` cash.
- **Row-specific dependencies preserved:**
  - `P3:10a` requires at least `190` native frames (`7.91 s` at `24 fps`) from an 8 s Lite take (`192` observed in `J5724`). Actual native frame count must be read from the generated file; any shortfall returns to the Chief with zero stretch or freeze.
  - `P5:09a` Today-passage alignment remains with `J5678` (re-derived from the same take without stretch; shortfall returns to Chief; no circular wait).
- **Privacy defect confirmed on PR #1960 (`adac3270`):** `derive_hashes_crops.py` (lines 13–14) and `mkmanifest.py` (lines 2, 7, 8, 9) hardcode local home paths. Both files are excluded from this ruling; full verified hashes, windows, and prompts are recorded cleanly in `INPUT_CHECKS.json`.

---

## Why Live Flow Commissioning Is Held Today

1. **Standing HOS 011 Flow coverage gate (`J6224`):** Under `HOS jobs/reviews/J6224/DECISION.md` (`HOS PR #1181` merged `4fa28c69`, `PR #1183` merged `4358ed3f`), disabled v06 keeps `COVERAGE_SOURCES = ()` and `LIVE_AUTHORIZED = False` because no authoritative whole-project Flow activity/completeness proof source has been verified yet. Live Flow execution on HOS 011 stays held pending a qualifying read-only observation commission, independent review, and separate Chief decision (consistent with the `J5743` / `P4:09b` ruling on 17 Dec).
2. **Stale Flow balance read:** `J5735`'s `FLOW_READ_2026-12-13T0722Z.json` (`10,030` credits, `7,624` HOS 013 active reservation caps) is 5 days old and predates `J6191` HOS 013 reservation cleanup. Any future commission must record a fresh locked Flow read.

---

## Mandatory Preconditions for Future Commission

Before a separate elected-Chief commission authorises these four takes (`20` credits total, `£0`):
1. Resolve the `J6224` whole-project Flow activity/completeness proof gate via qualifying observation, independent review, and separate Chief ruling.
2. Perform a fresh read under `SharedFlowAccounting()` writer lock proving Ultra entitlement, live balance, `pending=false`, `liability=0`, sufficient headroom over all active reservations, exact settings (`Veo 3.1 - Lite`, `Video`, `Frames`, `16:9`, `8s`, `720p`, `x1`), and exact displayed price `"Generating will use 5 credits"`.
3. Issue a new reservation ID (never `HOS011_J5722_FOUR_STARTS`, cap `20`), bind the exact original/crop/prompt SHA-256 pins in `jobs/reviews/J5735/INPUT_CHECKS.json`, enforce one attempt per row / exact 5-credit debit / native frame count check (`P3:10a >= 190`), and require independent motion-capable review before any assembly use.

---

## Preserved Holds (Unchanged)

- `OWB PR #1960` (`adac3270`) remains unmerged (superseded by this ruling).
- `J5668` (incomplete), `J5669`, `J5678`, `J4643`, `J4644`, `J6115` permanent STOP, `J6195` held, `J6224` (`COVERAGE_SOURCES = ()`), `J5717`/`J5729`, and Ben's final watch remain unchanged.
- No generation, browser action, NAS write, YouTube/Studio mutation, or spend occurred in this ruling (`£0`, `0` credits).
