# J4432: OWB 031 Hubble Short v02 — independent claims check

**Checker:** Gemini (`gemini`, via `agy`), 2 December 2026. Independent of the Codex-authored v02 draft in `jobs/reviews/J4429/HUBBLE_SHORT_SCRIPT_v02.md`.
**Checked artifact:** `jobs/reviews/J4429/HUBBLE_SHORT_SCRIPT_v02.md`
**Verified SHA-256:** `30cd10ad8ec8fc17deea0161e9c2bafeb9f8550592a024e7d67df4be753bb928`
**Verified counts:** 47 whitespace-separated spoken words (3 / 8 / 11 / 14 / 11); 300 spoken characters without line breaks (308 including the blank-line separators in the spoken block).
**Context read:** `jobs/reviews/J4429/REVIEW.md`, `jobs/reviews/J4429/HANDOFF.md`, `jobs/reviews/J4428/CLAIMS_CHECK.md`.
**Scope:** text facts only. No script lock, PASS, VO, credit spend, picture, YouTube or Buffer changes. J4423 remains held. No audio or moving video was perceived. No spoken line is rewritten here; dependent reviewer J4433 decides lock or exact wording changes.
**Method:** all primary pages cited below were fetched live on 2 December 2026 (HTTP 200) and every quotation was verified verbatim against the fetched text.

## Result: NO FACTUAL FLAGS — 2 lines OK, 3 lines OK with guards (advances to J4433 script review; not a script lock)

All factual FLAGs raised in J4428 (600 km as general boundary, `"safely"`, `"feel nothing"`, reversed patch as sole cause, `"sags that shield to 200 kilometres"`, placing Hubble at 200 km, and the 200 km / ISS 400 km overlay) have been cleanly removed from v02. No spoken line in v02 contains an unsupported number or factual falsehood. Three lines (L1, L2, L5) carry explicit factual/editorial guards that J4433 and any future picture/description pass must enforce.

### Per-line verdict table

| Item | Exact v02 text | Verdict | Primary basis & why |
|---|---|---|---|
| **L1** (3w) | "Why's Hubble pausing?" | **OK, with guard** | **A, C.** Supported only because L2 immediately defines "pausing" as *observations* halting during SAA crossings — never orbit cessation or spacecraft power-off. (Some UV detector HV supplies — STIS MAMAs, ACS/SBC — do power down across SAA-impacted orbits, while Hubble keeps orbiting and powered.) |
| **L2** (8w) | "Its observations normally stop over the South Atlantic." | **OK, with guard** | **A, D, G, H.** `"observations ... stop"` matches STScI Cycle 34; `"normally"` preserves rare allowed WFC3 observations. `"over the South Atlantic"` is partial geographic shorthand matching the anomaly's name, but primary sources specify South America and the South Atlantic Ocean (BGS notes the minimum is centred over South America). |
| **L3** (11w) | "It crosses the region on seven to nine consecutive orbits daily." | **OK** | **A (vs. E).** Directly backed by STScI's active Cycle 34 operational primer (`"seven to nine orbits in a row"` repeated `"every day"`). Conflicts with NASA's public `hubble-vs-webb` page (`"10 consecutive orbits each day"`, updated 5 Aug 2026); STScI's operational constraint manual is the stronger primary source. |
| **L4** (14w) | "On the ground, this region currently causes no visible effects on people's daily lives." | **OK** | **D, F, G, H.** Tracks NASA Goddard's exact surface statement (`"Currently, the SAA creates no visible impacts on daily life on the surface."`), backed by ESA Swarm (`"no cause for alarm"`) and BGS (atmosphere stops most radiation). Does not claim zero surface radiation. |
| **L5** (11w) | "Here, trapped particles reach Hubble's orbit and flood its detectors, so—" | **OK, with guard** | **A, B, C, D, G, H, I.** Trapped inner-belt particles dipping to Hubble's orbit (~483–500 km) is solidly sourced across STScI, NASA, BGS and ESA. `"flood its detectors"` is an editorial paraphrase of STScI's `"high background induced in the scientific instruments and FGSs"`, not a quotation and not a claim of guaranteed damage. Guard required on damage implication, detector state, and the `"On the ground..." -> "Here,"` handoff. |
| **Title** | "Why's Hubble pausing?" | **OK, with guard** | Same factual basis as L1. Does not claim shutdown/orbit halt; standalone cold-viewer clarity is an editorial call for J4433. |
| **Frame 0** | `HUBBLE PAUSES / OBSERVATIONS` (yellow `OBSERVATIONS`) | **OK** | **A.** Immediately anchors `"pausing"` to observations. Must sit over moving Hubble footage, never a stopped or powered-down telescope. |
| **Overlay** | Count 7 to 9 orbits during L3 (ends before 9 s) | **OK, with guard** | **A.** Matches `"seven to nine orbits in a row"`. Must not imply observations stop for the full 95–96 min orbit (STScI: ~20–25 min halt per crossing, except rare WFC3 work; STIS MAMAs/ACS SBC excluded across whole SAA-impacted orbits). No altitude/ISS diagram. |
| **Loop** | `...flood its detectors, so— Why's Hubble pausing?` | **OK (facts)** | Adds no new factual claim. Naturalness and rhetorical seam stay with J4433 and any future audio review. |
| **Banner** | Exact parent listing title at 9–14 s | **Not checked here** | Not a factual claim in v02; deferred to fresh YouTube metadata check in assembly. |

## Specific verification points & exact guard / correction requirements

No spoken lines are rewritten below. Each item states what the script, description, and any future visuals MUST or MUST NOT claim or depict:

1. **L1 ("pausing") — observations only, never orbit or spacecraft power:**
   - **Requirement:** Keep L1 immediately paired with L2's `"observations"` qualifier and frame-0 caption `HUBBLE PAUSES / OBSERVATIONS`. Never depict Hubble stopping in orbit, turning off solar arrays/power, or entering a full-spacecraft shutdown.
   - **Editorial note for J4433:** Whether `"pausing"` is clear enough in the title before L2 arrives is a packaging/hook judgment for J4433, not a factual error.
2. **L2 ("normally") — preserve rare WFC3 exceptions:**
   - **Requirement:** Retain `"normally"` (or an equivalent non-absolute qualifier). Do not remove it or claim *all* Hubble observations or *every* instrument always stops identically during SAA crossings; STScI Cycle 34 explicitly excepts `"some specialized and infrequently executed WFC3 observations"` (e.g. planetary occultations and transits).
3. **L2 ("over the South Atlantic") — geographic scope guard:**
   - **Requirement:** Because STScI Cycle 34 (`"above South America and the South Atlantic Ocean"`), NASA Goddard (`"over South America and the southern Atlantic Ocean"`), BGS (`"now centred over south America"`), and ESA Swarm (`"between Africa and South America"`) all include South America, the spoken phrase `"over the South Atlantic"` must **never** be expanded or illustrated as an ocean-only zone.
   - **Required packaging/visual guard:** Any future globe/map visual showing the region must span South America as well as the South Atlantic Ocean, and the eventual YouTube description must state the full name **"South Atlantic Anomaly"** and note that it extends over South America and the South Atlantic Ocean.
4. **L3 ("seven to nine consecutive orbits daily") — source-conflict documentation & crossing duration guard:**
   - **Requirement:** Retain `"seven to nine"` backed by STScI's active Cycle 34 Primer (not Cycle 26, and not `"ten"`). Record the conflicting NASA public page (`"10 consecutive orbits each day"`, `science.nasa.gov/mission/hubble/observatory/hubble-vs-webb/`, updated 5 Aug 2026) transparently in `SOURCES.md` rather than treating sources as unanimous.
   - **Visual/overlay guard:** Any 7–9 orbit counter must represent SAA-impacted orbits with ~20–25 min observing halts during passage (STScI Cycle 34), never implying continuous all-orbit blackouts across 7–9 full orbits.
5. **L4 ("On the ground, this region currently causes no visible effects on people's daily lives.") — surface limit guard:**
   - **Requirement:** Preserve both `"currently"` (NASA/ESA note the SAA is evolving, weakening, moving westward, and splitting) and `"visible effects on people's daily lives"`. Never simplify back to "zero radiation reaches the ground" or "you feel nothing".
6. **L5 ("Here, trapped particles reach Hubble's orbit and flood its detectors, so—") — high-background paraphrase & handoff guards:**
   - **High background, not guaranteed damage:** `"flood its detectors"` is an **editorial paraphrase** of STScI Cycle 34's `"high background induced in the scientific instruments and FGSs"` (supported alongside NASA Goddard's `"interfere with the data collection"`). It must never be cited as STScI's wording, and must never be paired with wording or visuals implying guaranteed acute hardware damage, sparks, or spacecraft failure. (Primary STScI docs do note *cumulative* long-term CCD radiation degradation over years and that STIS MAMA high-voltage supplies are powered down across SAA-impacted orbits, while NASA Goddard notes high-energy protons *can* cause temporary SEUs or permanent damage to LEO satellites if a key component is hit — conditional, not guaranteed.)
   - **Indicative vs. conditional nuance (for J4433):** Strictly, Hubble halts standard observations *because* passage induces high background (and powers down STIS MAMA / ACS SBC high voltage across SAA-impacted orbits). Saying particles `"flood its detectors"` in the present indicative is physically grounded in the high particle flux traversing Hubble's orbit and inducing high detector background, but J4433 should consciously accept this compressed editorial paraphrase rather than treating it as literal operational phrasing.
   - **Antecedent clarity (`"On the ground..."` -> `"Here,"`, for J4433):** Because L4 opens with `"On the ground,"`, starting L5 with `"Here,"` briefly risks sounding like "here on the ground" until `"reach Hubble's orbit"` clarifies the altitude five words later. Factually `"reach Hubble's orbit"` resolves the location within the clause, so this is a guard/clarity note for J4433 (not a factual FLAG): if kept verbatim, vocal contrast and an immediate orbital cut at L5 are required so `"Here"` unmistakably refers to the SAA at Hubble's orbit.

## Verification of J4428 FLAG removals

| J4428 correction item | Status in v02 |
|---|---|
| 1. Remove `"safely"` and fixed 600 km general boundary | Removed (absent from v02) |
| 2. Attach ground safety to Anomaly; use `"no visible impacts on daily life"` limit | Resolved in L4 |
| 3. Make trapped particles (not `"that shield"`) reach lower | Resolved in L5 (`"trapped particles reach Hubble's orbit"`) |
| 4. Remove unsourced `"two hundred kilometres"` | Removed |
| 5. Break `"200 km, where ... Hubble"` link; anchor to Hubble's orbit | Resolved in L5 |
| 6. Remove reversed patch as sole/settled cause | Removed |
| 7. Drop 200 km / ISS 400 km overlay | Removed (`"No altitude diagram is authorised."`) |
| 8. Keep 7–9; cite Cycle 34 (not Cycle 26); do not use 10 | Resolved in L3 and `J4429/REVIEW.md` |

## Live primary evidence (fetched 2 December 2026)

**A. STScI — HST Primer for Cycle 34: Orbital Constraints** (active call confirmed live at `https://hst-docs.stsci.edu/hsp`, listing `"The current call for HST proposals ( Cycle 34 )"`)
URL: `https://hst-docs.stsci.edu/hsp/the-hubble-space-telescope-primer-for-cycle-34/hst-primer-orbital-constraints`
- `"HST is in a relatively low orbit (500 km above Earth)"`
- `"The South Atlantic Anomaly, a lower extension of the Van Allen radiation belts, lies above South America and the South Atlantic Ocean."`
- `"No astronomical or calibration observations are possible (except for some specialized and infrequently executed WFC3 observations) during spacecraft passage through the SAA because of high background induced in the scientific instruments and FGSs."`
- `"the southern part of the HST orbit intersects the SAA each day for seven to nine orbits in a row (so-called “SAA-impacted” orbits)."`
- `"These SAA-impacted orbits are followed by five to six orbits (eight to ten hours) without SAA intersections."`
- `"During SAA orbit intersections, HST observing activities must be halted for approximately 20 to 25 minutes, except for the previously mentioned WFC3 observations."`
- `"This cycle of SAA-impacted orbits and SAA-free orbits lasts approximately 24 hours, so is repeated every day."`
- `"STIS MAMAs and the ACS/SBC have tighter operating constraints than other instruments in that they cannot be operated in an orbit that is even partially impacted by the SAA."`
- `"Some WFC3 science observations are allowed during SAA passage (e.g., planetary occultations and transits)."`

**B. STScI — HST Primer for Cycle 34: Scientific Instrument STIS**
URL: `https://hst-docs.stsci.edu/hsp/the-hubble-space-telescope-primer-for-cycle-34/hst-primer-scientific-instrument-stis`
- `"However, the STIS CCD has continued to accumulate radiation damage."` (cumulative long-term degradation, not guaranteed single-pass failure)

**C. STScI — STIS Instrument Handbook §7.5 (MAMA Operation and Feasibility Considerations)**
URL: `https://hst-docs.stsci.edu/stisihb/chapter-7-feasibility-and-detector-performance/7-5-mama-operation-and-feasibility-considerations`
- `"In practice because the MAMA high-voltage power supplies have to be shut down during SAA impacted orbits, the detector temperature varies from about 27 ° C to 40 ° C on a roughly daily time scale"` (confirms UV MAMA HV shutdown during SAA-impacted orbits, distinct from spacecraft power-off)

**D. NASA Goddard — "NASA Researchers Track Slowly Splitting 'Dent' in Earth's Magnetic Field"** (17 Aug 2020; footer: `Page Last Updated: Sep 29, 2023`)
URL: `https://www.nasa.gov/missions/icon/nasa-researchers-track-slowly-splitting-dent-in-earths-magnetic-field/`
- `"over South America and the southern Atlantic Ocean, an unusually weak spot in the field – called the South Atlantic Anomaly, or SAA – allows these particles to dip closer to the surface than normal."`
- `"Particle radiation in this region can knock out onboard computers and interfere with the data collection of satellites that pass through it"`
- `"Currently, the SAA creates no visible impacts on daily life on the surface."`
- `"allowing charged particles trapped in Earth’s magnetic field to dip closer to the surface."`
- `"This can cause the satellite’s function to glitch temporarily or can cause permanent damage if a key component is hit."` (conditional *"can"*, not guaranteed)

**E. NASA Science — "Hubble vs. Webb"** (footer: `Page Last Updated: Aug 05, 2026` — recorded source conflict on orbit count)
URL: `https://science.nasa.gov/mission/hubble/observatory/hubble-vs-webb/`
- `"Hubble passes through this region for 10 consecutive orbits each day, nearly 15 percent of its time."`
- Ruling basis: STScI's Cycle 34 Primer (source A) is Hubble's active operational scheduling manual and gives the exact range (`"seven to nine orbits in a row"`), so `seven to nine` remains the better-supported number while this NASA public-page conflict is preserved transparently.

**F. NASA Science — "Flip Flop: Why Variations in Earth's Magnetic Field Aren't Causing Today's Climate Change"**
URL: `https://science.nasa.gov/science-research/earth-science/flip-flop-why-variations-in-earths-magnetic-field-arent-causing-todays-climate-change/`
- `"The magnetosphere, together with Earth’s atmosphere, continue protecting Earth from cosmic rays and charged solar particles, though there may be a small amount of particulate radiation that makes it down to Earth’s surface."` (backs why v02 must keep `"no visible effects on people's daily lives"` rather than "zero radiation")

**G. British Geological Survey (BGS) — "Magnetic Reversals"**
URL: `https://geomag.bgs.ac.uk/education/reversals.html`
- `"This reverse patch is also responsible for the minimum in field strength called the South Atlantic Anomaly, now centred over south America."`
- `"In this region energetic particles can approach Earth more closely, causing increased radiation risk to low Earth orbit satellites."`
- `"At the Earth's surface, the atmosphere acts as an extra blanket to stop all but the most energetic of the solar and galactic radiation. In the absence of a magnetic field, the atmosphere would still stop most of the radiation."`

**H. ESA — "Swarm probes weakening of Earth's magnetic field"** (20 May 2020)
URL: `https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Swarm/Swarm_probes_weakening_of_Earth_s_magnetic_field`
- `"A large region of reduced magnetic intensity has developed between Africa and South America and is known as the South Atlantic Anomaly."`
- `"At surface level, the South Atlantic Anomaly presents no cause for alarm."`
- `"the magnetic field is weaker in this region, so charged particles can penetrate the altitudes of low-Earth orbit satellites."`

**I. NASA Science — "Hubble FAQs"** (footer: `Page Last Updated: Jun 15, 2026`)
URL: `https://science.nasa.gov/mission/hubble/overview/faqs/`
- `"The Hubble Space Telescope orbits just above Earth’s atmosphere at an altitude of approximately 300 miles (483 km)."`
- `"completes one orbit approximately every 95 minutes."`

## Handoff to J4433

- **Factual status:** 0 FLAGs on `HUBBLE_SHORT_SCRIPT_v02.md` (`30cd10ad8ec8fc17deea0161e9c2bafeb9f8550592a024e7d67df4be753bb928`); L3 and L4 are **OK**; L1, L2, and L5 are **OK, with guard**.
- **Not decided here:** Script lock, PASS, standalone clarity of `"Why's Hubble pausing?"`, whether `"On the ground..." -> "Here,"` or `"flood"` (indicative) needs an editorial tweak, the `"so—"` loop seam, natural delivery timing against the 22–24 s / <=50-word band, telescope-subject opener adaptation, and any bounded ElevenLabs VO authorization all belong to J4433.
- **Unchanged:** Locked 031 long, all existing media, YouTube/Buffer state, and J4423's existing-VO-only hold remain untouched.
