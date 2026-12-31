# HOS137 Cut v05 — Bounded Moving-Window Supporting Review (for Codex J6996)

- **Role / Scope:** Bounded supporting visual review of the two changed moving windows (`46.42–51.16 s` and `546.02–551.88 s`) only. **No final film PASS is issued here** — Codex (`J6996`) is the independent final marker.
- **Rules checked:** History of Science `AGENTS.md` and `studio/RULES.md` (*Teach on screen*: cream teach card / Didot italic, one card at a time, animated fade-in/out ~0.3–0.6 s, no hold > 4 s, clear of faces/heads/hands/hero object).
- **Constraints observed:** No queue claim, no edits to film, no spend, no public actions, no repeat of full soundtrack review (v04 audio playback evidence already supplied; audio layer was only checked alongside frames for VO-to-card timing alignment in these two windows).

---

## 1. File Verification & Native Moving-Video Inspection Method

- **Inspected file:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v05/hos137_cut_v05_with_music.mp4`
- **SHA256 verified:** `71bb4f258ccb643f83dd55bfa37489b14902df833705ea0ba86c51ba46ca5d51` (exact match to expected).
- **Video stream (`ffprobe`):** `1920x1080`, `30 fps`, duration `596.166 s`, size `675,111,261 bytes` (`643.8 MB`).
- **Native moving-video perception & stated tool limitation:**
  - Direct `read_file` on the full `643.8 MB` master hit the tool's `100 MB` file-size cap.
  - To perform genuine native moving-video inspection from the SHA256-verified master without touching the film or J6996 scratch outputs, two frame-accurate subclips (`46.00–51.60 s` and `545.00–552.50 s`) were trimmed to this session's private scratch directory and read natively via `read_file` (`VideoOptions`, `MediaResolution="high"`):
    - Full Window 1 (`46.20–51.40 s`) and Full Window 2 (`545.80–552.20 s`) at **5 FPS** (`200 ms` step) with `ContentLayers=["frames", "audio"]`.
    - High-density transition passes at **15 FPS** (`67 ms` step) on `46.30–47.20 s` and **10 FPS** (`100 ms` step) on `48.90–49.40 s`, `50.70–51.30 s`, `545.90–546.80 s`, `548.20–548.80 s`, and `550.60–552.00 s`.
  - **Limitation:** Native `read_file` `VideoOptions` ingests timestamped sampled video frames (here 5–15 FPS) plus the native audio track rather than continuous 30 FPS real-time playback; a hypothetical single-frame artifact shorter than `67 ms` between samples would not be individually rendered. However, all cuts, fades (~200–300 ms), camera moves, character motion, and card states are directly observed in motion.
  - **Phone-size check:** True portrait-phone-width (`390 px` wide) downscales of all four card states (`47.60 s`, `49.80 s`, `547.40 s`, `549.60 s`) plus the `551.40 s` top-right pill were rendered in session scratch and visually inspected.

---

## 2. Window 1: `46.42–51.16 s` (`SCALE` Card — Greatbatch & Green Oscilloscope)

### Observed Motion & Exact Timestamps
- **`46.33 s`:** Prior shot (close-up of vintage amber-trace oscilloscope) with top-right `DATA / 1.8 ms pulse` card still fully opaque.
- **`46.40–46.67 s` — FINDING (BLOCKER CANDIDATE FOR CODEX): Outgoing `DATA / 1.8 ms pulse` card bleeds across the cut directly over Greatbatch's face/glasses/head.**
  - Picture cuts to Greatbatch (engineer with glasses, bowtie, argyle vest, raised hands over circuit board; green-trace oscilloscope on left) by **`46.40 s`**.
  - Inside the changed window from **`46.42 s` through `46.53 s`**, the previous shot's top-right `DATA / 1.8 ms pulse` card stays **100% opaque directly over the engineer's forehead, right eye/glasses rim, glasses bridge, nose bridge, ear, and hair**.
  - At **`46.60 s`** (~60% opacity) and **`46.67 s`** (faint ghost), it fades out directly across his face, glasses, and hair.
  - Completely gone by **`46.73 s`**.
  - *(Note: Stills starting at `47.0 s` miss this ~0.25 s face-cover carryover completely; only moving-window inspection from `46.42 s` catches it.)*
- **`46.73–46.87 s`:** Clean frame, no card on screen. Green oscilloscope pulse trace animates across the CRT; slow camera push-in is underway.
- **`46.93–47.13 s`:** New top-left cream card **State 1 (`SCALE` / `<0.002 s pulse` + tiny burnt-orange square)** fades in cleanly (`~46.93 s` start, full opacity by `~47.13 s`).
- **`47.13–49.00 s`:** State 1 holds (~1.9 s full opacity; under the 4 s max hold rule). VO aligns with *"less than two thousandths of a second"*. Greatbatch shifts gaze down to the circuit board, blinks, and looks left toward the green CRT while his raised fingers hover and adjust over the circuit board.
- **`49.10–49.30 s`:** Clean state transition (`49.10 s` State 1 fading down; `49.20 s` State 2 fading in; `49.30 s` State 2 full opacity).
- **`49.30–50.90 s`:** **State 2 (`SCALE` / `100–400 ms blink` + tiny orange square stacked above full-width dark-brown comparison bar)** holds (~1.6 s full opacity; VO aligns with *"a tiny fraction of a blink"*). Greatbatch blinks cleanly around `49.7–49.8 s` and stares at the oscilloscope.
- **`51.00–51.10 s`:** State 2 fades out (`~50%` at `51.00 s`, `~20%` at `51.10 s`).
- **`51.20 s`:** Cut to next shot (warm amber oscilloscope on right); card is completely gone before the cut (no exit bleed).

### Checklist — Window 1
1. **Faces / heads / hands:**
   - **New `SCALE` card (`46.93–51.10 s`, both states):** **CLEAR** — stays in top-left with wide clearance from Greatbatch's head, face, glasses, and both hands throughout the slow push-in.
   - **Window start (`46.42–46.67 s`):** **OVERLAP DEFECT** — outgoing `DATA / 1.8 ms pulse` card from the previous shot covers Greatbatch's face, eyes/glasses, forehead, and hair for ~0.25 s inside the window.
2. **Oscilloscope:**
   - **CRT screen, glowing green trace, front bezel, and control knobs:** **CLEAR** throughout both states and across the entire push-in.
   - **Top metal casing / lamp mount (minor contact note):** Because the camera slowly pushes in, the `SCALE` card's bottom border sits right at the top rim of the oscilloscope's upper rear metal housing (`47.2 s`) and slightly overlaps the top ~10–15 px of the rear metal lid edge and lamp-arm base sitting on top of the casing by `49.8–51.0 s`. Front bezel and green screen remain untouched.
3. **Yellow notes:** N/A in Window 1.
4. **Phone-size readability (`390 px` width):**
   - **Main italic text (`<0.002 s pulse`, `100–400 ms blink`):** **Tight / borderline small at portrait-phone width.** Decipherable at `390 px`, but thin Didot italic strokes (`<`, `0.002`, `100–400`) sit small inside a card whose right ~45% text band is blank whitespace.
   - **Kicker (`SCALE`):** **Very faint / low-contrast at `390 px`** (small pale tan uppercase on cream).
   - **Visual bar:** State 2's tiny orange tick vs full dark-brown bar reads clearly; State 1's lone tiny orange square reads faint until State 2 appears.

---

## 3. Window 2: `546.02–551.88 s` (`DATA` Card + Top-Right Pill — 1970s Office & Yellow Notes)

### Observed Motion & Exact Timestamps
- **`545.90 s`:** Prior shot (desk with rotary/push-button phones covered in yellow sticky notes). No card.
- **`546.00 s`:** Clean cut to open-plan 1970s office (seven seated workers holding up bright yellow note sheets; slow camera pan/track rightward; man in brown suit enters walking on far left from `~546.4 s`; bald man with large mustache slides into frame on far right from `~547.4 s`). No outgoing card carryover.
- **`546.00–546.40 s`:** Clean office motion, no card yet.
- **`546.50–546.70 s`:** Top-left-center cream card **State 1 (`DATA` / `90% buyer intent` + 10 squares: 9 warm gold, 1 muted tan/grey)** fades in (`~546.50 s` mid-fade, full opacity by `546.60–546.70 s`).
- **`546.60–548.40 s`:** State 1 holds (~1.8 s full opacity; VO aligns with *"Ninety percent of testers"*).
- **`548.50–548.70 s`:** Clean state swap with a brief full clear frame at `548.50 s` (State 1 fully gone), then **State 2 (`DATA` / `9 of 10 offices` + same 9-gold / 1-tan 10-square row)** fades in (`548.60 s` mid-fade, full opacity by `548.70 s`).
- **`548.70–550.60 s`:** State 2 holds (~1.9 s full opacity; VO aligns with *"nine out of every ten offices"*).
- **`550.70–550.90 s`:** State 2 fades out (`~75%` at `550.70 s`, `~40%` at `550.80 s`, completely gone by `550.90 s`).
- **`551.10–551.88 s` (Top-right cream pill `90% wanted to buy`):**
  - Fades in cleanly at top-right (`551.10 s` ~35%, `551.20 s` ~70%, full opacity by `551.30 s`) over the venetian blinds while VO says *"said they would buy them"*. Never overlaps the `DATA` card (`550.90–551.00 s` is completely clear between cards, satisfying one-card-at-a-time).
  - **`551.80 s`:** Picture cuts to stationery store with large pyramids of yellow sticky notes; `90% wanted to buy` persists cleanly at top-right over cardboard boxes on the upper shelf (still full opacity through `551.88 s`), clear of all people and all yellow note pyramids.

### Checklist — Window 2
1. **Faces / heads / hands:** **CLEAR throughout motion** for both `DATA` states (`546.50–550.80 s`) and the `90% wanted to buy` pill (`551.10–551.88 s`).
   - Walking man on far left stays completely left of the `DATA` card's left edge throughout his walk.
   - All seated workers' heads/hair (including the tallest foreground-left brunette woman directly below the card) keep a clean strip of wood wall/frame between the top of their hair and the bottom border of the card across the entire pan.
   - All hands remain far below the card.
   - Top-right `90% wanted to buy` pill stays well above the bald mustachioed man's head in the office (`551.10–551.70 s`) and above the store staff/shoppers (`551.80–551.88 s`).
2. **Yellow notes:**
   - **All foreground/midground held yellow note sheets (all 7 office workers) and store yellow note pyramids (`551.80 s`+):** **CLEAR throughout motion** with large vertical separation.
   - **Background wall corkboard (minor set-dressing note):** Between `546.50 s` and `550.80 s`, the `DATA` card sits over the back wood-paneled wall, covering the right half of the framed landscape painting and the upper-left/upper-middle portion of the distant wall corkboard that has small pale-cream pinned papers on it (visible uncovered at `546.00–546.40 s`, `548.50 s`, and `550.90 s+`). None of the hero held yellow Post-it notes are touched.
3. **Oscilloscope:** N/A in Window 2.
4. **Phone-size readability (`390 px` width):**
   - **Main italic text (`90% buyer intent`, `9 of 10 offices`):** **Readable at `390 px`** (slightly cleaner than Window 1's `<0.002 s pulse`, though still compact with unused whitespace on the right half of the card).
   - **Kicker (`DATA`):** **Very faint / near-illegible at `390 px`** (same low-contrast small tan uppercase).
   - **10-square graphic:** Squares are clearly separated at `390 px`, though the colour contrast between the 9 warm-yellow squares and the 1 muted-tan 10th square is somewhat subtle on a small phone screen.
   - **Top-right pill (`90% wanted to buy`):** **Clearly readable at `390 px`** with strong cream/dark-border separation against the blinds and upper shelf.

---

## 4. Summary for Codex J6996 (No Final Film PASS)

| Window | Finding | Severity / Note for Codex |
|---|---|---|
| `46.42–46.67 s` | **Outgoing `DATA / 1.8 ms pulse` card from previous shot bleeds across the `46.40 s` cut directly over Greatbatch's face, eyes/glasses, forehead, and hair** (100% opaque `46.40–46.53 s`, fading out `46.60–46.67 s`, gone `46.73 s`). | **Concrete face-overlap defect inside changed window** (missed by `47.0 s`+ stills). |
| `46.93–51.10 s` | New `SCALE` card (`<0.002 s pulse` -> `100–400 ms blink`) stays completely off faces/heads/hands and completely off the green CRT screen, bezel, and dials. Bottom border slightly grazes the top rear metal lid edge/lamp-arm base atop the oscilloscope during push-in (`~49.8–51.0 s`). | Placement mostly clean; minor top-casing grazing + small/borderline `390 px` text and very faint `SCALE` kicker noted. |
| `546.02–551.88 s` | Both `DATA` states (`90% buyer intent` -> `9 of 10 offices`, `546.50–550.80 s`) and the `90% wanted to buy` pill (`551.10–551.88 s`) stay completely off all faces, heads, hands, and all held yellow notes / store pyramids throughout camera pan and walk-in. One card at a time holds cleanly. | Clean placement over background wall (covers part of distant wall painting and background corkboard pinned papers only). Main text readable at `390 px`; `DATA` kicker faint and 9-vs-1 square contrast somewhat subtle. |

**Status:** Supporting moving-window evidence complete. **No final film PASS issued** — handed back to Codex (`J6996`) for independent final marking.
