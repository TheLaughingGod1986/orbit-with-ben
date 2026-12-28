# J7267 Independent Non-Builder QA (Recheck): WW2 022 *Yamato* Cut v03b

- **Date:** 2026-12-28
- **Reviewer:** `macbook-2` (Gemini; independent of cut builder `claudecode` in `J7266`, per Chief ruling `2026-12-28 01:54Z`)
- **Film / Card:** `WW2:022` (`022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go`), scheduled `2027-01-05 17:00Z` as `yWXi2WMHj-U` (untouched fallback = `v02`)
- **Candidate reviewed:** `J7266` (`ww2-channel` PR `#713`, branch `claudecode/J7266-yamato-v03b`), NAS `/Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/07_Edit/J7266-cut-v03b/yamato_cut_v03b.mp4`
- **Prior round:** `jobs/reviews/J7267/REVIEW.md` (OWB PR `#2359`, upheld by Chief `2026-12-28 00:50Z` — everything in `v03` passed except Shot 3's centre crop)
- **Verdict:** **PASS recommendation** (technical/independent check only; formal Chief PASS and merges of this OWB PR and `ww2-channel` PR `#713` remain the Chief's). `WW2:022` updated to `v03b` in `05_Analytics/scorecard/film_scores.json` (`9/10 ready`, `subjectSeen: 0`, `subjectNamed: 0` on screen / `0.1` spoken) and `jobs.py awaits` armed for Ben's watch (`WW2:022`, `v03b`, due `2027-01-03 12:00` London; fallback = scheduled `v02`).

---

## Scoped Check Summary (Chief Rulings `00:50Z` & `01:54Z`)

| Criterion | Result | Evidence |
|---|---|---|
| (1) Only frames `492..684` differ from `v03`; sound & captions unchanged | **PASS** | Full `14,630`-frame decoded video `framemd5` diff (`v03` vs `v03b`) shows **exactly `193` differing frames**, contiguous range `492..684` (`20.500–28.542 s`, Shot 3). Frames `0..491` (Shots 1–2) and `685..14,629` (Shots 4–72) are 100% bit-identical to `v03`. Audio packet MD5 (`bbe02416...`), decoded PCM MD5 (`ea546512...`), subtitle packet MD5 (`d94169c4...`), and `yamato_en-GB_v01.srt` SHA-256 (`45e909c5...`) match `v03` and `v02` bit-for-bit. `v03` (`cddfcf73...`) and `v02` (`0a5a3f8b...`) remain untouched. |
| (2) *Yamato* readable at phone size (`360 px`) in Shot 3 (`80-G-313714`) | **PASS** | Extracted frame at `24.52 s` scaled to `360 px` wide directly from `yamato_cut_v03b.mp4`: *Yamato* is plainly visible top-centre (~20% of frame width, dark hull down at the bow, unmistakable pagoda superstructure and aft smoke), above escort destroyer *Fuyuzuki* firing her aft 10 cm guns. Fits `"Yamato had been built to win a battle between ships. Her attackers were bringing a different kind of fight."` (`0:20.52–0:27.48`). Shot 1 (`0.0 s`, `80-G-325953`, unchanged from `v03`) re-verified at `360 px`: **`subjectSeen = 0.0 s`**, **`subjectNamed = 0.0 s` on screen / `0.1 s` spoken**. |
| (3) No border, mount, number or writing at the top edge | **PASS** | Top crop `(0, 18, 5734, 3243)` on the `5734×4508` source starts below the thin white paper edge in rows `0–16`. Direct visual inspection of full `1920×1080` frame, `960×120` zoomed top-left/top-right strips, and `920×320` *Yamato* close-up confirms smooth, continuous bright-sea gradient right to `y = 0` (`y=0..14` mean luma `216.8–218.9`, min `28–38`, max `253–254`), with zero border, mount, number, or writing on any edge. |
| (4) Label / date honesty & gates | **PASS** | Shot 3 carries no text label (same as `v03`/`v02` for 7 April 1945 photos), which is honest: NHHC/NARA `80-G-313714` (US Federal PD) is an authentic 7 April 1945 Operation Ten-Go photograph north of Okinawa matching the narration date. Shot 1 retains `"Yamato, Sibuyan Sea, 24 October 1944"`. Independent Shot 3 `960×540` pixel stats (`mean=121.85, std=73.67, p95=238, edge_gt12=0.5497`) are clean; `POLISH_PICTURE_v05_RAW.txt` (`row 3 80-G-313714 ok`) and `PICTURE_QA_v05_RAW.txt` have zero new failures (sole raw FAIL is unchanged `S5 80-G-K-4919` real sea horizon at `0:39`, accepted in `J6832`/`J7267`). |

---

## 1. Exact File, Stream & Frame-Hash Verification

Read-only verification directly against the NAS masters (`studio-live`):

- **`v03b` master:** `07_Edit/J7266-cut-v03b/yamato_cut_v03b.mp4`
  - Size: `238,348,576` bytes
  - SHA-256: `e7e03266bad7d511ad59163a4a507d0824d41a381a367a9e1f37bb3dd3a926ab` (matches `CUT_v03b_BUILD.json`)
- **`v03` prior candidate (untouched):** `07_Edit/J7266-cut-v03/yamato_cut_v03.mp4`
  - Size: `238,558,103` bytes
  - SHA-256: `cddfcf73d3128932f443cd15604fbb89fb9f01ee5d0f8268953261a8c60b5b71`
- **`v02` scheduled baseline (untouched):** `07_Edit/J6626-cut-v02/yamato_cut_v02.mp4`
  - Size: `238,977,464` bytes
  - SHA-256: `0a5a3f8b3a5469ddd37d2e0baba8c3ce8970efc5f5b7e730871204b682e5bf42`
- **UAT copy:** `WW2 UAT/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/yamato_cut_v03b.mp4` — present in iCloud Drive with matching size `238,348,576` bytes (dataless cloud placeholder on this MacBook, `blocks=0`; NAS SHA-256 verified directly).
- **SRT (`yamato_en-GB_v01.srt`):** `13,309` bytes, SHA-256 `45e909c5836e80814e714a3971edf08bb73567acf189971ff6d87b717c1a9a87` (identical across `v02`, `v03`, `v03b`).
- **`ffprobe` parity (`v03` vs `v03b`):**
  - Duration: `609.583333 s` vs `609.583333 s`
  - Video: `h264`, `1920×1080`, `24/1` fps, `14,630` frames (identical)
  - Audio: `aac`, `48000` Hz, `28,575` frames, `609.578667 s` (identical)
  - Subtitles: `mov_text`, `317` frames, `609.448000 s` (identical)
- **Stream MD5 parity (`v03` vs `v03b`):**
  - Audio packet MD5 (`-map 0:a:0 -c copy -f md5`): `bbe0241646c1f8a7df83f7e6bac1db7e` — **MATCH**
  - Audio decoded PCM MD5 (`-map 0:a:0 -f md5`): `ea546512186a0ed7db84e9b6bd1ec0f4` — **MATCH**
  - Subtitle packet MD5 (`-map 0:s:0 -c copy -f md5`): `d94169c4c80baff4fef7b00216e4f973` — **MATCH**
- **Full `14,630`-frame decoded video `framemd5` diff (`v03` vs `v03b`):**
  - Differing frames: **`193`** total
  - Contiguous differing range (0-indexed inclusive): **`492..684`** (`20.500 s .. 28.542 s`, Shot 3 only)
  - Frames `0..491` (`0.000 s .. 20.500 s`, Shots 1–2) and `685..14,629` (`28.542 s .. 609.583 s`, Shots 4–72) are **100% bit-identical** to `v03`.
  - Combined with the upheld `v02` vs `v03` diff (`jobs/reviews/J7267/REVIEW.md`), only Shot 1 (`0..246`, `0.000–10.292 s`) and Shot 3 (`492..684`, `20.500–28.542 s`) differ from the scheduled `v02` cut; Shot 2 and every frame after `28.542 s` (`13,945` frames) are bit-identical to `v02`.
- **Perception boundary:** Audio was not re-listened to on this pass (verified byte-identical packet + decoded PCM MD5 against already-approved `v02`/`v03`). Shot 3 is a static hold (`-loop 1`, `crf 16`, `-g 48` in `build_cut_v03b.py`), matching the rest of the edit (`mad = 1.78` between first frame `492` and last frame `684` from normal x264 GOP quantization, zero wobble).

---

## 2. Direct Visual Inspection of Shot 3 (`v03b`)

Extracted directly from `yamato_cut_v03b.mp4` and visually inspected:
- `24.52 s` at `360×203` (phone size) and full `1920×1080`
- `28.500 s` (last frame `684`) at full `1920×1080`
- Zoomed top-edge strips (`0..960 × 0..120`, `960..1920 × 0..120`) and *Yamato* close-up (`500..1420 × 0..320`)
- `0.0 s` at `360×203` (re-confirming Shot 1 `80-G-325953` overhead *Yamato* and top-left `"Yamato, Sibuyan Sea, 24 October 1944"` label remain intact)

Findings:
- **Phone-size legibility (`360 px`):** *Yamato* is immediately readable top-centre with her dark elongated hull, prominent pagoda mast, and trailing smoke; escort destroyer *Fuyuzuki* sits mid-left with bright muzzle flash from her aft 10 cm guns. Both ships read clearly without zooming.
- **Top edge & all four borders:** Zero white paper border, zero mount, zero archive number, and zero writing on top, bottom, left, or right edges. Row-by-row top luminance (`y = 0..14`) is smooth bright water (`mean 216.8–218.9`).
- **Date & narration match:** `80-G-313714` is US Navy / NARA / NHHC public domain from 7 April 1945 north of Okinawa (Operation Ten-Go), matching the 7 April 1945 context and the spoken line `"Yamato had been built to win a battle between ships. Her attackers were bringing a different kind of fight."`

---

## 3. Film Score & Ben Watch Action

- Updated `WW2:022` in `05_Analytics/scorecard/film_scores.json` to `cut: "v03b"`, `markedAt: "2026-12-28"`, `markedBy: "gemini (macbook-2)"`, `measured.subjectSeen: 0`, `measured.subjectNamed: 0` (on screen at `0.0 s` in Shot 1 label; spoken at `0.1 s` in cue 1 `"How was the Yamato sunk?"`). `scripts/film_score.py` grades `WW2:022` **`9/10 ready`** with **`first look yes`**.
- Armed `jobs.py awaits J7267` for Ben's watch:
  - Card: `WW2:022`, version `v03b`
  - File: `WW2 UAT/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/yamato_cut_v03b.mp4`
  - What: `"Only the opening pictures changed (0:00-0:10 and 0:20-0:29); the sound and the rest of the film are identical. Watch the first half minute"`
  - Due: `2027-01-03 12:00` London (`2027-01-03T12:00Z`)
  - Airs: `2027-01-05 17:00` London (`2027-01-05T17:00Z`)
  - If not: `"v02 (yWXi2WMHj-U), the version already scheduled on YouTube, airs as planned"`
- **Chief follow-up:** Merge this OWB PR (`REVIEW_v03b.md` + `film_scores.json`) and `ww2-channel` PR `#713` (`claudecode/J7266-yamato-v03b`). No upload or YouTube Studio change before Ben's OK; scheduled `v02` (`yWXi2WMHj-U`) stays untouched as the fallback. GBP 0.
