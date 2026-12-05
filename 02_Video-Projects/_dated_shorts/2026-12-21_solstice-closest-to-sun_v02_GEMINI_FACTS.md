# Independent Gemini Facts Check: December Solstice Dated-Event Short (v02)

- **Job:** `J4869` (follows `J4868` PR #1738; hands off evidence to dependent independent lock reviewer `J4870`)
- **Checked by:** `gemini` (specialist worker on the Mac mini via `agy`, 5 Dec 2026). **Facts, arithmetic, metadata-count, and source/licence audit only — no spoken lines rewritten, no PASS/KEEP/lock ruling, no slot reservation, £0 spend, no TTS/generation, no YouTube/Studio/Buffer change.**
- **Exact draft checked:** `02_Video-Projects/_dated_shorts/2026-12-21_solstice-closest-to-sun_v02.md` and bundled `02_Video-Projects/_dated_shorts/2026-12-21_solstice_v02_evidence/` on PR #1738 (`claudecode/J4868-solstice-v02`, head `44c6866e99188e2092c24df0c66fececfb95ef9f`). Original v01 (PR #1735 `a68251bf30e16b31905768cbe5414c930ce46aca`) and Chief FIX review (`jobs/reviews/J4867/REVIEW.md`, PR #1737 `05ff507ee2`) are untouched.
- **Reproducible live query dump:** `02_Video-Projects/_dated_shorts/2026-12-21_solstice_v02_gemini_evidence/live_verification_2026-12-05.json` (queried live 5 Dec 2026 UTC).
- **J4867 state:** Remains `FIX` / held pending `J4870` independent lock review.
- **Spoken lines modified:** None (strictly preserved verbatim).
- **Media perception disclaimer:** Live API, web, and text/metadata verification only. No video clip was watched and no audio was heard; **no footage clip is marked KEEP**.

---

## 1. Executive Summary (OK / FLAG Counts)

- **Hard factual errors in v02 spoken VO (`§4`):** **0**. USNO UTC solstice (`2026-12-21 20:50 UTC`), 2026 aphelion (`2026-07-06 17:30 UTC`), 2027 perihelion (`2027-01-03 02:33 UTC`), JPL Horizons `UT` Earth–Sun distances (`152,087,774 km`, `147,164,115 km`, `147,104,592 km`), percentage (`3.237%` → `"Three percent"`), 1-metre scale (`3.24 cm` → `"three centimetres"`), hemisphere qualification (`"northern winter"`, `"the north leans away"`), removal of v01's noon-shadow claim, and absence of any coldest-day claim all verify cleanly.
- **Concrete FLAGs for `J4870` independent lock review:** **10** (4 factual/scope precision flags, 1 metadata count error, 5 footage/licence/credit flags):
  1. **FLAG — Elapsed days to perihelion (`§7` Description):** Description says `"only 13 days before its closest point of the year (perihelion, 3 January 2027, 02:33 UTC)"`. Calendar-date difference is `3 Jan − 21 Dec = 13` dates, but exact UTC elapsed duration from `2026-12-21 20:50 UTC` to `2027-01-03 02:33 UTC` is **12 days, 5 hours, 43 minutes (`12.24 days`)** — closer to 12 days than 13.
  2. **FLAG — Tilt reference-plane geometry in internal source note (`§2 F4`):** v02 quotes NASA Science *Earth Facts* accurately verbatim (`"tilted 23.4 degrees with respect to the plane of Earth's orbit around the Sun"`) and repeats `(Reference plane: the orbit plane, i.e. the ecliptic.)`. Geometrically, Earth's rotation axis is tilted **`23.4°` from the *perpendicular (normal)* to the orbital plane** (equivalently, Earth's equatorial plane is tilted `23.4°` to the ecliptic; the axis makes `66.6°` with the orbital plane itself), as stated verbatim by USNO (`https://aa.usno.navy.mil/faq/seasons_orbit`). Public copy (`§4` VO and `§7` description) does **not** misstate the plane (**OK**); the imprecision is in `§2 F4` only.
  3. **FLAG — Polar-night and northern-tropics scope of `"the north leans away, so the Sun stays low"` (`§2 F6`, VO Line 4, Description S3):** Using JPL Horizons apparent solar declination (`−23.43742°` at solstice), noon solar altitude is genuinely low across northern mid-latitudes (London `15.1°`, Edinburgh `10.6°`, New York `25.9°`). However, north of the Arctic Circle (`66.56° N` geometric; `~67.4° N` including standard USNO `34′` horizon refraction + `16′` solar semidiameter so the upper limb never rises), **the Sun does not rise at all (polar night)**; and in the northern tropics (`0°`–`23.44° N`) noon solar altitude is `43.1°`–`66.6°` (yearly minimum, but neither low nor cold). Defensible everyday mid-latitude shorthand, flagged explicitly per `J4869` / v02 `§2 F6`.
  4. **FLAG — Local-date limit for `"December twenty-first"` / `"Dec 21"` (`§4` VO Line 1, Title, `§7`):** Because the solstice occurs at `20:50 UTC` (`3 h 10 min` before midnight UTC), it falls on **Monday 21 December 2026** across the UK (`20:50 GMT`), Europe (`21:50 CET`, `22:50 EET`), and North America (`15:50 EST` to `12:50 PST`), but on **Tuesday 22 December 2026** local time everywhere at **UTC+4 or farther east** (India `02:20 IST`, China `04:50 CST`, Japan `05:50 JST`, Australia `07:50 AEDT`, New Zealand `09:50 NZDT`). Description specifies `20:50 UTC`; VO and Title omit `UTC`.
  5. **FLAG — Frame-0 caption token count error (`§1` & `§4`):** v02 states `6 tokens` for `**5 MILLION KM** CLOSER THAN IN JULY`. Exact space-delimited count is **7 tokens** (`['5', 'MILLION', 'KM', 'CLOSER', 'THAN', 'IN', 'JULY']`), repeating the token-count error class from `REVIEW.md` Fix 6. (Title `56` chars and VO `45` whitespace-separated words are verified exact; also note `5 MILLION KM` in Frame 0 vs `4.9 million km` in description / `152.1 − 147.2 = 4.9` in the DATA bar is valid 0 dp vs 1 dp rounding of `4.924 M km`, and Cover `"STILL COLD?"` shares `"Cold"` with Title.)
  6. **FLAG — EPIC `s01` vs `s05` frame-reuse contradiction (`§5`):** `s01` plans to use all `13` frames from `2025-12-21` (`epic_1b_20251221010436` → `epic_1b_20251221224102`), while `s05` plans `"a different frame from those in s01, e.g. epic_1b_20251221115249"`. Verified live: `epic_1b_20251221115249` is **frame #7 inside that exact 13-frame list**. Furthermore `s05` starts at `11.51 s`, which is `8.91 s` after `s01` ends (`2.60 s`) — check `picture_qa.py`'s 10 s reuse rule if both come from the same clip/source.
  7. **FLAG — SDO (`s02`) exact asset (`SVS 4323`), credit omission, and EUV false-colour note (`§5`, `§7`):** `031`'s `harvest_sdo_motion_v01.py` fetches **NASA SVS 4323** (`June2015LimbLoops_304A_1080p.mp4`, *"Summer Sun from SDO"*, AIA 304 Å extreme-ultraviolet false colour, June 2015). SVS is public domain (`https://svs.gsfc.nasa.gov/help/`) and SDO data are uncopyrighted (`https://sdo.gsfc.nasa.gov/data/rules.php`), but v02's `NASA/SDO` credit omits both SVS 4323's requested credit (`NASA's Scientific Visualization Studio`) and SDO's requested attribution (`Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.`). `1920×1080` requires 9:16 crop/upscale review (not visually inspected here).
  8. **FLAG — Blue Marble (`s03`) official credit omission (`§5`, `§7`):** Verified live on NASA Images API (`GSFC_20171208_Archive_e002130`, *NASA Blue Marble 2007 East*): official credit is **`NASA/Goddard Space Flight Center/Reto Stöckli`** (`based on data from NASA and NOAA`). v02 description writes `NASA Goddard (Blue Marble)`, omitting `Reto Stöckli`. Free reuse explicitly encouraged by NASA; file confirmed on NAS.
  9. **FLAG — On-screen corner credits proposed on a Short (`§4` vs `studio/RULES.md`):** v02 `§4` proposes corner credits (`NASA EPIC Team`, `NASA/SDO`, plus gap credits) on screen. `studio/RULES.md` §Polish pass item 5 explicitly states **`"Shorts carry none."`** None of EPIC, SVS, SDO, or NASA Media Usage Guidelines mandate burned-in on-screen labels when full credit appears in the YouTube description. Requires `J4870`/Chief alignment (only a third-party licence for GAP 1/2 that explicitly rejects description-only credit would warrant a Chief exception).
  10. **FLAG — Unresolved footage gaps (`s04` GAP 1, `s06` GAP 2), invalid `"sourced diagram"` fallback note, and placeholder credit (`§5`, `§7`):** Both GAP 1 (fire) and GAP 2 (low midday winter Sun) remain unnamed/unverified and `[fire and low-Sun credits once cleared]` remains in the description. In `s04`, the parenthetical fallback `"sourced diagram of the 3 cm on 1 m"` would violate `studio/RULES.md` Lesson 7 (sourced diagrams hard-FAIL `picture_qa.py`) AND putting our own code graphic in `s04` right after `s03` (`code_graphics.py`) would violate `studio/RULES.md` *Teach on screen* (`"never two code graphics back to back anywhere in the film, with real moving imagery between them"`).

---

## 2. Public Copy Audit (Every Spoken Line, Title, Caption, Cover, Overlay, Description, Tags)

### 2A. Spoken VO Script (`§4` — 45 whitespace-separated words verified; 46 if splitting `"twenty-first"`; lines quoted verbatim, never rewritten)

| # | Verbatim VO line (`v02`) | Words (`.split()`) | Status | Independent factual verification & notes |
|---|---|---:|---|---|
| 1 | `Earth is almost at its closest to the Sun as northern winter starts, December twenty-first.` | 15 | **OK (local-date note)** | **Solstice date & season start: OK** — USNO `seasons?year=2026` confirms December solstice at `2026-12-21 20:50 UTC` (Monday), marking the start of astronomical winter in the Northern Hemisphere (USNO Seasons FAQ). **"almost at its closest": OK** — JPL Horizons `UT` gives `147,164,115 km` at solstice vs `147,104,592 km` at perihelion (`2027-01-03 02:33 UTC`), a remaining gap of `59,522 km` (`0.039%` of Earth–Sun distance, `1.19%` of the `4,983,182 km` annual swing). **Local-date note (FLAG #4):** At `20:50 UTC`, observers at UTC+4 and eastward experience the solstice instant on 22 Dec local time; UK/Europe/North America are on 21 Dec. |
| 2 | `Three percent nearer than July, like a fire a metre away, moved three centimetres closer.` | 15 | **OK** | **Percentage: OK** — JPL Horizons `UT`: aphelion (`2026-07-06 17:30 UTC`) `152,087,774.32 km`, solstice `147,164,114.74 km`; difference `4,923,659.58 km` = **`3.2374%`** closer than July aphelion (rounds to `3%`; USNO Seasons FAQ also says `"about 3% less"`). **1-metre analogy: OK** — `3.2374% × 100 cm = 3.237 cm` (rounds to `3 cm`). Inverse-square radiant flux gain is `(152.088/147.164)^2 − 1 = +6.80%`; moving an ideal point fire from `1.00 m` to `0.9676 m` yields the exact same `+6.80%` (`+6.28%` at rounded `3 cm`). |
| 3 | `Why the cold?` | 3 | **OK** | Rhetorical transition to the seasonal-cause explanation, scoped by Line 1 (`northern winter`) and Line 4 (`the north`). No coldest-day claim. |
| 4 | `Tilt: the north leans away, so the Sun stays low, even though` | 12 | **FLAG (polar-night & tropics scope)** | **Mechanism & hemisphere: OK** — NASA Science *Earth Facts* and USNO Seasons FAQ both confirm axial tilt (`23.4°`), with the Northern Hemisphere tilted away from the Sun in December, causing lower solar elevation and less direct solar heating. **Scope limit (FLAG #3):** Accurate across northern mid-latitudes (London `15.1°`, New York `25.9°` noon altitude at `dec = −23.437°`), where northern winter is experienced; however, north of `~67.4° N` (Arctic polar night, accounting for refraction + solar semidiameter) the Sun never rises above the horizon at all, and in northern tropics (`0°`–`23.44° N`) noon altitude is `43.1°`–`66.6°`. Flagged for `J4870`; no line rewritten. |

### 2B. Title, Captions, Cover, Overlay, Description & Tags (`§4` & `§7`)

| Element | Verbatim draft text (`v02`) | Status | Independent verification & notes |
|---|---|---|---|
| Title (56 chars verified) | `Why Is the North Cold on Dec 21 With Earth Near the Sun?` | **OK (local-date note)** | Exact length `56` characters verified. Correctly qualifies `"the North"` (Northern Hemisphere) and `"Near the Sun"` (not claiming exact perihelion on Dec 21). **Local-date note (FLAG #4):** `Dec 21` is UTC / UK / Europe / North America date; UTC+4 eastward is Dec 22. |
| Frame-0 hook caption | `**5 MILLION KM** CLOSER THAN IN JULY` | **FLAG (token count & rounding note)** | **Token count error (FLAG #5):** Draft `§1` & `§4` state `6 tokens`; actual space-delimited count is **7 tokens** (`5`, `MILLION`, `KM`, `CLOSER`, `THAN`, `IN`, `JULY`). Zero title words reused (verified). **Value:** `4,923,659.58 km` rounds to `5 million km` at nearest integer million (valid), though DATA bar (`152.1 − 147.2 = 4.9`) and description (`4.9 million km`) show 1 decimal place (`4.9`). |
| Cover text | `**3%** CLOSER / STILL COLD?` | **OK (packaging note)** | `3%` matches `3.237%` rounded. Note for packaging panel/`J4870`: `"COLD"` overlaps `"Cold"` in Title (`studio/RULES.md` §Reference lessons 2: cover text should not repeat title words). |
| Teaching overlay (DATA bar, `s03`) | `JULY: 152.1 MILLION KM` / `DEC 21: 147.2 MILLION KM` | **OK** | Exact 1-dp rounding of JPL Horizons `UT` distances: `152,087,774 km → 152.1 M km` (6 Jul 2026 17:30 UTC), `147,164,115 km → 147.2 M km` (21 Dec 2026 20:50 UTC). |
| Corner credits (`§4` line 74) | `NASA EPIC Team on EPIC shots, NASA/SDO on SDO, source credits on the gap shots once cleared` | **FLAG (rule conflict)** | **FLAG #9:** `studio/RULES.md` §Polish pass item 5 states `"Shorts carry none."` NASA EPIC, SVS, and SDO do not require burned-in on-screen labels when full credit is provided in the description. |
| Description — S1 | `The December solstice is at 20:50 UTC on Monday 21 December 2026: the start of astronomical winter in the northern hemisphere and of summer in the southern.` | **OK** | USNO `seasons?year=2026` confirms `2026-12-21 20:50 UTC`; calendar verified **Monday**; astronomical season start in both hemispheres verified (USNO Seasons FAQ). |
| Description — S2 | `Earth is then about 147.2 million km from the Sun, about 4.9 million km (3 percent) closer than in early July, and only 13 days before its closest point of the year (perihelion, 3 January 2027, 02:33 UTC).` | **FLAG (13 vs 12.24 days)** | Distances (`147.164 M km → 147.2`, diff `4.924 M km → 4.9`, `3.24% → 3 percent`), `"early July"` (`6 July 2026 17:30 UTC`), and perihelion (`3 January 2027, 02:33 UTC`, USNO `seasons?year=2027`) are all **OK**. **FLAG #1:** Elapsed UTC duration from `2026-12-21 20:50 UTC` to `2027-01-03 02:33 UTC` is **`12 days, 5 hours, 43 minutes` (`12.24 days`)**, not 13 full days (`13` is the calendar-date subtraction `Jan 3 − Dec 21`). |
| Description — S3 | `Seasons come from Earth's 23.4-degree tilt, not its distance: in December the northern hemisphere leans away from the Sun, so the Sun stays low in northern skies and its light arrives less directly.` | **OK (scope note)** | `23.4°` tilt, mechanism, hemisphere orientation, and less direct solar heating verified verbatim against NASA Science *Earth Facts* and USNO Seasons FAQ. Does **not** misstate the tilt reference plane. Same polar-night/tropics scope note as VO Line 4 (FLAG #3). |
| Description — Sources | `Sources: US Naval Observatory, Earth's seasons 2026 and 2027 (aa.usno.navy.mil); NASA/JPL Horizons, Earth-Sun distances (ssd.jpl.nasa.gov/horizons); NASA Science, Earth Facts (science.nasa.gov/earth/facts/).` | **OK** | All three official sources verified live and directly support the claims. |
| Description — Image credits | `Image credits: NASA EPIC Team (DSCOVR); NASA/SDO; NASA Goddard (Blue Marble); [fire and low-Sun credits once cleared]. Scale graphic: Orbit With Ben.` | **FLAG (credits & placeholders)** | **FLAG #7, #8, #10:** `NASA/SDO` omits `NASA's Scientific Visualization Studio` (SVS 4323) and SDO's requested team credit (`AIA, EVE, and HMI science teams`); `NASA Goddard (Blue Marble)` omits `Reto Stöckli`; `[fire and low-Sun credits once cleared]` is an unresolved placeholder. |
| Tags | `winter solstice 2026`, `december 21 2026`, `shortest day of the year`, `why is winter cold`, `earth closest to the sun`, `perihelion`, `earth tilt seasons`, `solstice`, `space`, `astronomy`, `orbit with ben` | **OK (hemisphere-tag note)** | No third-party channel names. Note `"winter solstice 2026"`, `"shortest day of the year"`, and `"why is winter cold"` reflect the Northern Hemisphere framing (Southern Hemisphere is summer solstice / longest day). |

---

## 3. Core Astronomical, Physical & Scope Verifications (Exact Quotes & Outputs)

### 3A. USNO UTC Solstice, Aphelion, and 2027 Perihelion
- **Live URLs queried 5 Dec 2026:**
  - `https://aa.usno.navy.mil/api/seasons?year=2026` (`HTTP 200`, `apiversion: "4.0.1"`, `tz: 0`, `dst: false`)
  - `https://aa.usno.navy.mil/api/seasons?year=2027` (`HTTP 200`, `apiversion: "4.0.1"`, `tz: 0`, `dst: false`)
- **Verified exact readouts (byte-for-byte match to PR #1738 `usno2026.json` and `usno2027.json`):**
  - 2026 Perihelion: `2026-01-03 17:15 UTC`
  - 2026 Aphelion: `2026-07-06 17:30 UTC`
  - **2026 December Solstice:** `2026-12-21 20:50 UTC` (**Monday**)
  - **2027 Perihelion:** `2027-01-03 02:33 UTC` (**Sunday**)
- **Independent JPL Horizons solar-observer cross-check at `2026-12-21 20:50:00 UTC`:**
  - Query: `COMMAND='10'` (Sun), `CENTER='500@399'` (Earth geocenter), `EPHEM_TYPE='OBSERVER'`, `TIME_TYPE='UT'`, `QUANTITIES='2,20,31'`, `ANG_FORMAT='DEG'`
  - Output: `2026-Dec-21 20:50:00.000  R.A.=269.99980°  DEC=-23.43742°  delta=0.98373136489741 au  deldot=-0.1217828 km/s  ObsEcLon=269.9998199°  ObsEcLat=+0.0002314°`
  - Confirms apparent solar ecliptic longitude `270.000°` (exact solstice) to within `0.65″` (~15 s), and apparent solar declination `−23.4374°`.
- **Elapsed-time check (FLAG #1):** `2027-01-03T02:33:00Z − 2026-12-21T20:50:00Z = 12 days, 5 hours, 43 minutes (12.2382 days)`. Calendar date difference (`3 Jan − 21 Dec`) is `13`, but elapsed duration is `12.24 days`.

### 3B. Reproducible JPL Horizons Distances, Time Scale (`UT` vs `TDB`), and Arithmetic
- **Method:** Queried `https://ssd.jpl.nasa.gov/api/horizons.api` (`COMMAND='399'` Earth geocenter, `CENTER='500@10'` Sun body centre, `EPHEM_TYPE='VECTORS'`, `VEC_TABLE='3'`, `REF_PLANE='ECLIPTIC'`, `OUT_UNITS='KM-S'`, `CSV_FORMAT='NO'`) at all three USNO instants for both `TIME_TYPE='UT'` and `TIME_TYPE='TDB'`. Full URLs and `$$SOE..$$EOE` blocks saved in `live_verification_2026-12-05.json`.
- **Verified readouts (exact match to PR #1738 `horizons.json`):**

| Event | Instant | `RG` (`TIME_TYPE='UT'`) | `RR` (`UT`) | `RG` (`TIME_TYPE='TDB'`) | Note |
|---|---|---:|---:|---:|---|
| Aphelion 2026 | `2026-07-06 17:30` | `152,087,774.322 km` | `+0.000003 km/s` | `152,087,774.321 km` | `RR ≈ 0` confirms USNO uses `399` vs `500@10` |
| Solstice 2026 | `2026-12-21 20:50` | `147,164,114.742 km` | `−0.121782 km/s` | `147,164,123.168 km` | Proves v01's `147,164,123 km` was `TDB` (`+8.43 km` from `ΔT ≈ 69.18 s`) |
| Perihelion 2027 | `2027-01-03 02:33` | `147,104,592.324 km` | `+0.000001 km/s` | `147,104,592.324 km` | `RR ≈ 0` confirms exact perihelion minute |

- *(Cross-check: Earth–Moon Barycenter `COMMAND='3'` differs by ~1–4 thousand km — `152,088,853 km`, `147,167,876 km`, `147,101,595 km` — confirming `399` geocenter is the matching convention for USNO's aphelion/perihelion table.)*
- **Verified arithmetic (`UT`):**
  - `Aphelion − Solstice` = `4,923,659.58 km` (`4.924 million km` → rounds to `4.9 M km` at 1 dp, `5 M km` at 0 dp).
  - `Solstice − Perihelion` = `59,522.42 km` (`1.194%` of the `4,983,182.00 km` full aphelion–perihelion range; `0.039%` of Earth–Sun distance).
  - Percent nearer than July aphelion = `4,923,659.58 / 152,087,774.32 = 3.23738%` (`3.24%` → `"Three percent"`). *(Note: relative to December distance it is `3.3457%`; full aphelion-to-perihelion swing is `3.2765%`.)*
  - One-metre analogy = `3.23738% × 100 cm = 3.237 cm` → `"three centimetres closer"`.
  - Inverse-square irradiance ratio = `(152.087774 / 147.164115)^2 = 1.06803` (`+6.80%`); moving an idealized point fire from `1.00 m` to `0.9676 m` yields the exact same `+6.80%` (`+6.28%` at rounded `3 cm`).

### 3C. Axial Tilt & Reference Plane (`REVIEW.md` Fix 1, FLAG #2)
- **NASA Science, *Earth Facts*** (`https://science.nasa.gov/earth/facts/`, read live 5 Dec 2026):
  > `"Earth's axis of rotation is tilted 23.4 degrees with respect to the plane of Earth's orbit around the Sun. This tilt causes our yearly cycle of seasons. During part of the year, the northern hemisphere is tilted toward the Sun, and the southern hemisphere is tilted away. With the Sun higher in the sky, solar heating is greater in the north producing summer there. Less direct solar heating produces winter in the south. Six months later, the situation is reversed."`
- **USNO, *The Seasons and the Earth's Orbit*** (`https://aa.usno.navy.mil/faq/seasons_orbit`, read live 5 Dec 2026):
  > `"We have all been taught that the seasons are caused by the 23.4° angular offset (obliquity) between the Earth's axis of rotation and a perpendicular to the Earth's orbital plane with the Sun (see obliquity below)."`
  > `"...the tilt of the Earth's axis of rotation with respect to the perpendicular to its orbital plane."`
- **Verdict:** v02 `§2 F4` quoted NASA accurately, but its parenthetical `(Reference plane: the orbit plane, i.e. the ecliptic.)` misses the key geometric word **perpendicular**: Earth's spin axis is `23.4°` from the *normal (perpendicular)* to the ecliptic (`66.6°` from the ecliptic plane itself), while Earth's *equatorial plane* is inclined `23.4°` to the ecliptic. Public copy (`§4` VO and `§7` description) does not state a reference plane and is **OK**.

### 3D. Coldest-Day Distinction (Seasonal Lag)
- Confirmed **0 occurrences** of `"coldest"` in `§4` and `§7`.
- Verified primary sources confirming solstice ≠ coldest day:
  - **NOAA Climate.gov**, *What's the coldest day of the year? (1981–2010 Normals)* (`https://www.climate.gov/news-features/featured-images/whats-coldest-day-year-1981%E2%80%932010-normals`, read live 5 Dec 2026): `"Historically, the western half of the Lower 48 has its coldest day in December, near the beginning of winter. In contrast, most eastern locations have their coldest day in January."`
  - **National Weather Service (NOAA/NWS Cleveland)**, *The Seasons, the Equinox, and the Solstices* (`https://www.weather.gov/cle/Seasons`, read live 5 Dec 2026): documents seasonal thermal lag between solstices and temperature extrema (~3 weeks later at mid/high continental latitudes).

### 3E. Shadow Removal, Polar Night, Tropics, and Local-Date Limits (FLAGS #3 & #4)
- **Noon-shadow claim:** Confirmed completely removed (`0` occurrences of `"shadow"` or `"longest"` in `§4` and `§7`).
- **Solar noon altitude across northern latitudes on 2026-12-21** (using JPL Horizons apparent declination `−23.43742°`; USNO `https://aa.usno.navy.mil/faq/RST_defs` notes standard horizon atmospheric refraction `34′` plus solar semidiameter `~16′` ≈ `0.83°` for upper-limb visibility):

| Latitude / Place | Geometric noon altitude (`90° − (φ − δ)`) | Upper-limb noon altitude (`+0.83°`) | Fits `"the Sun stays low"`? |
|---|---:|---:|---|
| Equator (`0.00° N`) | `66.56°` | `67.40°` | Yearly minimum north of equator, but high & warm (tropics) |
| Tropic of Cancer (`23.44° N`) | `43.12°` | `43.96°` | Yearly minimum, moderate height (tropics edge) |
| New York (`40.71° N`) | `25.85°` | `26.69°` | **Yes** — genuinely low midday winter Sun |
| London (`51.51° N`) | `15.05°` | `15.89°` | **Yes** — genuinely low midday winter Sun |
| Edinburgh (`55.95° N`) | `10.61°` | `11.45°` | **Yes** — very low midday winter Sun |
| Arctic Circle (`66.56° N`) | `0.00°` | `+0.83°` | Grazing horizon (refraction lets upper limb peek) |
| Tromsø (`69.65° N`) | `−3.09°` | `−2.25°` | **No (polar night)** — Sun never rises above horizon |
| Utqiaġvik (`71.29° N`) | `−4.73°` | `−3.89°` | **No (polar night)** — Sun never rises above horizon |

- **Local-date boundary for `2026-12-21 20:50 UTC`:**
  - **21 December 2026 local:** UTC−12 through UTC+3 (all North/South America, UK `20:50 GMT`, Western/Central/Eastern Europe, Africa, Moscow `23:50 MSK`).
  - **22 December 2026 local:** UTC+3:10 / UTC+4 eastward (UAE `00:50 GST`, India `02:20 IST`, China `04:50 CST`, Japan `05:50 JST`, Sydney `07:50 AEDT`, Auckland `09:50 NZDT`).

---

## 4. Footage Source, Licence & Technical Flags (`§5` & `§7`)

*No video was watched and no clip is marked KEEP.*

| Shot | Proposed source (`v02` §5) | Official licence / terms (verbatim, read live 5 Dec 2026) | Status & Flags for `J4870` |
|---|---|---|---|
| `s01` (`0.00–2.60 s`) & `s05` (`11.51–15.30 s`) | NASA DSCOVR EPIC natural colour `2025-12-21` (`https://epic.gsfc.nasa.gov/api/natural/date/2025-12-21`, 13 frames) | **EPIC About (`https://epic.gsfc.nasa.gov/about`):** `"Image Use Policy: Materials published by the NASA EPIC Team, including imagery, are freely available for re-production or re-use, including commercial purposes. We ask that the NASA EPIC Team be given credit for the original materials."` | **Licence: OK** (commercial YouTube permitted with credit `NASA EPIC Team`; no endorsement). **API/geometry: OK** — 13 frames verified live (`00:59:48` → `22:36:13`), lat `−28.69°` to `−28.87°` (southern hemisphere sunlit, Arctic on dark limb), lon `+160.72°` stepping westward by `~27°` to `−162.77°` (prograde rotation). **FLAG #6:** `s05` asks for `"a different frame from those in s01, e.g. epic_1b_20251221115249"`, which **is frame #7 of the 13 frames planned for `s01`**. Also `s05` starts `8.91 s` after `s01` ends (`2.60 → 11.51 s`); verify against `picture_qa.py` 10 s reuse rule. Note `2025` imagery (not `2026`) is properly undisclosed as `"this year's solstice"`. |
| `s02` (`2.60–5.76 s`) | NASA SDO Sun motion from `031_.../07_Edit-Project/harvest_sdo_motion_v01.py` (**NASA SVS 4323**, `June2015LimbLoops_304A_1080p.mp4`) | **SVS Help (`https://svs.gsfc.nasa.gov/help/`):** `"All of our content is in the public domain (unless otherwise noted), meaning that it is free to download, use, and redistribute for whatever purposes you see fit. For more information, see NASA’s media usage guidelines"` **SVS 4323 (`https://svs.gsfc.nasa.gov/4323/`):** `"Please give credit for this item to: NASA's Scientific Visualization Studio"` (Visualizer: Tom Bridgman, Global Science and Technology, Inc.; Producer: Genna Duberstein, USRA; no rights exception). **SDO Rules (`https://sdo.gsfc.nasa.gov/data/rules.php` & `/gallery/copyright/`):** `"SDO images and movies are not copyrighted unless explicitly noted. The use of SDO images for non-commercial purposes and public education and information efforts is strongly encouraged and requires no expressed authorization. It is requested, however, that any such use properly attributes the source of the images or data as: 'Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.'"` **NASA Media Guidelines (`https://www.nasa.gov/nasa-brand-center/images-and-media/`):** `"NASA content used in a factual manner that does not imply endorsement may be used without needing explicit permission. NASA should be acknowledged as the source of the material."` | **Licence: OK** (public domain / NASA media guidelines, use silently, no implied endorsement). **FLAG #7:** (1) v02 description credit `NASA/SDO` omits `NASA's Scientific Visualization Studio` and SDO's requested team attribution (`AIA, EVE, and HMI science teams`); (2) SVS 4323 is June 2015 false-colour 304 Å extreme-ultraviolet solar-limb footage (`1920×1080`), requiring 9:16 crop/upscale check (`≤2.35×`) and visual verification before KEEP. |
| `s03` (`5.76–8.90 s`) | Own `code_graphics.py` orbit graphic + DATA bar using NASA Blue Marble `GSFC_20171208_Archive_e002130.jpg` + SDO Sun plate | **NASA Images API (`https://images-api.nasa.gov/search?nasa_id=GSFC_20171208_Archive_e002130`):** Title `"NASA Blue Marble 2007 East"`, `"Credit: NASA/Goddard Space Flight Center/Reto Stöckli"`, `"In their hope that these images will inspire people to appreciate the beauty of our home planet and to learn about the Earth system, the developers of these images encourage readers to re-use and re-publish the images freely. NASA images by Reto Stöckli, based on data from NASA and NOAA."` | **Licence & file: OK** (free reuse encouraged; file confirmed on NAS under `2026-11-24_supermoon/.../pool_v01/earth/GSFC_20171208_Archive_e002130.jpg`). **FLAG #8:** v02 description writes `NASA Goddard (Blue Marble)`, omitting `Reto Stöckli` (and NOAA data). |
| `s04` (`8.90–11.51 s`) | **GAP 1:** real fire footage at ~1 m | Unresolved (no asset named) | **FLAG #10:** Named footage gap, not KEEP. Also flag the fallback note `"sourced diagram of the 3 cm on 1 m"`: a *sourced* diagram hard-FAILs `picture_qa.py` (`studio/RULES.md` Lesson 7), and an own `code_graphics.py` graphic in `s04` immediately after `s03` would violate `studio/RULES.md` *Teach on screen* (`"never two code graphics back to back"`). |
| `s06` (`15.30–17.86 s`) | **GAP 2:** real low midday winter Sun at northern mid-latitude | Unresolved (no asset named) | **FLAG #10:** Named footage gap, not KEEP. Description credit placeholder `[fire and low-Sun credits once cleared]` remains unresolved. |

---

## 5. Repo-Record Checks (`§6` Slot & Conditional Related)

- **`00_Brand/Channel-Setup/social/UPLOADS.json` (read 5 Dec 2026):** Confirmed `0` solstice entries, `0` entries on 15 Dec or 17 Dec 2026; Shorts recorded on 14, 16, 18, 19, 21 Dec (11:30Z) and long `7WOH8YGkPgU` on 16 Dec (18:00Z). Matches v02 `§6` (records only, not a live Studio calendar check).
- **`05_Analytics/kanban/film_briefs.json`:** Confirmed `0` solstice entries.
- **`02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/status.json` (`oASsmqZfWU4`):** Confirmed `privacy: "private"`, `publishAt: "2026-12-09T18:00:00Z"`, Ben UAT watch pending, and Shorts revised to January 2027 (`J4755`). Matches v02 `§6` conditional-only wording.

---

## 6. Handoff to `J4870` (Independent Lock Review)

- **Exact v02 draft audited:** PR #1738 (`claudecode/J4868-solstice-v02`, head `44c6866e99188e2092c24df0c66fececfb95ef9f`), `02_Video-Projects/_dated_shorts/2026-12-21_solstice-closest-to-sun_v02.md`.
- **Evidence files in this PR:**
  - `02_Video-Projects/_dated_shorts/2026-12-21_solstice-closest-to-sun_v02_GEMINI_FACTS.md`
  - `02_Video-Projects/_dated_shorts/2026-12-21_solstice_v02_gemini_evidence/live_verification_2026-12-05.json`
- **No ruling issued:** `J4870` / Chief resolves script lock/FIX, evaluates Flags #1–#10 (plus the `§4` 1 s opening-surprise timing and packaging panel), and decides whether GAP 1 and GAP 2 can clear before the 9 Dec readiness cutoff.
