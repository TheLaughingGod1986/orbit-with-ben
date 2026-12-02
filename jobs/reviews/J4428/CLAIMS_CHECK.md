# J4428: OWB 031 Hubble Short, independent claims check

**Checker:** Claude Code (Claude Opus 5.5), 2 December 2026. Draft author: Gemini (J4425, `jobs/reviews/J4425/REVIEW.md` section 4).
**Scope:** text facts only. No script lock, PASS, VO, picture, spend or live change. J4423 stays held. No audio or video was perceived.
**Method:** pages fetched live today and quotations copied from the fetched text. No spoken line is rewritten here. A correction says what a line must or must not claim; the writer chooses the words.

## Result: NOT READY TO LOCK. S2 is OK; S1 is OK with a guard; S3 and S4 are FLAG.

| # | Draft claim | Verdict | Why |
|---|---|---|---|
| S1 | "Why does Hubble stop observing over the South Atlantic?" | **OK, with guard** | A, B. Rare WFC3 work is excepted, and the region also covers South America. Never say powered off or that everything stops. |
| S2 | "Every day, it crosses that region on seven to nine orbits in a row." | **OK** | A. Conflicts with a NASA public page ("10"); ruling below. |
| S3a | "Above most of Earth" ... trapped radiation beyond six hundred kilometres | **FLAG** | C, D. 600 km is an approximate inner-belt lower edge, not a general boundary of trapped radiation. |
| S3b | "our shield holds ... safely" | **FLAG** | C. Makes a belt edge sound like a safe shielding limit. |
| S3c | "and on the ground you feel nothing" | **FLAG (wording and placement)** | F. No ground harm is sourced; "feel nothing" is not, and it is tied to "most of Earth" rather than the Anomaly. |
| S4a | "A reversed magnetic patch" as the cause | **FLAG (sole cause)** | B, G. Link is sourced, but NASA names two causes and ESA calls the origin unsolved. |
| S4b | "sags that shield to two hundred kilometres" | **FLAG** | E. Wrong thing is described as reaching 200 km, and no primary page opened supports the number. |
| S4c | "two hundred kilometres, where radiation would swamp Hubble's instruments" | **FLAG (misleading)** | H. Places Hubble's problem at 200 km; Hubble is at about 483 km. |
| S4d | "radiation would swamp Hubble's instruments" (without the location) | **OK as paraphrase** | A: "high background induced in the scientific instruments and FGSs". "Swamp" is ours, not STScI's. |
| Title | same as S1 | **OK, with guard** | as S1 |
| Hook | HUBBLE STOPS / OBSERVING | **OK** | A; must not become "shuts down". |
| Overlay | 200 KM vs ISS 400 KM / HALF ISS HEIGHT | **FLAG: do not use** | E, I. 200 is not primary-sourced; ISS is a range; the comparison omits Hubble's height. |
| Banner | parent title | Not a factual claim | Not checked against YouTube. |

## Required editorial corrections

1. **S3: remove "safely", and remove the implication of one fixed boundary.** If 600 km stays, it must be *about* 600 km and about where the **innermost belt** begins (NASA: "about 400 miles", which is about 644 km by our conversion). It must not say all trapped radiation stays above it.
2. **S3: separate ground safety from the 600 km sentence and attach it to the Anomaly.** The supported wording limit is "no visible impacts on daily life on the surface". Do not say zero radiation reaches the ground. If Chief keeps "you feel nothing" because the locked long has it, record it as an editorial hedge, not a sourced fact.
3. **S4: the subject reaching lower must be the trapped particles or inner belt**, not "that shield".
4. **S4: remove "two hundred kilometres"** (preferred; corrections 3 and 5 still carry the answer). Keeping it needs a primary source first and "down to about". Wikipedia must not be its backing. The secondary papers only appeared as search snippets and are not evidence here.
5. **S4: break the "200 km, where ... Hubble" link.** The supported chain is: weak field lets particles dip lower, to **Hubble's orbit**; they raise high background in its instruments. If a height is given for Hubble it is about 483 km (NASA), never 200 km.
6. **S4: do not make the reversed patch the sole or settled cause.** "Helps weaken" or equivalent is supported; NASA also names the tilt of the magnetic axis.
7. **Overlay: drop 200 KM / ISS 400 KM / HALF ISS HEIGHT.** Nothing in the corrected draft needs it.
8. **S2: keep seven to nine.** Cite the Cycle 34 primer, not Cycle 26. Do not use "ten".
9. Corrections 1 to 6 change S3 and S4, so the J4425 word count (61, recounted and correct: 9+14+21+17), run time and 70% answer position must be recalculated. The new lines need a fresh claims check before lock.

## Evidence

**A. STScI, HST Primer for Cycle 34** (linked as the current call from https://hst-docs.stsci.edu/hsp)
https://hst-docs.stsci.edu/hsp/the-hubble-space-telescope-primer-for-cycle-34/hst-primer-orbital-constraints
- "No astronomical or calibration observations are possible (except for some specialized and infrequently executed WFC3 observations) during spacecraft passage through the SAA because of high background induced in the scientific instruments and FGSs."
- "the southern part of the HST orbit intersects the SAA each day for seven to nine orbits in a row"
- "These SAA-impacted orbits are followed by five to six orbits (eight to ten hours) without SAA intersections."
- "HST observing activities must be halted for approximately 20 to 25 minutes"
- "lies above South America and the South Atlantic Ocean"; "a lower extension of the Van Allen radiation belts"

The Cycle 26 page cited in 031 `SOURCES.md` row 11 has the same observing-halt and seven-to-nine sentences.

**Conflict on the count.** NASA, https://science.nasa.gov/mission/hubble/observatory/hubble-vs-webb/ (footer: updated 5 August 2026): "Hubble passes through this region for 10 consecutive orbits each day, nearly 15 percent of its time." STScI's current planning document is the operational source and states a range, so seven to nine is the better-supported number. This is a judgement between two primary pages, not agreement.

**B. BGS** https://geomag.bgs.ac.uk/education/reversals.html
- "This reverse patch is also responsible for the minimum in field strength called the South Atlantic Anomaly, now centred over south America."
- "In this region energetic particles can approach Earth more closely, causing increased radiation risk to low Earth orbit satellites."

**C. NASA Goddard** https://www.nasa.gov/missions/icon/nasa-researchers-track-slowly-splitting-dent-in-earths-magnetic-field/
- "The innermost belt begins about 400 miles from the surface of Earth, which keeps its particle radiation a healthy distance from Earth and its orbiting satellites."
- "allows these particles to dip closer to the surface than normal"
- "a localized field with reversed polarity grows strongly in the SAA region, thus making the field intensity very weak"

**D. The edge is not universal.**
- Same Goddard page: "the Van Allen belts can become highly energized and the magnetic field can be deformed, allowing the charged particles to penetrate the atmosphere" (strong solar storms).
- SPENVIS (ESA-supported; supplementary), https://www.spenvis.oma.be/help/background/traprad/traprad.html : "electron fluxes can be very high at high latitudes where field lines from the outer electron belt reach down to low altitudes".

**E. 200 km.** No NASA, STScI, BGS or ESA page opened today gives 200 km as the Anomaly's reach. 031 `SOURCES.md` row 10 rests that number on Wikipedia only.
- NASA, https://science.nasa.gov/learn/basics-of-space-flight/chapter1-2/ : "extends down into low-Earth-orbital altitudes" (no figure).
- NASA/TM-2015-217547, https://ntrs.nasa.gov/api/citations/20160003393/downloads/20160003393.pdf (PDF page 12): "All of the SAA's trapped particles are part of the inner zone of the Van Allen belts, and are hundreds to thousands of kilometers removed from the Earth's surface". (PDF page 5 gives "about 100-200 km" for the **atmospheric cut-off level**; that is not a 200 km belt-reach claim.)

The figure is plausible as *belt reach*, but not established to this job's standard. It is never Hubble's altitude.

**F. Ground.**
- NASA Goddard (C): "Currently, the SAA creates no visible impacts on daily life on the surface."
- ESA, https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Swarm/Swarm_probes_weakening_of_Earth_s_magnetic_field : "At surface level, the South Atlantic Anomaly presents no cause for alarm."
- BGS (B): "the atmosphere would still stop most of the radiation"; "stop all but the most energetic".
- NASA, https://science.nasa.gov/science-research/earth-science/flip-flop-why-variations-in-earths-magnetic-field-arent-causing-todays-climate-change/ : "there may be a small amount of particulate radiation that makes it down to Earth's surface".

**G. Cause is not single or settled.**
- NASA Goddard (C): "The South Atlantic Anomaly arises from two features of Earth's core: The tilt of its magnetic axis, and the flow of molten metals within its outer core."
- ESA (F): "The mystery of the origin of the South Atlantic Anomaly has yet to be solved."

**H. Hubble's height.** NASA, https://science.nasa.gov/mission/hubble/overview/faqs/ (updated 15 June 2026): "at an altitude of approximately 300 miles (483 km)". Same page: "Hubble's altitude is slowly decreasing."

**I. ISS height.** NASA, https://www.nasa.gov/reference/international-space-station/ : "370–460 km".

## Not verified

- NASA SVS 4840 returned 503; BGS's guessed SAA page and NASA IMAGE a11789 returned 404. None is used above.
- Title, banner and hook were not checked on YouTube, and no timing was measured.

## For Chief

The locked 031 long also says the shield "sags down to 200 kilometers, half the height of the space station" and gives the reversed patch as the cause. Findings C, E and G therefore touch its locked wording too. This job changes nothing there; whether to act is Chief's call.

**Next:** Chief script review. Facts completion does not release recording or assembly.
