# J7267 Independent Non-Builder QA: WW2 022 *Yamato* Cut v03

> **Update (2026-12-28):** The Shot 3 crop FIX below was upheld by the Chief (`00:50Z`), rebuilt as **`v03b`** (`e7e03266...`, `ww2` PR `#713`), and independently verified with a **PASS recommendation** in [`REVIEW_v03b.md`](REVIEW_v03b.md).

- **Date:** 2026-12-28
- **Reviewer:** `macbook-2` (Gemini Neon High; independent of cut builder `claudecode` in `J7266`)
- **Film / Card:** `WW2:022` (`022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go`), scheduled `2027-01-05 17:00Z` as `yWXi2WMHj-U` (untouched fallback = `v02`)
- **Candidate reviewed:** `J7266` (`ww2-channel` PR `#704`, branch `claudecode/J7266-yamato-v03`), NAS `/Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/07_Edit/J7266-cut-v03/yamato_cut_v03.mp4`
- **Verdict:** **FIX recommendation (1 item: Shot 3 `80-G-313714` crop cuts *Yamato* completely off the top edge)** — parked for Chief. `film_scores.json` and `jobs.py awaits` are held until the Chief rules.

---

## Summary Table

| Criterion | Result | Evidence |
|---|---|---|
| (1) Sound identical & post-opening frames identical by hash | **PASS** | Audio packet MD5 (`bbe02416...`), decoded PCM MD5 (`ea546512...`), subtitle packet MD5 (`d94169c4...`), SRT SHA-256 (`45e909c5...`) all match `v02` bit-for-bit. Full 14,630-frame `framemd5` diff shows ONLY frames `0..246` (S1) and `492..684` (S3) differ; S2 and all `13,945` frames from `28.542 s` (`685`) to `609.583 s` (`14,629`) are bit-identical to `v02`. |
| (2) `subjectSeen` ≤ 0:03 & `subjectNamed` ≤ 0:10 at phone size (360 px) | **PASS** | At `0.0 s` (`360 px` wide), overhead *Yamato* (`80-G-325953`) spans ~95% of frame width with bow, stern, superstructure, and all three triple 46 cm turrets immediately readable. **`subjectSeen = 0.0 s`**, **`subjectNamed = 0.1 s` spoken** (`"How was the Yamato sunk?"`, cue 1 `00:00:00,100`) and **`0.0 s` on screen** (`"Yamato, Sibuyan Sea, 24 October 1944"`). |
| (3) Labels & dates true to sources; picture fits words spoken over it | **MISS on S3** | **S1 PASS:** `"Yamato, Sibuyan Sea, 24 October 1944"` matches NARA NAID `221951023` / NHHC `80-G-325953`, honestly distinguishing the Oct 1944 photo from the 7 Apr 1945 narration, clear of bottom captions and clean on all 4 edges. **S3 MISS:** `80-G-313714` reused `PREP_FRAMES_v03`'s centre crop `[0, 642, 5734, 3867]`, which cuts *Yamato* (at `y = 0–9%` of the `5734×4508` original) completely off the top of the frame—showing **only** escort destroyer *Fuyuzuki* firing her aft 10 cm guns while the narrator delivers the title thesis *"Yamato had been built to win a battle between ships. Her attackers were bringing a different kind of fight."* (`0:20.52–0:27.48`). |
| (4) Gates pass | **PASS** | S1 & S3 clean on `polish_gate` and `picture_qa` (independent pixel stats match `POLISH_PICTURE_v04.json` to 4 decimals). Rule 1 independently verified: `83.36%` archive, longest hold `11.92 s` ≤ 12 s, min repeat gap `62.42 s` ≥ 60 s (`80-G-325953` gap `498.88 s`, `80-G-313714` gap `188.08 s`), max uses `2` ≤ 4, first 60 s and last 20 s 100% archive. Sole raw gate FAIL (`S5` `80-G-K-4919` horizontal seam `0.396`) directly inspected at `39.35 s` and confirmed to be the real sea horizon (same accepted finding as `v02` `J6832`). |

---

## 1. Exact File & Stream Verification

Read-only inspection on NAS (`studio-live`):

- **`v03` master:** `07_Edit/J7266-cut-v03/yamato_cut_v03.mp4`
  - Size: `238,558,103` bytes
  - SHA-256: `cddfcf73d3128932f443cd15604fbb89fb9f01ee5d0f8268953261a8c60b5b71` (matches `CUT_v03_BUILD.json`)
- **`v02` baseline:** `07_Edit/J6626-cut-v02/yamato_cut_v02.mp4`
  - Size: `238,977,464` bytes
  - SHA-256: `0a5a3f8b3a5469ddd37d2e0baba8c3ce8970efc5f5b7e730871204b682e5bf42`
- **UAT copy:** `WW2 UAT/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/yamato_cut_v03.mp4` — present in iCloud Drive with matching size `238,558,103` bytes (dataless cloud placeholder on this MacBook, `blocks=0`; NAS SHA-256 verified directly).
- **SRT (`yamato_en-GB_v01.srt`):** `13,309` bytes, SHA-256 `45e909c5836e80814e714a3971edf08bb73567acf189971ff6d87b717c1a9a87` (identical in `v02` and `v03`).
- **`ffprobe` parity (`v02` vs `v03`):**
  - Duration: `609.583333 s` vs `609.583333 s`
  - Video: `h264`, `1920×1080`, `24/1` fps, `14,630` frames (identical)
  - Audio: `aac`, `48000` Hz, `28,575` frames, `609.578667 s` (identical)
  - Subtitles: `mov_text`, `317` frames, `609.448000 s` (identical)
- **Stream MD5 parity (`v02` vs `v03`):**
  - Audio packet MD5 (`-map 0:a:0 -c copy -f md5`): `bbe0241646c1f8a7df83f7e6bac1db7e` — **MATCH**
  - Audio decoded PCM MD5 (`-map 0:a:0 -f md5`): `ea546512186a0ed7db84e9b6bd1ec0f4` — **MATCH**
  - Subtitle packet MD5 (`-map 0:s:0 -c copy -f md5`): `d94169c4c80baff4fef7b00216e4f973` — **MATCH**
- **Full 14,630-frame decoded video `framemd5` comparison (`v02` vs `v03`):**
  - Differing frames: **`440`** total
  - Contiguous differing ranges (0-indexed inclusive):
    - `0..246` (`247` frames = `0.000 s .. 10.292 s`, Shot 1)
    - `492..684` (`193` frames = `20.500 s .. 28.542 s`, Shot 3)
  - Shot 2 (`247..491`, `10.292 s .. 20.500 s`) and every frame from `685` (`28.542 s`) through `14,629` (`609.583 s`, `13,945` frames) are **100% bit-identical** to `v02`.
- **Perception boundary:** Audio was not re-listened to on this pass (verified byte-identical packet + decoded PCM MD5 against already-approved `v02`). Both `v02` (`render_picture_v03.py`) and `v03` (`build_cut_v03.py`) use static holds (`-loop 1`) throughout, matching the film's edit style.

---

## 2. Opening Visual Inspection (Phone Size 360 px & Full 1920×1080)

Extracted and directly visually inspected frames from `yamato_cut_v03.mp4` at `0.0 s`, `3.0 s`, `10.0 s`, `10.35 s` (S2), `20.55 s` (S3), `28.60 s` (S4), and `39.35 s` (S5), plus the original harvested photograph `03_Picture/harvest_v01/archive/80-G-313714.jpg` (`5734×4508`).

- **Shot 1 (`0.000–10.292 s`, `80-G-325953`):**
  - Overhead photograph of *Yamato* spanning ~95% of frame width. Forward twin triple 46 cm turrets, superstructure, aft triple turret, and white bow/stern wake are unmistakable at `360 px` phone width from frame 0 (`0.0 s`).
  - Top-left label `"Yamato, Sibuyan Sea, 24 October 1944"` (Arial Bold 30 pt in dark translucent box, `x=48..~610, y=48..98`) is crisp, clear of the ship and bottom soft captions, accurate to NARA NAID `221951023` / NHHC `80-G-325953` (US Federal PD), and honestly dates the photograph against the 7 April 1945 narration. All four edges are full-bleed dark sea/wake with zero paper mounts, borders, or archive text.
  - **`subjectSeen = 0.0 s`** (PASS ≤ 3 s).
  - **`subjectNamed = 0.1 s` spoken** (`"How was the Yamato sunk?"`, cue 1 `00:00:00,100 --> 00:00:01,880`), and **`0.0 s` on screen** in the label (PASS ≤ 10 s).
- **Shot 2 (`10.292–20.500 s`, `L42-09.06.02`):** Unchanged from `v02`. 7 April 1945, *Yamato* struck under low clouds; fits `"toward her seventy-two-thousand-ton hull. Captain Kosaku Aruga faced them without a friendly fighter overhead."`
- **Shot 3 (`20.500–28.542 s`, `80-G-313714`) — MISS:**
  - Official NHHC caption (`03_Picture/HARVEST_MANIFEST_v01.json`): *"Operation 'Ten-Go': The Japanese battleship Yamato and a destroyer in action with U.S. Navy carrier planes north of Okinawa on 7 April 1945. Yamato appears to be down at the bow and moving slowly after being hit by multiple air attacks. The destroyer is probably Fuyuzuki and appears to have fired her after 10cm guns at the instant this photo was taken."*
  - `HARVEST_MANIFEST_v01.json` explicitly noted: `Two-ship wide combat view (Yamato at top edge y 0-9%, destroyer Fuyuzuki foreground)`.
  - `build_cut_v03.py` reused `PREP_FRAMES_v03.json`'s vertical centre crop `[0, 642, 5734, 3867]` on the `5734×4508` source. Starting at `y = 642` (14.2% down from the top) **cropped *Yamato* (`y = 0–405 px`) completely off the top of the frame**, leaving only the escort destroyer *Fuyuzuki* firing her aft 10 cm guns over empty sea.
  - Narration over S3 (`00:00:20,520 --> 00:00:27,480`): *"Yamato had been built to win a battle between ships. Her attackers were bringing a different kind of fight."*
  - In `v02`, S3 showed *Yamato* (`80-G-325953`) over that title-thesis line; swapping in the centre-cropped `80-G-313714` replaced *Yamato* with a lone destroyer inside the first half minute Ben is watching.

---

## 3. Gate & Timeline Audit

- Independently verified `SHOT_ALLOCATION_v04.json` and `EDIT_TIMELINE_v04.json` against `v03`: only S1 and S3 changed; `72` shots, `14,630` frames, `83.36%` archive (`12,195/14,630`), max hold `11.917 s` (S32 `80-G-316085` ≤ 12.0 s), min repeat gap `62.417 s` (`NH 62585` S39→S48 ≥ 60 s; `80-G-325953` gap `498.875 s`, `80-G-313714` gap `188.083 s`), max asset uses `2` (≤ 4), first 60 s all archive (8 shots), last 20 s all archive (3 shots).
- Independently recomputed `polish_gate` luma/edge statistics on `yamato_cut_v03.mp4` (`960×540` gray):
  - S1 (`5.15 s`, `80-G-325953`): `mean=68.85, std=73.74, p95=208, edge=0.2174` (matches `POLISH_PICTURE_v04.json`, clean)
  - S2 (`15.40 s`, `L42-09.06.02`): `mean=126.79, std=86.40, p95=240, edge=0.0035` (unchanged low-detail WARN from `v02`)
  - S3 (`24.52 s`, `80-G-313714`): `mean=96.37, std=62.65, p95=207, edge=0.4472` (matches `POLISH_PICTURE_v04.json`, clean)
  - S5 (`39.35 s`, `80-G-K-4919`): `mean=134.89, std=76.79, p95=246, edge=0.0115` — directly inspected frame at `39.35 s`; the raw `split panel: horizontal seam at 0.396` FAIL is the real ocean horizon behind *USS Hutchins* (DD-476), identical to the accepted `v02` (`J6832`) ruling.

---

## 4. Exact Fix for `J7266` (Recommended) & Chief Options

### Recommended: 1-item rebuild (`v03b`, GBP 0)
1. **S3 (`20.500–28.542 s`, frames `492..684`, `80-G-313714`):** Change ONLY Shot 3's crop of `03_Picture/harvest_v01/archive/80-G-313714.jpg` (`5734×4508`) from `(0, 642, 5734, 3867)` to **`(0, 10, 5734, 3235)`** (`5734×3225` → `1920×1080`, Lanczos, `0.335×` downscale; trims the 1-px bright scan line at `y=0`).
   - Independently rendered and inspected in scratch: places **both *Yamato* (top-centre, pagoda mast and hull down at the bow, smoking) and escort destroyer *Fuyuzuki* (mid-left, firing aft 10 cm guns)** cleanly in the 16:9 frame, clean on all four edges, polish stats `mean=123.99, std=73.56, edge=0.3855` (clean, zero seams/warns).
2. Keep S1 (`80-G-325953` with `"Yamato, Sibuyan Sea, 24 October 1944"` label), S2, and every frame from `28.542 s` (`frame 685`) to the end—including S27 (`216.62 s`)—bit-identical to `v02`/`v03`, with audio and captions stream-copied from `v02`.
3. Write the new master to a **new** version path/filename (never replacing `yamato_cut_v03.mp4` on the NAS): `07_Edit/J7266-cut-v03b/yamato_cut_v03b.mp4` and `WW2 UAT/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/yamato_cut_v03b.mp4`, re-run gates and hash checks, update `ww2-channel` PR `#704`, and return to `J7267` for quick recheck, `film_scores.json` update, and `jobs.py awaits` (due `2027-01-03 12:00` London; airs `2027-01-05 17:00Z`).

### Chief override option (if no rebuild is wanted)
If the Chief rules that reusing the already-approved `v02` centre crop `[0, 642, 5734, 3867]` at S3 is acceptable without a rebuild, every other check on `v03` (`cddfcf73...`) has already passed independently (`subjectSeen: 0`, `subjectNamed: 0.1` spoken / `0.0` on screen; audio, captions, and all post-`28.542 s` frames bit-identical to `v02`). The Chief may then merge `ww2` PR `#704`, update `WW2:022` in `05_Analytics/scorecard/film_scores.json` to `cut: "v03"`, `subjectSeen: 0`, `subjectNamed: 0.1`, and set `jobs.py awaits` for Ben (`due 2027-01-03 12:00` London, `airs 2027-01-05 17:00` London, fallback = scheduled `v02` `yWXi2WMHj-U`).
