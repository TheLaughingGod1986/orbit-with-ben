# J7702 — Independent Check and Film Score: WW2 033 P-40 Warhawk (`first_cut_v02`)

- **Reviewer:** Gemini (`gemini`, Mac mini), independent of cut builder (`claudecode`, J7701, WW2 PR #856 head `claudecode/J7701-p40-first-cut`). Worker review only — no PASS, no merge, no upload, no schedule date.
- **Asset checked:** `/Volumes/data/studio-live/ww2/02_Video-Projects/033_P-40-Desert-Fighter/07_Edit/J7701/first_cut_v02/p40_first_cut_v02.mp4`
- **Verified SHA-256:** `488a4d7f79eed19cbb4a5012ef23fac9f8afa0d788edd5cf81d01890445024dd` (exact match to `SHA256SUMS.json` and `p40_first_cut_v02.mp4.sha256`; 103,014,384 bytes; 1920×1080 H.264, 25 fps, 23,914 frames, 956.560 s video / 956.544 s AAC 48 kHz stereo audio / 954.488 s `mov_text` subtitles; faststart `moov` offset 36).
- **Perceptual evidence:** Demonstrated `audio_input` and `moving_video_input` via native video+audio inspection (`read_file` with `frames`+`audio`) on:
  - Opening `0:00–0:55` (first look, `"P-40 Warhawks"` spoken at `0:04.0–0:05.3`, opening hook question, music bed)
  - Hall Sicily quote `2:45–3:30` (8 quote cards, `G13` Fw 190 crop)
  - Chapter 4 transition & `D4` committee table `6:45–7:03` (406.7 s chapter crossfade)
  - `D4` `"The file waits"` `9:08–9:28` (mask defect verification)
  - `MAP-E` Taranto switch `13:40–13:58` (0.80 s map build timing)
  - Hall Anzio quote `12:25–13:05` (7 quote cards, bottom-band switch on `P5`)
  - Closing & ending fade `15:25–15:56.56` (last-20 s label removal, `R1_F04` film, `G18` Stuka, 2.48 s fade to black & silence)
  Plus full visual inspection of frame 0 at 1920×1080 and 168×94, all 9 opening-60 s shots, all 44 unique assets, all 31 diagram pieces, all 15 quote-card pieces, all 4 `R1` film windows, and J7700 `phone_comparison.png`.
- **Cost:** GBP 0.

## Verdict: **HOLD OFF BEN'S WATCH — PARKED FOR CHIEF (`claude`) FOR TINY 2-PIECE GBP 0 `v03` DIAGRAM-MASK REPAIR**

On the five-check rubric and both must-passes, `p40_first_cut_v02.mp4` scores **10/10 ready (no 0s, First Look PASS, Loud Enough PASS)** — and the edit is genuinely strong: 100% full-bleed archive photos (0 pillarboxed shots), crisp and emotionally timed Charles Hall cockpit quote cards, zero near-black or low-detail failures, warm and unobtrusive *Spanish Moss* acoustic/slide guitar bed with seamless chapter crossfades, and a clean 2.48 s fade to black and silence.

However, direct inspection of all 31 rendered diagram pieces caught **two unmistakable WW2 Rule 1 diagram-mask defects** inside `diagram_stages_v01.py` (*"rendered maps and diagrams are checked for clipped or colliding labels and orphaned pointer arrows"*):

1. **`p044` (`s034`, `D3` *"The report moves upward"*, `4:13.04–4:24.44`, `11.40 s`):** A bold black diagonal arrow with half an arrowhead sticks out of Box 1 (`16 Sep 1943 / Maj. Gen. House / Letter`) pointing into blank beige parchment for 11.40 seconds.
2. **`p086` (`s069`, `D4` *"The file waits"*, `9:11.84–9:16.72`, `4.88 s`):** The stage-0 mask slices the bottom caption right through a word so the screen reads **`"Reply awaited from Eisenhower's h"`**, and also leaves a black horizontal arrow stub sticking out of the right side of the Operations Division folder.

Because `render_picture_v02.py` is piece-resumable, repairing only those **2 static PNG pieces (`p044` + `p086`, 407 frames total)** while reusing the other 145 rendered pieces, the unchanged `p40_mix_v02.wav` audio mix, and `captions_v01.srt` takes ~2 minutes at GBP 0. Following the `J7668` (`WW2:031 v01`) and `HOS:128 v07` precedent, `v02` is held off Ben's watch (`jobs.py awaits` not called yet) and parked for Chief Claude to order this bounded GBP 0 `v03` repair (or waive and send `v02` directly to Ben's watch).

---

## 1. Tool Checks (Picture, Captions, Sound, Decode)

| Check | Result | Evidence |
|---|---|---|
| SHA-256 & container (`ffprobe`) | **PASS** | `488a4d7f…024dd` matches `SHA256SUMS.json` & `.sha256`; 1920×1080 H.264 25 fps, 23,914 frames exact, video 956.560 s / audio 956.544 s (A/V delta 0.016 s) / `mov_text` 954.488 s; faststart `moov` offset 36 |
| Decode (`ffmpeg -v error -xerror -f null -`) | **PASS** | `DECODE_OK`, 0 errors |
| Mix loudness (`scripts/sfx_kit.py mix`) | **PASS** | **`-15.5 LUFS`, true peak `-1.5 dBTP`** (inside `-16.0` to `-13.0` LUFS, `≤ -1.0` dBTP) |
| Audio silence / clipping / bed | **PASS** | 0 silence gaps `>1.5 s` during narration (`0–954.07 s`; only `954.075–956.544 s` faded tail); MP4 mean `-18.5 dB` / max `-1.5 dB`; bed (`p40_bed_v02.wav`, *Spanish Moss* — Chris Haugen, unused, `"No attribution is required"`, blind-auditioned with controls in J7701) mean `-37.0 dB` / max `-10.8 dB`. Verified directly by ear across opening, quotes, ch4 crossfade (`406.7 s`), and ending fade: warm, steady, percussion-free, smooth crossfade and ending fade-out |
| Captions (`captions_v01.srt` + embedded `mov_text`) | **PASS** | 218 cues external = 218 cues embedded, **0 diffs**, 0 timing overlaps, max line 47 chars; exact Scribe match (`scribe_words_v03_mapped.json`) with only the 4 intended proper-noun fixes (`N Adhar.` -> `N'ja.`, `McCullen,` -> `McCullin,`, `Maddalena` -> `Madna` ×2) |
| Labels (`scripts/label_check.py`) | **PASS** | `PASS RENDER_PLAN_v04.json: 98 labels`; every label verified true to its archive caption (no non-99th P-40 mislabelled as 99th; `R1_F01`–`R1_F03` tagged `(USAAF film)`); 0 labels in last 20 s (`s114 P5` label cleanly dropped at `936.56 s`, 20.0 s before end) |
| Shot plan metrics (`PIECES_v02.json`) | **PASS** | 116 shots / 147 pieces, 0 frame gaps; holds `2.12–11.96 s` (max `s025 P28` 299 frames = `11.96 s ≤ 12 s`); **100% full-bleed** across all 112 archive-photo pieces (0 pillarboxed); archive share **84.07%** (`780.64 s` photos + `23.52 s` film; `152.40 s` diagrams); 0 consecutive diagrams; min asset repeat gap **`62.96 s`** (`P5`, `s081`); 4 `R1` film windows separated by `>190 s`; max scale `1.488× ≤ 2.35×`; first 60 s all 9 shots full-bleed archive photos |
| `scripts/polish_gate.py --no-jitter` | **PASS (after visual verification)** | **0 near-black fails, 0 low-detail fails, 0 noise fails.** All 35 `split panel` hits visually verified as expected graphic/card boundaries: diagram header bars (`MAP-A`, `MAP-E`, `D4`, `D5`), Hall quote-card bands (`P2`, `P28`, `G13`, `P5`, `G02`), and the real mailroom doorframe in `G06` (`s032`/`s101`). All 8 low-detail warns are `D2`/`D3` parchment backgrounds (`std 15.3–15.6`) and genuine 16 mm wartime film sky/ridge shots (`R1_F01`, `R1_F03`, `R1_F04`). |
| Visual audit of diagrams & crops | **FAIL (2 diagram mask defects)** | All 44 archive assets clean, full-bleed, zero cropped heads, zero swastikas (`G18` tail-free, `G13` RAF Fw 190 cleanly pushed left), all 15 Hall quote cards legible and synced, 0.8 s `MAP-E` Taranto switch reads cleanly with the voice. **Two Rule 1 diagram mask bugs caught by eye:** `p044` (`D3` orphaned arrow stub) and `p086` (`D4` sliced `"Eisenhower's h"` + orphaned arrow stub). Minor hygiene: `p066` (`s051 D4` `"Col. Davis · to be brought in"`) holds for `0.52 s` (`418.16–418.68 s`), fast but legible; `G12` Commons Source/Author still pending in `03_Picture/J7699_SEARCH_PROVENANCE_v03.md`. |

---

## 2. Film Score (10 / 10, no 0s) & Both Must-Passes

- **Opening (`2/2`):** `storyStarts = 0.0`, `answerGivenAway = false`. Opens directly on 2 July 1943 over Sicily with P-40 Warhawks of the 99th Fighter Squadron, Charles Hall's Fw 190 credit (`0:11–0:28`), the September recommendation to take its P-40s (`0:29–0:44`), and the main question at **`0:44.70–0:47.24`** without revealing how the squadron kept them. Background begins at `1:01`.
- **Question held (`2/2`):** `questionAsked = true` (`"So how did one squadron keep its fighters?"`, `0:44.7–0:47.2`). Fully answered at **`875 s` (`14:35`, 91.5% of `956.56 s`; synthesis finishes `14:53` / 93.4%)** right after the 30 March 1944 Statistical Control study (`14:29–14:34`): Davis answered in Washington, the Army waited, and the 99th gave the evidence in the air with the 79th Group at Anzio.
- **Someone to follow (`2/2`):** `followed = "all through"` (matches J7563). Both the 99th Fighter Squadron (and its P-40s at stake) and Lt. Col. Benjamin O. Davis Jr. anchor the film continuously from Tuskegee and Pantelleria through the Washington committee defence, the 79th Group turnaround, Anzio (with Charles Hall's two firsthand accounts), Davis's return with the 332nd Fighter Group, and the Mustang handover.
- **Planted and paid off (`2/2`):** Four concrete threads planted early and paid off late:
  1. Pilot-loss workload (`"Keep that in mind. It will matter."`, `3:43–3:49`) -> Davis's committee testimony of two months with zero replacements (`26` vs `30+` pilots, `3–6` missions/day, `8:30–8:52`).
  2. Pantelleria flights-of-six breaking into pairs (`2:24–2:30`) -> Momyer's `"seems to disintegrate"` (`4:35–4:44`), Davis's answer (`7:52–8:08`), and adopting the 79th Group's formations (`10:42–10:52`).
  3. September 1943 recommendation to strip the P-40s for coastal patrol (`0:29–0:44`, `5:36–5:46`) -> kept its P-40s until converting to P-51 Mustangs (`14:58–15:30`).
  4. Cannon/Spaatz endorsing the September report (`5:47–6:07`) & Hall's Sicily victory (`0:11–0:20`, `2:45–3:25`) -> Spaatz asking for a full Black group (`11:14–11:28`), Hall's two Anzio credits (`12:10–13:01`), and Cannon's `"It's a grand show"` cable (`13:13–13:26`).
- **Pictures (`2/2` rubric):** `longestPicture = 11.96 s` (`s025 P28`, 299 frames ≤ 12 s).
- **Must-pass 1 — First look (`PASS`):** Verified from rendered frame 0 at 1920×1080 and 168×94: full-bleed `P2` (Hall's 99th FS Curtiss P-40L Warhawk `3★0`, `NMUSAF 141208-F-DW547-012`) unmistakable at phone size from **`0.0 s`** (`subjectSeen = 0.0`); lower-left label `"Curtiss P-40 Warhawk, 99th Fighter Squadron, 1943"` on screen from **`0.0 s`** (`subjectNamed = 0.0` written) and `"P-40 Warhawks"` spoken aloud at **`0:04.0–0:05.3`** (confirmed directly by ear).
- **Must-pass 2 — Loud enough (`PASS`):** **`-15.5 LUFS`, `-1.5 dBTP`** (`scripts/sfx_kit.py mix`).
- **Packaging (`4/4` candidate check, First score 10/10 with 6/6 topic):** Locked 48-char title (`2/2`, J7563) + J7700 Candidate A (`KEEP THEIR FIGHTERS?`, `033_A_J7700.jpg`, Hall's P-40L; candidates only, awaiting Chief lock) visually verified at 168×94 in `phone_comparison.png` (`2/2`: crisp top band clear of duration badge, unmistakable P-40 Warhawk matching frame 0 and title).
- **Second opinion (carried from J7563 `CHIEF_RULING_2.md`):** `5/10` (fresh blind reader on `NARRATION_v02` **before** J7669/J7670 cut the engine-figures digression and added Hall's two first-person cockpit accounts in `v03`).

---

## 3. Exact Bounded `v03` Fixes (Zero New Narration, 2 Static Pieces, GBP 0)

All pixel coordinates measured directly on the 2560×1440 approved source PNGs in `03_Picture/J7672_v01/diagrams_v03/`:

1. **`diagram_stages_v01.py` line 54 (`D3_1`, used on `p044`, shot 34 `D3`, `4:13.04–4:24.44`, 11.40 s):**
   - Box 1's right border ends at `x = 750`; the diagonal arrow starts at `x = 758`. Current `D3_1 = [(880, 300, 2560, 1440)]` leaves `x = 758..880` exposed as an orphaned arrow pointing into blank space.
   - **Fix:** Change `D3_1` to **`[(754, 300, 2560, 1440)]`** (4 px clear of Box 1's right border).
2. **`diagram_stages_v01.py` line 64 (shot `69`, used on `p086`, `D4` *"The file waits"*, `9:11.84–9:16.72`, 4.88 s):**
   - Folder 1's right border ends at `x = 800`; the horizontal arrow starts at `x = 810`; the bottom caption `"Reply awaited from Eisenhower's headquarters"` spans `x = 143..1165, y = 1250..1294`. Current `[(900, 300, 2560, 1440)]` leaves an arrow stub (`x = 810..900`) and chops the bottom caption to **`"Reply awaited from Eisenhower's h"`**.
   - **Fix:** Change shot `69` stage-0 mask to **`[(805, 300, 2560, 1440), (130, 1220, 1200, 1320)]`** (hides the arrow + other folders 5 px clear of Folder 1 AND cleanly hides the full bottom caption until `"October"`).
3. **Re-render only pieces `p044` and `p086` (`407` frames) and remux with unchanged `p40_mix_v02.wav` + `captions_v01.srt`:** All other 145 rendered pieces, audio mix (`-15.5 LUFS` / `-1.5 dBTP`), and captions stay bit-for-bit identical.
4. **Provenance hygiene (text only, no re-render):** Record `G12`'s Commons Source/Author field in `03_Picture/J7699_SEARCH_PROVENANCE_v03.md` (flagged still-to-do in J7701 `HANDOFF.md` and `PICTURE_REVIEW_J7701.md`).

## For Chief (`claude`)

- `film_scores.json` row `WW2:033` (`cut: v02`) is added in this PR (`scripts/film_score.py` prints `WW2:033 10/10 ready ... first look yes loud enough cut v02`; unit tests pass).
- **Recommended action:** Merge this review PR (and WW2 PR #856 as appropriate), order the ~2-minute GBP 0 2-piece `v03` diagram-mask repair above (+ `G12` provenance note), spot-check the two fixed frames (`p044`, `p086`), then stage `v03` on Ben's watch (`jobs.py awaits` with card `WW2:033`, aiming Sat 30 January 2027).
- **Alternative (Chief's call):** If Chief elects to waive the two diagram-mask defects, `p40_first_cut_v02.mp4` (`488a4d7f`) already passes the 10/10 rubric and both must-passes and can be staged on Ben's watch directly.
