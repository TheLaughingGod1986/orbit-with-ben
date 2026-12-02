# J4088 — Geminids packaging proofs review (J4086, PR #1451)

29 November 2026 · Claude Code (Mini worker, Chief-delegated visual review). Reviewed PR #1451 at `d5712c6f1d` against `05_Analytics/tests/panels/owb-geminids-short-j4015/DECISION.md` (J4049). **This is a recommendation for the Chief, not a PASS or a merge.** The Chief merges #1451 and this branch on the next sweep.

**How I checked:** I looked at the still images and measured frames I pulled out with ffmpeg. I did **not** watch any moving video and did not listen to audio. This session has no moving-video input. The opening low-motion warning, the per-shot picture-QA motion warnings and the v05 footage KEEP are **still OPEN**. They are judged on the assembled, voiced Short and at Ben's watch.

## Integrity

- `shasum -a 256 -c SHA256SUMS.txt` in the NAS proof root: **74/74 OK**, 0 failures.
- Seam proof: `shot6_credit.mp4` has 39 frames at 30 fps. I extracted frame 38 myself and compared it with `shot6_seam_last.png`: PSNR inf (pixel-identical). So the seam proof really is the last encoded ESO frame.

## Verdicts

| Item | Verdict | Why |
|---|---|---|
| Opening crop: clean `y0` fallback (534×950 @ x940,y0, 2.022×) | **KEEP** | `y130.png` shows NASA's burnt-in "Photometric Me…" badge in the lower right, crossing the trail. We can't paint it out (no invented or altered source). At y0 the head sits at y1125 (58.6%), still inside the 34–66% centre band, low. That matches DECISION's own fallback clause: "If no `y` keeps both… keep v05's `y=0` and say so." |
| Frame-0 caption `HOW MANY / METEORS?` (layout, colour, 0.00–0.95 s full, fade to 1.15 s) | **KEEP** | In `opening_0.00.png` and `opening_0.80.png` the caption is clear of the head (ink ends above y451; head at y1125 and y713). In `opening_1.15.png` the caption is gone before the head reaches 23.5% at 1.33 s. The clearance sheet agrees. The meteor is never called a Geminid. |
| Frame-0 168 px stills | **KEEP** (noted) | The portrait 168 px reads: caption legible, head and green trail visible. In the centre crop 168 px you see the head but no caption, because the caption sits above the band (v05 FIX 2 layout, kept by DECISION). This is disclosed, not hidden. |
| Cover text `120 AN HOUR?` (120 yellow #FFE000, rest white, heavy outline, inside centre band) | **KEEP** | Reads in the portrait tile and the centre crop in `thumb_preview.jpg`. Shares no word with the title. No Geminid label. |
| Cover frame: film 13.80 s (src 116.95) | **FIX** | DECISION asks for the frame in 13.6–14.2 s "where the white head and the longest green trail are both inside the centre band". At 13.80 the cover shows a short white dash with almost no green: at phone size it reads as a tick in blue noise. I measured green-trail pixels below the head (same threshold every frame, column band x400–700): 13.80 → 28 rows; 14.00 → 74 rows (head y828, 43%); 14.10 → 138 rows (head y790, 41%); 14.20 → 253 rows (head y718, 37%). All are before the 14.70 s teaching overlay. The later frames carry clearly more of the trail inside the band. |
| ESO credit, two lines, 48 px Arial Bold, x60 y225/278, pill | **KEEP** | `shot3_phone390.png`, `shot4_phone390.png` and `shot6_seam_last_phone390.png`: every character of `ESO/Gianluca Lombardi` / `(glphoto.it)` is legible at 390 px. It sits under the top bar, clear of the right-hand icon column and the bottom title/channel block. (The masks are representative, not live Studio.) |
| Loop seam | **KEEP** | Last ESO frame carries the full credit. The first NASA frame (`seam_first_nasa.png`) is frame 0 with the caption and no credit, on a hard cut. No crossfade. |
| ESO clip list (G7 0–2.8, G3 6–9.55, G4 12–13.3) | **KEEP** | Matches DECISION's Credits paragraph exactly; G6/G9 unused. Later description must use these three URLs. |
| Gates | **Noted, not waived** | polish_gate and picture_qa exit 0 on all five proof clips. `gate_shorts_open.py` FAILs on the silent opening proof (no narrator, 2.40 s duration, first-second motion 7.52 < 10). That is expected for a silent shot proof. Re-run on the assembled, voiced Short. |

## The FIX (queued as J4148)

Cover only. Nothing else in the package changes.

1. Re-pick the cover frame from Shot 5 at film **14.00–14.10 s** (src ≈117.15–117.25). Take the frame with the longest visible green trail where the head and that trail are inside the centre band (y656–1264). Stay before 14.70 s.
2. Keep `120 AN HOUR?` exactly: same colours and outline, inside the centre band. Place it **above the head** with no overlap. The head is at about y790–830 in that window, so the text block must fit in roughly y656 to (head top − 20 px). If it can't fit at a legible size, reduce the point size; never leave the band. If no frame in 14.00–14.10 fits text and head, use 13.90 or the latest frame that does, and record the measurements.
3. Don't change the grade, denoise or enlarge the meteor. Re-run `thumb_preview.py short` and add the new `cover_*` stills + 168 px portrait/centre to the NAS proof root, updating `SHA256SUMS.txt`.

## Conditions that still stand

The v05 footage KEEP (moving-video review), script lock, Rule 16 cohort and the 5 December deadline are unchanged. This review authorises no VO, final Short build, upload, scheduling or spend. Not checked here: any motion, the opening low-motion warning, audio.
