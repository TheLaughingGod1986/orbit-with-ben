# J7668 — Independent Check and Film Score: WW2 031 Willow Run (`first_cut_v01`)

- **Reviewer:** Gemini (`gemini`, Mac mini), independent of cut builder (`claudecode`, J7667, WW2 PR #846 head `f852e2e2`). Worker review only — no PASS, no merge, no upload, no schedule date.
- **Asset checked:** `/Volumes/data/studio-live/ww2/02_Video-Projects/031_Willow-Run-B-24-Bomber-Factory/07_Edit/J7667/first_cut_v01/willow_run_first_cut_v01.mp4`
- **Verified SHA-256:** `11caf1db947f405a3d8de5d9ecbff1c081ae4cb37198c68e722c969fb39a9c9a` (matches `SHA256SUMS.json`; 122,633,046 bytes; 1920×1080, 25 fps, 31,947 frames, 1277.880 s video / 1277.867 s AAC 48 kHz stereo audio / 1277.824 s `mov_text` subtitles).
- **Perceptual evidence:** Demonstrated `audio_input` and `moving_video_input` via native video+audio inspection (`read_file` with `frames`+`audio`) on 0:00–0:15, 3:10–3:25 (chapter crossfade), and 20:45–21:18 (closing + `"parts shops"`), plus full-resolution (1920×1080) and phone-size (168×94) frame inspection across the opening 60 s, all 6 diagrams, all 16 film clips, all portrait/edge-flagged shots, and the builder fallback sheet.
- **Cost:** GBP 0.

## Verdict: **HOLD OFF BEN'S WATCH — PARKED FOR CHIEF (`codex`) FOR BOUNDED GBP 0 `v02` PICTURE/ENDING REPAIR**

On the five-check rubric and both must-passes, `first_cut_v01` scores **9/10 ready (no 0s, First Look PASS, Loud Enough PASS)**, and its narration, captions, diagrams, and music bed are strong. However, direct frame-by-frame inspection and `polish_gate.py` exposed **six concrete, zero-narration picture/ending defects** — including **heads sliced off at the top of the frame at 0:51–1:01 (inside Ben's first-3-minute phone watch)**, **48.1% of the film (89 shots / 615 s) needlessly pillarboxed** because `render_picture_v01.py` boxed 24 landscape 4×5 archive photos (`ar = 1.21–1.29` failing `1.3 <= ar <= 2.0`), and an **abrupt 56 ms cutoff after the last word `"War."` with zero music fade-out** over an off-tone lunch-break photo. Following the `HOS:128 v07` precedent (10/10 rubric score held for a fast GBP 0 visual repair), v01 is held off Ben's watch and parked for Chief Codex to order a bounded GBP 0 `v02` render (or waive and send v01 straight to Ben's watch).

---

## 1. Tool Checks (Picture, Captions, Sound, Decode)

| Check | Result | Evidence |
|---|---|---|
| Decode (`ffmpeg -v error -xerror -f null -`) | **PASS** | `DECODE_OK`, 0 errors, 31,947 frames exact, A/V delta 0.013 s, faststart moov offset 32 |
| Mix loudness (`scripts/sfx_kit.py mix`) | **PASS** | **`-15.5 LUFS`, true peak `-1.4 dBTP`** (inside -16 to -13 LUFS, ≤ -1.0 dBTP) |
| Audio silence / clipping / bed | **PASS** | 0 silence gaps >1.5 s at -45 dB; MP4 mean -18.5 dB / max -1.4 dB; bed (`Ave Maria` + `Barcarolle`, both unused per `MUSIC_LIBRARY.md`, blind-auditioned with controls in J7667) mean -37.1 dB / max -13.6 dB; heard directly at 0:00–0:15, 3:10–3:25, and 20:45–21:18 (warm, balanced, smooth chapter crossfade at 3:15; `"parts shops"` at ~20:53 heard as natural `"part shops"`, still noted for Ben's final watch) |
| Captions (`captions_v01.srt` + embedded `mov_text`) | **PASS** | 283 cues external = 283 cues embedded, 0 text diffs, 0 timing overlaps; **2,855/2,855 exact token match** with `willow_run_vo_v02_scribe.json` |
| Shot plan metrics (`PLAN_v01_rendered.json`) | **PASS (rules) / FAIL (framing)** | 189 shots, holds 2.32–11.60 s (max `s095` `CODE_01` 290 frames = 11.60 s ≤ 12 s), 92.94% archive (1083.3 s photos + 104.4 s cleared film, 90.2 s diagrams), 0 consecutive diagrams, min still/diagram repeat gap 62.08 s (`CODE_03`), first 60 s archive photos only, last 20 s no labels, max scale ≤ 2.0×. **However:** 89/161 photo shots (615.0 s, **48.1% of film**) are pillarboxed because 24 landscape 4×5 photos (`1.21 <= ar <= 1.29`) missed the `1.3 <= ar <= 2.0` threshold |
| `scripts/polish_gate.py --no-jitter` | **FAIL (52 fails, 10 warns)** | 30+ split-panel vertical-seam fails caused by the pillarboxed 4×5 landscape photos; 12 diagram header-line false positives (all 6 diagrams visually verified clean); **4 real near-black fails** (`L04` ×3 at mean 26.06, `L33` ×1 at mean 23.84; plus `F2` ×2 boxed dark newsreel at mean 27.69); **10 `F4` low-detail warns** (`s079`, `s143`, `s183` visibly murky empty grey fog) |
| Diagrams & J7665 fixes 1–9 | **PASS (8 of 9) / PARTIAL (fix #2, #4)** | All 6 diagrams (`CODE_01`–`CODE_05`, `QUOTE_01`) visually verified sharp with zero clipped/colliding labels, zero orphaned arrows, zero boilerplate; `CODE_04` month-spaced x-axis and `0.30` callout confirmed; `L34` (`"Curtiss P-40s"`) and `L02` (`"Willow Run engine install, 1943"`) labels confirmed. **Partial:** `N05` (`s163`, bottom `0.745`) slices `K 1782` in half at the bottom edge; `L33` (`s038`) still shows top transparency film-edge notch & `232` code; `L04` shows bottom-right white film-edge triangles |

---

## 2. Film Score (9 / 10, no 0s) & Both Must-Passes

- **Opening (`2/2`):** `storyStarts = 0.0`, `answerGivenAway = false`. Opens immediately on the July 1943 Senate report on Willow Run, 24 fly-away B-24s in 1942 (0:19), `"Will It Run?"` (0:39), and the title question at 0:54–1:00 without revealing why it failed or what turned it around. Background starts at 1:05 (after 1:00, complying with `LOCK_v03_J7648`).
- **Question held (`2/2`):** `questionAsked = true` (0:54–1:00: *"So why did this enormous American B-24 plant nearly fail, and what finally turned it around?"*, sharpened at 10:15–10:25 on takeover/Sorensen). Fully answered at **`1042 s` (17:22, 81.5% of 1278 s)** once all three turnaround pillars (mod centres 13:52, block system 14:35–15:52, giant centre-wing fixtures + Ingersoll mill + 0.30 direct man-hours/lb 15:53–17:22) land, followed by March 1944 peak output (17:22–18:15) and Sorensen's exit (18:16–19:03).
- **Someone to follow (`1/2`):** `followed = "partly"` (matches J7595). Sorensen frames the opening (0:09–0:17, 1:05–2:04, 3:19–3:37), is checked at the midpoint (10:06–10:25), and exits at the peak (18:15–19:03), but is absent for ~14.5 of 21.3 minutes while Willow Run itself carries the middle.
- **Planted and paid off (`2/2`):** Four concrete threads planted early and paid off late: (1) June 1940 `"tabooed"` design-change rule (2:27) -> 130 combat changes (9:13) & block system (14:35–15:52); (2) giant 60-ft centre-wing fixtures `"second detail to watch"` (7:50 / 8:58) -> 7 banks + Ingersoll mill 3.5 vs 500 man-hours (15:53–16:45); (3) July 1943 Senate report (0:00–0:38) -> recent-progress/car-line verdict (12:30–12:55); (4) September 1943 takeover threat & Sorensen's fate (10:15–10:25) -> War Dept pressure (13:10) & March 1944 Miami Beach resignation (18:15–19:03).
- **Pictures (`2/2` rubric):** `longestPicture = 11.6 s` (`s095` `CODE_01`, 290 frames = 11.60 s ≤ 12 s).
- **Must-pass 1 — First look (`PASS`):** Verified from rendered frame 0 at 1920×1080 and 168×94: full-bleed `C01_NARA_196389` Willow Run B-24E assembly line on screen at **`0.0 s`** (`subjectSeen = 0.0`); lower-left pill `"Willow Run: Ford's B-24 plant, 1943"` on screen from **`0.0 s`** (`subjectNamed = 0.0` written) and `"Willow Run bomber plant"` spoken aloud at **0:07.56–0:09.02** (confirmed by ear).
- **Must-pass 2 — Loud enough (`PASS`):** `-15.5 LUFS`, `-1.4 dBTP` (`scripts/sfx_kit.py mix`).
- **Packaging (`4/4` candidate check, First score 10/10 with 6/6 topic):** Locked 50-char title (`2/2`, J7595/J7648) + J7666 candidate A (`24 IN 1942`, `willow_run_A_v01.jpg`, PR #839; candidates only, awaiting Chief lock) visually verified at 168×94 in `PHONE_COMPARISON_v01.png` (`2/2`: crisp dark top band clear of `21:18` badge, unmistakable B-24 line matching the title).
- **Second opinion (carried from J7595):** `6/10` (`grok-4.7`, blind on `NARRATION_v02`).

---

## 3. Exact Bounded `v02` Fixes (Zero New Narration, GBP 0)

1. **Fix `render_picture_v01.py` line 65 landscape threshold (`1.3 <= ar <= 2.0` -> `1.15 <= ar <= 2.0`):** Restores full-bleed 16:9 framing (WW2 Rule 1) for all 24 high-res 4×5 landscape archive photos (`ar = 1.211–1.290`: `C01`–`C05`, `C07`, `C15`, `L01`, `L02`, `L11`, `L15`–`L17`, `L20`–`L24`, `L29`, `L31`, `L33`, `L34`, `N01`, `N02`), eliminating 70+ pillarboxed shots (~40% of runtime) and 30+ `polish_gate` split-panel fails while keeping genuine portraits (`ar < 1.0`: `L03`, `L04`, `L05`, `L12`, `L19`, `L27`, `N05`) cleanly boxed after 0:60.
2. **Replace portrait center-crops `s009` (0:50.8–0:54.1 `L03`) and `s010` (0:54.1–1:01.3 `L04`) in the first 60 s:** Both decapitate the workers across the top edge during the opening hook question. Swap both to unused landscape Willow Run photos (e.g. `L06`/`L07`/`L08`/`L09`/`L10`, respecting the 60 s repeat gap).
3. **Fix closing shot `s189` (21:14.1–21:17.9) and ending tail/fade:** Replace `L14` (workers eating lunch on stairs with cropped heads and `"DANGER"` sign) over *"Subscribe for more stories on the machines of the Second World War"* with a clean full-bleed Willow Run B-24 or flying B-24 archive photo (respecting ≥60 s gap), and extend the picture + music tail by **2.5 s past `"War."`** (`1277.82 s` -> `~1280.4 s`) with a smooth 2.0–2.5 s fade to black and silence (eliminating the abrupt 56 ms cutoff).
4. **Trim three remaining scan/edge artifacts:**
   - `N05` (`s163`, 17:59): tighten bottom crop `y1` from `0.745` to `0.725` so `K 1782` is removed cleanly instead of sliced in half.
   - `L33` (`s038`, 4:18): shave top 3% to remove the transparency film-edge notch & `232` code (and apply a mild gamma lift so mean luma clears `polish_gate`'s 28.0 near-black floor, or swap to a brighter Fort Worth B-24 shot).
   - `L04` (`s061`, `s116`, `s179`): shave bottom 3% to remove the white bottom-right film-edge triangles (`▲ ▲ ■`) and lift shadows slightly or replace so it clears `polish_gate`'s 28.0 near-black floor.
5. **Replace three featureless grey-fog `F4` film stretches (`s079` 9:09, `s143` 15:50, `s183` 20:30, plus `s171`/`s173` 6.3 s `F4` proximity):** `s183` holds 9.0 s on near-empty grey mist (`luma std 17.21`, `edge 0.004`), and `s079`/`s143` are blurry clouds (`edge 0.0040`/`0.0032`). Swap those three stretches to crisp B-24 archive stills or clear B-24 frames from `F4` (keeping ≥60 s between `F4` uses where possible).
6. **Keep existing VO, captions, and music bed:** Re-mux with the unchanged passed `willow_run_vo_v02.wav` (extending only the trailing 2.5 s music fade-out), exact `captions_v01.srt`, and `-15.5 LUFS / -1.4 dBTP` loudness target.

## For Chief (`codex`)

- `film_scores.json` row `WW2:031` (`cut: v01`) is added in this PR (`scripts/film_score.py` prints `WW2:031 9/10 ready ... first look yes loud enough cut v01`; unit tests pass).
- **Recommended action:** Merge this review PR (and PR #844/#845/#846 as appropriate), order the bounded GBP 0 `v02` picture/ending repair above (estimated ~10–15 min render on Mini scratch, zero VO spend), spot-check `v02` on the changed sections, then stage `v02` on Ben's watch (`jobs.py awaits`) with the `"parts shops"` listening note and Chief-assigned air date.
- **Alternative (Chief's call):** If Chief elects to waive these visual/ending issues, `first_cut_v01` is already verified at 9/10 with both must-passes and can be sent to Ben's watch directly.
