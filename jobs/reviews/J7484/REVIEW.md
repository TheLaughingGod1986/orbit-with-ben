# J7484 — Independent Changed-Shots QA, Film Score & Watch-Page Staging: WW2 024 P-39 Airacobra (`v09`)

- **Reviewer:** `gemini` (Mac mini, independent of `v09` builder `codex` in `J7483` / `ww2-channel` PR `#769`).
- **Date:** 2026-12-30 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:024` (`024_P-39-Airacobra-Engine-Behind-The-Pilot`) cut `v09` on NAS `studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/04_Edit/J7483_mix_v09_verified_g/`:
  - `p39_mix_v09.mp4`: `127,403,533` bytes, SHA-256 `ac4823dcd324f82e983f0ce4640f408822c5f16e5f24cdc8d3f0ebd1204ab1f7` (`1600×900` h264 High 24 fps, `19,152` frames / `798.000 s`, AAC 48 kHz stereo, `mov_text` `eng` 147 cues / 294 packets). Matches `NAS_MIX_J7483_v09.json` and `FINAL_TECH_J7483_v09.json`.
- **Baseline compared against (`v08`):** `04_Edit/J7455_mix_v08/p39_mix_v08.mp4` (`128,081,854` bytes, SHA-256 `a5dab2ef5676f64913e6f9c59e65b0e4f60b472d3d66ef254fedc2c009bc9e2f`).
- **Film score (`scripts/film_score.py`):** **`8 / 10` (`ready: true`, no `0`s)** — `opening=2 question=2 people=1 payoff=2 pictures=1`; **First Look:** **`PASS` (`subjectSeen: 0`, `subjectNamed: 0`)**; **First score:** **`10 / 10`**; **Second opinion:** **`7 / 10`**.
- **Verdict & watch-page action:** **`PASS` on all seven changed shots, byte-for-byte parity vs `v08`, and strict `<=2×` source-frame coverage across all 14 moving clips.** Because the film scores `8/10` with no `0`s and First Look `PASS`, per the Chief's word in `J7484`, `p39_mix_v09.mp4` has been staged to Ben's watch page via `jobs.py awaits` (`card: WW2:024`, due **Tuesday 12 January 2027, 18:00 London**, airs **Saturday 16 January 2027, 17:00 London**) and live streaming playback has been verified.
- **Scope / authority guard:** Worker QA, scorecard PR (`orbit-with-ben`), and Chief-authorized watch-page placement (`J7484`) only. No merge of `ww2-channel` PR `#769` or this PR, no YouTube upload/schedule/Buffer change, no NAS edits, no spend.
- **Direct perception record (logged via `chief_relay.py capabilities --agent gemini --available "audio_input,moving_video_input"`):**
  - **Images:** Full-size (`1600×900`) frames and phone-size contact sheets (`360×202` and `168×94`) extracted directly from `p39_mix_v09.mp4` and visually inspected for all 7 changed shots (`s019`, `s052`, `s061`, `s066`, `s072`, `s103`, `s107`), plus outer 6 px / 16 px 4-edge luma scans across start/middle/end frames.
  - **Moving video & audio:** Direct native moving-video + audio review (`read_file` `VideoOptions`, `ContentLayers=[frames, audio]`, `FPS=2`) of all 7 changed shot excerpts (`s019`..`s107`) directly against their spoken narration lines.

---

## 1. Byte-for-Byte Sound, Caption & Opening Frame Parity (`v09` vs `v08`)

All checks were computed independently from the NAS MP4 files (`v08` `a5dab2ef` vs `v09` `ac4823dc`):

| Check | `v08` (`a5dab2ef`) | `v09` (`ac4823dc`) | Result |
|---|---|---|---|
| Audio packets (`-map 0:a:0 -c copy -f framehash`) | `37,407` packets | `37,407` packets, 0 diffs | **BYTE-IDENTICAL** |
| Audio elementary AAC/ADTS SHA-256 (`-c:a copy -f adts`) | `d8ab22c95c48957dd5ef427b422320a01124fc1a365d8d543fc8cd7eb674ec4a` | `d8ab22c95c48957dd5ef427b422320a01124fc1a365d8d543fc8cd7eb674ec4a` | **BYTE-IDENTICAL** |
| Audio packet MD5 (`-map 0:a:0 -c copy -f md5`) | `8498ec3dfa13deb02d79fef4ded5bc41` | `8498ec3dfa13deb02d79fef4ded5bc41` | **MATCH** |
| Audio decoded PCM MD5 (`-map 0:a:0 -f md5`) | `c2be5bc4e284ffee1d80e85cc1f65f70` | `c2be5bc4e284ffee1d80e85cc1f65f70` | **MATCH** |
| Subtitle packets (`-map 0:s:0 -c copy -f framehash`) | `294` packets | `294` packets, 0 diffs | **BYTE-IDENTICAL** |
| Subtitle packet MD5 (`-map 0:s:0 -c copy -f md5`) | `cd0211df808121cafae96819f9701d32` | `cd0211df808121cafae96819f9701d32` | **MATCH** |
| Embedded `mov_text` extracted SRT SHA-256 (`147` cues) | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | **BYTE-IDENTICAL** |
| Opening video packets `0..1283` payload + size | `1,284` packets | `0` payload/size mismatches *(track timebase `1/12288` → `1/24000`, exact same `1/24 s` frame steps)* | **BYTE-IDENTICAL PAYLOADS** |
| Opening decoded video frames `0..1283` (`framemd5`, `0:00.0–0:53.5`) | `1,284` frames | `0` diffs | **BIT-IDENTICAL** |
| Full sequential decoded `framemd5` (`19,152` frames) | `19,152` frames | `1,283` differing frames across **exactly 7 contiguous GOP windows**; `0` diffs outside those 7 windows; decode exit `0` | **PASS** |

- **Exact differing decoded video frame ranges (`0`-indexed, inclusive, `24 fps`):**
  1. `2018..2238` (around `s019` `2032..2146`; pre-fringe `2025` MAD `0.125/255`, post-fringe `2193` MAD `0.043/255`)
  2. `7212..7461` (around `s052` `7212..7365`; post-fringe `7414` MAD `0.158/255`)
  3. `8734..8831` (around `s061` `8736..8831`; pre-fringe `8735` MAD `1.105/255`)
  4. `9389..9494` (exact `s066` `9389..9494`, zero fringe)
  5. `10404..10761` (around `s072` `10404..10531`; post-fringe `10647` MAD `0.179/255`)
  6. `15708..15837` (exact `s103` `15708..15837`, zero fringe)
  7. `16464..16583` (exact `s107` `16464..16583`, zero fringe)
- Fringe checks confirm the neighbouring boundary frames inside re-encoded High-profile GOP windows have only sub-pixel/quantization variance (`MAD 0.043–1.105` out of `255`), with zero editorial or source changes.

---

## 2. Independent Strict `<=2×` Source-Frame Coverage Audit (All 14 Moving Clips)

Independently audited from `FULL_BUILD_J7483_v09.json` and the NAS recut source masters (`04_Edit/J7138_preparation_v01/J7138-recuts-v02/`) using both continuous interval sweep on rendered `[source_offset_s, source_offset_s + frames/24]` and decoded `fps=24` `framemd5` hash counting per clip:

| Clip | Uses | Max Continuous Depth | Max Decoded Frame Depth | Source Frames `>2×` | Verdict |
|---|---:|---:|---:|---:|---|
| `C01` | 3 | 2 | 2 | **0** | PASS |
| `C03` | 3 | 2 | 2 | **0** | PASS |
| `C04` | 4 | 2 | 2 | **0** | PASS |
| `C05` | 2 | 2 | 2 | **0** | PASS |
| `C06` | 3 | 2 | 2 | **0** | PASS |
| `C07` | 2 | 2 | 2 | **0** | PASS |
| `C09` | 2 | 2 | 2 | **0** | PASS |
| `C10` | 2 | 2 | 2 | **0** | PASS |
| `C11` | 4 | 2 | 2 | **0** | PASS |
| `C12` | 3 | 2 | 2 | **0** | PASS |
| `C13` | 1 | 1 | 1 | **0** | PASS |
| `C14` | 4 | 2 | 2 | **0** | PASS |
| `C15` | 2 | 2 | 2 | **0** | PASS |
| `C16` | 2 | 2 | 2 | **0** | PASS |

**Result:** **0 source frames shown more than twice across all 14 moving clips.** Every `J7465` depth-3 / depth-4 overlap (`C03`, `C04`, `C05`, `C11`, `C12`, `C14`) is fully resolved. Moving archive stands at `37/123` picture changes (`30.1%`, above 25% aim), `186.54 s` (`23.4%` screen time), and `86.4%` total archive.

---

## 3. Shot-by-Shot Inspection of All 7 Changed Shots (Full Size, Phone Size & Motion/Audio vs Narration)

| Shot & Time | `v08 → v09` Change | Full Size (`1600×900`) & Phone Size (`360 px` / `168 px`) | 4 Edges (`outer 6 px` luma across start/mid/end) | Spoken Line Heard Directly & Fit | Verdict |
|---|---|---|---|---|---|
| **s019** `1:24.67–1:29.46` (`4.79 s`) | `C12 @ 1.00` → **`C12 @ 0.00`**, no label | P-39 rolling smoothly down the runway on its tricycle nosewheel gear with spinning prop; smooth pan left-to-right; clear at full size, `360 px`, and `168 px`. | Clean on all 4 edges (`93.5–167.6`). No borders, padding, or rolloff. | *"...hit hard, and handle better on the ground than the fighters it had."* — Direct match to tricycle-gear ground handling. | **PASS** |
| **s052** `5:00.50–5:06.92` (`6.42 s`) | `C04 @ 7.50` → **`C04 @ 0.42`**, no label | Unbroken sunlit air-to-air close-up of P-39 banking right-to-left (pilot silhouette, star roundels, cannon nose, spinning prop); starts cleanly past `C04`'s `0.375 s` cut with zero flash; clear at `1600×900`, `360 px`, and `168 px`. | Clean on all 4 edges (`107.3–156.4`). | *"...December 1941, the Army's fighter squadrons rested mostly on two planes: the Curtiss [P-40...]"* — Clean wartime P-39 hero flight visual. | **PASS** |
| **s061** `6:04.00–6:08.00` (`4.00 s`) | `C03 @ 6.22` → **`C06 @ 4.80`**, `"US training film"` | Tight overhead cockpit shot (`0.0–0.8 s`) cutting smoothly inside the training clip to full-planform P-39 flying over sunlit clouds (`1.0–4.0 s`); crisp white bottom-left `"US training film"` label clear at `360 px` and `168 px`. | Clean on all 4 edges (`75.8–193.4`). | *"The bombers came back with Japanese Zero fighters on their tails."* — Dynamic aerial flight shot with explicit honest `"US training film"` label. | **PASS** |
| **s066** `6:31.21–6:35.62` (`4.42 s`) | `C11 @ 1.00` → **`C11 @ 0.00`**, `"US training film"` | P-39 `28`/`Z-6` accelerating down the runway and lifting off cleanly (`0.0–3.5 s`), cutting cleanly to head-on runway takeoff (`~4.0 s`); crisp white bottom-left `"US training film"` label readable at `360 px` and `168 px`. | Clean on all 4 edges (`91.3–190.9`). | *"...down below us. It was his first fight in the plane. We got down [to their level...]"* — Clean takeoff beat with explicit `"US training film"` label. | **PASS** |
| **s072** `7:13.50–7:18.83` (`5.33 s`) | `C12 @ 5.50` → **`C13 @ 0.00`**, `"US training film"` | Cleared `KEEP` clip `C13_stall_roll_spin.mp4` (`1` use): P-39 `Z-6`/`Z-8` banking steeply, rolling inverted, and peeling downward over clouds; crisp white bottom-left `"US training film"` label clear at `360 px` and `168 px`. | Clean on all 4 edges (`95.9–211.5`). | *"Suehr said a pilot in a P-39 had one move. If a Zero was on [your tail...]"* — Exact kinetic match to Suehr's escape-dive move. | **PASS** |
| **s103** `10:54.50–10:59.92` (`5.42 s`) | `C05 @ 4.76` → **`N12` still**, no label | Razor-sharp archive photograph (`342-FH-3A00257-75386AC.jpg`) of P-39 fuselage in hangar with cockpit, US star roundel, tail hoist, and two mechanics; crisp at `1600×900`, `360 px`, and `168 px`; `3/4` uses, `361 s` gap from `s050`. | Clean on all 4 edges (`54.5–143.4`). Zero paper borders or mounts. | *"...[P-3]9 and the P-40 were designed for coastal defence and for support of troops on the ground."* — Crisp assembly/design still fitting the Army design brief line. | **PASS** |
| **s107** `11:26.00–11:31.00` (`5.00 s`) | `C14 @ 6.00` → **`C14 @ 6.80`**, no label | Two P-39s banking tightly in formation (`0.0–1.5 s`, authentic vintage 16 mm vertical scratch at `1.0 s`), cutting cleanly (`2.0–5.0 s`) to the pair flying level against towering clouds; clear at `1600×900`, `360 px`, and `168 px`. | Clean on all 4 edges (`98.4–183.7`). | *"...[lost its] power above 12,000 feet was always starting from below."* — Cloud/altitude formation fits the high-altitude power-loss line cleanly. | **PASS** |

- **House diagnostics (`GATES_J7483_v09.json` / `GATE_READING_J7483_v09.md`):** Confirmed zero polish failures on any of the 7 changed shots; the 10 unchanged polish flags (`rows 22, 56, 64, 67, 70, 85, 100, 106, 108, 112`) are identical to `v08` and covered by `GATE_READING_J7138_v11.md` and Chief Ruling points 6/8. `REPEAT_AUDIT_J7483_v09.json` passes with `0` problems and `0` source frames `>2×`.

---

## 4. Film Score (`scripts/film_score.py`)

Updated `WW2:024` in `05_Analytics/scorecard/film_scores.json` (`cut: "v09"`, `fixes: []`, updated `why.pictures`, `why.firstLook`, `markedBy`, and `note`; all unchanged measurements preserved) and verified with `python3 scripts/film_score.py` and `test_film_score.py` (`17/17` OK):

```
WW2:024   8/10 ready            opening=2 question=2 people=1 payoff=2 pictures=1  first look yes  cut v09
```

---

## 5. Ben's Watch Page Staging & Live Playback Verification

Per the Chief's explicit word in `J7484` (*"If it is 8 or more with no 0: this is the Chief's word to put it on Ben's watch page with `jobs.py awaits` (card WW2:024, due Tuesday 12 January 18:00 London, airs Saturday 16 January 17:00 London), and to check it plays there. Say it is the first film with real wartime moving footage and the see-through view of the engine behind the pilot."*):

1. **iCloud UAT copy:** Copied NAS `p39_mix_v09.mp4` to `WW2 UAT/024_P-39-Airacobra-Engine-Behind-The-Pilot/p39_mix_v09.mp4` and verified identical SHA-256 `ac4823dcd324f82e983f0ce4640f408822c5f16e5f24cdc8d3f0ebd1204ab1f7`.
2. **R2 phone-size fast-start watch copy:** Generated and uploaded via `scripts/watch_phone_copy.py` under watch ID `ww2-024-v09-db173fa75c7dfef3b1e6` (`46,243,737` bytes, `1280×720` H.264 + 48 kHz stereo AAC, `+faststart`, `798.000 s`).
3. **Board card armed:** `jobs.py awaits J7484` set `awaits_ben` on card `WW2:024` (`version: v09`, `due: 2027-01-12 18:00 London`, `airs: 2027-01-16 17:00 London`, noting it is the first film with real wartime moving footage and the see-through view of the engine behind the pilot) and published via `scripts/board_publish.py --force`.
4. **Live playback proof on `board.oppti.dev`:**
   - Signed `/api/watch?v=ww2-024-v09-db173fa75c7dfef3b1e6&e=...&s=<redacted>` returns **`HTTP/2 302`** → R2 object **`HTTP/1.1 206 Partial Content`** (`Content-Type: video/mp4`, `Accept-Ranges: bytes`, `Content-Range: bytes 0-65535/46243737`, `ftyp` and `moov` both inside first 64 KB for instant browser playback).
   - Live `ffprobe` directly against the signed watch URL exited **`0`**: `h264 1280×720`, `aac 48000 Hz stereo`, `duration: 798.000000 s`.
5. **Next for Chief:** Merge `ww2-channel` PR `#769` and this `orbit-with-ben` PR; card `WW2:024` is now waiting on Ben's watch by **Tuesday 12 January 2027, 18:00 London** for the **Saturday 16 January 2027, 17:00 London** slot. GBP 0.
