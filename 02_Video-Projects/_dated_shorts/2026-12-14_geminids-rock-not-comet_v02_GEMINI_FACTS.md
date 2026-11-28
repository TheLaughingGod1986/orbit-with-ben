# Independent Gemini Facts Check: Geminids Dated-Event Short (v02)

- **Job:** `J4007` (dependent on `J4006`; hands off to dependent independent reviewer `J4008`)
- **Checked by:** `gemini` (worker on the Mac mini via `agy`, 28 Nov 2026). **Facts/sources audit only — no script rewrite, no PASS/KEEP ruling, no slot lock, no spend, no generation, no VO, no YouTube/Buffer change.**
- **Exact draft checked:** `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v02.md` (commit `4e6251b189`; original v01 `c2a6d4641d` and J4005 Chief FIX review `0c805917d5` unchanged).
- **J4005 state:** `J4005` remains `FIX` and held pending independent review (`J4008`).
- **Spoken lines modified:** None (strictly preserved verbatim).
- **Media perception disclaimer:** This is a live web/PDF/API text-and-metadata verification only. No video clip was watched and no audio was heard; **no footage clip is marked KEEP**.

---

## 1. Executive Summary (OK / FLAG Counts)

- **Hard factual errors in v02 VO (`§4`):** **0**. The v01 `35 km/s` misattribution to Earth is confirmed completely removed from VO, title, captions, cover, overlay, description, tags, and social copy (`0` occurrences).
- **Substantive factual/source FLAGs for `J4008` to weigh:** **6**
  1. **FLAG — Phaethon diameter source conflict (VO Line 2 & Description Sentence 3):** NASA Science *Geminids* still quotes `5.10 kilometers` (`3.17 miles`, pre-radar Hanuš et al. 2016), which backs `"almost fifty football pitches wide"` (`5,100 m ÷ 105 m = 48.6`) and `"about 5 km across"`. However, **JPL Small-Body Database (SBDB)** and the **Dec 2017 JPL Arecibo radar release** adopt **`6.25 ± 0.15 km`** (`~6 km` / `3.6 miles`, Taylor et al. 2019 — ~59.5 pitches at 105 m), derived from the exact Dec 2017 Arecibo radar observations (`PIA22185`) proposed for Shot 2.
  2. **FLAG — Description Sentence 4 viewing-time latitude scope (`"anywhere dark after mid-evening"`):** Accurate for Northern/mid-latitudes (UK/US/CA, where NASA says `"starts around 9 or 10 p.m."`), but IMO `cal2026.pdf` p. 20 states that in the **Southern Hemisphere** (e.g. Australia/NZ) `"the radiant appears only around local midnight or so."`
  3. **FLAG — Description Sentence 4 peak-duration phrasing (`"the broad peak lasts most of the 14th"`):** IMO `cal2026.pdf` p. 21 gives a high-rate plateau (`ZHR >= 100`) of `"roughly 10–12 hours"` centred on `December 14, 14h UT` (historical peak-time variability spans 21 hours: `13 Dec 21h – 14 Dec 18h UT`); NASA separately states `"nearly 24-hour broad maximum"`. Clarify whether description relies on NASA's `"nearly 24-hour"` wording or IMO's `"roughly 10–12 hours"` plateau.
  4. **FLAG — `PIA22185` credit line mismatch & media format (`§5` Shot 2):** Draft writes `NASA/JPL-Caltech/Arecibo Observatory/USRA/NSF`. All live official NASA/JPL pages credit **`Arecibo Observatory/NASA/NSF`** (NSF/USRA partner imagery, not sole federal-employee public domain; credit required, no endorsement). Asset exists as both `1440×960` still JPG and animated GIF (`PIA22185.gif`, 690,563 bytes).
  5. **FLAG — Candidate real-camera footage still unresolved (`§5` Shots 1, 3–6 & Description `Credits:` placeholder):** SVS 20271 is confirmed an animation and properly removed. `images.nasa.gov` search for `geminid`/`geminids` videos returns only 6 monthly JPL *What's Up* magazine shows (no raw real-camera clips). No specific NASA All Sky Fireball Network clip ID/URL is named. **ESO** has 13 verified real-camera 4K Geminid time-lapses (`Geminidstimelapse1`–`Geminidstimelapse13`) under **CC BY 4.0**, but ESO mandates unaltered visible credit (`ESO/Gianluca Lombardi (glphoto.it)`) — J4008/Chief must rule on Shorts credit-placement compliance (`studio/RULES.md` vs ESO CC BY 4.0) and visual/vertical-crop review before any clip is selected.
  6. **FLAG (minor citation precision) — IMO `cal2026.pdf` page-index label (`§6` S3) & ZHR difference:** Draft cites `printed pp. 20–21 (PDF pp. 19–20)` and leaves the quote missing. Verified directly on the 28-page `cal2026.pdf`: printed pp. 20–21 are **1-indexed PDF pp. 20–21** (0-indexed indices 19–20). Also note IMO lists **`ZHR = 150`** (vs NASA's `"120 ... under perfect conditions"`) and active dates `December 4–20` (vs NASA's `Dec. 4 to Dec. 17, 2026`).
- **Confirmed OK items:** Word count (`50` whitespace-separated words: 9+10+7+9+12+3), Title length (`45` chars), `35 km/s` removal + meteor vs Earth velocity distinction, NASA `"Observed Under Dark Skies"` / `"Expect 40 to 50 meteors per hour"` verbatim qualifier, NASA `"120 ... under perfect conditions"` verbatim qualifier, UK & US Moonset verification (`20:02` GMT London / `20:42` EST New York / `21:00` PST Los Angeles on 13 Dec 2026, ~18–20% crescent setting before prime viewing), no clock time in public copy, and `§2` Rule 16 snapshot counts.

---

## 2. Public Copy Audit (Every Spoken Line, Title, Caption, Overlay, Description, Tags, Social)

### 2A. Spoken VO Script (`§4` — 50 whitespace-separated words verified; lines quoted verbatim, never rewritten)

| # | Verbatim VO line (`v02`) | Words | Status | Independent factual verification & notes |
|---|---|---|---|---|
| 1 | `How many Geminids can you really see this December?` | 9 | **OK** | Geminids occur in December 2026 (NASA Science S1: `"Dec. 4 to Dec. 17, 2026 (Peak Dec. 13-14)"`; IMO S3 p. 20: `"Active: December 4–20; Maximum: December 14, 14h UT"`). |
| 2 | `They're grit from asteroid Phaethon, almost fifty football pitches wide.` | 10 | **FLAG (source/scale nuance)** | **Parent body & grit: OK** — NASA Science S1 calls 3200 Phaethon an asteroid (`"Unlike most meteor showers which originate from comets, the Geminids originate from an asteroid: 3200 Phaethon"`) and describes `"the bits and pieces (2-3 gm/cc) that break off to form the Geminid meteoroids"` (also noting scientists discuss it as a possible `"dead comet"` or `"rock comet"`). **Size & scale: FLAG** — `5.10 km` is verbatim on NASA Science S1 (`"3.17 miles (5.10 kilometers) across"`), and `5,100 m ÷ 105 m = 48.57` (`"almost fifty"` using the 105 m FIFA/UEFA top-tier pitch length; IFAB Law 1 allows 100–110 m for international matches → 46.4–51.0 pitches). **However**, JPL SBDB (`3200 Phaethon`) and the Dec 22, 2017 JPL Arecibo radar release adopt **`6.25 ± 0.15 km`** (`~6 km`, Taylor et al. 2019 = ~59.5 pitches at 105 m) from the exact Arecibo observations proposed for Shot 2. For `J4008` to weigh; no line rewritten. |
| 3 | `Earth ploughs through its trail every year.` | 7 | **OK** | Supported by NASA Science S1 (`"Every year Earth passes through these debris trails, which allows the bits to collide with our atmosphere..."`). Confirmed `35 km/s` is absent from this line and all public copy (see §3 below). |
| 4 | `Perfect skies give a hundred and twenty an hour.` | 9 | **OK (note IMO ZHR=150)** | Supported verbatim by NASA Science S1 (`"During its peak, 120 Geminid meteors can be seen per hour under perfect conditions."`). Primary IMO `cal2026.pdf` p. 20 gives `ZHR = 150` (`"ZHR of 100 and more over roughly 10–12 hours"`), so NASA's 120 is conservative and properly qualified with `"Perfect skies"`. |
| 5 | `From somewhere dark, the night of the thirteenth, expect forty or fifty.` | 12 | **OK (precision notes)** | **Rate & qualifier: OK** — NASA Science S1 Fast Facts literally pairs `Observed Under Dark Skies` with `Expect 40 to 50 meteors per hour`. **Night: OK** — matches NASA `"Peak Dec. 13-14"` and IMO's historical peak window `13 Dec 21h – 14 Dec 18h UT`. **Notes for `J4008`:** (a) rates are best at northern/mid-latitudes (lower in Southern Hemisphere, IMO p. 20); (b) because IMO centres the broad peak at `14 Dec 14h UT`, Europe/Asia also gets strong activity on the night of 14–15 Dec; (c) `"an hour"` is carried over from Line 4 (overlay states `40–50 AN HOUR · DARK SKY`). |
| 6 | `So look up.` | 3 | **OK** | Call to observe; no factual claim. |

### 2B. Title, Captions, Cover, Overlay, Description, Tags & Social Copy (`§4`)

| Element | Verbatim draft text (`v02`) | Status | Independent verification & notes |
|---|---|---|---|
| Title (45 chars) | `How Many Geminids Can You See on December 13?` | **OK (minor precision note)** | Exact length 45 chars. `"December 13"` names the starting evening of the primary viewing night (13–14 Dec); IMO's nominal maximum centre is `14 Dec, 14h UT` within the `13 Dec 21h – 14 Dec 18h UT` window. Defensible for UK/US skywatchers heading out Sunday night 13 Dec; note date-span nuance (`13` vs `13–14`) for `J4008`. |
| Frame-0 hook caption | `HOW MANY METEORS?` | **OK** | No factual claim or error. |
| Cover text | `DARK SKIES` | **OK** | Confirmed v01's absolute `NO MOON` promise is gone. Matches NASA dark-sky viewing guidance. |
| Teaching overlay | `40–50 AN HOUR · DARK SKY` | **OK** | Exact match to NASA Science S1 Fast Facts (`Observed Under Dark Skies`: `Expect 40 to 50 meteors per hour`). |
| Description — S1 | `The Geminids peak on the night of 13–14 December 2026.` | **OK** | Supported by NASA S1 (`Peak Dec. 13-14`) and IMO S3 (`2026 December 13, 21h to December 14, 18h UT`, broad maximum centred `14 Dec, 14h UT`). |
| Description — S2 | `Under perfect skies observers can see up to 120 meteors an hour; from a dark site, expect about 40 to 50.` | **OK** | Matches both NASA S1 rate statements with their exact qualifiers. |
| Description — S3 | `They come from asteroid 3200 Phaethon, about 5 km across, not from a comet like most showers.` | **FLAG (source nuance)** | Parent body (`3200 Phaethon`, asteroid vs comet) is **OK**. `"about 5 km across"` matches NASA S1 (`5.10 kilometers`), but conflicts with JPL SBDB / Arecibo 2017 radar (`6.25 ± 0.15 km`, `about 6 kilometers`). |
| Description — S4 | `Look from anywhere dark after mid-evening, and keep looking: the broad peak lasts most of the 14th.` | **FLAG (latitude & duration precision)** | **Two issues:** (1) `"anywhere dark after mid-evening"` holds for Northern/mid-latitudes (NASA: `"starts around 9 or 10 p.m."`; IMO p. 20: `"Well north of the equator, the radiant rises about sunset, reaching a usable elevation already from the local evening hours onwards"`), but **not** the Southern Hemisphere (`"In the southern hemisphere, the radiant appears only around local midnight or so"`, IMO p. 20). (2) `"lasts most of the 14th"` slightly overstates IMO's `ZHR >= 100` plateau duration (`"roughly 10–12 hours"` centred at `14 Dec 14h UT`, i.e., ~08h–20h UT), whereas NASA writes `"a nearly 24-hour broad maximum"`. |
| Description — S5 | `The Moon is a thin crescent that sets early, so it won't spoil the view.` | **OK (verified for UK & US)** | Verified live via Time and Date (`§5` below): New Moon 9 Dec 00:51 UTC; on Sun 13 Dec 2026 the ~18–20% waxing crescent sets at **20:02 GMT** (London), **20:42 EST** (New York), and **21:00 PST** (Los Angeles) — before or right at NASA's 9–10 p.m. observing start and 5–6 hours before the ~02:00 local radiant culmination. On Mon 14 Dec it sets at 21:15–21:57 local (26–29% lit). Aligns with IMO (`"moon-free nights"`, `"broad moon-free maximum"`) and EarthSky (`"about 18% illuminated"`, `"minimal impact"`). |
| Description — Sources | `Sources: NASA Science, Geminids (rates, parent body, size, dates); International Meteor Organization, 2026 Meteor Shower Calendar (maximum and Moon conditions).` | **OK** | Both primary sources verified live; no clock time appears in public copy (`05:44`, `14h UT`, `UTC` all absent from `§4`). |
| Description — Credits | `Credits: [footage credit lines from §5 once chosen]` | **FLAG (unresolved placeholder)** | Footage candidates in `§5` are still not selected/cleared. |
| Tags | `Geminids, Geminid meteor shower, Geminids 2026, meteor shower December 2026, how to see the Geminids, Phaethon, 3200 Phaethon, asteroid meteor shower, shooting stars, night sky, stargazing, Orbit With Ben, space shorts` | **OK** | All factually accurate; no third-party channel names. |
| Social — hook | `Up to 120 an hour? Here's the honest number.` | **OK** | Accurately frames ideal vs dark-sky observed rates. |
| Social — question | `Are you going out on the night of the 13th?` | **OK** | Consistent with script and peak night. |
| Social — alt | `Geminid meteors streaking across a dark winter sky` | **OK (footage-contingent)** | Factually accurate for Northern Hemisphere December; note if ESO Paranal (Chile) December footage is selected, December there is austral summer (still visually a dark night sky). |

---

## 3. Core Scientific Distinctions Checked

### 3A. Meteor Velocity (`35 km/s`) vs Earth Orbital Speed (`~29.8 km/s`)
- **Status:** **OK (v01 error confirmed fixed by removal in v02)**
- **Verification:**
  - `35 km/s` is the **Geminid meteoroid atmospheric entry speed ($V_\infty$)**, NOT Earth's orbital velocity:
    - NASA Science *Geminids* (`https://science.nasa.gov/solar-system/meteors-meteorites/geminids/`): Fast Facts label `"Meteor Velocity"` → `"22 miles (35 kilometers) per second"`.
    - IMO *2026 Meteor Shower Calendar* (`https://www.imo.net/files/meteor-shower/cal2026.pdf`, p. 20 & Table 5 p. 25): `"V∞ = 35 km/s"`.
  - **Earth's orbital velocity around the Sun:** NASA NSSDC *Earth Fact Sheet* (`https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html`):
    - `"Mean orbital velocity (km/s) 29.78"` (`Max. orbital velocity (km/s) 30.29`, `Min. orbital velocity (km/s) 29.29`).
  - **Check of v02 `§4`:** Searched v02 `§4` for `35`, `thirty-five`, `22 miles` → **0 hits**. The misattributed speed is completely removed.

### 3B. Ideal / Zenithal Rates (`120` / `ZHR = 150`) vs Typical Dark-Sky Rates (`40–50`)
- **Status:** **OK (NASA qualifiers verified verbatim; IMO ZHR discrepancy documented)**
- **NASA Science *Geminids*** (`https://science.nasa.gov/solar-system/meteors-meteorites/geminids/`, updated Aug 13, 2026):
  - Ideal rate quote: `"During its peak, 120 Geminid meteors can be seen per hour under perfect conditions."`
  - Dark-sky observed rate quote (Fast Facts):
    - Heading: `"Observed Under Dark Skies"`
    - Value: `"Expect 40 to 50 meteors per hour"`
- **IMO *2026 Meteor Shower Calendar*** (`https://www.imo.net/files/meteor-shower/cal2026.pdf`, p. 20, p. 21, p. 25):
  - Nominal peak ZHR: `"ZHR = 150"` (p. 20 & Table 5 p. 25).
  - Sustained plateau quote (p. 21): `"The Geminids are known for their broad maximum, producing ZHR of 100 and more over roughly 10–12 hours."`
- **Conclusion:** v02 properly pairs `120` with `"Perfect skies"` (VO) / `"Under perfect skies"` (description) and `40–50` with `"From somewhere dark"` / `"DARK SKY"` / `"from a dark site"`.

### 3C. 3200 Phaethon Size and Football-Pitch Scale Math
- **Status:** **FLAG (NASA Science vs JPL SBDB / Arecibo diameter discrepancy)**
- **Primary sources & exact quotes:**
  - **NASA Science *Geminids*** (`https://science.nasa.gov/solar-system/meteors-meteorites/geminids/`):
    - `"Phaethon is a small asteroid – its diameter measures only 3.17 miles (5.10 kilometers) across."`
  - **JPL Small-Body Database** (`https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=3200&phys-par=1`, queried live 28 Nov 2026):
    - `diameter = 6.25 km` (`sigma = 0.15`), reference: `Taylor et al, "Arecibo Radar Observations of near-Earth asteroid (3200) Phaethon during the 2017 apparition", Planetary and Space Science. 10.1016/j.pss.2019.01.009`.
    - Verbatim SBDB notes: `"Delay-depth and 5% bandwidth variations suggest slightly oblong equatorial dimensions of 6.1 x 6.4 km. Thermophysical modeling by Hanus et al. (2016) found effective diameter of 5.1 +/- 0.2km."`
  - **JPL News Release, Dec 22, 2017** (`https://www.jpl.nasa.gov/news/arecibo-radar-returns-with-asteroid-phaethon-images/`):
    - `"Radar images obtained by Arecibo indicate Phaethon has a diameter of about 3.6 miles (6 kilometers) -- roughly 0.6 miles (1 kilometer) larger than previous estimates."`
  - **IFAB Laws of the Game, Law 1 — The Field of Play** (`https://www.theifab.com/laws/latest/the-field-of-play/`):
    - `1.3 Dimensions`: `"Length (touchline): minimum 90 m (100 yds) / maximum 120 m (130 yds)"`
    - `1.4 Dimensions for international matches`: `"Length (touchline): minimum 100 m (110 yds) / maximum 110 m (120 yds)"` (standard FIFA/UEFA stadium length: `105 m`).
- **Scale calculation check:**
  - Using NASA Science `5.10 km` (`5,100 m`):
    - At `105 m` (standard international stadium pitch): `5,100 ÷ 105 = 48.57` → `"almost fifty football pitches wide"` (**math OK**).
    - Across IFAB international range (`100–110 m`): `46.4` to `51.0` pitches.
  - Using JPL SBDB / Arecibo radar `6.25 km` (`6,250 m`):
    - At `105 m`: `6,250 ÷ 105 = 59.52` (~60 football pitches — **~22% larger** than `"almost fifty"`).
- **Flag for `J4008`:** Because Shot 2 displays the Dec 2017 Arecibo radar imagery (`PIA22185`), pairing it with NASA Science's older `5.10 km` (`almost fifty`) figure while JPL SBDB adopts `6.25 km` from those very radar data is a real internal NASA source divergence for the independent reviewer to decide on.

---

## 4. IMO `cal2026.pdf` Primary Maximum vs Secondary `05:44 UTC`

- **Primary source verified live (28 Nov 2026):** International Meteor Organization, *2026 Meteor Shower Calendar*, edited by Jürgen Rendtel, `https://www.imo.net/files/meteor-shower/cal2026.pdf` (28 pages; extracted verbatim via macOS `PDFKit`).
- **Page-number correction (minor FLAG on `v02` §6 S3):** `v02` cites `printed pp. 20–21 (PDF pp. 19–20)`. Verified directly: printed page `20` (`20 IMO INFO(3-25)`) is **1-indexed PDF page 20** (0-indexed index `19`), and printed page `21` (`IMO INFO(3-25) 21`) is **1-indexed PDF page 21** (0-indexed index `20`). Table 5 is on printed/PDF page `25`.
- **Verbatim quotes captured directly from `cal2026.pdf`:**
  - **Printed p. 1 (Introduction):**
    > `"For the three strongest annual shower peaks in 2026, we find the Quadrantid peak at Full Moon and moon-free nights for the peaks of the Perseids and the Geminids."`
  - **Printed p. 20 (`Geminids (004 GEM)`):**
    > `"Active: December 4–20; Maximum: December 14, 14h UT (λ⊙ = 262.2°); ZHR = 150;"`
    > `"Radiant: α = 112°, δ = +33°; Radiant drift: see Table 6; V∞ = 35 km/s; r = 2.6."`
    > `"The best and most reliable of the major annual showers presently observable reaches its broad moon-free maximum on December 14 centred at 14h UT. The shower is known for bright meteors and fireballs."`
    > `"Well north of the equator, the radiant rises about sunset, reaching a usable elevation already from the local evening hours onwards. Observing locations at middle and northern latitudes are best suited. In the southern hemisphere, the radiant appears only around local midnight or so. It culminates near 02h local time."`
  - **Printed p. 21 (continued):**
    > `"The peak has shown little variability in its timing in recent years, with the more reliably-reported maxima during the past two decades (WB, p. 66) all having occurred within λ⊙ = 261.5° to 262.4°, that is 2026 December 13, 21h to December 14, 18h UT."`
    > `"The Geminids are known for their broad maximum, producing ZHR of 100 and more over roughly 10–12 hours."`
  - **Table 5, printed p. 25:**
    > `"Geminids (004 GEM) Dec 04–Dec 20 Dec 14 262.2° 112° +33° 35 2.6 150"`
- **Secondary source verified live (28 Nov 2026):** EarthSky, *Geminid meteor shower 2026*, `https://earthsky.org/astronomy-essentials/everything-you-need-to-know-geminid-meteor-shower/`:
  - Verbatim quote: `"Predicted peak: is predicted** for 5:44 UTC on December 14, 2026."`
  - Additional quote: `"A waxing crescent moon — about 18% illuminated — will have minimal impact on meteor watching. The moon will set a few hours after the radiant point rises leaving dark skies the rest of the night."`
- **Comparison & verdict:** **OK on v02's handling of the discrepancy.** IMO (`14 Dec, 14h UT` at $\lambda_\odot = 262.2^\circ$, broad maximum with `ZHR >= 100` over `10–12 hours`, historical peak range `13 Dec 21h – 14 Dec 18h UT`) is the primary astronomical reference and differs by ~8.3 hours from EarthSky's secondary `05:44 UTC` (which falls inside IMO's historical window around $\lambda_\odot \approx 261.85^\circ$). Both predictions describe a global geocentric maximum, not a single local clock time. Confirmed v02 keeps **no clock time** in public copy (`§4`).

---

## 5. Moon Phase, Illumination & UK/US Moonset Verification (13–14 Dec 2026)

- **Moon phases (UTC):** Verified live at `https://www.timeanddate.com/moon/phases/timezone/utc?year=2026`:
  - **New Moon:** `9 Dec 2026, 00:51 UTC` (matches `v02` S4 verbatim)
  - **First Quarter:** `17 Dec 2026, 05:42 UTC` (matches `v02` S4; note EarthSky wrote `5:43 UTC`, 1-minute rounding difference)
- **Local Sunset, Moonset & Illumination on 13–14 December 2026 (verified live via Time and Date):**

| Location & URL | Date (2026) | Sunset (local) | Moonrise (local) | Moonset (local) | Illumination (lunar noon) | Relation to Geminid viewing (NASA start ~21:00–22:00; IMO radiant culmination ~02:00 local) |
|---|---|---|---|---|---|---|
| **London, UK** (`https://www.timeanddate.com/moon/uk/london?month=12&year=2026`, `/sun/uk/london?month=12&year=2026`) | Sun 13 Dec | `15:51` GMT | `11:03` GMT | **`20:02` GMT** | `17.9%` | Sets ~1–2 h **before** 21:00–22:00 start; ~6 h before ~02:00 culmination. |
| **London, UK** | Mon 14 Dec | `15:51` GMT | `11:19` GMT | **`21:15` GMT** | `25.9%` | Sets in early-mid evening; prime late-night/predawn hours moon-free. |
| **New York, US** (`https://www.timeanddate.com/moon/usa/new-york?month=12&year=2026`, `/sun/usa/new-york?month=12&year=2026`) | Sun 13 Dec | `16:29` EST | `10:30` EST | **`20:42` EST** | `19.4%` | Sets just **before** 21:00 start; >5 h before ~02:00 culmination. |
| **New York, US** | Mon 14 Dec | `16:29` EST | `10:54` EST | **`21:45` EST** | `27.7%` | Sets before late-night/predawn peak hours. |
| **Los Angeles, US** (`https://www.timeanddate.com/moon/usa/los-angeles?month=12&year=2026`, `/sun/usa/los-angeles?month=12&year=2026`) | Sun 13 Dec | `16:44` PST | `10:16` PST | **`21:00` PST** | `20.4%` | Sets right at 21:00 start; 5 h before ~02:00 culmination. |
| **Los Angeles, US** | Mon 14 Dec | `16:44` PST | `10:44` PST | **`21:57` PST** | `28.8%` | Sets before late-night/predawn peak hours. |

- **Verdict on Moon wording:** **OK.** The Moon IS up briefly in early evening twilight (~16:00–20:00/21:00 local), so removing v01's absolute `NO MOON` cover promise was factually required. Meanwhile, v02's description sentence (`"The Moon is a thin crescent that sets early, so it won't spoil the view"`) is **factually verified** for both UK and US evenings on 13–14 December 2026.

---

## 6. Candidate Footage Identity & Rights Verification (`§5` — Factual/Licensing Only; No Clip Is KEEP)

| Candidate / Asset | Exact URL / ID | Verified Identity | Verified Licence / Terms & Exact Credit | Status for `J4008` |
|---|---|---|---|---|
| **NASA SVS 20271** *(removed in v02)* | `https://svs.gsfc.nasa.gov/20271` | Verbatim: `"Geminid Meteor Showers viewing guide animation"`, released 12 Dec 2017, animator Krystofer Kim (USRA). **Animation/CGI, NOT real camera footage.** | Credit: `"NASA's Goddard Space Flight Center Conceptual Image Lab"`. | **OK (properly removed from v02 as real camera opening)** |
| **3200 Phaethon Arecibo radar imagery** *(v02 Shot 2)* | `https://photojournal.jpl.nasa.gov/catalog/PIA22185` (NASA API: `https://images-api.nasa.gov/search?nasa_id=PIA22185`; still JPG `1440×960`: `https://images-assets.nasa.gov/image/PIA22185/PIA22185~orig.jpg`; animated GIF `690,563 B`, HTTP 200: `https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia22/pia22185/PIA22185.gif`) | Real Arecibo planetary radar delay-Doppler images of 3200 Phaethon, 17 Dec 2017 (released 22 Dec 2017). Both still collage and animated GIF exist. | Official credit on NASA Science, Photojournal `PIA22185`, and JPL News: **`Arecibo Observatory/NASA/NSF`** (NOT `NASA/JPL-Caltech/Arecibo Observatory/USRA/NSF` as written in v02 `§5`). Partner-funded (NSF/USRA/NASA NEOO); credit required, no implied endorsement (`https://www.nasa.gov/nasa-brand-center/images-and-media/`). | **FLAG (fix credit line; check GIF/still resolution & 9:16 upscale at build)** |
| **NASA MEO / All Sky Fireball Network** *(v02 candidate 1)* | `https://fireballs.ndc.nasa.gov/` | NASA Marshall Space Flight Center (MSFC) Meteoroid Environment Office all-sky fireball camera network. | NASA works by U.S. government employees are generally not subject to copyright in the U.S. (`https://www.nasa.gov/nasa-brand-center/images-and-media/`); third-party/partner camera stations and non-endorsement caveats must be checked per clip. Circular all-sky fisheye frames pose severe 9:16 crop/upscale risk. | **FLAG (no specific Geminid clip ID/URL named; unresolved gap)** |
| **NASA Image & Video Library** *(v02 candidate 2)* | `https://images-api.nasa.gov/search?q=geminid` & `q=geminids&media_type=video` | Live API search returns **6 video items total**, all monthly JPL magazine videos (`What's Up: December 2020/2021/2023/2024/2025` & `May 2025`) containing narration/graphics/animations — **no raw real-camera Geminid clips** returned. | NASA Media Usage Guidelines apply; mixed-source magazine segments require checking embedded third-party clips. | **FLAG (yields no raw real-camera Geminid clip)** |
| **ESO Geminids time-lapses** *(v02 candidate 3 — newly identified exact IDs)* | `https://www.eso.org/public/videos/?search=geminid` — **13 real-camera 4K Ultra HD (30 fps) clips**: `Geminidstimelapse1` through `Geminidstimelapse13`. Inspected metadata: `Geminidstimelapse4` (`17 s`, `https://www.eso.org/public/videos/Geminidstimelapse4/`), `Geminidstimelapse7` (`12 s`, `https://www.eso.org/public/videos/Geminidstimelapse7/`), `Geminidstimelapse8` (`10 s`, `https://www.eso.org/public/videos/Geminidstimelapse8/`). | Verbatim: `"On 14–16 December 2012 the Geminids meteor shower made a spectacular appearance over ESO's Paranal Observatory."` Real camera sky time-lapse footage (4K UHD & 1080p available). | Verified verbatim (`https://www.eso.org/public/copyright/`): **Creative Commons Attribution 4.0 International (CC BY 4.0)** — free commercial/educational use and adaptation **provided mandatory unaltered visible credit is given**: **`ESO/Gianluca Lombardi (glphoto.it)`** (`"the full image or footage credit must be presented in a clear and readable manner to all users, with the wording unaltered... The credit should not be hidden or disassociated from the image footage"`). | **VERIFIED CANDIDATE POOL — NOT KEEP (FLAG: check whether Shorts description credit satisfies ESO CC BY 4.0 vs `studio/RULES.md` no-corner-credit rule; requires visual/motion/9:16 crop check)** |
| **ESA** *(v02 candidate 3)* | `https://www.esa.int/` | No specific ESA Geminid real-camera clip ID named in `v02`. | ESA multimedia is generally released under **CC BY-SA 3.0 IGO** (ShareAlike), which `v02` itself excludes (`"not BY-SA or NC"`). | **FLAG (no clip named; BY-SA licence mismatch risk)** |
| **Existing Orbit asset** *(v02 Shot 7)* | None named in `v02` | Approved Orbit looking-up asset referenced generically. | Internal studio asset; exact file path/ID still needs naming before build. | **FLAG (unspecific asset path)** |

---

## 7. Quick Cross-Check of `§2` Rule 16 Snapshot Numbers (Factual Verification)

Checked directly against `05_Analytics/owb/snapshots/2026-11-26.json`, `2026-11-27.json`, and `2026-11-28.json` (daily 06:40 UTC captures):
- `HXacmpYkXcA` (*How Close Will the Supermoon Get on November 24?*, pub `2026-11-19T11:30:24Z`): `96` views (26 Nov, 6.8 d) / `98` (27 Nov, 7.8 d) / `99` (28 Nov) → `< 236` (**OK**, minor note that 26 Nov 06:40 UTC is 6.8 d rather than full 7.0 d; still well below 236 at 7.8 d).
- `93JL_IK57EM` (*Will Asteroid 2024 YR4 Hit the Moon in 2032?*, pub `2026-11-20T11:30:15Z`): `1,023` views (27 Nov, 6.8 d) / `1,025` (28 Nov, 7.8 d) → `≥ 236` (**OK**).
- `_dVWVUnbDzA` (*Where Will the International Space Station Crash?*, pub `2026-11-25T11:30:07Z`): `1,219` views (28 Nov, 2.8 d) → `≥ 236` (**OK**).
- `GbELka8Yu9U` (*Why Is Jupiter Beside the Moon on November 30?*, pub `2026-11-26T11:30:39Z`): `1,068` views (28 Nov, 1.8 d) → `≥ 236` (**OK**).
- `MScK2CK2ZFg` (sched `2026-11-28T11:30:00Z`) and `71tXqugE-AI` (sched `2026-12-03T11:30:00Z`): dates match `v02` (**OK**).

---

## 8. Handoff to Dependent Independent Reviewer (`J4008`)

- **Evidence file:** `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v02_GEMINI_FACTS.md`
- **Target draft verified:** `02_Video-Projects/_dated_shorts/2026-12-14_geminids-rock-not-comet_v02.md` (`4e6251b189`)
- **Decisions handed to `J4008` (independent reviewer, NOT an absent Chief):**
  1. Decide whether VO Line 2 (`"almost fifty football pitches wide"`) and Description S3 (`"about 5 km across"`) stand on NASA Science's `5.10 km` or need alignment with JPL SBDB / Arecibo radar `6.25 km` (especially if showing `PIA22185`).
  2. Fix Description S4's Northern-Hemisphere assumption (`"anywhere dark after mid-evening"`) and clarify IMO's `"roughly 10–12 hours"` plateau vs NASA's `"nearly 24-hour broad maximum"`.
  3. Require exact credit `Arecibo Observatory/NASA/NSF` for `PIA22185`, fix IMO page label (`printed pp. 20–21`, 1-indexed PDF pp. 20–21), and resolve the real-camera footage gap (e.g., whether ESO's CC BY 4.0 `Geminidstimelapse1`–`13` clips pass visual/crop inspection and credit-placement rules).
  4. Rule KEEP or FIX on `v02` alongside the Rule 16 cohort, slot/cadence conflicts, Rule 6 timing, and packaging panel prerequisites.
- **No spend, no generation, no VO, no YouTube/Buffer change, no script lock, no PASS claimed.**
