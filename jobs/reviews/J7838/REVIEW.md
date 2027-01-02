# J7838 — Independent Check and Film Score: WW2 034 TBF Avenger (`first_cut_v01`)

- **Reviewer:** Gemini (`gemini`, Mac mini), independent non-builder specialist worker (**no Chief authority, no PASS, no merge, no upload, no schedule date, GBP 0**).
- **Builders (excluded from scoring):** Claude Code (`claudecode`, J7837 steps 1–2 and 5–8, WW2 PR #936) and Codex (`codex`, J7837 steps 3–4, framing/captions/workprint).
- **Asset checked:** `NAS studio-live/ww2/02_Video-Projects/034_TBF-Avenger-At-Midway/07_Edit/J7837-first-cut-v01/tbf_first_cut_v01.mp4`
- **Verified SHA-256:** `4f6d26f1fc3ae16cbd59cdc41376cd17613874f8eab18b63a1d9f9ee624c41c6` (exact match to `MIX_RECEIPT_J7837_v01.json`, `SHA256SUMS.json`, and `tbf_first_cut_v01.mp4.sha256`; 85,136,101 bytes; 1920×1080 H.264 `yuv420p`, 25 fps, 19,660 frames, 786.400 s video / 786.389 s AAC 48 kHz stereo audio / 783.780 s `mov_text` subtitles; A/V diff 0.0107 s).
- **Perception boundary (honest statement):** **Tool-only check plus direct still-frame visual inspection; no listening and no moving-video review are claimed.** `chief_relay.py capabilities --agent gemini` is recorded as empty (`""`) for this session. Ben's watch supplies listening and motion review.
- **Blind captions-only reading (before builder judgments):** Conducted first from ONLY the locked title (*TBF Avenger: What It Was Like to Survive Midway*) and the 349-cue SRT extracted directly from `tbf_first_cut_v01.mp4`, independently corroborated by a fresh zero-context blind reader subagent (`43cdcee6`).

---

## Verdict: **HOLD OFF BEN'S WATCH — PARKED FOR ELECTED CHIEF (`codex`) FOR GBP 0 `v02` CAPTION-TEXT FIX**

On the five-check rubric and both must-passes, `tbf_first_cut_v01.mp4` scores **10/10 ready (no 0s, First Look PASS, Loud Enough PASS)** — and the edit, archive framing, diagrams, QR code, and audio levels are solid: 92.75% archive share, max static hold 11.72 s (`S004 P18`), zero asset repeats under 60 s, all 5 function diagrams (`D1`–`D5`) clean with zero clipping/orphaned arrows/cable routing, crisp 360 px QR codes independently decoded from actual encoded master frames in both the early window (`2:53.92–3:07.92`, 14.0 s) and end card (`12:50.66–13:06.40`), and balanced mix loudness (`-15.4 LUFS / -1.4 dBTP`, unused YouTube Audio Library bed).

However, direct comparison of the extracted captions against locked `NARRATION_v06.txt` and visual inspection of the rendered master frames caught **three viewer-facing Scribe transcription errors burned directly into the video pixels and muxed into the serving SRT** (`prepare_captions_J7837.py` read raw Scribe tokens without fixing proper-noun/punctuation errors):

1. **Pilot's name misspelled 30 times in burned-in captions (and 32 times in the serving/embedded SRT):** Ensign **Bert Earnest** is burned on screen as **`Burt Ernest`** / **`Ernest`** starting at **0:03.30–0:06.42** (`the morning, Ensign Burt Ernest flies a`), `0:30.96`, `0:45.20`, and across 30 burned-in events through `12:12.44–12:15.56` (`Harry Ferrier lived, so did Burt Ernest.`). Inside the **same** film, the top photo labels (`Earnest's Avenger on Midway after the battle`, `Based on Earnest's account`) and all gold quote attributions (`Bert Earnest`) spell his name correctly — creating a glaring on-screen contradiction.
2. **Missing period merging the early subscribe ask into the Midway attack (`3:03.24–3:05.98`, SRT cue 77 / `burn_events[75]`):** Raw Scribe dropped the period after `"screen"`, burning **`screen They found the Japanese fleet a`** directly onto the opening shot of the Japanese fleet (`S022 P53`, Hiryu).
3. **Word typo (`6:16.78–6:19.46`, SRT cue 167 / `burn_events[160]`):** Burns **`the nose, a thin hinge strip on`** instead of locked `"a thin hinged strip"` (directly underneath diagram `D4`'s own `"Thin hinged strip"` label).

Because `render_picture_J7837.py` caches all 100 shot parts individually, fixing these three items in `prepare_captions_J7837.py` re-renders **only the 38 affected shot parts** (keeping 62 shots, all 5 diagrams, all 27 quote cards, all QR overlays, and the passed `tbf_mix_v01.wav` audio mix unchanged) with **zero new narration and GBP 0**. Following the `J7702` (`WW2:033 v02`) and `HOS:128 v07` precedent, `v01` is **held off Ben's watch** (`jobs.py awaits` not set yet) and parked for the elected Chief to order this fast `v02` caption repair (or waive and stage `v01` for Ben's watch with card `WW2:034`, `--airs "2027-01-26 17:00"`, `--due "2027-01-16 20:00"`).

---

## 1. Independent Blind Captions-Only Reading (Title + Embedded SRT Only)

Run before reading `HANDOFF_J7837_v04/v05.md` or `MIX_RECEIPT_J7837_v01.json` (both my own cold read and zero-context blind reader subagent `43cdcee6` agree):

- **Title:** *TBF Avenger: What It Was Like to Survive Midway*
- **Story starts:** **`0:00.08`** (*"June 4th, 1942, just after seven in the morning, Ensign Burt Ernest [Bert Earnest] flies a Grumman TBF Avenger... low over the Pacific at the Japanese fleet."*). No answer given away in the first minute (`answerGivenAway = false`).
- **Main question asked:** **`0:45.2–0:48.1`** (*"How did Burt Ernest [Bert Earnest] get that Avenger home?"*), explicitly restated mid-film at **`8:18.2–8:21.0`** (*"So how did Burt Ernest [Bert Earnest] get that Avenger home?"*).
- **Earlier partial answers vs. full answer:**
  - Partial step 1 (staying airborne after elevator cables cut): `6:15–6:59` (`374.7–419.2 s`, instinctive up-elevator trim). Still over open ocean behind the Japanese fleet with no compass and no landing.
  - Partial step 2 (navigation without compass): `8:22–9:17` (`502.4–556.7 s`, rising sun + Kure + Midway smoke). Final hurdle remains (`9:18`: *"Now came the last problem, the landing"*, one wheel retracted, two wave-offs).
  - **Fully answered:** **`10:16–10:26`** (`616.3–626.3 s`, **78.3%–79.6%** of `786.4 s` — *"I said, 'To hell with it,' and brought her in." Ernest brought the Avenger down on one wheel. It held long enough. The aircraft stopped.*), with explicit three-part summary complete at **`10:27–10:42`** (`627.3–642.3 s`, **79.7%–81.6%**). Both exceed the `75%` (`589.8 s`) threshold.
- **Who is followed:** **Ensign Bert Earnest** (`0:03–12:50`, 9 direct quotes) and **17-year-old Radioman Harry Ferrier** (`0:19–12:16`, 4 direct quotes) — **`all through`** (plus Gunner Jay Manning through his death at `3:43` and aftermath).
- **Blind viewer keep-watching mark (`second`):** **`8.5/10`** (strongest spot `9:48–10:58`: one-wheel touchdown into *"no formation left to pull out of"*; first mild sag `2:31–3:05`: crew-station recap running into the early subscribe ask before combat begins — already recorded in `v02` VO, so no new narration; monitor 7-day retention around `2:54` per `SUBSCRIBERS_2027-01-02.md`).

---

## 2. Independent Tool & Visual Checks

| Check | Result | Independent Evidence (`gemini`) |
|---|---|---|
| NAS hashes (`SHA256SUMS.json`) | **PASS** | All 5 NAS files re-hashed: `tbf_first_cut_v01.mp4` `4f6d26f1…41c6` (85,136,101 B), `tbf_bed_v01.wav` `41af8b09…e01c`, `tbf_mix_v01.wav` `6d9047d1…6307`, `ww2_034_en-GB_J7837_v01.srt` `15872dcb…ec1f`, `MIX_RECEIPT_J7837_v01.json` `a2526927…b9ec` — 5/5 exact matches. |
| Container & full decode | **PASS** | `ffprobe`: 1920×1080 H.264 `yuv420p` 25 fps, 19,660 frames exact, 786.400 s video / 786.389 s AAC 48 kHz stereo / 349 `mov_text` cues (`eng`). `ffmpeg -v error -xerror -f null -`: exit `0`, 0 errors. |
| Mix loudness (`sfx_kit.py mix`) | **PASS** | **`Mix level PASS: -15.4 LUFS, true peak -1.4 dBTP`** (inside `-16.0` to `-13.0` LUFS and `≤ -1.0` dBTP). |
| Audio stems, chapters & fade (tool-only) | **PASS** | Independent `ebur128`: Master MP4 `-15.4 LUFS / -1.4 dBTP / LRA 4.0`; Mix WAV `-15.4 / -1.8 / 4.0`; Ducked bed WAV `-33.1 / -13.2 / 10.5` (`18.1 LU` under normalized VO); Raw VO WAV `-20.1 / -4.0 / 4.3`. Chapter balance: Ch0 `-15.7`, Ch1 `-15.0`, Ch2 `-15.8`, Ch3 `-15.2 LUFS` (max spread `0.8 LU`). Cold-open bed (`0–3 s`): `-50.3 dB` mean / `-33.2 dB` max. Ending fade (`783.5–786.38 s`): `-32.6` → `-34.9` → `-44.3 dB` mean over smooth picture fade (`71.02` → `33.59` → `0.30` mean luma on final frame `786.36 s`). Bed *Maestro Tlakaelel — Jesse Gallagher* (`"No attribution is required."`) has 0 prior WW2 uses. No separate SFX hits required by WW2 rules (per Chief routing ruling). |
| Phone QR code (master frames) | **PASS** | Independently extracted frames from `tbf_first_cut_v01.mp4` and decoded via Apple Vision (`VNDetectBarcodesRequest`): **all 4 early frames** (`174.5`, `180.0`, `184.5`, `187.5 s`) and **all 4 end-card frames** (`772.0`, `779.0`, `783.8`, `785.2 s`) decode cleanly to `https://www.youtube.com/@FieldOrderHistory?sub_confirmation=1` (`bbox x=0.052, y=0.121, w=0.151, h=0.269`, bottom-left 360 px square clear of captions); `173.5 s` and `188.5 s` return `NONE` (exact 14.0 s early window `173.92–187.92 s`). |
| Labels & timeline metrics | **PASS** | `ww2/scripts/label_check.py TIMELINE_J7837_v03.json`: `PASS: 100 labels`. Independent slot audit: 92.75% archive (`715.46 s` archive photos + `11.63 s` F2 film; `43.57 s` diagrams; `13.26 s` end screen), longest non-end-card hold `11.72 s` (`S004 P18 ≤ 12 s`), `S081+S082 P18` = `10.14 s`, `S095+S096 P18` = `9.02 s`, `END_018` = `13.26 s` (+ 2.48 s fade), 0 repeats `< 60 s`, 0 diagrams in first 60 s, 0 consecutive diagrams, 0 excluded assets (`P27`, `F1`, `F3`–`F7`). |
| `polish_gate.py --no-jitter` | **PASS (visually verified)** | 0 archive near-black, low-detail, or noise fails. All 47 `split panel` hits are expected caption/label bars (`y=0.843/0.906`), portrait mattes (`P01`/`P12`), diagrams, and `END_018`. Sole non-split hit (`S066 D5`, `mean 28.71 / p95 26.0`) is the dark-navy schematic background (`#101820`), visually verified clean and legible. |
| Visual inspection (all 100 slots + full-res) | **PASS on imagery / FAIL on burned caption text** | All 100 slot midpoints inspected on 4 contact sheets + full-res checks on frame 0 (`1920×1080` & `168×94`), all 5 diagrams (`D1`–`D5`), both `F2` film windows (`S064`, `S089`), `S015`, `S030`, `S074`, `S092`, `S093`, QR frames, quote cards, and end card. Imagery, framing, diagrams (no cable routing on `D3`/`D4`, no clipped text or orphaned arrows), and `168×94` First Look are clean. **Only defect:** burned-in & serving caption typos below. *(Non-blocking polish note: on bright carrier/sky shots `S054 P25`, `S077 P21`, `S091 P44`, the gold `"Bert Earnest"`/`"Harry Ferrier"` quote attribution sits directly on bright grey without a dark pill.)* |
| Captions (`embedded` vs `external` vs `NARRATION_v06.txt`) | **FAIL (3 exact text bugs)** | Embedded = external (`349/349` cues, 0 diffs, 0 timing overlaps, max 50 chars/line); all 27 quote cards match `NARRATION_v06.txt` verbatim. **Defects:** (1) `Burt`/`Ernest` instead of `Bert`/`Earnest` in 30 burned-in events & 32 SRT cues; (2) missing period in `screen They found the Japanese fleet a` (`183.24–185.98 s`, cue 77 / `burn_events[75]`); (3) `thin hinge strip` instead of `thin hinged strip` (`376.78–379.46 s`, cue 167 / `burn_events[160]`). |

---

## 3. Film Score (10 / 10, no 0s) & Both Must-Passes

- **Opening (`2/2`):** `storyStarts = 0.0`, `answerGivenAway = false`. Drops straight into 4 June 1942 over the Pacific with Earnest, Manning, and Ferrier; poses the main question at `0:45.2–0:48.1` without revealing the answer.
- **Question held (`2/2`):** `questionAsked = true`, `answeredAt = 626 s` (`10:26`, `79.6%` of `786.4 s`; landing `10:16–10:26`, explicit three-part summary `10:27–10:42` / `81.6%`, corroborated by blind captions-only reader `43cdcee6`).
- **Someone to follow (`2/2`):** `followed = "all through"` (Ensign Bert Earnest and 17-year-old Radioman Harry Ferrier).
- **Planted and paid off (`2/2`):** Four concrete threads ($2 bill on runway → billfold years later; torpedo drop mystery → confirmed gone; four B-26s taking off → two wrecked on Midway runway; six Avengers / Fieberling / Midway photo → no formation left, Fieberling lost, 70-hole Midway photo).
- **Pictures (`2/2` rubric):** `longestPicture = 11.72 s` (`S004 P18 ≤ 12 s`).
- **Must-pass 1 — First look (`PASS`):** `subjectSeen = 0.0`, `subjectNamed = 0.0`. Verified on extracted frame 1 (`0:00.04`) at 1920×1080 and 168×94: full-bleed Grumman TBF-1 Avenger (`P21`) unmistakable at phone size, top bar `"Grumman TBF-1 Avenger, March 1942"` from `0:00.0`, spoken at `0:06.48–0:08.5`.
- **Must-pass 2 — Loud enough (`PASS`):** `loudness = -15.4` (`sfx_kit.py mix`: `-15.4 LUFS, -1.4 dBTP`).
- **Packaging (`4/4`):** Locked 48-char title (`2/2`) + Chief-picked J7805 Candidate A (`HOW DID IT RETURN?`, `034_J7805_A_v01.jpg`, NHHC `80-G-11637`, spare B `GET HOME ALIVE`) verified at 168×94 in `PHONE_COMPARISON.jpg` (`2/2`).

---

## 4. Exact Bounded `v02` Fixes (Zero New Narration, GBP 0)

1. **Patch `07_Edit/prepare_captions_J7837.py` word normalization before chunking (zero change to Scribe timestamps or narration audio):**
   - Replace token `Burt` → `Bert` (5 occurrences) and `Ernest` / `Ernest's` / `Ernest,` / `Ernest.` / `"Ernest` → `Earnest` / `Earnest's` / `Earnest,` / `Earnest.` / `"Earnest` (32 occurrences across 30 burned-in events & 32 SRT cues).
   - Add missing period on the subscribe-insert ending token `screen` at `~183.24 s` → `screen.` so cue 77 splits cleanly between `"screen."` and `"They found the Japanese fleet a"`.
   - Fix `hinge` at `~377.7 s` (`cue 167`) → `hinged` (`"a thin hinged strip"`).
2. **Re-run `prepare_captions_J7837.py` and resumable `render_picture_J7837.py`:** Only the **38 affected cached shot parts** (`[1, 4, 6, 8, 12, 13, 16, 19, 21, 22, 36, 37, 38, 41, 43, 46, 47, 49, 50, 51, 52, 53, 56, 63, 66, 70, 71, 75, 77, 78, 79, 87, 89, 91, 92, 93, 94, 95]`) re-encode; the other 62 shot parts, all 5 diagrams, all 27 quote cards, and all QR overlays remain unchanged.
3. **Remux `tbf_first_cut_v02.mp4`** with the already-passed unchanged `tbf_mix_v01.wav` (`6d9047d1`, `-15.4 LUFS / -1.4 dBTP`) and corrected `ww2_034_en-GB_J7837_v02.srt`, then spot-check `0:04.2`, `3:04.5`, `6:18.0`, and `12:14.0` plus `sfx_kit.py mix` / QR decode before setting `jobs.py awaits` (`WW2:034`, `--airs "2027-01-26 17:00"`, `--due "2027-01-16 20:00"`).

## For Elected Chief (`codex`)

- `05_Analytics/scorecard/film_scores.json` row `WW2:034` (`cut: v01`) is added in this PR (`scripts/film_score.py` verified).
- **Recommended action:** Merge this review PR (and WW2 PR #936 as appropriate), order the fast GBP 0 `v02` caption-only repair above (zero new narration), run a spot re-check on the fixed frames + SRT, then place `v02` on Ben's watch (`jobs.py awaits`, card `WW2:034`, `--airs "2027-01-26 17:00"`, `--due "2027-01-16 20:00"`).
- **Alternative (Chief's call):** If Chief elects to waive the burned-in/SRT `Burt Ernest` spelling and missing period, `tbf_first_cut_v01.mp4` (`4f6d26f1`) already passes the 10/10 rubric, both must-passes, and QR decode, and can be staged for Ben's watch directly.
