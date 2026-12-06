# Dated-event Short: December solstice, 21 December 2026 20:50 UTC (v02)

- **Job:** `J4868`, applying the six fixes in elected-Chief `J4867` FIX (`jobs/reviews/J4867/REVIEW.md`, PR #1737 head `05ff507ee2`) to v01 (`2026-12-21_solstice-closest-to-sun.md`, PR #1735 at `a68251bf30`, left unchanged in this branch).
- **Prepared by:** `claudecode` (worker on the Mac mini, 5 Dec 2026). Draft only: **not locked, not a PASS, no footage KEEP.** Next: `J4869` Gemini facts on this exact text, then `J4870` independent lock review.
- **Spend:** £0. No TTS, no generation, no Studio, YouTube, Buffer or publish change.
- **Evidence folder:** `2026-12-21_solstice_v02_evidence/` (USNO JSON, Horizons readouts with full query URLs and the script that made them, EPIC frame list).

## 1. What changed from v01 (REVIEW.md fixes 1-6)

| Fix | v01 | v02 |
|---|---|---|
| 1 Sources | JPL endpoint only; tilt quote not rechecked | Full Horizons query URLs, time scale (`TIME_TYPE='UT'`), readouts and arithmetic (§2 F3). NASA tilt quote re-read 5 Dec with its reference plane ("the plane of Earth's orbit") |
| 2 Scope | "as winter starts"; unqualified title; noon-shadow payoff "longest of the year" for everyone | Speech says **"northern winter"** and **"the north leans away"**; title names **the North**. Shadow payoff **dropped** (polar night has no noon Sun; tropics differ). Payoff is now "the Sun stays low" for the north, sourced to NASA (F4). No coldest-day claim anywhere |
| 3 Answer start | 9.8 s / 18.2 s = 53.8% | Setup compressed; the why-question is spoken, then the direct answer "**Tilt**" starts at **≈12.82 s of ≈17.86 s = 71.8%**, after the banner ends (12.2 s). No silence padding, no relabelling (§3) |
| 4 Loop and length | Two standalone sentences; 43/41-word trims | Last line runs grammatically into line 1 as one sentence (§4). **45 words.** Trims A and B **removed**; the one-metre denominator stays in the only version |
| 5 Picture | 4.2 s final shot; ISS limb as shadow fallback; axis line + DATA bar | Every shot ≤3.8 s; no ISS shot at all; DATA bar is the **only** teaching overlay (axis line removed). Two **named footage gaps** (fire, low winter Sun), none KEEP (§5) |
| 6 Packaging | Caption counted as 3 tokens (was 4); fragment caption; Uranus public state asserted | New caption is a readable fact sentence (§4, 6 tokens counted). Title recounted (56 chars). Related to Uranus is **conditional only** (§6) |

## 2. Facts (re-read 5 Dec 2026; not a Gemini pass)

| ID | Claim used | Source and exact readout |
|---|---|---|
| F1 | December solstice **2026-12-21 20:50 UTC** | USNO `https://aa.usno.navy.mil/api/seasons?year=2026` (`"tz": 0`, `"dst": false`): `Solstice 12/21 20:50`; also `Aphelion 7/6 17:30`, `Perihelion 1/3 17:15` (2026). Saved `usno2026.json` |
| F2 | Next perihelion **2027-01-03 02:33 UTC** (description only) | USNO `https://aa.usno.navy.mil/api/seasons?year=2027`: `Perihelion 1/3 02:33`. Saved `usno2027.json` |
| F3 | Earth-Sun distance: aphelion 2026-07-06 17:30 UT **152,087,774 km**; solstice 2026-12-21 20:50 UT **147,164,115 km**; perihelion 2027-01-03 02:33 UT **147,104,592 km** | NASA/JPL Horizons API, `COMMAND='399'` (Earth), `CENTER='500@10'` (Sun body centre), `EPHEM_TYPE='VECTORS'`, `VEC_TABLE='3'`, `REF_PLANE='ECLIPTIC'`, `OUT_UNITS='KM-S'`, `TIME_TYPE='UT'`, `TLIST` = the USNO instants. `RG` = range. Exact URLs in `horizons.json`; rerun with `python3 hz.py`. Example (solstice): `https://ssd.jpl.nasa.gov/api/horizons.api?format=json&COMMAND=%27399%27&CENTER=%27500%4010%27&EPHEM_TYPE=%27VECTORS%27&TLIST=%272026-12-21+20%3A50%27&TLIST_TYPE=%27CAL%27&TIME_TYPE=%27UT%27&VEC_TABLE=%273%27&OUT_UNITS=%27KM-S%27&REF_PLANE=%27ECLIPTIC%27&CSV_FORMAT=%27NO%27`. v01's 147,164,123 km was 8 km off (time-scale default); v02 uses the UT query |
| F3a | Arithmetic | 152,087,774 − 147,164,115 = **4,923,659 km** ("5 million km"); ÷ 152,087,774 = **3.237%** ("three percent nearer than July"); solstice − perihelion = **59,522 km** ("almost at its closest") |
| F4 | Tilt causes seasons; the north leans away in December; low Sun = less direct heating | NASA Science, Earth Facts, `https://science.nasa.gov/earth/facts/` (read 5 Dec): "Earth's axis of rotation is tilted 23.4 degrees with respect to the plane of Earth's orbit around the Sun. This tilt causes our yearly cycle of seasons. During part of the year, the northern hemisphere is tilted toward the Sun, and the southern hemisphere is tilted away. With the Sun higher in the sky, solar heating is greater in the north producing summer there. Less direct solar heating produces winter in the south." (Reference plane: the orbit plane, i.e. the ecliptic.) |
| F5 | Scale: 3.24% of one metre = **3.2 cm** ("a fire a metre away, moved three centimetres closer") | Arithmetic on F3a |
| F6 | "the Sun stays low" (north) | At the December solstice the Sun's declination is about −23.4°, its yearly minimum, so the noon Sun is at its lowest of the year at every northern latitude where it rises; north of the Arctic Circle it does not rise (polar night). Follows from F4; **Gemini to check** and to confirm the spoken line's scope ("the north") is accurate enough, given polar night |

Not claimed anywhere: coldest day, a noon-shadow length, a local date other than UTC.

## 3. Length and answer start

- **Spoken words: 45** by `.split()` (`15 + 15 + 3 + 12`; "twenty-first" = 1). Inside 44-52.
- **Estimate (Geminids lock method):** 2.7 words/s plus 0.2 s at each of three line breaks.

| Line | Words | Est. window |
|---|---:|---|
| 1 | 15 | 0.00-5.56 s |
| 2 | 15 | 5.76-11.31 s |
| 3 (question) | 3 | 11.51-12.62 s |
| 4 (**answer**) | 12 | **12.82**-17.26 s; tail ≤0.6 s, hard loop to line 1 |

- **Cut ≈17.86 s** (target 17-19). **Answer START ≈12.82 s = 71.8%** and under 13.0 s. Banner ends 12.2 s, 0.6 s before the answer.
- **Pace window (honest limits):** the three gates (≥70%, ≤≈13.0 s, 17-19 s) all hold for a read at about **2.65-2.8 words/s** with a 0.5-0.6 s tail. At 2.5 w/s the answer starts ≈13.8 s and the cut runs ≈19.2 s (fails); at 2.9 w/s the cut is ≈16.7 s. VO direction: steady, not slow; real word timestamps decide the later VO gate, and a failing take is re-read, not padded.

## 4. Script and package

### Spoken script (45 words)

```
Earth is almost at its closest to the Sun as northern winter starts, December twenty-first.
Three percent nearer than July, like a fire a metre away, moved three centimetres closer.
Why the cold?
Tilt: the north leans away, so the Sun stays low, even though
```

- **Opening surprise, measured whole:** subject "Earth" at ≈0.0 s; "closest to the Sun" ends ≈2.6 s; the contrast "as northern winter starts" ends ≈4.4 s. The frame-0 caption carries the surprise as a fact from 0.0 s. The full spoken surprise is **not** inside 1 s; the lock reviewer rules on it.
- **Loop, as one passage (last line + first line):** "Tilt: the north leans away, so the Sun stays low, even though / Earth is almost at its closest to the Sun as northern winter starts, December twenty-first." Line 1 also stands alone as the opening sentence.
- **Answer:** the why-question is spoken (line 3); the direct answer starts on its first word, "Tilt".
- **Pronunciation:** "twenty-first"; "metre" British.

### Packaging (for the later independent packaging panel; no PASS here)

- **Title (56 characters, plain question, subject + date):** `Why Is the North Cold on Dec 21 With Earth Near the Sun?`
- **Frame-0 caption (6 tokens, 0.0-2.0 s, no title words, yellow `5 MILLION KM`):** `**5 MILLION KM** CLOSER THAN IN JULY`
- **Cover text:** `**3%** CLOSER / STILL COLD?` (yellow `3%`)
- **Title banner:** 9.3-12.2 s (v01 window; ends before the answer at ≈12.82 s).
- **The one teaching overlay (DATA bar, shot s03, ≈6.0-8.9 s):** `JULY: 152.1 MILLION KM` / `DEC 21: 147.2 MILLION KM`. No axis line or other teaching graphic.
- **Corner credits** (not overlays): `NASA EPIC Team` on EPIC shots, `NASA/SDO` on SDO, source credits on the gap shots once cleared.

## 5. Picture plan (no shot over 4 s; literal footage; gaps named, nothing KEEP)

All 1080×1920 full-bleed, no bars or blur-pad. First cut at 2.6 s.

| Shot | Window | Dur | Words under it | Source | Status |
|---|---|---:|---|---|---|
| s01 | 0.00-2.60 | 2.60 | "Earth is almost at its closest to the Sun" | NASA DSCOVR EPIC natural colour, **2025-12-21**, 13 frames from `https://epic.gsfc.nasa.gov/api/natural/date/2025-12-21` (list saved `epic_2025-12-21.json`). Order by `date` ascending (`epic_1b_20251221010436` 00:59:48 → `epic_1b_20251221224102` 22:36:13); centroid longitude falls 160.7° → −162.8°, so the frames turn Earth the right way. Centroid lat −28.7°: the southern hemisphere faces the Sun and the Arctic sits on the dark limb (December lighting). Fetch with `02_Video-Projects/027_What-If-Earth-Stopped-Spinning/07_Edit-Project/fetch_epic_v01.py --day 2025-12-21`. Licence: EPIC "Image Use Policy: Materials published by the NASA EPIC Team, including imagery, are freely available for re-production or re-use, including commercial purposes. We ask that the NASA EPIC Team be given credit" (`https://epic.gsfc.nasa.gov/about`, read 5 Dec). Crop: centre 2048→1152×2048 window then scale to 1080×1920, whole disc not needed; keep the dark northern limb in frame. 2025 imagery, not 2026: lighting geometry repeats; caption/description never call it this year's solstice | Source identified; motion/crop not yet built or checked |
| s02 | 2.60-5.76 | 3.16 | "...as northern winter starts, December twenty-first." | NASA SDO Sun motion from the 031 harvest (`031_.../07_Edit-Project/harvest_sdo_motion_v01.py`; 031 records NASA/SDO corner credit). **Licence quote not re-read in this job:** facts/clearance job to read SDO's data-use page and record the exact words before KEEP | Source identified; terms to quote |
| s03 | 5.76-8.90 | 3.14 | "Three percent nearer than July," | Own `code_graphics.py` true-scale orbit (near-circle; Earth at July and December positions; Sun plate SDO, Earth NASA Blue Marble `pool_v01/earth/GSFC_20171208_Archive_e002130.jpg`) + **DATA bar** | Own graphic; to build |
| s04 | 8.90-11.51 | 2.61 | "like a fire a metre away, moved three centimetres closer." | **GAP 1: real footage of a fire (hearth or campfire) seen from about a metre**, ≥1080 px tall after 9:16 crop, native motion ≥2.7 s, no people's faces, no logos. None on disk (grep of project notes found none). Search order per AGENTS "Missing footage fallback": project/NAS → (no agency archive fits) → Wikimedia Commons / Pexels / Pixabay with the asset's own licence page quoted. Budget 20 min, ≤3 candidates. If none passes, Chief decides (sourced diagram of the 3 cm on 1 m, or another literal shot) | **Named gap, not KEEP** |
| s05 | 11.51-15.30 | 3.79 | "Why the cold? Tilt: the north leans away," | EPIC 2025-12-21 single frame (a different frame from those in s01, e.g. `epic_1b_20251221115249`), slow push toward the dark northern limb; the real lighting shows the north tipped away. **No drawn axis line** (one-overlay limit). Starts 11.5 s after s01 starts (10 s reuse rule) | Source identified; push not built |
| s06 | 15.30-17.86 | 2.56 | "so the Sun stays low, even though" + tail | **GAP 2: real footage of a low midday winter Sun** at a northern mid-latitude (December or within ~3 weeks of the solstice; date and place on the asset page), native motion ≥2.6 s, 9:16 croppable. Same search order and budget as GAP 1, counted separately. **Not** an ISS limb, not generated. If none passes, Chief decides | **Named gap, not KEEP**; hard loop to s01 |

Longest shot 3.79 s (s05). Audio: house SFX `scripts/sfx_kit.py`, existing own bed; VO and music by later jobs.

## 6. Slot and Related (provisional, records only)

- **Provisional slot: Thursday 17 December 2026, 11:30 UTC** (4 d 9 h 20 min before the event). `UPLOADS.json` read 5 Dec: Shorts 14, 16, 18, 19, 21 Dec at 11:30Z and a long 16 Dec 18:00Z; nothing on 15 or 17 Dec; no "solstice" in `UPLOADS.json` or `film_briefs.json`. Records only, not a live Studio calendar read. The publishing job rechecks the live calendar, object and parent spacing before any reservation. Not an upload, schedule or cadence approval.
- **Related video (conditional):** Uranus long `oASsmqZfWU4` only if, when the package is built, it actually reads Public and its current title is re-read then. The board shows 033 with Ben's UAT watch pending and its own Shorts plans revised to January (J4755); this draft does not assert any future public state. If it is not Public, leave Related unset.
- **Work-back (unchanged from REVIEW.md):** Gemini facts 7 Dec, lock decision 8 Dec, readiness cutoff 9 Dec (else reviewer decides feasibility or drops the event), finished-cut watch target 14 Dec.

## 7. Upload package draft (not uploaded)

```json
{
  "type": "short",
  "film": "dated_2026_12_21_solstice",
  "version": "v02",
  "title": "Why Is the North Cold on Dec 21 With Earth Near the Sun?",
  "frame0Caption": "**5 MILLION KM** CLOSER THAN IN JULY",
  "coverText": "**3%** CLOSER / STILL COLD?",
  "relatedVideoId": "CONDITIONAL: oASsmqZfWU4 only if Public when packaged",
  "schedule": {"publishAt": "PROVISIONAL 2026-12-17T11:30:00Z", "eventUtc": "2026-12-21T20:50:00Z"},
  "description": "The December solstice is at 20:50 UTC on Monday 21 December 2026: the start of astronomical winter in the northern hemisphere and of summer in the southern. Earth is then about 147.2 million km from the Sun, about 4.9 million km (3 percent) closer than in early July, and only 13 days before its closest point of the year (perihelion, 3 January 2027, 02:33 UTC). Seasons come from Earth's 23.4-degree tilt, not its distance: in December the northern hemisphere leans away from the Sun, so the Sun stays low in northern skies and its light arrives less directly.\n\nSources: US Naval Observatory, Earth's seasons 2026 and 2027 (aa.usno.navy.mil); NASA/JPL Horizons, Earth-Sun distances (ssd.jpl.nasa.gov/horizons); NASA Science, Earth Facts (science.nasa.gov/earth/facts/).\n\nImage credits: NASA EPIC Team (DSCOVR); NASA/SDO; NASA Goddard (Blue Marble); [fire and low-Sun credits once cleared]. Scale graphic: Orbit With Ben.",
  "tags": ["winter solstice 2026", "december 21 2026", "shortest day of the year", "why is winter cold", "earth closest to the sun", "perihelion", "earth tilt seasons", "solstice", "space", "astronomy", "orbit with ben"]
}
```

The Related line is omitted from the description until Related is actually set.

## 8. For the next jobs

1. `J4869` (Gemini facts): F1-F6 above, every spoken/caption/title/description line, the EPIC licence quote, SDO terms (not yet quoted), and the F6 scope.
2. `J4870` (lock review): script lock or exact FIX; the 1 s opening-surprise question (§4); footage gaps 1 and 2; packaging panel before any packaging PASS.
