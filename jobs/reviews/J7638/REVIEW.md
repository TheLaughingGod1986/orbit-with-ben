# J7638 — Independent Check and Film Score: WW2 032 Fw 190 (`first_cut_v03`)

- **Reviewer:** Gemini (`gemini`, Mac mini), independent of narration cut/workprint builder (`claudecode`, J7651) and cut assembler (`codex`, J7637, `ww2` PR #840 on `ww2` main). Worker review only — no film-stage PASS, no merge, no upload, no schedule date.
- **Independence boundary (Chief Claude, 1 Jan 09:46Z):** Everything in `first_cut_v03` is checked independently **except** Gemini's own J7663 moving film clips `M01–M15` (used in shots `43 [M03]`, `107 [M10]`, `118 [M11]`, `148 [M13]`, and `150 [M14]`): for those five shots, **only tool-proven measurements** are reported below (no subjective visual review).
- **Asset checked:** `/Volumes/data/studio-live/ww2/02_Video-Projects/032_Fw-190-Captured-At-Wright-Field/07_Edit/J7637/first_cut_v03/fw190_first_cut_v03_captioned.mp4`
- **Verified SHA-256:** `73e2e12a15901af96f1a172762c8e32af4dec69747eb758c8cd24a4bd2003222` (109,144,684 bytes; matches `FINAL_NAS_CHECKSUMS.json` and iCloud `WW2 UAT` copy byte-for-byte).
- **Stems & sidecar SHA-256 verified:**
  - `fw190_bed_v03.wav`: `476b84c2a5ccf03c71918de9e3acc933d2c294894b9c23cc866c8aeb2fd70d7b`
  - `fw190_mix_v03.wav`: `4f175f30e9fd7c74e7ee767a34dc63b53cbb7c0817e607b1fdc03e564e5ac778`
  - `captions_cut02.srt`: `5f11845c4e12184b9b774b8ed80a133b8cec405fb8746b4cba60fa8875d30f97` (identical to repo `07_Edit/J7637/captions_cut02.srt`)
- **Limits & honesty:** Audio and moving-video checks are **tool-only**; visual inspection covers **still frames extracted directly from the rendered MP4** (all unique non-`M01–M15` photos, all 11 diagrams/quotes, opening 60 s, all J7652 repaired shots, full-res lower-left labels, closing 20 s, and J7636 thumbnails). **No listening or motion review is claimed.** Hearing the cut is Ben's final watch (not held for a listener).
- **Cost:** GBP 0.

---

## Verdict: **READY FOR BEN'S WATCH (`10/10` READY, NO `0`s, BOTH MUST-PASSES GREEN) — PARKED FOR CHIEF**

`fw190_first_cut_v03_captioned.mp4` passes every tool gate (decode, loudness, timing, holds, repeat gaps, archive share, captions, and `polish_gate`), clears both must-passes (**First Look PASS** and **Loud Enough PASS**), scores **10/10** on the five film checks (with **10/10** first score: 6/6 topic + 4/4 packaging), and shows zero blocking visual defects across all inspected non-`M01–M15` frames. Per the J7638 brief, v03 has been staged to iCloud `WW2 UAT` (`73e2e12a`), placed on Ben's watch via `jobs.py awaits` (watch by Mon 18 Jan 18:00 London; target Sat 23 Jan 17:00 London if market check is green), and parked for Chief review/merge.

---

## 1. Independent Tool Checks (Picture, Captions, Sound, Decode)

| Check | Result | Independent Evidence |
|---|---|---|
| Streams & container (`ffprobe`) | **PASS** | `1920×1080`, H.264 High (`yuv420p`, `50/1` CFR, `53,093` frames = `1061.860 s`); AAC LC `48 kHz` stereo (`1061.845 s`, A/V diff `0.0147 s`); `mov_text` (`eng`, `1061.676 s`); faststart `moov` offset `32` |
| Full decode (`ffmpeg -v error -i … -f null -`) | **PASS** | Exited `0`, zero stderr decode errors across all 53,093 frames |
| Mix loudness (`scripts/sfx_kit.py mix`) | **PASS** | **`-15.4 LUFS`, true peak `-1.5 dBTP`** (inside `-16.0` to `-13.0 LUFS`, `≤ -1.0 dBTP`) |
| Cold open, silences, bed & ending tail | **PASS (tool)** | Zero MP4 silences `>1.5 s` at `-45 dB`; zero bed silences `>4.0 s` at `-55 dB`; cold open `0.00–3.15 s` bed mean/max `-91.0 dB`; ending bed fades smoothly (`-40.5` at `1055 s` → `-71.5 dB` at `1061 s`); final 110 ms of MP4 audio (`1061.75–1061.86 s`) drops to `-58.7 dB` mean / `-44.6 dB` max (last spoken cue ends `1061.676 s`, `0.184 s` tail before EOF) |
| Music provenance & cross-repo check | **NOTE FOR CHIEF** | Source `/Volumes/data/studio-live/ww2/00_Brand/Music-Library/_candidates/The Quiet Aftermath - Sir Cubworth.mp3` verified SHA-256 `2a5a34f49d0a7f1d56be507340fa3d51952e27e940334fd38426bc2ec8fd73a2`. Unused in any other OWB/HOS/WW2 film (cross-repo grep confirmed). `finish_mix.py` slices only `0–130 s` (`quiet_safe_loop.wav`), cleanly excluding the `146–180 s` bass chord slams noted in `025/07_Edit/BED_AUDITION_J7485_gemini.md`. **Pre-upload note:** unlike `Thin Places` and `Air on the G String`, no standalone verbatim `MUSIC_LICENCE_*.txt` popup copy is committed for *The Quiet Aftermath* yet (held aside in J7485 before saving a licence file); confirm its YouTube Audio Library `"No attribution is required"` licence popup (and add an approved row to `MUSIC_LIBRARY.md`) before release |
| Captions (`captions_cut02.srt` + embedded `mov_text`) | **PASS** | `333` embedded cues = `333` sidecar cues, `0` text diffs, `0` timing overlaps; **`2,417 / 2,417`** exact token match with `02_Voiceover/cut02/fw190_vo_v02_cut02_WORDS.json` (`type == "word"`). *(Upload-prep note: raw verbatim Scribe ASR tokens include minor spelling quirks such as `"right field"` ×11, `"tow brakes"` at 4:48, `"brake"` at 8:35, `"Lundqvist's"` at 14:35 — optional cleanup on the YouTube sidecar SRT at upload time, not a cut blocker.)* |
| Shot plan (`RENDER_PLAN_picture_v04.json`) | **PASS** | `155` shots, `53,093` frames (`1061.86 s`), `0` frame gaps; **86.98% archive photos** (`923.56 s`), `58.04 s` moving archive (**92.44% total archive**), `67.22 s` diagrams (9 shots), `13.04 s` quotes (2 shots); **max static hold `9.30 s`** (`s155 N20`, `≤ 12 s`); **min canonical-ID & `source_sha256` repeat gap `60.16 s`** (`N00_NHHC_80-G-225134.jpg`, `s39 → s50`, `≥ 60 s`); `0` consecutive diagram/quote shots; first `60 s` 100% archive photos (`0 s` diagrams); final `20.00 s` (`1041.86–1061.86 s`) clean/unlabelled |
| `scripts/polish_gate.py --no-jitter` (all 155 shots) | **PASS (0 real photo fails)** | `11` reported `FAIL`s are **100% false-positive horizontal frame lines on the 9 diagrams and 2 quote cards** (all 11 visually verified clean). **`0` real photo fails, `0` near-black fails, `0` pillarbox/vertical-seam fails.** `8` low-detail `WARN`s: `s16`/`s97` (`N19` authentic grainy gun-camera Fw 190 photo, visually clean), `s64`/`s81`/`s93` (`F3` J7651 gun-camera film, expected sky grain), and `s118`/`s148`/`s150` (`M11`/`M13`/`M14`, reported tool-only below) |
| Moving clips `M01–M15` (tool-only: `s43 M03`, `s107 M10`, `s118 M11`, `s148 M13`, `s150 M14`) | **TOOL-ONLY PASS** | Source reel SHA-256 verified against `SOURCE_HASH_CHECK.json` (`F5` `495d855e…`, `F2` `4def04a5…`, `F4` `9bd757ee…`). Full MP4 decode exit `0`. RGB/luma probe at start/mid/end of all 5 clips confirms **zero black frames and zero green Theora seek corruption**: `s43` (`290.36–295.76 s`, luma `140–155`, `green_excess 0.0`, `polish_gate ok`), `s107` (`710.70–718.96 s`, luma `81.3–140.3`, `green_excess 0.0`, `polish_gate ok`), `s118` (`795.74–804.56 s`, luma `110.9–140.1`, `green_excess 0.0`, `polish_gate WARN edge 0.0087`), `s148` (`994.76–1000.32 s`, luma `132.8–142.0`, `green_excess 0.0`, `polish_gate WARN edge 0.0099`), `s150` (`1007.50–1013.50 s`, luma `107.4–119.1`, `green_excess -0.8..-0.4`, `polish_gate WARN luma std 14.48 / edge 0.0065`). *No subjective visual opinion claimed on M03/M10/M11/M13/M14.* |

---

## 2. Direct Rendered-Frame Inspection (Non-`M01–M15` Assets)

Every unique non-`M01–M15` photo asset, all 11 diagrams/quotes, the full opening 60 seconds, all J7652-repaired shots, full-resolution lower-left labels, and the closing 20 seconds were extracted directly from `fw190_first_cut_v03_captioned.mp4` and inspected:

- **Opening 60 seconds (`s1–s10`):** 10/10 full-bleed 16:9 archive photos, zero pillarboxes/beige borders, zero Nazi insignia in the first 30 seconds (`s1–s6` show US-marked captured Fw 190s and Wright Field buildings/tower — Rule 13 clean).
- **J7652 swaps, folds & truthful labels:** All confirmed rendered in the master:
  - `s16` (`N19`): `Fw 190 in flight over Germany | Archive context (not EB-104)`
  - `s19`, `s73` (swapped from `C11`), `s130` (`N11`): `BMW 801 radial engines | Orly, July 1945 (upkeep context, not EB-104)`
  - `s83`, `s95`: J7652 tail folds applied cleanly (no 1-second photo flashes).
  - `s144` (swapped from `N18`): `USAAF P-51B Mustang in England | 1944 (general context)`
  - `s149` (`S08`): `P-80A Shooting Star | NACA Ames, July 1948`
  - `s1150` (`N01`): `Yeager, Lundquist and Fitzgerald with Bell X-1 | Muroc, 1947-48`
  - `s154` (`S02`): `NACA Bell X-1 #6063 | c. 1952 (not Lundquist's 1948 X-1)` retained through `1041.86 s`
  - `s155–s157` (`1041.86–1061.86 s`): exact final 20.00 s completely free of lower-left source/context labels, closing cleanly on captured Fw 190 photos (`N00_NHHC_80-G-225140`, `C03_NHHC_6005_Patuxent`).
  - *Minor cosmetic note (not a blocker):* `s149`, `s1150`, and `s154` (re-rendered in `clean_ending.py`) use a slightly larger solid-black 28 px lower-left pill compared with the semi-transparent grey pill on earlier shots; all labels are crisp, unclipped, and fully legible at 1920×1080.
- **All 11 diagrams & quote cards (`CODE_01`–`CODE_05`, `QUOTE_01`, `QUOTE_02`):** Crisp navy/parchment typography, zero clipped/colliding labels, zero orphaned arrows, zero internal job IDs or boilerplate. J7624 lock conditions verified: `CODE_05` keeps `Airframe buffeting` and `Heavy elevator` as separate callouts (never "heavy elevator shake"), and `QUOTE_02` quotes Section IX verbatim without claiming Section IX names 140-grade fuel or that fuel ran out.
- **Remaining 10 unique photo assets (`C12`, `S03`, `N05`, `N06`, `N04`, `N21`, `S07`, `C33`, `N23`, `N03`):** All full-bleed 16:9, sharp, zero cropped heads or edge artifacts.

---

## 3. Film Score (`10 / 10` Ready, No `0`s) & Both Must-Passes

| Check | Mark | Evidence (cut02 exact timings, total `1062 s` / `17:41.86`) |
|---|---|---|
| **Opening** | **2 / 2** | `storyStarts = 0.0`, `answerGivenAway = false`. Opens immediately at `0:00.10` on Major Gustav Lundquist flying captured Fw 190 EB-104 at Wright Field (25 Mar – 15 Apr 1944), poses the title question at `0:23–0:32`, the Section IX minimum-testing question at `0:31–0:41`, and the personal combat question at `0:42–0:59`, without revealing the answers. The v04 pre-flight inventory flagged in J7620 is now two concise sentences (`1:44–2:07`, 23 s) |
| **Question held** | **2 / 2** | `questionAsked = true`. All three first-minute questions are restated at the `7:29–7:43` midpoint hinge and held past 75% (`13:16` / `796 s`): the title's own question (*"what America actually found"*) is answered in full at **`14:06` (`846 s`, 79.7%)**, the Section IX report question at **`15:39` (`939 s`, 88.4%)**, and the last first-minute question (*"What happened to him once he went to war?"*) at **`16:17` (`977 s`, 92.0%)** (`answeredAt = 977`) |
| **Someone to follow** | **2 / 2** | `followed = "all through"`. Major Gustav Lundquist anchors every chapter from Wright Field (`0:02`), through cockpit/handling/climb/turn/dive/mock-dogfight tests (`2:34–13:24`), his 26 May 1944 report (`14:07–15:48`), July 1944 shoot-down and POW captivity (`15:58–16:33`), and post-war Thompson Trophy / X-1 test career (`16:33–17:23`) |
| **Planted and paid off** | **2 / 2** | **3 payoffs:** (1) 140-grade fuel & BMW 801-D upkeep (`1:56–2:13`) → Section IX closing recommendation on parts/maintenance (`14:49–15:39`); (2) electric tailplane toggle switch (`4:09–4:45`) → too slow under heavy tight-turn elevator loads + verbatim Section IV.F quote (`9:19–10:18`); (3) Lundquist leaving Ohio for combat over Europe (`0:46–0:59`, `7:16–7:29`) → July 1944 shoot-down and POW captivity (`15:58–16:33`) |
| **Pictures** | **2 / 2** | `longestPicture = 9.3 s` (`s155 N20`, `1041.86–1051.16 s`, `≤ 12 s`), 86.98% archive photos, 92.44% total archive, 0 pillarboxes, 0 real `polish_gate` photo fails, min repeat gap `60.16 s` |
| **Must-pass 1: First look** | **PASS** | `subjectSeen = 0.0`, `subjectNamed = 0.0` written (`7.52 s` spoken). Verified directly from rendered `0:00.04` frame at `1920×1080` and `168×94`: full-bleed US-marked captured Fw 190 (`N00_NHHC_80-G-225140.jpg`) fills the frame cleanly at phone size, with lower-left label `"Captured Fw 190 W.Nr. 6005 | 1944 (not EB-104)"` from `0:00.0` and `"captured German FW 190"` spoken at `7.52–8.80 s` |
| **Must-pass 2: Loud enough** | **PASS** | `loudness = -15.4` LUFS (`-1.5 dBTP`) via `scripts/sfx_kit.py mix` |
| **Packaging (`4/4` -> First score `10/10`)** | **PASS** | Locked 44-char title `"Fw 190: What America Found in a Captured One"` (`2/2`, J7620/J7624) + J7636 candidate A (`032_J7636_A_v01.jpg`, SHA-256 `c5f35cf7…`, `"400 MPH SHAKE"`, visually verified at full size and in `comparison_168.png`: `2/2`, sharp US-marked Fw 190, dark top band clear of duration badge, zero Nazi insignia, matches title & v05 without claiming elevator shake) |
| **Second opinion (J7620)** | `5 / 10` | `grok-4.7` blind on `NARRATION_v04` (31 Dec 2026); the pre-flight inventory it named (`v04` lines 15–19) was cut to two sentences in locked `v05` |

---

## 4. Ben's Watch & Handoff for Chief (`claude`)

- **iCloud UAT copy staged & SHA-256 verified:** `WW2 UAT/032_Fw-190-Captured-At-Wright-Field/fw190_first_cut_v03_captioned.mp4` (`73e2e12a15901af96f1a172762c8e32af4dec69747eb758c8cd24a4bd2003222`).
- **Ben's watch armed (`jobs.py awaits`):** Card `WW2:032`, version `v03`, due **Mon 18 Jan 2027 18:00 London**, target air **Sat 23 Jan 2027 17:00 London** (if market check is green). Watch notes call out listening for narration/Dayton pronunciation, the solo-piano music bed (*The Quiet Aftermath* 0–130 s loop), and the 0.18 s post-speech tail.
- **For Chief (`claude`):**
  1. Review and merge this PR (`film_scores.json` row `WW2:032` + `jobs/reviews/J7638/REVIEW.md`).
  2. Note the two light pre-upload items (no re-render required): (a) record the verbatim YouTube Audio Library `"No attribution is required"` licence popup for *The Quiet Aftermath* (Sir Cubworth) and add its approved row to `ww2/00_Brand/MUSIC_LIBRARY.md`, and (b) optionally clean Scribe homophones (`"right field"`, `"tow brakes"`, `"brake"`, `"Lundqvist's"`) in the YouTube sidecar SRT when building the upload package.
  3. Because Gemini generated `M01–M15`, Chief or another non-Gemini reviewer may confirm `s43/s107/s118/s148/s150` visually if desired (Codex already verified boundary frames in `J7637/FRAME_CHECK.md`, and Ben's watch covers the full cut).
