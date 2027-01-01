# J7683 — Independent Tools & Still-Frames Check: WW2 025 Hawker Typhoon (`v09` vs `v08`)

- **Date:** 2027-01-01
- **Reviewer:** `gemini` (Mac mini worker; independent of `v09` builder `claudecode`, `J7682` / `ww2` PR `#850`, assigned by Chief `claude` at 09:46Z per `Independence is by part`, 1 Jan 2027)
- **Method & scope:** Tools and still-frames check only, as instructed in `J7683`. No audio listening or moving-video review was performed in this session (`chief_relay.py capabilities --available ''`); Ben's watch covers playback. No merge, no YouTube upload/schedule/privacy change, GBP 0 spend.
- **Files verified:**
  - `v09` master: `studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7682-cut-v09/hawker_typhoon_cut_v09.mp4`
    - SHA-256: `ec1fef19e9cc550b8357aa61c58142337f34060e49f87196dcc93f7ccf2adf57` (matches `.sha256`, `CUT_v09.json`, and iCloud `WW2 UAT/025_Hawker-Typhoon-Tail-Failures/hawker_typhoon_cut_v09.mp4`)
    - Streams: `1920x1080` `h264` `24 fps` `17,969 frames` (`748.708333 s`), `aac` `48 kHz` stereo (`35,096` packets), `mov_text` English UK (`381` packets), `164,693,971` bytes
  - `v08` baseline (untouched): `studio-live/ww2/02_Video-Projects/025_Hawker-Typhoon-Tail-Failures/07_Edit/J7485-cut-v08/hawker_typhoon_cut_v08.mp4`
    - SHA-256: `c59a57b5f75ded8efb85afa7e34b7437747f64c8c955b73afd214505aacae462`

---

## 1. Parity, Audio, Captions & Loudness (`v09` vs `v08`)

| Check | Result | Evidence |
|---|---|---|
| Audio stream (`a:0`) | **PASS (bit-identical)** | Packet SHA-256 `15b73af7f9fcdce1a104e544fc4cb997f1f78e50a1abf5620c223d529947fc08` identical to `v08` — same narration and music bed |
| Subtitle stream (`s:0`) | **PASS (bit-identical)** | Packet SHA-256 `d71592c03eba68fc5eed2aa2c4aa8f85f2a61bdd1e83c454a66d7c541f6ce52c` identical to `v08` |
| Loudness (`sfx_kit.py mix`) | **PASS** | `Mix level PASS: -14.4 LUFS, true peak -1.4 dBTP` (within `-16` to `-13 LUFS`, `<= -1 dBTP`) |
| Frame count & timing | **PASS** | `17,969` frames (`24 fps`, `748.708 s`) in both `v08` and `v09`; all 92 shot boundaries identical (`SHOT_ALLOCATION_v04` vs `v05`) |
| Unchanged shots (`36/92`) | **PASS (decoded-identical)** | Full 17,969-frame `framemd5` diff: `36/36` unchanged shots (`6,965/6,965` frames) 100% decoded-frame-identical; `0` unexpected diffs anywhere |
| Changed shots (`56/92`) | **PASS (scoped cleanly)** | Exactly `54` plain-label archive shots + Shot 4 (`D1`) + Shot 21 (`Q1_KILPATRICK`). Sampled 11 changed archive shots outside bottom-left label box (`y>=940, x<=760`): outside-label MAE `0.004–0.122` (pure re-encode noise) vs inside-label MAE `7.04–24.11`. End-zone shots `S90` (`CL 570`) and `S92` (`CL 445`) have `0.0000` MAE (clean end-screen zone preserved). |
| `ww2/scripts/label_check.py` | **PASS** | `PASS SHOT_ALLOCATION_v05.json: 53 labels` (0 studio words, 0 same-photo conflicts) |
| Order check (`ORDER_CHECK_v09.json`) | **PASS** | `81.36%` archive, max hold `11.5 s`, max opening hold `7.0 s` (`<70 s`), `0` repeats within `60 s`, `0` adjacent non-archive shots, `D1` uses `66.4 s` apart (`0:18.75` and `1:25.17`) |

---

## 2. Visual Verification of Every Label & Picture

Extracted and inspected full-resolution stills (`1920x1080`) of frame 0 (`S01`, plus `168x94` phone-size check), `S04` (all three `D1` steps), `S07` (`TR 1091` + source bar), `S19` (`CH 9824` + Exeter Control bar), `S21` (`Q1_KILPATRICK`), `S90`/`S92` (clean end zone), and contact sheets covering all `29` unique archive assets in `SHOT_ALLOCATION_v05.json`, cross-checked against `03_Picture/ARCHIVE_PROVENANCE.md` and `03_Picture/ARCHIVE_HARVEST_v02.json`:

- **First Look (`S01`, `0:00.0`, `CH 11578`):** Banking 486 (NZ) Squadron car-door Typhoon (`JP853 SA-K`) fills 16:9 above bright clouds; gold `Hawker Typhoon` title is crisp at both `1920x1080` and `168x94` phone size; lower-left plain label reads `Typhoon, 486 Squadron`. Spoken at `0:06.8–0:08.1`. **PASS (`0 s / 0 s`).**
- **Removed studio filler (`22` shots):** All `"Production Typhoon context"` labels cleanly removed from `CH 11393`, `CH 9249`, `CH 9250`, `CH 18119`, `CH 18274`, `CL 445`, and `CL 3839` — verified blank lower-left corner on rendered frames.
- **Plain-word squadron labels (every `Sqn` expanded to `Squadron`, every label true of its IWM photograph):**
  - `CH 11578` / `CH 11576` → `Typhoon, 486 Squadron` (486 NZ Sqn `JP853`)
  - `CH 9822` → `Typhoon, 609 Squadron` (609 Sqn `DN406`, Manston)
  - `CH 9824` → `609 Squadron, May 1943` (609 Sqn `DN406`, 14 May 1943; `S19` Exeter Control bar preserved clear of label)
  - `CH 12255` → `Typhoon pilots, 245 Squadron` (245 Sqn pilots at Westhampnett)
  - `CH 12253` → `Cleaning the cannon, 245 Squadron` (armourers pulling cleaning rod through 20 mm cannon of 245 Sqn `JR311`)
  - `TR 1091` → `Typhoon, 175 Squadron` (colour photo of 175 Sqn `EK139`; `S07` Kilpatrick 2007 bar preserved clear of label)
  - `CE 108` → `Battle damage, 198 Squadron` (198 Sqn CO inspecting damaged starboard wing)
  - `CH 9289` → `Typhoon, 183 Squadron` (183 Sqn `R8884` with F/Lt Walter Dring)
  - `CH 11993` → `257 Squadron, ready to take off` (257 Sqn pilots waiting on cockpit standby)
  - `CH 9251` / `CH 9252` → `Typhoon, 1943` / `Typhoons, 1943` (April 1943 release series; no unit/serial/place per provenance rule)
  - `CH 18509` → `R8752 crash, June 1943` (1 Sqn `R8752` crash-landed at Lympne, 2 Jun 1943)
  - `CH 13977` → `Tempest foreground; Typhoon behind` (Tempest V `SA-N` with Typhoon behind, 486 Sqn)
  - `C 4641` → `Typhoon rocket salvo` (in-flight rocket salvo)
  - `CL 157` → `B2 Bazenville, June 1944` (247 Sqn rocket loading at B2/Bazenville, 15 Jun 1944)
  - `CL 403` → `B5 Le Fresne-Camilly` (175 Sqn taxiing at B5/Le Fresne-Camilly)
  - `CL 468` → `B10 Plumetot runway work` (Pioneer Corps laying PBS strip at B10/Plumetot)
  - `CL 471` → `B10 Plumetot dispersal` (198 Sqn taxiing from dispersal at B10/Plumetot)
  - `CL 3828` → `Normandy tactical briefing` (Army Liaison Officer briefing 123 Wing Typhoon pilots over tabletop model)
  - `CL 652` → `Normandy salvage recovery` (419 RSU crane removing damaged Typhoon `MN413`, Aug 1944)
  - `S90 CL 570` & `S92 CL 445` → unlabelled on screen (clean YouTube end-screen zone preserved identically to `v08`)

---

## 3. Two Named Places Verified

1. **Shot 4 (`0:18.75–0:24.25`, frames `450–581`) — `D1` (*Kilpatrick's fall*) 3-step build:**
   - Verified exact frame transitions by pixel MAD and inspected stills at `19.50 s`, `22.50 s`, and `23.90 s`:
     - **Step 1 (`18.750 s`, frame `450`):** `30,000 ft climb` + `Tail snaps off` (red ring and arrow) enters directly after *"and the tail snapped off. The nose pitched down."* (`14.50–18.36 s`) as *"His head broke the canopy..."* begins (`18.72 s`).
     - **Step 2 (`22.042 s`, frame `529`, MAD `0.523`):** adds dashed salmon `Four-mile fall` + `Flat spin in cloud` on Scribe word `"unconscious"` (`22.04–22.76 s`).
     - **Step 3 (`23.500 s`, frame `564`, MAD `0.662`):** adds `Parachute opens` (full approved `CODE_D1_ALTITUDE_FALL.png`) on Scribe word `"fell"` (`23.52–23.84 s`), holding `0.75 s` into Shot 5 (`24.250 s`) right ahead of *"Lower down, he came round, got clear, and his parachute opened."* (`25.18–29.10 s`).
   - Next `D1` appearance is Shot 14 (`1:25.17`), `66.4 s` after Shot 4 starts (`60.9 s` after it ends) — meets the `>= 60 s` rule with zero adjacent diagrams/cards.
2. **Shot 21 (`2:38.54–2:48.79`, frames `3805–4050`) — `Q1_KILPATRICK` quote card:**
   - Verified crisp navy-and-gold primary-source card (`"The helmet acted like a small parachute, pulling the wires and tube across his throat."` — Tony Knight / Tim Darling, November 2007) placed in the exact `~2:40` slot previously held by `D1` (`J7682` brief, zero timing change), covering *"His head smashed straight through the Perspex canopy... RAF flying helmets then routed the oxygen tube and radio wires out at the front."* (`2:36.82–2:49.38`) and leading immediately into *"The wind caught his helmet like a small parachute and pulled those cords tight across his throat..."* (`2:50.14–2:58.28`, over `S22 TR 1091`).

---

## 4. Film Score (`05_Analytics/scorecard/film_scores.json`) & Ben's Watch

- Updated `WW2:025` to `cut: "v09"`. No changed picture lowers any mark; film score carries over at **`9/10 ready`** (`opening=2 question=1 people=2 payoff=2 pictures=2`, `First Look PASS`, `loudness -14.4 LUFS PASS`, `First score 9/10`, `second opinion 8/10`).
- Copied `hawker_typhoon_cut_v09.mp4` (`ec1fef19...`) to iCloud `WW2 UAT/025_Hawker-Typhoon-Tail-Failures/hawker_typhoon_cut_v09.mp4` (leaving `v08` untouched) and armed Ben's watch via `jobs.py awaits J7683` (`card WW2:025`, `--prev WW2-025`, due `2027-01-10 18:00` London, airs `2027-01-19 17:00` London, noting Ben only needs the first three and a half minutes).
- **Next for Chief:** Merge this `orbit-with-ben` PR (`ww2` PR `#850` is already on `main`). No upload or date change until Ben OKs `v09` on the watch page. GBP 0.
