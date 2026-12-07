# Dated-event Short: December solstice, 21 December 2026 20:50 UTC (v03)

- **Job:** `J4877`, applying the seven fixes in independent review `J4870` FIX (`jobs/reviews/J4870/REVIEW.md`, merged PR #1742 `6f2cff81da3a`) to v02 (PR #1738 head `44c6866e99188e2092c24df0c66fececfb95ef9f`) and Gemini facts `J4869` (PR #1739 head `acf6c93f4fcb14fd18452e72f9492604d2cf5a6f`, flags 1-10).
- **Prepared by:** `claudecode` (worker on the Mac mini, 5 Dec 2026), the original draft author. **Draft only: not locked, no KEEP, no PASS.** Next: `J4878` Gemini facts on this exact text, then `J4879` non-author lock and packaging-panel decision.
- **Prior drafts preserved unchanged** on this branch: v01 `2026-12-21_solstice-closest-to-sun.md`, v02 `..._v02.md` and `2026-12-21_solstice_v02_evidence/`.
- **Spend:** £0. No TTS, no generation, no Studio, YouTube, Buffer or publish change. Text, API and metadata only: no audio heard, no motion perceived, no footage watched.
- **Evidence folder:** `2026-12-21_solstice_v03_evidence/` (search log with start time, candidate metadata, EPIC 2025-12-22 frame list, mock-up script and PNG).

## 1. What changed from v02 (J4870 fixes 1-7)

| Fix | v02 | v03 |
|---|---|---|
| 1 Opening | Subject "Earth" at 0.0 s; surprise "closest to the Sun" ends ≈2.6 s; winter contrast ≈4.4 s | Line 1 opens on the contrast itself: **"Winter begins nearly closest to the Sun"**. Subject "Winter" 0.00-0.37 s; "closest" is word 4, **≈1.11-1.48 s**; "the Sun" ends ≈2.59 s. Honest: the surprise word lands at about 1.1-1.5 s, not strictly under 1.0 s; the lock reviewer rules on it (§3) |
| 2 Scope | "the north ... the Sun stays low" (implied every northern viewer) | The observable payoff is scoped to **one named place, the Alaska Range**, matching the one cleared-candidate low-Sun shot (CIRA, 8 Dec 2025, "The Alaska Range Casts Long Shadows in Winter Light"). Spoken date stays "December twenty-first"; **title says "Dec 21 UTC"**; description gives 20:50 UTC and says it is already 22 December from UTC+4 eastward. No coldest-day claim |
| 3 Gemini flags 1-4 | "13 days"; F4 reference plane imprecise | Description: **"about twelve days"** before perihelion (computed 12 d 5 h 43 min), exact perihelion instant kept. F4 corrected to USNO geometry (§2); the NASA sentence kept as a quote only. Flags 3-4 handled by fix 2 |
| 4 Flags 5, 9 | Caption claimed 6 tokens (was 7); corner credits on screen; "COLD" in cover and title | Caption `**5 MILLION KM** NEARER THAN JULY` = **6 tokens** (`.split()`); **no burned-in credits** (full credits in description only); title has no "cold", cover has no title word; phone-size mock-up supplied (§6) |
| 5 Flag 6 / literal picture | s05 frame was inside s01's 13 frames; SDO under "northern winter starts" | s01 = EPIC **2025-12-21** frames 1-13; s04 = EPIC **2025-12-22** frame `epic_1b_20251222114328` (a different day, disjoint asset). Gap from **end** of s01 (3.70 s) to start of s04 (10.94 s) = **7.24 s**; disjoint assets, so the 10 s same-stretch rule is not triggered, but the gap is recorded honestly. **SDO removed from the cut** (no solar footage under winter words) |
| 6 Flags 7-8 | Short credits | No SDO/SVS shot remains, so no SVS/SDO credit is needed; if a later reviewer restores it, credit is NASA's Scientific Visualization Studio, SVS 4323, AIA 304 Å, June 2015, plus SDO/AIA, EVE and HMI teams. Blue Marble: **NASA/Goddard Space Flight Center/Reto Stöckli** (NASA/NOAA data). EPIC: **NASA EPIC Team** |
| 7 Flag 10 | Fire and low-Sun gaps unnamed | Bounded search run (§5b): **GAP 1 fire: one candidate passes size/length and is commercially licensed (CC BY-SA 4.0)**, share-alike flagged for the reviewer. **GAP 2 low Sun: one candidate (CIRA/NOAA VIIRS loop, Alaska Range, 8 Dec 2025), native 1080×1920, PD-USGov-NOAA on Commons, but only 2.50 s long** (0.70× retime proposed, flagged). Neither is KEEP. "Sourced diagram" fallback deleted |

## 2. Facts (changed or new claims flagged ★ for J4878)

| ID | Claim used | Source and readout |
|---|---|---|
| F1 | December solstice **2026-12-21 20:50 UTC** (Monday) | USNO `https://aa.usno.navy.mil/api/seasons?year=2026` (v02 evidence `usno2026.json`); unchanged |
| F2 | Perihelion **2027-01-03 02:33 UTC** | USNO `?year=2027` (`usno2027.json`); unchanged |
| F2a ★ | **About twelve days** from solstice to perihelion | `2027-01-03T02:33Z − 2026-12-21T20:50Z` = **12 days 5 h 43 min** (Python `datetime`; matches J4870 and Gemini flag 1) |
| F3 | Distances 152,087,774 / 147,164,115 / 147,104,592 km (aphelion / solstice / perihelion, JPL Horizons UT) | v02 `horizons.json`, `hz.py`; rerun by J4870 and J4869; unchanged |
| F3a | 4,923,659 km = 3.237% nearer than July | Arithmetic; unchanged. Spoken "about three percent" |
| F4 ★ | Seasons come from tilt; in December the northern hemisphere is tilted away | **Geometry (USNO, `https://aa.usno.navy.mil/faq/seasons_orbit`):** Earth's rotation axis is tilted about **23.4° from the perpendicular to the orbital plane** (66.6° from the plane itself); equivalently the equator is tilted 23.4° to the ecliptic. **Quote only (NASA Earth Facts):** "Earth's axis of rotation is tilted 23.4 degrees with respect to the plane of Earth's orbit around the Sun. This tilt causes our yearly cycle of seasons." The quote is kept as NASA's wording, not as the geometry |
| F5 | 3.24% of 1 m ≈ 3 cm | Arithmetic; the fire is an analogy for distance only, **not** a heat-transfer claim |
| F6 ★ | "Alaska's low Sun casts long shadows" (at the December solstice) | Solar declination −23.437° at the solstice instant (Gemini J4869 Horizons readout). Noon altitude ≈ 90° − latitude − 23.44°: at **63° N (Alaska Range, Denali 63.07° N)** ≈ **3.5°** (before refraction), so the Sun is very low and shadows are long. Source asset title: "The Alaska Range Casts Long Shadows in Winter Light" (CIRA, 8 Dec 2025). **J4878 to verify the latitude, the altitude arithmetic and that the asset shows the Alaska Range** |
| F7 ★ | Date scope | Spoken "December twenty-first" is the UTC/UK/Europe/Americas date. At 20:50 UTC it is already **22 December at UTC+4 and east**; the title says "Dec 21 UTC" and the description says so |

Not claimed: coldest day; any noon-shadow length; any December-2026 footage; any London or "everyone in the north" visibility.

## 3. Length and answer start (planning estimate, not a VO gate)

- **Spoken words: 46** by `.split()` (`19 + 10 + 4 + 13`; "twenty-first" = 1). Inside 44-52.
- **Estimate (Geminids lock method):** 2.7 words/s plus 0.2 s at each of three line breaks; tail 0.6 s.

| Line | Words | Est. window |
|---|---:|---|
| 1 | 19 | 0.00-7.04 s ("closest" 1.11-1.48 s; "Sun:" ends 2.59 s; "twenty-first," ends 3.70 s) |
| 2 | 10 | 7.24-10.94 s |
| 3 (question) | 4 | 11.14-12.62 s |
| 4 (**answer**) | 13 | **12.82**-17.64 s; tail ≤0.6 s; hard loop to line 1 |

- **Cut ≈18.24 s** (target 17-19). **Answer START ≈12.82 s = 70.3%**, under 13.0 s.
- **Honest margin:** the ratio is about 70.2-70.3% for any steady pace between 2.6 and 2.9 words/s, so it holds only if the tail is ≤0.6 s and the line breaks stay ≈0.2 s. At 2.5 w/s the answer starts ≈13.8 s (fails the 13 s limit). Real word timestamps decide; a failing take is re-read, never padded or relabelled. If the reviewer wants more margin, the one-word trim "casts long shadows" → "casts shadows" is **not** proposed here because it weakens the literal match; the reviewer decides.

## 4. Script

### Spoken script (46 words)

```
Winter begins nearly closest to the Sun: on December twenty-first, Earth is about three percent nearer than in July,
like a fire a metre away, moved three centimetres closer.
So why the cold?
Tilt: the north leans away; Alaska's low Sun casts long shadows, even though
```

- **Opening:** spoken subject ("Winter") at 0.0 s and the surprise ("nearly closest to the Sun") by ≈1.5-2.6 s; the frame-0 caption carries the number from 0.0 s. Not a caption repair: the words themselves now open on the contrast.
- **Loop, read as one passage:** "Tilt: the north leans away; Alaska's low Sun casts long shadows, even though / winter begins nearly closest to the Sun: on December twenty-first, Earth is about three percent nearer than in July, like a fire a metre away, moved three centimetres closer." Line 1 also stands alone as an opening sentence.
- **Answer:** the why-question is spoken (line 3); the answer starts on its first word, "Tilt".
- **Pronunciation:** "twenty-first"; "metre" British; "Alaska's" uh-LASS-kuhz.
- **Fallback line if GAP 2's licence fails** (not proposed for lock; would need its own cleared shot and facts rerun): "Tilt: the north leans away; London's noon Sun climbs just fifteen degrees, even though" (14 words; 51.5° N → ≈15.1°, Gemini J4869). No London footage is cleared, so this is not usable now.

## 5. Picture plan (every shot ≤4 s; 1080×1920 full-bleed; nothing KEEP)

| Shot | Window | Dur | Words under it | Source | Status |
|---|---|---:|---|---|---|
| s01 | 0.00-3.70 | 3.70 | "Winter begins nearly closest to the Sun: on December twenty-first," | NASA DSCOVR EPIC natural colour **2025-12-21**, frames 1-13 (`epic_1b_20251221010436` → `epic_1b_20251221224102`, v02 `epic_2025-12-21.json`). Earth turns the right way (centroid lon 160.7° → −162.8°); centroid lat −28.7°, dark Arctic limb. Credit NASA EPIC Team; terms quoted in v02 (`https://epic.gsfc.nasa.gov/about`). 2048² → centre 1152×2048 → 1080×1920 (downscale). **First-frame motion and crop still to be built and checked**; a frame list is not KEEP. 2025 imagery: never called this year's solstice | Identified |
| s02 | 3.70-7.04 | 3.34 | "Earth is about three percent nearer than in July," | Own `code_graphics.py` true-scale orbit, Earth at July and December positions, **DATA bar** (the one teaching overlay): `JULY: 152.1 MILLION KM` / `DEC 21: 147.2 MILLION KM`. Earth plate: Blue Marble `GSFC_20171208_Archive_e002130.jpg` (NASA/GSFC/Reto Stöckli). Sun plate: a plain own-drawn disc (no SDO) | Own graphic; to build |
| s03 | 7.04-10.94 | 3.90 | "like a fire a metre away, moved three centimetres closer." | **GAP 1 candidate:** Wikimedia Commons `File:Fireplace 1 2021-02-14.webm`, 3840×2160, 15.58 s, SHA-1 `d9364a111f54b0729071b85021f91ee16dafe6bf`, CC BY-SA 4.0, uploader/author account Fastily, recorded 2021-02-13. Crop 1215×2160 centre → 1080×1920 (downscale, no upscale). Window: any 3.9 s inside 0-15.5 s, chosen at build. **Reviewer flag: share-alike.** BY-SA permits commercial use with credit, but an edited clip is an adaptation; the reviewer decides whether BY-SA on that clip is acceptable for a channel Short. Real imagery between the s02 graphic and s04 EPIC, so no back-to-back graphics | Candidate, not KEEP |
| s04 | 10.94-14.67 | 3.73 | "So why the cold? Tilt: the north leans away;" | NASA EPIC natural colour **2025-12-22** single frame `epic_1b_20251222114328` (11:38:39 UTC, centroid lat −28.97°, lon +1.97°: Europe and Africa facing, northern limb in shadow). Slow push toward the dark northern limb, no drawn axis. **Disjoint from s01** (different day). Gap from end of s01 = 7.24 s | Identified; push not built |
| s05 | 14.67-18.24 | 3.57 | "Alaska's low Sun casts long shadows, even though" + tail | **GAP 2 candidate:** Wikimedia Commons `File:The Alaska Range Casts Long Shadows in Winter Light (CIRA 2025-12-08 - nolabels portrait).webm`, **native 1080×1920** (no crop or upscale), **2.502 s**, SHA-1 `db5cc64226306cdca062c1c0aa56ef7b704dbd00`. Commons licence **{{PD-USGov-NOAA}}**; author "JPSS imagery: CSU/CIRA & NOAA/NESDIS"; VIIRS Day/Night Band (NOAA-20, NOAA-21, S-NPP), taken 2025-12-08 23:35 UTC; description "The mountains of the Alaska Range cast their long shadows to the north under the low winter sun." Source page `https://satlib.cira.colostate.edu/weather_media/the-alaska-range-casts-long-shadows-in-winter-light`. **Two flags:** (a) CSU/CIRA is a university co-author, so the PD tag should be checked against the CIRA source page's own terms (J4878); (b) **native length 2.50 s is short of the 3.57 s window**: proposal is a 0.70× retime (no frame repeat); otherwise the reviewer shortens the window or re-plans. Hard loop to s01 | Candidate, not KEEP |

Longest shot 3.90 s (s03). No SDO, no ISS, no diagram, no generated picture. Audio: house SFX and existing own bed; VO and music by later jobs.

### 5b. Bounded footage search log (budget 20 min total; ≤3 candidates per gap; never resets)

- **Started:** 2026-12-05 16:34 UTC (`search_start.txt`). **Used this run:** about 6 minutes of active search (16:34-16:37 UTC plus the retry). **Remaining budget: about 14 minutes.** A resumed run continues from here and does not reset.
- **Searches run** (Commons `list=search`, namespace File, `filetype:video`): "fireplace", "campfire", "winter sun low London", "low winter sun December"; then "winter sun December England", "low sun winter timelapse" (0 results), "December sunset London" (HTTP 429 rate limit). Results in `search1.txt`.
- **GAP 1 candidates examined (metadata read; 4 reads, one over the 3-candidate limit, recorded honestly):**
  1. `Fireplace 1 2021-02-14.webm`: 3840×2160, 15.6 s, CC BY-SA 4.0. **Passes size/length; chosen candidate** (share-alike flag above).
  2. `Fire.ogv`: public domain, 480×640, 9.4 s. Fails: a 9:16 crop needs >3× upscale (limit 2.35×).
  3. `Campfire.webm`: 639×480, 21.1 s, CC BY-SA 4.0. Fails size; people in frame (scout camp).
  4. `Fire burning in a fireplace in Bosnia and Herzegovina (2026)-bs.webm`: 478×850, CC BY-SA 4.0. Fails size (2.26× upscale, borderline, and BY-SA too).
- **GAP 2 candidates:** 1. CIRA Alaska Range 2025-12-08 nolabels portrait: metadata and file-page wikitext read on retry (`cand_lowsun.txt`, `alaska.json`, `alaska_wikitext.txt`): native 1080×1920, 2.50 s, PD-USGov-NOAA; landscape nolabels version 1920×1080, 2.50 s (SHA-1 `bdc604f8...`), same length so no gain. No other GAP 2 candidates examined (1 of 3 used). Still to do: J4878 reads the CIRA source page terms.

## 6. Packaging (for the later independent panel; no PASS)

- **Title (57 characters):** `Why Does Winter Start With Earth Near the Sun? Dec 21 UTC`
- **Frame-0 caption (6 tokens by `.split()`, 0.0-2.0 s, no title words, yellow `5 MILLION KM`):** `**5 MILLION KM** NEARER THAN JULY`
- **Cover text (no title word):** `**3%** CLOSER / STILL COLD?` (yellow `3%`)
- **Title banner:** 9.3-12.2 s, ends 0.6 s before the answer (≈12.82 s).
- **Teaching overlays:** DATA bar in s02 only. **No on-screen credits.**
- **Phone-size mock-up:** `2026-12-21_solstice_v03_evidence/mockup_phone.png` (board), `mockup_phone_frame0.png`, `mockup_phone_cover.png` (1080×1920), made by `mockup.py` (Pillow, Arial Black) from the planned s01 asset only: NASA EPIC `epic_1b_20251221010436.jpg` (SHA-1 `fc45657314b46934662fa790834748bf86060ac5`). No generation. Shows frame 0 and cover at 540×960, phone feed ≈390×693 and shelf tile ≈180×320. Text is fitted to ≤66% of frame width: the frame-0 caption's longer line forces it down to **62 px** (cover 98 px), so **the caption reads small at shelf size; the panel should judge it** (a shorter second line would allow larger type, but that is a packaging call, not made here). Not a PASS.

## 7. Upload package draft (not uploaded; Related conditional; slot provisional)

```json
{
  "type": "short",
  "film": "dated_2026_12_21_solstice",
  "version": "v03",
  "title": "Why Does Winter Start With Earth Near the Sun? Dec 21 UTC",
  "frame0Caption": "**5 MILLION KM** NEARER THAN JULY",
  "coverText": "**3%** CLOSER / STILL COLD?",
  "relatedVideoId": "CONDITIONAL: oASsmqZfWU4 only if actually Public with its current title re-read when packaged; else unset",
  "schedule": {"publishAt": "PROVISIONAL 2026-12-17T11:30:00Z", "eventUtc": "2026-12-21T20:50:00Z"},
  "description": "The December solstice is at 20:50 UTC on Monday 21 December 2026 (already Tuesday 22 December from UTC+4 eastward): the start of astronomical winter in the northern hemisphere and of summer in the southern. Earth is then about 147.2 million km from the Sun, about 4.9 million km (3 percent) closer than in early July, and about twelve days before its closest point of the year (perihelion, 3 January 2027, 02:33 UTC). Seasons come from the tilt of Earth's axis, about 23.4 degrees from upright to its orbit, not from distance: in December the northern hemisphere leans away from the Sun. In Alaska the Sun then stays only a few degrees above the horizon at midday, so even mountains cast long shadows.\n\nSources: US Naval Observatory, Earth's seasons 2026 and 2027 and Earth's seasons and orbit (aa.usno.navy.mil); NASA/JPL Horizons, Earth-Sun distances (ssd.jpl.nasa.gov/horizons); NASA Science, Earth Facts (science.nasa.gov/earth/facts/).\n\nImage credits: Earth from space: NASA EPIC Team (DSCOVR), 21 and 22 December 2025. Earth in the scale graphic: NASA/Goddard Space Flight Center/Reto Stöckli (Blue Marble, NASA and NOAA data). Fire: 'Fireplace 1 2021-02-14' by Fastily, Wikimedia Commons, CC BY-SA 4.0 (creativecommons.org/licenses/by-sa/4.0/). Alaska Range: JPSS imagery, CSU/CIRA and NOAA/NESDIS, 8 December 2025. Scale graphic: Orbit With Ben.",
  "tags": ["winter solstice 2026", "december 21 2026", "why is winter cold", "earth closest to the sun", "perihelion", "earth tilt seasons", "solstice", "space", "astronomy", "orbit with ben"]
}
```

- "shortest day of the year" tag dropped (northern-only and not spoken). The Alaska credit is taken from the Commons file page; if the CIRA source page's own terms do not permit commercial reuse, GAP 2 falls back to the reviewer's options (re-scope words to another cleared shot, or drop the event).
- **Slot:** 17 Dec 2026 11:30 UTC stays provisional (records only, no reservation). Related to Uranus stays conditional. Fresh live calendar, spacing and Related checks belong to the publishing job.

## 8. For the next jobs

1. `J4878` (Gemini facts): every ★ row in §2; title, caption, cover, description; the Alaska latitude/altitude arithmetic and that the CIRA asset shows the Alaska Range on 8 Dec 2025; the CIRA and Commons licence pages for both gap candidates; whether "Winter begins nearly closest to the Sun" is accurate enough given the 59,522 km to perihelion. Never rewrite speech.
2. `J4879` (non-author lock): opening at ≈1.1-1.5 s; the 70.3% answer-start margin; BY-SA on the fire clip; GAP 2 terms; the packaging panel on §6 and the mock-up.
