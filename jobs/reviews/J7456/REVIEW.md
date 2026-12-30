# J7456 — Independent Changed-Shots QA & Film Score Recheck: WW2 024 P-39 Airacobra (`v08`)

- **Reviewer:** `gemini` (Mac mini, independent of cut builder `claudecode` in `J7455` / `ww2-channel` PR `#766`).
- **Date:** 2026-12-30 UTC · **Spend:** GBP 0.
- **Candidate reviewed:** `WW2:024` (`024_P-39-Airacobra-Engine-Behind-The-Pilot`) cut `v08` on NAS `studio-live/ww2/02_Video-Projects/024_P-39-Airacobra-Engine-Behind-The-Pilot/04_Edit/J7455_mix_v08/`:
  - `p39_mix_v08.mp4`: `128,081,854` bytes, SHA-256 `a5dab2ef5676f64913e6f9c59e65b0e4f60b472d3d66ef254fedc2c009bc9e2f` (`1600×900` h264 24 fps, `19,152` frames / `798.000 s`, AAC 48 kHz stereo, `mov_text` `eng` 147 cues). Matches NAS `SHA256SUMS`.
  - `new.srt`: `15,893` bytes, SHA-256 `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381`. Matches NAS `SHA256SUMS`.
- **Baseline compared against (`v07`):** `04_Edit/J7138_mix_v07/p39_mix_v07.mp4` (`131,426,243` bytes, SHA-256 `98e9e6e2ff7d64b237c6e5dee3b959a11a946fae93e41b360ecf949516525cbd`) and `new.srt` (`2709f370...8381`).
- **Film score (`scripts/film_score.py`):** **`8 / 10` (`ready: true`, no `0`s)**; **First Look:** **`PASS` (`subjectSeen: 0`, `subjectNamed: 0`)**; **First score:** **`10 / 10`**; **Second opinion:** **`7 / 10`**.
- **Verdict recommendation for elected Chief:** **`KEEP` — merge `ww2-channel` PR `#766` and this PR, and place `WW2:024` `v08` on Ben's watch by Tuesday 12 January (planned slot: Saturday 16 January, 17:00 London).**
  - All four `J7455` Chief-ordered picture faults are fixed and verified at full size (`1600×900`), phone size (`360×203` & `168×95`), and all four edges.
  - Audio and captions are proven **byte-for-byte identical** to `v07` (`98e9e6e2`).
  - Only the 8 listed shots (`14, 17, 40, 53, 63, 90, 100, 119`) changed; all `17,881` other frames (including the entire First Look `0:00.0–0:53.5`) are bit-identical to `v07`.
- **Scope / authority guard:** Worker QA & scorecard PR only (`orbit-with-ben`). No Chief PASS, no merge, no Ben-watch arming, no upload/schedule/Buffer change, no NAS edits, no spend.
- **Direct perception record:**
  - **Images:** Full-size (`1600×900`), `360×203` phone-size, and `168×95` thumbnail-size frames extracted directly from `p39_mix_v08.mp4` and visually inspected for all 8 changed shots (`s014`, `s017`, `s040`, `s053`, `s063` start/mid/end, `s090`, `s100`, `s119`) plus frame 0 (`s001` at `360 px`) and 4× zoomed right-edge strips (`s014`, `s040`, `s063`).
  - **Moving video:** Direct native video inspection (`read_file` `VideoOptions`, 2 fps) of all three changed moving-clip shots (`s040` `5.5 s`, `s063` `6.0 s`, `s090` `5.0 s`); `moving_video_input` logged via `chief_relay.py capabilities`.
  - **Audio:** Not re-listened to in `J7456` — proven byte-for-byte identical (ADTS elementary stream, packet MD5, and decoded PCM MD5) to `v07` (`98e9e6e2`), which passed 100% direct ear listening (`00:00–13:18`) and the `J7417` listening checklist in `jobs/reviews/J7139/REVIEW.md`.

---

## 1. Byte-for-Byte Sound, Caption & Video Frame Parity (`v08` vs `v07`)

| Check | `v07` (`98e9e6e2`) | `v08` (`a5dab2ef`) | Result |
|---|---|---|---|
| Audio elementary AAC/ADTS (`-c:a copy -f adts`) | `19,638,196` B, SHA-256 `d8ab22c95c48957dd5ef427b422320a01124fc1a365d8d543fc8cd7eb674ec4a` | `19,638,196` B, SHA-256 `d8ab22c95c48957dd5ef427b422320a01124fc1a365d8d543fc8cd7eb674ec4a` | **BYTE-IDENTICAL** |
| Audio packet MD5 (`-map 0:a:0 -c copy -f md5`) | `8498ec3dfa13deb02d79fef4ded5bc41` | `8498ec3dfa13deb02d79fef4ded5bc41` | **MATCH** |
| Audio decoded PCM MD5 (`-map 0:a:0 -f md5`) | `c2be5bc4e284ffee1d80e85cc1f65f70` | `c2be5bc4e284ffee1d80e85cc1f65f70` | **MATCH** |
| Subtitle packet MD5 (`-map 0:s:0 -c copy -f md5`) | `cd0211df808121cafae96819f9701d32` | `cd0211df808121cafae96819f9701d32` | **MATCH** |
| Embedded `mov_text` extracted SRT SHA-256 | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | **BYTE-IDENTICAL** |
| External NAS `new.srt` SHA-256 (`15,893` B) | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | `2709f37073eb0b33554531363785342ad253a0d3c65caa3909aed39b8f3c8381` | **BYTE-IDENTICAL** |
| Decoded video `framemd5` (`19,152` frames total) | — | **`1,271` differing frames across exactly 8 contiguous ranges**; `17,881` frames (`0..1283` etc.) 100% bit-identical | **PASS** |

- **Exact differing decoded video frame ranges (`0`-indexed, `24 fps`):**
  1. `1284..1447` (`53.500–60.333 s`, Shot 14 `54.583–60.333 s`)
  2. `1757..1922` (`73.208–80.125 s`, Shot 17 `74.417–80.000 s`)
  3. `5520..5651` (`230.000–235.500 s`, Shot 40 `230.000–235.500 s`)
  4. `7352..7461` (`306.333–310.917 s`, Shot 53 `306.917–310.917 s`)
  5. `8977..9143` (`374.042–381.000 s`, Shot 63 `375.000–381.000 s`)
  6. `13614..13755` (`567.250–573.167 s`, Shot 90 `568.208–573.167 s`)
  7. `15021..15263` (`625.875–636.000 s`, Shot 100 `626.833–636.000 s`)
  8. `18297..18443` (`762.375–768.500 s`, Shot 119 `763.500–768.500 s`)
- *Pre-cut GOP verification:* Samples taken inside the ~0.6–1.2 s leading into edited cuts (`53.75 s`, `73.50 s`, `567.50 s`) measure pixel `MAD = 0.000–0.148` out of `255` (normal x264 GOP lookahead quantization only; visually identical to `v07`). Zero unintended shots changed.

---

## 2. Shot-by-Shot Inspection of All 8 Changed Shots

| Shot & Time | Change (`v07 → v08`) | Full Size (`1600×900`) & Phone Size (`360 px` / `168 px`) | All 4 Edges (`outer 16 px` luma) | Narration Line (`new.srt`) & Fit | Verdict |
|---|---|---|---|---|---|
| **s014** `0:54.58–1:00.33` (`5.75 s`) | `N3` right crop tightened by 26 src px (`[2750,707,4174,1508]`); `"New Guinea, 1943"` | Crisp cockpit close-up of P-39N `42-18802`; clean bottom-left white label; reads cleanly at `360 px` and `168 px`. | **Clean on all 4 edges.** v07's 19 px white right paper edge (`206`) is 100% gone: right `89.1..87.6` (verified 4× zoom), top `181.0..177.6`, bottom `86.0..86.7`, left `158.4..157.6`. | *"Three years later, an American pilot flew it in New Guinea. Years afterwards he said, 'I thought it was a beautiful airplane...'"* — Exact match. | **PASS** |
| **s017** `1:14.42–1:20.00` (`5.58 s`) | `C10 @ 0.2 s` (soft pilot) → Still `N12` (P-39 hangar assembly), `"March 1937"` bottom left | Sharp P-39 side view with cockpit, US star roundel, tail hoist and two mechanics; crisp white `"March 1937"` card; clear at `360 px` & `168 px`. | **Clean on all 4 edges.** Top `54.6..50.5`, bottom `143.4..142.0`, left `114.8..115.6`, right `71.4..71.9`. Zero border/mount. | *"In March 1937 the Army Air Corps asked for a new fighter."* — Meets J7455 #4 (*"clear aircraft picture"*); carries date only without mislabelling as prototype/Buffalo (see Note 3). | **PASS** |
| **s040** `3:50.00–3:55.50` (`5.50 s`) | `C10 @ 0.0 s` cropped `1584:891:0:4` (16 px off right); `"US training film"` | Same training clip (pilot on wing beside open car door), smooth 24 fps motion (`s040_clip.mp4`), crisp white bottom-left `"US training film"`; soft source but readable at `360 px`. | **Clean on all 4 edges.** v07's dark right film-edge rolloff (`132 → 91`) is 100% gone: right `131.2..133.1` (verified 4× zoom), top `180.0..180.8`, bottom `77.8..81.0`, left `171.9..173.3`. | *"was one of the worst parts they found. Their report said that for a fast plane it was imperative to enclose the supercharger inside the airplane."* — Labelled training footage in Langley passage (unchanged placement from v07). | **PASS** |
| **s053** `5:06.92–5:10.92` (`4.00 s`) | `C01 @ 0 s` (blank fuselage + gold top box) → Still `3` (`42-18802` + crew), white `"Port Moresby, 1943"` bottom left | Razor-sharp full P-39N `42-18802` profile with ground crew; gold top box gone, standard white bottom-left `"Port Moresby, 1943"`; reads cleanly at `360 px` & `168 px`. | **Clean on all 4 edges.** Top `169.5..170.9`, bottom `104.6..105.1`, left `103.4..95.8` (natural foliage/tree edge), right `109.3..108.1`. Zero border/mount. | *"the Army's fighter squadrons rested mostly on two planes: the Curtiss P-40, and Woods's P-39. Which brings us to the pilot from New Guinea."* — Leads cleanly into Dick Suehr (`3+N3` total uses = `4`, min gap `158.7 s`). | **PASS** |
| **s063** `6:15.00–6:21.00` (`6.00 s`) | `C01 @ 0 s` (blank fuselage + gold top box) → `C01 @ 9.0–15.0 s` (cannon nose), white `"US training film"` bottom left | Unmistakable P-39 nose, spinning prop and 37 mm cannon through hub (`s063_clip.mp4`, smooth pan with parked P-39s in background); gold box gone, standard white bottom-left `"US training film"`; clear at `360 px` & `168 px`. | **Clean top/bottom/left; mild ~6–8 px soft right film-gate shading** (`127.3 → 106.9`, same source edge present in unchanged frame 0 `s001`, invisible at `360 px`; see Note 2). | *"went into the sea off Salamaua. Its pilot, First Lieutenant Willis Bench, and his whole crew were killed. At 10:40, just as the Zeros were breaking off,"* — Labelled US training clip per Ruling 3; `C01` stretch depth `<= 2`, `>5:00` after opening. | **PASS** |
| **s090** `9:28.21–9:33.17` (`4.96 s`) | `C06 @ 2 s` (3rd overlap) → `C10 @ 0.4 s` cropped, white `"US training film"` bottom left | Cropped `C10` (pilot on parked P-39 wing beside open car door, `s090_clip.mp4`); honest white bottom-left `"US training film"`; soft/blurry source, recognizable at `360 px`. | **Clean on all 4 edges.** Top `180.2..181.0`, bottom `78.2..81.7`, left `171.8..173.1`, right `131.2..133.1`. | *"On the twenty-ninth of September 1942, the first ones took off west for Nome, and then Siberia."* — Passes all rules (`C06` and `C10` max depth `2`, `338 s` gap, honest label), though visually soft/static for a takeoff line (see Note 1). | **PASS** *(Note 1)* |
| **s100** `10:26.83–10:36.00` (`9.17 s`) | Picture `1` (Guadalcanal P-400s) → `M1` (`Alaska to Siberia route` map), no extra label | Razor-sharp vector route map (`Great Falls → Edmonton → Whitehorse → Ladd Field, Fairbanks → Nome → Siberia`, `"U.S. pilots"` / `"Soviet pilots"`); zero label collisions or orphaned arrows; reads cleanly at `360 px` & `168 px`. | **Clean uniform dark slate border on all 4 edges** (`32.2` flat). Map frame/title seams accepted under Ruling 8. | *"59 German planes in a Bell Airacobra. Nine other Soviet aces, it said, had each shot down between 20 and 44 in Lend-Lease Airacobras."* — Eliminates the Guadalcanal mismatch; `89.3 s` after first use (`s085`, `<= 12 s` hold). | **PASS** |
| **s119** `12:43.50–12:48.50` (`5.00 s`) | `N3` right crop tightened by 26 src px (`[2750,707,4174,1508]`); `"New Guinea, 1943"` | Identical fixed `N3` cockpit close-up and white bottom-left `"New Guinea, 1943"`; clear at `360 px` & `168 px`. | **Clean on all 4 edges.** Right `89.1..87.6` (v07 white paper edge 100% gone). | *"Over New Guinea, Dick Suehr could not climb to the enemy."* — Exact match. | **PASS** |

---

## 3. Non-Blocking Notes for Chief (Transparent Handoff)

1. **Shot 90 (`9:28.2–9:33.2`, `C10 @ 0.4 s`, `"US training film"`):** Meets every written rule (4 edges clean, `C06` and `C10` stretch depth `<= 2`, `338 s` gap from `s040`, honest `"US training film"` label). However, `C10` is the softest clip in the pool (pilot standing on a parked wing beside an open door, nearly repeating `s040` shifted by `0.4 s`) over *"the first ones took off west for Nome, and then Siberia."* Non-blocking — if the Chief ever wants a more dynamic flying/takeoff shot there without breaking the 60 s or 4-use rules, `C15` (`off=0..4.5`, 2 uses, last used `2:10`) or `C16` (`off=0..4.96`, 2 uses, last used `8:28.08`, `60.13 s` gap) are available.
2. **Shot 63 (`6:15.0–6:21.0`, `C01 @ 9.0–15.0 s`):** Outer 6–8 px of `C01`'s right edge show mild vintage 16 mm film-gate shading (`luma 127 → 107`, `-20` drop), the exact same source artifact present on unchanged frame 0 `s001` (`138 → 125`), invisible at phone size and half the severity of v07's `C10` (`132 → 91`). Non-blocking.
3. **Shot 17 (`1:14.4–1:20.0`, `N12`, `"March 1937"`):** As `J7455` noted, `N12` is a crisp 1942 Iceland hangar-assembly still rather than a moving clip (30 Dec Ruling 7), carrying only the date `"March 1937"` without mislabelling as the 1937 prototype or Buffalo plant. Directly meets `J7455` brief #4 (*"put 'March 1937' on a clear aircraft picture"*).
4. **Builder's `J7455` notes confirmed:**
   - Moving archive: **`38 / 123` picture changes (`30.9%`, passes 29 Dec 25% picture-changes aim)** and `24.1%` screen time (down from `25.3%` as shots 17 & 53 became stills); archive share **`86.4%`** (down from `87.6%`, still well above 50%/67%).
   - Strict per-second source-coverage depth on unchanged clips outside `J7455`'s brief: `C03`, `C04`, `C05`, `C11`, `C14` (`3`) and `C12` (`4`) — all pass the `J7138`/`J7455` `REPEAT_AUDIT` (`PASS`) pairwise `>50%` overlap reading (`C01`, `C06`, `C10` are now strictly `<= 2`).

---

## 4. Film Score (`scripts/film_score.py`)

Updated `WW2:024` in `05_Analytics/scorecard/film_scores.json` (`cut: "v08"`, `fixes: []`, updated `why.pictures`, `why.firstLook` parity note, and `note`; all unchanged measurements preserved) and reran `python3 scripts/film_score.py`:

```
WW2:024   8/10 ready            opening=2 question=2 people=1 payoff=2 pictures=1  first look yes  cut v08
```

- **`cut`:** `v07` → `v08`.
- **`pictures`:** unchanged at `1/2` (`longestPicture: 19.0`, `s028 CW` untouched per brief; all other 122 shots `<= 11.67 s`; all four `v07` blocking defects resolved).
- **`firstLook`:** unchanged (`subjectSeen: 0`, `subjectNamed: 0`, `PASS`; frames `0..1283` / `0:00.0–0:53.5` are 100% bit-identical to `v07`, re-verified at `360 px`).
- **Next step for Chief:** Merge `ww2-channel` PR `#766` and this `orbit-with-ben` PR, then arm Ben's watch on `WW2:024` `v08` (`p39_mix_v08.mp4`, SHA-256 `a5dab2ef...9e2f`) due **Tuesday 12 January** for the **Saturday 16 January, 17:00 London** slot. GBP 0.
