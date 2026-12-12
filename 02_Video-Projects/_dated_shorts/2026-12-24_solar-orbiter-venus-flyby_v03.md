# Dated-event Short: Solar Orbiter Venus flyby, 24 Dec 2026 (v03 final correction)

- **Job:** `J5648`, the one final editorial correction ordered by the Chief's J5633 FIX ruling (`codex/J5633-review` 9de53c4e32, `jobs/reviews/J5633/REVIEW.md`). v01 (`2026-12-24_solar-orbiter-venus-flyby.md`), v02 (`..._v02.md`) and Gemini's J5632 report (`..._v02_GEMINI_FACTS.md`, b6b3c5cbc0) are left unchanged.
- **Prepared by:** `claudecode` (Mac mini), 12 Dec 2026, in one pass of about 25 active minutes. **Draft only.** This is not a script lock, footage KEEP, source PASS, packaging PASS, slot reservation or upload authority. I wrote v02 and ran J5632, so I cannot review or lock this. Next is the Gemini recheck (J5649), then an independent Chief lock-or-skip decision (J5652).
- **Spend:** £0. No generation, no TTS or VO, no Studio/YouTube/Buffer change. I did not search the archive for new candidates. Every secondary asset below was already indexed in a project pool and was fetched from the exact URL that pool records.
- **Verdict on feasibility:** a complete honest plan exists on paper (section 3). The Chief may still skip the event.

## 1. Spoken script v03 (51 words)

```
Venus's night side, seen by NASA's Parker Solar Probe.
On December twenty-fourth, Solar Orbiter skims it, under a thousand kilometres, over twice the Space Station's height.
From Earth, we only see the Sun's poles nearly edge-on.
Solar Orbiter's orbit tilts to twenty-four degrees for a steeper view, thanks to Venus's gravity.
```

| Line | Words (`.split()`) | Characters | Beat |
|---|---:|---:|---|
| 1 | 9 | 54 | Opens on generic Venus, and names the camera that actually took the footage (Parker), so nothing implies it shows Solar Orbiter or 24 Dec |
| 2 | 17 | 118 | Then the event: Solar Orbiter, the date, the altitude and the ISS comparison (F1–F3) |
| 3 | 10 | 55 | The puzzle: from Earth we only see the Sun's poles nearly edge-on (F4, a paraphrase, not a quote) |
| 4 | 15 | 97 | **The answer:** the 24° tilt, the steeper view, and Venus's gravity named outright (F5) |

- **Totals:** 51 words by `.split()`, inside the 44–52 brief. 327 characters when the lines are joined with spaces.
- **Answer start:** "Solar Orbiter's" (line 4) is word 37 of 51, so the answer starts 72.5% of the way through by word position. This is a planning estimate, not a VO gate.
- **Target length:** an actual cut of 17–19 s. At about 2.8 words a second, 51 words come to about 18.2 s. That figure is unmeasured. No VO exists and none is made here. If a recorded take runs long, the lock reviewer decides on any change of words. No automatic trim is pre-approved.
- **Loop (truthful, no causal claim):** the last words "...thanks to Venus's gravity." cut hard to the first word "Venus's night side...", so the loop runs Venus into Venus. Nothing claims that the flyby causes anything you can see from Earth, or that Parker's footage shows the flyby.
- **Visibility line removed from the spoken script.** v02's line 2 ("On clear mornings from London to Sydney...") overstated the checked scope (Gemini flag 4), and the only picture under it was a May dusk photo (flag 10). Rather than pair it with another picture that doesn't match, v03 drops it from the VO and gives the scoped visibility in the description only (section 2): the checked cities, the checked dates and the direction, and it says the spacecraft itself cannot be seen. The cost is the "look up this week" hook. That editorial trade is for the lock reviewer.
- **What changed from v02:** line 1 now opens on Venus and Parker, not on "Solar Orbiter skims Venus" over Parker footage (ruling: reject s01 as paired). The visibility line is gone, and with it the dusk-as-dawn pairing (reject s03 as paired). Line 4 says "Solar Orbiter's orbit", not "the probe's orbit", because once Parker is named, "the probe" is ambiguous. The 24° and Venus's gravity are unchanged.

## 2. Packaging v03 (paper only; needs the independent panel)

- **Working title (48 characters, Python `len`):** `Why Will Solar Orbiter Skim Venus on Dec 24 UTC?`. Unchanged from v02. The J5633 ruling withdrew the doubt about its count.
- **Frame-0 caption:** `VENUS NIGHT SIDE, 2021` (22 characters, with `2021` in yellow `#FFE000`). It matches line 1 and the footage (Parker WISPR, 4th Venus flyby, February 2021), and the year tells the viewer this is not the December flyby. It repeats no title word except "Venus", which is the titled subject at frame 0 (lesson 5). It replaces v02's `SUN PROBE, 945 KM UP`, which would have put Solar Orbiter's altitude on Parker footage. Legibility at shelf size is checked only when the caption is set. Nothing here claims a 168 px pass.
- **Cover text:** `GRAVITY / SLINGSHOT` (unchanged from v01/v02), for the panel to judge. No art is made or authorised.
- **Related video (parent candidate):** `VBaYRPp85Sw`, *What Happened to Venus?* The live public title was re-read by oEmbed at 21:31 UTC on 12 Dec 2026. Reasons: the Short opens and closes on Venus, and four of its five pictures come from that film's pools (023). The Sun film `h8HGfyShEHI` is the alternative. The parent spacing and the full live and planned calendar must be read again before any upload (J5633).
- **Music: there is no own bed for this Short, and none is claimed.** Existing candidates, both needing a Chief call, with nothing generated:
  - (a) the parent's own `venus_score_bed_v01` (023 `05_Music/venus_score_bed_v01_full_plan.json`). As the parent's bed it may suit a Short cut for that parent, but `music_gate.py` wants the bed in this Short's own `05_Music`.
  - (b) the existing standalone-Shorts bed `owb-standalone-shorts_score_bed_v01.mp3`, reused before only under a Chief waiver (`_dated_shorts/2026-11-24_supermoon/05_Music/music_gate_j1468_chief_waiver.json`, J1468).
  - No waiver is granted or implied here. If neither is accepted, the music for this event is **unavailable** with no spend, and the event is skipped.
- **Tags:** `Solar Orbiter`, `Venus flyby`, `Solar Orbiter Venus flyby`, `ESA`, `Venus`, `Sun's poles`, `Parker Solar Probe`, `gravity assist`, `December 24 2026`, `space news`, `astronomy`, `Orbit With Ben`.
- **Hook (social):** `Solar Orbiter skims about 945 km above Venus on Dec 24 UTC.`
- **Question:** `Why would a Sun probe need Venus to see the Sun's poles?` This replaces v02's "Have you seen Venus before dawn this month?", which leaned on the dropped visibility line.
- **Alt text (accurate to all five pictures):** `Real Venus night-side footage from NASA's Parker Solar Probe (2021), a Mariner 10 photo of Venus's clouds, a photo of Earth from the International Space Station, SDO footage of the Sun with Venus crossing it in 2012, and our own orbit-tilt graphic.`
- **Description draft (viewer-facing, with no internal checking prose):**

  > On 24 December 2026 at about 22:58 UTC (already 25 December from UTC+2 eastward), ESA's Solar Orbiter, a mission with strong NASA participation, passes about 945 km above the surface of Venus. That is more than twice the height of the International Space Station. Earth and the other planets orbit close to the Sun's equator, so from here we only see the Sun's poles nearly edge-on. Venus's gravity tilts Solar Orbiter's orbit to about 24° from the Sun's equator (up from about 17°), giving it a steeper view of the poles.
  >
  > You can't see the spacecraft, but you can see Venus. On clear mornings around 20–25 December it is the brilliant point before sunrise: to the south-south-east from London (about 21° up an hour before sunrise), to the south-east from New York (about 28° up), and due east from Sydney (about 23° up). These three cities were checked against NASA/JPL Horizons.
  >
  > The opening footage is not Solar Orbiter. It shows Venus's night side, filmed by NASA's Parker Solar Probe WISPR camera during its fourth Venus flyby in February 2021.
  >
  > Sources: NASA/JPL Horizons, Solar Orbiter (-144) and Venus (299) ephemerides, queried 12 Dec 2026; ESA, "Solar Orbiter gets world-first views of the Sun's poles"; ESA, Solar Orbiter factsheet; NASA Science, Venus Facts; NASA Science, Sun Facts; NASA, International Space Station reference.
  >
  > Image credits: Parker Solar Probe WISPR footage, NASA/APL/NRL (NASA SVS 14095). Venus from Mariner 10, NASA/JPL-Caltech (PIA23791). Earth from the ISS, NASA (iss074e0494675). Transit of Venus, 2012, NASA/SDO (SVS 3941, AIA 171). Sun full disk, NASA/SDO (GSFC_20171208_Archive_e002035). Orbit-tilt graphic: Orbit With Ben.

  - The Parker disclosure stays in the description as well. The fix itself is in the spoken words and the frame-0 caption, as the ruling requires ("description-only disclosure is insufficient").
  - "These three cities were checked" is the only checking phrase left. It tells the viewer the scope; it is not a QA note. The panel may cut it.
  - Altitudes: London 20.9° at 07:00 UTC, New York 27.6° at 11:30 UTC, Sydney 23.5° at 05:00 AEDT (Gemini F6 table). "About 21/28/23° up an hour before sunrise" rounds those values. Gemini's sunrise times put each sample about 1 h before sunrise (London ~08:12, New York ~12:23, Sydney ~18:47 UTC), so the times are approximate.

## 3. Picture plan v03 (paper plan; no source, motion or crop-quality acceptance)

The timings are proportional to word count at about 0.35 s a word and get re-cut to the recorded VO. Every shot is full-bleed 9:16 (1080×1920) with no band, blur, bars or padding. There is **one teaching overlay** (s05). The frame-0 caption is the house caption, not a teaching overlay. The opening is moving footage, not a pushed still.

Durable media: everything is on the NAS at `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-24_solar-orbiter-venus-flyby_J5648/` (`assets/`, `frames/`, `SHA256SUMS.txt`). There is a working copy in the Mini's `~/_desk/J5648/`. None of it is in git.

| Shot | Approx. window | Words under it | Asset (identified, **not KEEP**) | Interval and crop recipe | Licence / credit |
|---|---|---|---|---|---|
| s01 | 0.0–3.2 s | "Venus's night side, seen by NASA's Parker Solar Probe." | **C1** `WISPR_4thflyby.mp4` (NASA SVS 14095, `https://svs.gsfc.nasa.gov/vis/a010000/a014000/a014095/WISPR_4thflyby.mp4`). 1920×1080, 29.97 fps, 3.80 s, 5,163,450 B, sha256 `11aa1171fa36e9ae32d39183500d591ca5565796b3ed2732768627b07cb6ac8e`. The 023 pool also indexes SVS 14095 (`svs14095_14095_ParkerVenus_YouTube_NoText_NoMusic`). | Source 0.00–3.20 s. Crop 608×1080 at x 430–1038, scale 1.776× to 1080×1920 (v02 recipe, from frame `frames/c1_wispr_1.9s.jpg` sha256 `0696425…`). The crop leaves out the occulter panel. It also leaves out the 2021 timestamp, but the date now comes from the spoken "Parker" and the caption's `2021`, so the crop is not standing in for honest framing. | `Credit: NASA/APL/NRL` (verbatim on the SVS 14095 page). The NASA media guidelines (saved in Gemini raw `nasa_media_guidelines.html`) say NASA marks third-party copyright material with the holder's name. SVS 14095 names no copyright holder, only the partner credit. Precedent: the 023 pool already indexes SVS 14095 footage, credited NASA. **Open for the reviewer:** APL is a non-federal partner, so the final partner-rights acceptance belongs to the lock reviewer. Nothing here passes it. |
| s02 | 3.2–7.1 s | "On December twenty-fourth, Solar Orbiter skims it, under a thousand kilometres," | `PIA23791` *Venus from Mariner 10* (023 pool `open/PIA23791.jpg`, 94,315 B, matching the pool manifest), `https://images-assets.nasa.gov/image/PIA23791/PIA23791~orig.jpg`, 2245×1096, sha256 `853268f7922ea572a0966df4a378e6b54221102d6740bdc78f4011708ee71007`. | The right-hand (enhanced-colour) panel only. Crop 617×1096 at x 1350–1967, y 0–1096, scale 1.752× (under 2.35×, but over 2×, so it is a picture_qa WARN item for the reviewer). A slow push of ≤1.08× is allowed because this is not the opening. The picture is Venus's clouds: no spacecraft is shown or implied. | NASA/JPL-Caltech (023 pool credit; NASA image, no third-party holder named). |
| s03 | 7.1–9.2 s | "over twice the Space Station's height." | `iss074e0494675` *The Sun begins illuminating Earth's surface just after an orbital sunrise* (022 pool, ISS photo, 21 Apr 2026), `https://images-assets.nasa.gov/image/iss074e0494675/iss074e0494675~orig.jpg`, 4928×2768, 1,223,462 B, sha256 `99b4937328e8cba1a59296ddab9b47bc1a2412f1f2f73cf631bedc5b890fbe64`. | Crop 1557×2768 at x 1700–3257 along the limb diagonal, scaled down to 1080×1920 (0.69×, no upscale). Slow push ≤1.08×. The words name the station's height, and the picture is the view from that height. | NASA (ISS crew Earth photo, public domain). **Why not the 031 HDEV moving plate:** a 9:16 crop of its 1280×720 source needs a 2.67× upscale, which fails the 2.35× limit. |
| s04 | 9.2–12.7 s | "From Earth, we only see the Sun's poles nearly edge-on." | `AIA171VenusTransit_HD1080.mp4` (023 pool `sdo/AIA171VenusTransit_HD1080.mp4`, 25,920,723 B, matching the pool manifest), NASA SVS 3941, `https://svs.gsfc.nasa.gov/vis/a000000/a003900/a003941/AIA171VenusTransit_HD1080.mp4`, 1920×1080, 30 fps, 38.0 s, sha256 `e580945d4b767e7ed3524636d61520f1b03210c814e348727b18ed9e507d30fc`. Real SDO **AIA 171 Å** footage of the Sun, with Venus crossing it on 5–6 June 2012. | Source 24.0–27.5 s. Crop 608×1080 at x 900–1508, scale 1.776×. On the contact sheet `frames/aia_tile.jpg` (sha256 `071cc89…`, frames 6 s apart), Venus's disk sits at about x 1120 at 24 s and x 1340 at 30 s, inside the crop. The crop leaves out the burned-in date at the lower left. The description names the 2012 transit, and no spoken line claims a date for this shot. It carries the title banner and ends before the answer. "From Earth": SDO watches from an orbit around Earth, close to the ecliptic plane. | NASA/SDO, NASA image, no third-party holder named. This **replaces** v02's `SVS 5577` (whose rolling file can change under the same URL), so the AIA 171-vs-304 error and the rolling-hash problem no longer arise for any shot. |
| s05 | 12.7–~18.0 s | "Solar Orbiter's orbit tilts to twenty-four degrees for a steeper view, thanks to Venus's gravity." | **Own `code_graphics.py` tilt graphic, the single teaching overlay.** Real body frames: the Sun from `GSFC_20171208_Archive_e002035` (*Full disk view of the sun June 21, 2010*, NASA/SDO, in the 022/026/027/028 pools, 1024×1024, 190,551 B, sha256 `96ae2d0582944a62e850186333bfe2936b3ae63feab9b2e3fa2e1ef1379e82b9`). Venus from the PIA23791 right panel (above). | The orbit line tilts from 17° to 24° against a dashed solar-equator line, with one label `24°` (taken from the line being spoken). The Sun body is drawn at ≤1024 px, so it needs no upscale. A lifted-navy base keeps the frame above the near-black gate. No flat discs. This is the only graphic. It follows real footage, and the loop cuts back to real footage (s01), so no two graphics sit back to back. | Own graphic. The body frames are NASA images. |

**Unused and rejected:** C2 (`SVS 30357`, a still) and C3 (`SVS 13505`, ESA/ATG medialab conceptual animation, not public domain) stay rejected, as in v02. The NHQ202605180003 dusk photo is **not used**. The 031 HDEV plate is not used (upscale). No fourth archive candidate was searched.

## 4. Slot and spacing (planning evidence only; unchanged from v02 and the J5633 read)

- Sunday 20 December 2026, 11:30 UTC stays a **conditional one-off planning exception only**. It is not a reservation and carries no upload or schedule authority. If the slot is taken, fails spacing, or the cut isn't ready, the event is skipped.
- Rule 35: J5633 confirmed the 14/16/18/19 Dec bookings that follow the 12 Dec Sun Short, and the 2 Jan Venus Short, with seven other-subject Shorts in between. The parent is now proposed as `VBaYRPp85Sw` (Venus). The nearest Venus Short is `EGSkSBCdQX8` (2 Jan), so the same-subject spacing holds on that local evidence. A live recheck is needed before upload.

## 5. Receipts and corrections (F1–F7, and the three hard errors)

v02's §5 table stands except for the corrections below. The raw Horizons receipts are unchanged in `2026-12-24_solar-orbiter-venus-flyby_receipts/raw/`.

- **F1 wording (Gemini flag 8):** the UT run brackets the geometric minimum between 22:57:48 and 22:57:49 UTC (RR sign change; interpolated 22:57:48.37 UTC, RG_min 6,996.80 km). The **TDB** run brackets it between **22:58:57 and 22:58:58 TDB** (interpolated 22:58:57.55 TDB). 22:58:58 is only the next 1-s grid sample, not the minimum. The two agree through Horizons' **TDB − UTC = 69.183718 s** (QUANTITIES 30). v02 wrongly called this offset "ΔT". ΔT is TT − UT1, a different quantity. The description says only "about 22:58 UTC".
- **F2 (unchanged):** 6,996.80 − 6,051.84 = 944.96 km above the mean radius (944.91 km above the equatorial radius). It is spoken as "under a thousand kilometres".
- **F3 (unchanged):** NASA ISS reference "370–460 km". 944.96 ÷ 460 = 2.05, ÷ 370 = 2.55: over twice across the whole band.
- **F4 (Gemini flag 7):** "nearly edge-on" is **our paraphrase, not a quote**. The ESA poles release says images are "taken from around the Sun's equator". The 7.25° tilt between the solar equator and the ecliptic comes from Horizons body 10 ("Obliquity to ecliptic = 7.25 deg."), the NSSDC Sun Fact Sheet and NASA Science Sun Facts (Gemini raw `nssdc_sun_factsheet.html`, `nasa_sun_facts.html`).
- **F5 (unchanged):** ESA: "...its next flight past Venus will tilt its orbit to 24°." Gemini's projection onto the solar pole gives 16.85° (15 Dec) → 23.54° (5 Jan 2027).
- **F6, the hard error, corrected (Gemini flag 1):** the live NASA Venus Facts page carries **both** sentences: the lead "Venus is the **third** brightest object in the sky after the Sun and Moon." and, further down, "From Earth, Venus is the brightest object in the night sky after our own Moon." v02 clipped "third" out of the first and wrongly said that v01's quote (the second sentence) was not on the page. **v01's sentence was correct, and v02's statement is withdrawn.** v03 speaks neither. The description says only "the brilliant point before sunrise".
- **F6 scope (Gemini flags 4 and 5):** the visibility moves to the description, scoped to London, New York and Sydney on about 20–25 December. The directions follow Gemini's 16-point azimuths (London 152° SSE, New York 143° SE, Sydney 91° E). v02's "low in the south-east" is gone. Gemini's Sun-altitude runs for New York and Sydney (`_v02_gemini_evidence/raw/F6_*`) fill the gap in the writer's `fetch.sh`.
- **SVS 5577 identity, hard error (Gemini flag 2):** SVS 5577 is **AIA 171 Å**, not 304 Å. It is no longer used. s04 is now SVS 3941 AIA 171 (hashed above).
- **Missing receipts, hard error (Gemini flag 3), relinked:** the five files v02 cited existed only in the Mini's `~/_desk/J5631/`.
  - The three HTML pages are now committed at the paths v02 cited, under `2026-12-24_solar-orbiter-venus-flyby_receipts/raw/`: `F2_nasa_venus_facts.html` sha256 `439ec510…`, `F3_nasa_iss.html` `997d66ae…`, `F4F5_esa_poles.html` `b65085c2…`. Text only, captured 12 Dec ~19:49 UTC.
  - The two frame images stay out of git, on the NAS at `.../_J5648/frames/c1_wispr_1.9s.jpg` (`069642571a48a680029b10d48bafff1a46dc7487e6215ff03e5ce22c27bcd0ba`) and `c3_esa_flyby_7s.jpg` (`9a3680a51eb53779efa0125ca44c5d11e23193c92a63a009235bade2e3709f9e`).
  - Gemini's own receipts (`_v02_gemini_evidence/raw/nasa_venus_facts.html`, `nasa_iss_ref.html`, `esa_poles.html`) are an independent second capture.
- **F7 (unchanged):** 22:58 UTC on 24 Dec is already 25 Dec at UTC+2 and east of it. The title carries "UTC" and the description states the rollover.

## 6. The 12 Gemini flags, one by one

| # | Flag | v03 resolution |
|---|---|---|
| 1 | Venus Facts quote clipped; false claim against v01 | **Resolved.** Corrected in §5 F6. v02's statement is withdrawn, and neither sentence is spoken |
| 2 | SVS 5577 is AIA 171, not 304 | **Resolved.** Corrected, and the shot is replaced by SVS 3941 AIA 171 with a fixed hash |
| 3 | Five cited receipts missing | **Resolved.** 3 HTML files committed at the cited paths; 2 frames on the NAS with sha256 (§5) |
| 4 | "London to Sydney" broader than the checked sites; F6 Sun queries incomplete | **Resolved.** The line is removed from VO. The description names exactly the three checked cities and dates, using Gemini's Sun-altitude runs |
| 5 | Description altitude/azimuth precision; "it was checked" reads as QA | **Resolved.** Directions per 16-point azimuth, altitudes given, "low" removed. One scope phrase is kept and flagged for the panel |
| 6 | Sources omit the ESA factsheet ("strong NASA participation", gravity) | **Resolved.** ESA Solar Orbiter factsheet added to Sources |
| 7 | "Nearly edge-on" not verbatim; 7.25° unsourced | **Resolved.** Marked as a paraphrase; 7.25° sourced to Horizons/NSSDC/NASA Sun Facts |
| 8 | TDB bracket and ΔT terminology | **Resolved.** TDB bracket 22:58:57–58, TDB − UTC 69.183718 s, not ΔT |
| 9 | C1 is Parker 2021, credit string, partner rights, no attribution | **Resolved in words, caption and credit; rights left open.** Spoken line and caption name Parker/2021; credit is verbatim `NASA/APL/NRL`; description attributes it. Final partner-rights acceptance is the reviewer's |
| 10 | Dusk photo under a dawn line | **Resolved.** The photo and the dawn line are both removed |
| 11 | Alt text / Pictures omit shots | **Resolved.** Alt text and credits list all five pictures |
| 12 | Tags missing; s02/s05 assets unnamed; music and parent open; C3 non-PD | **Resolved except music.** Tags listed; every shot named with URL, size, sha256, interval and crop; parent proposed; C3 stays rejected. **Music stays open** (two existing candidates, both a Chief call; else unavailable) |

## 7. What this does not do

There is no script lock, KEEP, source or media PASS, packaging PASS, slot reservation, upload or schedule. No pixel, motion, audio or 168 px claim is made: the frame-level statements come from single stills and contact sheets only. Learning 51 remains unapproved. The deadlines stand: facts 15 Dec 12:00 UTC, final lock-or-skip **15 Dec 18:00 UTC**, otherwise skip.
