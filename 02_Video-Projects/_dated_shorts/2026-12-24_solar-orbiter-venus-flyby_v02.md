# Dated-event Short: Solar Orbiter Venus flyby, 24 Dec 2026 (v02 correction)

- **Job:** `J5631`: corrections ordered by the elected Chief's FIX ruling on `J5616` (thread comment `7658550861`). v01 (`2026-12-24_solar-orbiter-venus-flyby.md`, PR #1917 head `4aba0907`) is left unchanged as evidence.
- **Prepared by:** `claudecode` (Mac mini), 12 Dec 2026. **Draft only.** There is no script lock, footage KEEP, packaging PASS, slot reservation or upload authority. The facts check is still to come (Gemini, `J5632`), then the lock review.
- **Spend:** £0. No generation, no VO, no Studio/YouTube/Buffer change.
- **Facts status:** the figures below are my own reproduction from official sources. Gemini has not checked them yet. Raw receipts are in `2026-12-24_solar-orbiter-venus-flyby_receipts/`.

## 1. Spoken script v02 (51 words)

```
Solar Orbiter skims Venus on December twenty-fourth, under a thousand kilometres, over twice the Space Station's height.
On clear mornings from London to Sydney, Venus rises before dawn.
From Earth, we only see the Sun's poles nearly edge-on.
Venus's gravity tilts the probe's orbit to twenty-four degrees, for a steeper view.
```

| Line | Words (`.split()`) | Characters | Beat |
|---|---:|---:|---|
| 1 | 17 | 120 | The subject and the surprise come first ("Solar Orbiter skims Venus"), then one everyday scale comparison (F2, F3) |
| 2 | 11 | 65 | Visibility, limited to the sites I checked and to clear weather. The viewer sees Venus, not the flyby (F6) |
| 3 | 10 | 55 | The puzzle, said accurately: from Earth we see the poles nearly edge-on, not "hidden" (F4) |
| 4 | 13 | 83 | **The answer** names Venus's gravity outright and gives the 24° tilt and the steeper view (F5) |

- **Totals (recounted):** 51 words by `.split()` (inside the 44–52 brief), 54 if hyphenated words are split, 326 characters with spaces.
- **Answer start (Rule 6):** "Venus's" is word 39 of 51, so the answer starts 74.5% of the way through by word position. This is a planning estimate only; re-measure it on recorded VO. **No word-rate figure here is a VO gate,** and no spoken word is trimmed automatically after lock.
- **Target length:** an actual cut of 17–19 s. If the recorded VO runs long, the Chief or the lock reviewer decides on any change of words. Nothing is pre-approved.
- **Loop:** the last line ends "...for a steeper view." and cuts hard to "Solar Orbiter skims Venus...". Nothing says the flyby makes Venus appear before dawn. Line 2 says only that Venus rises before dawn, which is true whatever the flyby does.
- **What changed from v01:** "Why send a Sun spacecraft to Venus?" is gone (the slow mid-script question). "The Sun's poles stay hidden" becomes "we only see the Sun's poles nearly edge-on". "Gravity tilts it" becomes "Venus's gravity tilts the probe's orbit". The "because" loop, which tied dawn to the flyby, is gone. The unscoped "spot brilliant Venus before dawn" becomes a line limited to the checked sites and to clear skies.
- **For the facts check:** (a) The ISS comparison stays only if Gemini reproduces it: 945 km ÷ 460 km = 2.05×, so "over twice" holds across the whole published 370–460 km band. (b) Sydney: Venus rises before dawn there too, on the morning of 24 Dec local time. (c) "Nearly edge-on" comes from the 7.25° tilt between the ecliptic and the solar equator, which is a textbook value; Gemini should tie it to an official source.

## 2. Packaging v02 (needs its own panel and a Chief decision)

- **Working title (48 characters, counted by Python `len`):** `Why Will Solar Orbiter Skim Venus on Dec 24 UTC?`
  - I recounted both v01 titles and each is exactly 48 characters. The v01 *primary* (`Why Is a Sun Probe Skimming Venus on Dec 24 UTC?`) is dropped, as the ruling ordered.
- **Frame-0 caption (a concrete fact, not a catalogue label):** `SUN PROBE, 945 KM UP` (20 characters; `945 KM` in yellow `#FFE000`). The 945 km comes from the F1 and F2 receipts and still needs Gemini's check. The caption repeats no title word. Legibility at shelf size is checked when the caption is set.
- **Cover text:** unchanged from v01 (`GRAVITY / SLINGSHOT`), for the packaging panel to decide.
- **Social copy:** hook `Solar Orbiter skims about 945 km above Venus on Dec 24 UTC.`, question `Have you seen Venus before dawn this month?`, alt `Real NASA footage of Venus and the Sun, with our own orbit-tilt graphic`.
- **Related video:** not chosen yet. At final packaging, pick **one** public parent that matches, re-read its live title and link it. The candidates are `VBaYRPp85Sw` (*What Happened to Venus?*) and `h8HGfyShEHI` (*Is the Sun Getting Brighter?*), both listed `public` in the 12 Dec snapshot. That snapshot is planning evidence, not a live read.
- **Music:** **unresolved.** The Short's own existing music asset has not been named yet, so none is claimed here.
- **Description draft (not final):**

  > On 24 December 2026 at about 22:58 UTC (already 25 December from UTC+2 eastward), ESA's Solar Orbiter, a mission with strong NASA participation, passes about 945 km above the surface of Venus. Earth and the other planets orbit close to the Sun's equator, so from here we only see the Sun's poles nearly edge-on. Venus's gravity tilts Solar Orbiter's orbit from 17° to 24° relative to the Sun's equator, giving it a steeper view of the poles. You cannot see the spacecraft, but you can see Venus: on clear mornings before dawn it was checked low in the south-east from London and New York and in the east from Sydney.
  >
  > Sources: NASA/JPL Horizons, Solar Orbiter (-144) and Venus (299) ephemerides, queried 12 Dec 2026; ESA, "Solar Orbiter gets world-first views of the Sun's poles"; NASA Science, Venus Facts; NASA, International Space Station reference.
  >
  > Image credits: [completed after footage clearance]. Pictures: NASA footage and our own orbit-tilt graphic.

  The v01 sentence "every number is checked against the official sources" is **removed**. It cannot be said before the independent check has happened.

## 3. Picture plan v02 (paper plan, no source or motion acceptance)

**One teaching overlay in total:** the own-graphic orbit tilt in s05. The v01 altitude scale bar is removed (the ISS comparison is spoken only). The v01 sourced orbit-visualisation alternative (`SVS 4793`) is removed. All shots are full-bleed 9:16 with no pushed still at the opening, and every picture gate still applies.

| Shot | Approx. window | Words under it | Asset (identified only, not KEEP) | Notes |
|---|---|---|---|---|
| s01 | 0.0–2.6 s | "Solar Orbiter skims Venus on December twenty-fourth," | **Candidate C1:** `SVS 14095` `WISPR_4thflyby.mp4`, real Parker Solar Probe WISPR footage of Venus's night side (1920×1080, 29.97 fps, **3.80 s**, frame shows a 2021-02-20 timestamp). | Moving real Venus. Crop 608×1080 at about x 430–1038 (the left limb and stars). That keeps out the burned-in timestamp at bottom right and the occulter panel at x ≥ ~1044. Upscale 1.78×. **Honesty flag:** this is Parker, not Solar Orbiter, and not 24 Dec. With "Solar Orbiter skims Venus" spoken over it, the description must name it as Parker WISPR footage, and the lock reviewer rules on whether the pairing is honest enough. Rights: NASA/JHU APL/NRL. NASA hosting is not a per-asset clearance, so footage clearance checks the credit. |
| s02 | 2.6–6.0 s | "under a thousand kilometres, over twice the Space Station's height." | **Open.** Real ISS-in-orbit footage from the existing NASA pools, to be found at footage clearance. | No overlay here now. If nothing truthful is found, the fallback is the rest of C1 (3.8 s total, so it cannot also fill s01 without reuse). |
| s03 | 6.0–9.6 s | "On clear mornings from London to Sydney, Venus rises before dawn." | `NHQ202605180003` (NASA/Bill Ingalls, public domain, portrait 5420×7900, in the `023` pool), tight on Venus in twilight. | **Flag:** it was taken at **dusk on 18 May 2026**, so it must not be described as a December dawn. Not the opening, so a slow push (≤1.08×) is allowed. |
| s04 | 9.6–13.2 s | "From Earth, we only see the Sun's poles nearly edge-on." | `SVS 5577` `STWrolling_2048p30.mp4` (real SDO AIA 304 Å Sun, seen from near Earth's orbital plane). | Supports "edge-on" truthfully. Carries the title banner and must end before the answer starts. |
| s05 | 13.2–~18.0 s | "Venus's gravity tilts the probe's orbit to twenty-four degrees, for a steeper view." | **Own `code_graphics.py` tilt graphic, the single teaching overlay:** the orbit line tilts from 17° to 24° against the solar equator, with one label `24°`. | No flat discs (real Sun and Venus body frames). Lifted-navy base clears the near-black gate. Real footage comes before it and the cut loops back to s01, so there are no back-to-back graphics. |

### Footage investigation (20-minute bound, 3 candidates; about 6 active minutes used)

| # | Candidate | Result |
|---|---|---|
| C1 | NASA `SVS 14095` `WISPR_4thflyby.mp4` (Parker WISPR, Venus night side) | **Partial fit.** Real moving Venus, 3.80 s, and a 9:16 crop avoids the timestamp and occulter. It is Parker, not Solar Orbiter (see the honesty flag above). Frame: `receipts/footage/c1_wispr_1.9s.jpg`. |
| C2 | NASA `SVS 30357` *Computer-simulated Global View of Venus* (Magellan radar) | **Fails.** It is a still image, and the opening may not be a pushed still. |
| C3 | `SVS 13505` `20191129_Solo_Sequences_04.mp4` *Venus Flyby*, ESA/ATG medialab (15.4 s) | **Fails.** It is a conceptual animation, and at 7 s the frame shows the spacecraft with Venus nearly invisible behind it. The credit is ESA/ATG medialab, which is not public domain, and SVS hosting does not clear it. Frame: `receipts/footage/c3_esa_flyby_7s.jpg`. |

NASA Images video search found nothing for "Solar Orbiter Venus flyby" or "SoloHI Venus". **Concrete result:** no candidate shows Solar Orbiter itself at Venus in real, freely licensed footage. The only truthful moving Venus subject found is C1. If the lock reviewer rejects C1 as the opening, the other editorial approach is to open on s04's real moving SDO Sun with the line reordered. That is a word change and belongs to the reviewer. Otherwise the event is skipped. No generation, and no further searching.

## 4. Slot and spacing (planning evidence only)

- **Conditional one-off exception, approved by the Chief for planning only:** **Sunday 20 December 2026, 11:30 UTC.** That is 4 days 11 h 28 m before the flyby, inside the 3–7-day lead window. It is **not a reservation and grants no upload or schedule authority.** No other video moves. If the slot is taken, fails spacing, or the cut is not ready, this event is skipped and nothing is compressed. The v01 fallback of 17 December is **withdrawn**, because it is outside the lead window.
- **Calendar read:** `05_Analytics/owb/snapshots/2026-12-12.json` lists Shorts at 11:30 UTC on 14, 16, 18, 19, 21, 23, 25, 26, 28 and 30 Dec and 1, 2 and 4 Jan, with **none on 20 Dec**. Longs are on 13, 16 and 20 Dec (18:00). This is local evidence, not a fresh YouTube read. The full live and planned calendar must be read again before any upload.
- **Rule 35, intervening other-subject Shorts** (this replaces v01's obsolete "Rule 33 ≥5 days"):
  - **Sun topic:** the last Sun Short is `QEoYKIVvKBA` (*Solar Wind...*, 12 Dec, private until it airs, so its stayed-to-watch rate is unknown). Between it and 20 Dec come `rXKIOUoZSGg` (Betelgeuse, 14 Dec), `f17XCtUmN-g` (Gliese 710, 16 Dec), `McBNig_XScA` (Titan, 18 Dec) and `v6euXX2omz4` (approaching star, 19 Dec). That is **4 other-subject Shorts**, so the gap holds even if `QEoYKIVvKBA` stays below the 32.5% median and needs 2.
  - **Venus topic:** no Venus Short airs from 3–19 Dec. The next is `EGSkSBCdQX8` (*Venus 464°C...*, 2 Jan), with **7 other-subject Shorts** between (21, 23, 25, 26, 28 and 30 Dec, and 1 Jan).
  - **Parent:** whichever parent is chosen (`VBaYRPp85Sw` Venus or `h8HGfyShEHI` Sun), the nearest same-subject Shorts are the two above. Recheck when the parent is fixed.

## 5. Official-source receipts F1–F7 (reproducible; not a factual PASS)

To re-run, use `receipts/fetch.sh <outdir>`. Every query URL is in `receipts/raw/QUERIES.txt` and the raw JSON responses are next to it (fetched 12 Dec 2026, about 19:47 UTC).

| ID | Claim | Query / source | Raw readout and method |
|---|---|---|---|
| F1 | Closest approach 24 Dec 2026, about 22:58 UTC | Horizons `COMMAND='-144'`, `CENTER='500@299'` (Venus centre), `EPHEM_TYPE=VECTORS`, `VEC_TABLE=3`, `VEC_CORR=NONE` (**geometric**, no light-time). Run three ways: 1-min TDB, 1-s TDB, 1-s **UT** (`F1_vec_1min`, `F1_vec_1s`, `F1_vec_1s_UT`) | **Method:** take the minimum RG on a 1-s grid and confirm that RR changes sign. **UT run:** `22:57:48 UTC` RG 6,996.8037 km, RR −0.0203 km/s; `22:57:49 UTC` RG 6,996.8111 km, RR +0.0351 km/s. So the geometric minimum falls between 22:57:48 and 22:57:49 UTC. **TDB run:** the minimum is at 22:58:58 TDB, consistent once you allow ΔT ≈ 69.18 s. **Justified precision:** the receipt supports "22:57:48 UTC, ±1 s", but the brief only needs "about 22:58 UTC". The spoken line gives the date only. The v01 1-min *observer* readout (deldot) is not used: it is a light-time quantity. |
| F2 | About 945 km above the surface ("under a thousand kilometres") | `F1_vec_1s_UT` minimum RG and `F2_venus_body` (Horizons body data) | Horizons: `Vol. Mean Radius (km) = 6051.84`, `Equatorial Radius, Re = 6051.893 km`. 6,996.80 − 6,051.84 = **944.96 km**. NASA Venus Facts (saved HTML): "12,104 kilometers" diameter. |
| F3 | Over twice the ISS's height | NASA, *International Space Station* reference page (fetched; the quote matched) | "370–460 km (200–250 nmi)". 944.96 ÷ 460 = 2.05; ÷ 370 = 2.55. |
| F4 | From Earth we see the Sun's poles only nearly edge-on | ESA, *Solar Orbiter gets world-first views of the Sun's poles* (fetched; the quote matched) | "Any image you have ever seen of the Sun was taken from around the Sun's equator. This is because Earth, the other planets, and all other operational spacecraft orbit the Sun within a flat disc around the Sun called the e[cliptic]...". The 7.25° ecliptic tilt to the solar equator still needs an official source (open for Gemini). |
| F5 | The flyby tilts the orbit to 24° | Same ESA page; Horizons `F5_elements` (heliocentric osculating elements, ecliptic, 15 Dec–5 Jan, 7-day step) and `F5_helio_vec` | ESA: "until 24 December 2026, when its next flight past Venus will tilt its orbit to 24°." The Horizons element output is saved raw. Its inclination is to the **ecliptic**, not the solar equator, so it is supporting evidence only. ESA's figure is the one spoken. |
| F6 | On clear mornings, Venus rises before dawn at the checked sites | Horizons `COMMAND='299'`, topocentric `coord@399` (`SITE_COORD`: London −0.1276, 51.5072; New York −74.006, 40.7128; Sydney 151.2093, −33.8688), `QUANTITIES=4,9,23`; Sun at London (`F6_sun_london`) | London 07:00 UTC: Venus az 152.0°, alt 20.9°, mag −4.65, elongation 46.5°; Sun alt −9.4°. New York 11:30 UTC: az 143.1°, alt 27.6°. Sydney 23 Dec 18:00 UTC (05:00 AEDT, 24 Dec local): az 90.7°, alt 23.5°. **Scope:** these three sites only, a clear sky and a free south-east-to-east horizon. Not "global". NASA Venus Facts (saved HTML) actually reads "brightest object in the sky after the Sun and Moon". v01's quoted wording does not match the live page. |
| F7 | "Dec 24 UTC" date scope | Arithmetic on the F1 time | 22:58 UTC on 24 Dec is already 25 Dec at UTC+2 and east of it. The title carries "UTC" and the description states the rollover. |

**Not done here:** an independent facts PASS. Gemini (`J5632`) checks the exact revised words, caption, title, description and every number, and the later Chief checks the key quotes directly before VO lock.
