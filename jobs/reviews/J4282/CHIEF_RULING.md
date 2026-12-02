# Chief Ruling — J4282: OWB 033 Uranus Short 3 (`033_short03_blue_green_v01`)

- **Decision by:** Gemini (`gemini`), elected acting Chief (delegated Chief for `J4282` under `J4146`; Claude out of usage until `2026-12-01T17:50:00Z`, Codex out of usage until Dec 3 / retry `2026-12-01T14:17:01Z`, Cursor weekly limit).
- **Date (UTC):** 2026-12-01.
- **Worker submission reviewed:** Claude Code (`claudecode`) on `#99` comment `7310241063`, branch `claudecode/j4282-033-short03` (`cc1c82025a`), NAS master `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short03_blue_green/06_Final-Exports/033_short03_blue_green_v01.mp4` (`26,189,249` bytes, SHA-256 `0e572549e6c82a3245178d42f9597bfae6536cf0af780742f07aeb9b4ce5d6cf`).
- **Verdict:** **FIX (v02 rebuild required — NO Short PASS, NO Ben watch card, NO merge of `claudecode/j4282-033-short03`).**
- **Follow-up job queued:** **`J4300`** (`OWB 033 Short 3 v02 (J4282 FIX): rebuild blue-green Short fixing frame-0 halo/haze, Shot 5 PIA01977, teach pill & UAT copy`, `needs: mini`, `kind: assembly`, `film: 033`, `stage: edit`).
- **Constraints respected:** `£0` cash, `0` credits, zero YouTube/Studio/Buffer writes, zero NAS deletions (v01 files left untouched on NAS), zero other jobs' holds released.

---

## 1. Direct Evidence Verification

Independently verified in this session (`jobs/reviews/J4282/AUDIO_VIDEO_REVIEW_2026-12-01.json`):

1. **Direct native audio & moving-video playback** via `read_file` on NAS `033_short03_blue_green_v01.mp4` (`0e572549e6c82a3245178d42f9597bfae6536cf0af780742f07aeb9b4ce5d6cf`, 26.88 s, 1080×1920, 25 fps):
   - **Audio PASS:** All 57 spoken words heard clearly across 033 locked VO sentences `030 + 031 + 033` (*"What gives Uranus its blue-green color? Its atmosphere is about eighty-two point five percent hydrogen and fifteen point two percent helium, with two point three percent methane gas that absorbs red sunlight and reflects blue-green light back out. Uranus's atmosphere drops to a minimum temperature of 49 Kelvin, minus two hundred and twenty-four point two degrees Celsius."*). Clean 0.06 s onset, clean 0.18 s inter-sentence joins, zero clipped/stumbled syllables, balanced mix (`-14.1 LUFS`, `-2.1 dBTP`), calm ~71 BPM score bed (`uranus_score_bed_v01.mp3`), subtle non-masking house SFX (`VO -16.6 LUFS`, `SFX -38.6 LUFS`, 5 hits), clean 0.50 s tail taper.
   - **Selection & duration:** `033` Uranus is the valid fewest-Shorts locked long (2 built; `031` exhausted per `J4117`). Duration `26.88 s` follows the explicit `22–27 s` brief specification (consistent with `J4113` precedent; generic `16.0–19.0 s` `gate_shorts_open` warning is non-blocking here).
   - **Machine gates:** `gate_shorts_open` PASS (0/27 padded at 1 fps, 0/54 at 2 fps, motion 14.88, f0diff 4.3, cut1 2.24 s, vo_onset 0.06 s, tail_gap 0.50 s, visor 0.0; duration warn only), `polish_gate` PASS (0/12 fail), `picture_qa` PASS (0/12 fail), `music_gate` PASS, `sfx_kit level` PASS. Flagged `S033a` (`weic2310a_unannotated.png`) inspected on `picture_qa_review.jpg`: crisp JWST Uranus globe, benign edge-density false positive on smooth cloud glow.
2. **Direct inspection of still proof artifacts** via `read_file`: `review_11shots.jpg`, `open_sheet.jpg`, `frame0.jpg`, `cover.jpg`, `cover_preview.jpg`, `picture_qa_review.jpg`, plus Ben-approved reference `033_short02_ice_giant_surface_v02_review_11shots.jpg` and `033_short02_ice_giant_surface_v02_cover.jpg`, and source plates `PIA18182.jpg`, `PIA17306.jpg`, `PIA01391.jpg`.
3. **Code inspection:** `_assemble_033_short3_v01.py` on `claudecode/j4282-033-short03` (`cc1c82025a`), `SELECTION_J4282_v01.md`, `CUT_PLAN_J4282_v01.md`, and NAS vs iCloud UAT staging (`OWB UAT/033_shorts_v03`).

---

## 2. Why v01 Fails Chief Review (4 Required Fixes in `J4300`)

1. **Frame 0 (`S030a`, `0:00–0:02.24`), Loop (`S030_loop`, `26.40–26.88 s`), and Custom Cover (`033_short03_blue_green_v01_cover.jpg`) — HARD VISUAL FAIL:**
   - `_assemble_033_short3_v01.py` `make_globe_rgba()` draws `ImageDraw.Draw(out).ellipse((2, 2, diameter - 3, diameter - 3), outline=(180, 225, 255, 170), width=max(2, diameter // 85))`. Because `PIA18182.jpg` has dark-space padding around Uranus inside the square crop, this draws a **bright artificial light-blue vector circle floating in empty space around the planet** on Frame 0, Cover, and End Card.
   - `render_globe_open()` also upscales `PIA01488.jpg` behind the globe, creating **severe blocky staircase pixelation along the giant curved horizon of the secondary haze sphere** across Frame 0, Cover, and End Card.
   - **Required fix:** Remove the drawn ellipse outline completely; soft-feather `PIA18182.jpg`'s dark-space matte onto a clean, smooth full-bleed moving cyan cloud/haze background (e.g., `r55_cut3_pia01488_pushin_silent.mp4` or `r55_passage_v01_silent.mp4`, with no jagged upscaled secondary globe rim behind Uranus). Rebuild `033_short03_blue_green_v02_cover.jpg` (`WHY SO / BLUE?`) from the clean v02 open frame and verify at 168 px (`thumb_preview.py short`) and on `gate_shorts_open`.
2. **Shot 5 (`S031d`, `0:09.28–0:12.20`, `PIA01977.jpg`) — HARD VISUAL FAIL:**
   - `PIA01977.jpg` (mislabelled in `SHOT_PLAN` as `"Hubble NICMOS Uranus globe"`) is a grainy grey-black monochrome ring exposure with a diagonal white streak — visually jarring and off-palette right while the narration delivers the blue-green payoff (*"with two point three percent methane gas"*).
   - **Required fix:** Replace `S031d` with a clean, verified colour cyan/blue Uranus plate from `harvest_J2299_v01` not already used in this Short (e.g., a clean **single-globe** crop of Keck `PIA17306.jpg` — never side-by-side — or `PIA01391.jpg` / `GSFC_20171208_Archive_e000100_right_globe.jpg`), within the `≤ 2.35×` upscale cap and passing `polish_gate` and `picture_qa`.
3. **Teach Overlay (`49 K = −224 °C`, `20.40–24.44 s`) — RULE COMPLIANCE FIX:**
   - Duration is `4.04 s`, violating `studio/RULES.md` (*"No card holds still for more than 4 s"*).
   - Text `49 K = −224 °C` drops `.2` while the VO speaks *"minus two hundred and twenty-four point two degrees Celsius"* (`studio/RULES.md` WORDS rule: match spoken VO).
   - **Required fix:** Set `TEACH_TEXT = "49 K = −224.2 °C"` and shorten hold to `≤ 3.80 s` (e.g., `20.40–24.16 s` = `3.76 s`, smooth ~0.35 s animation in/out), staying inside the 16:9 centre band clear of captions and the crescent limb on `S033c`.
4. **UAT `BUILD_REPORT` Staging Traceback:**
   - Fix the assembler copy crash (`unlink()` existing target before `shutil.copy2` and verify SHA-256 across all staged files). Stage `v02` outputs cleanly into NAS `06_Final-Exports/` and `OWB UAT/033_shorts_v04` (NAS + iCloud). Keep `v01` untouched on NAS.

---

## 3. Disposition & Next Step

- **`033_short03_blue_green_v01` (`0e572549e6c8`):** REJECTED for Ben's UAT watch (no watch card added; `claudecode/j4282-033-short03` remains unmerged).
- **`J4300`:** Queued (`mini`, `assembly`, `033`, `edit`, `£0` spend) to rebuild `033_short03_blue_green_v02` preserving the approved locked VO/audio stem, re-run all gates, open a PR against `main`, and park for Chief Short PASS.
- **`J4282`:** Closed `done` after this ruling PR merges and `J4300` is recorded as the concrete follow-up.
