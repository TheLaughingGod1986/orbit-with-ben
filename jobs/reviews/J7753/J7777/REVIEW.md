# WW2 035 USS Texas: independent facts check, first score and script mark on NARRATION_v04 (J7777, for held J7753)

- **Reviewer:** Claude Code on the Mac mini (`claudecode`). The underlying model is Opus 5.5 (`claude-opus-5-5`). I did not write v01–v04: v01–v04 came from Gemini through macbook (J7751, J7772, J7776). I did not make the J7752 or J7753 facts checks or marks either. This check is by someone who did not write the script. I did not check my own work.
- **Candidate:** ww2 PR 882 (`macbook/J7776`), commit `783fba72`. `NARRATION_v04.txt` SHA-256 is `9826b666d5c38ec934f7fe38d1ef5e548d3f020814e27b35034ff9c28dc6c6c8`. It is based on v03 from PR 880 (`6a53deed`, SHA `613d7562…`).
- **What changed since v03:** 2,836 → 2,336 words (−500). No quote wording changed. One quote was dropped: Repair IV's "sixty-five solid explosions…", cut per blind fix 14. The other 11 quoted spans are exactly as they were in v03. A script check confirmed this.
- **Order of work:** the fresh blind read ran first (`BLIND_OUTPUT.md`). After that I read the primary scans. I did not read any earlier 035 review or the Gemini findings before the blind read.
- **Sources read directly (1 Jan 2027):** I downloaded and read these battleshiptexas.info scans: Baker's action report, Enclosure (A) pp. -2- to -10- and -12- to -13- (`ar-07` to `ar-17`). Cabanillas, Enclosure (C) p. -2- (`ar-20`). The deck log for 25 June (`25a`, `25b`). Sturdevant's account (`240mmShellEod.gif`). Hashes are in `SOURCE_SCANS_SHA256SUMS`. The war diary pages and ar-00 to -03 were downloaded but not read. No line depends on them alone.
- **Cost:** GBP 0. No voice-over, generation or merge.

## Verdict: FIX. Wording only, with exact words. No new facts. Six lines.

Every spoken number, name, time and quote checks out against the scans, except the items listed below. All four required quotes are exact, and so are the other four quotes I checked: 8 of 8. The checker has supplied the exact words here, so under the scorecard rule "Small fixes don't start the checks again", the Chief compares the changed lines and does not need a full recheck.

### Required fixes (line numbers = v04 line numbers)

| # | Line | Finding | Source words | Exact fix |
|---|---|---|---|---|
| F1 | L5 | **FLAG (overclaim).** The backup wheel and engine controls in the conning tower survived. L101 says so, and the blind reader caught the contradiction. | Baker, Enc. (A) p. -3-: "Ship Control **from the bridge** immediately ceased to exist with all controls instantly shattered" | `Every helm and engine control shatters at once.` → `Every control on the bridge shatters at once.` |
| F2 | L155 | **FLAG (not provable from the scans).** "a fresh officer relieved Spear" and "the new watch officer logged". The 16–20 signature is not on the scanned page (`25b` ends inside the medical list). The SOURCES.md S4 header also calls Spear the "16–20 Watch Officer", which contradicts its own line 67. | Deck log 16–20: "At 1600 secured from general quarters … At 1635 CHRISTENSEN, C.N., QM3c … died as result of injuries" | `At four o'clock, the crew secured from General Quarters and a fresh officer relieved Spear. At four thirty-five, steaming through the swept channel, the new watch officer logged the saddest line of the day:` → `At four o'clock, the crew secured from General Quarters. At four thirty-five, steaming through the swept channel, the ship's log recorded the saddest line of the day:` Also fix the SOURCES.md S4 header and SCRIPT.md L18 "relieved at 1600". |
| F3 | L75 | **FLAG (internal contradiction).** "bridge phones" are listed as smashed, but L143 has Spear conning by telephone from the same bridge. The Hit #1 damage list on p. -9- does not list phones. | p. -9-: "Engine order telegraph, revolution indicators and electric steering controls shattered. Wiring … severed … Steering compasses damaged." | `…compasses, voice tubes, wires, and bridge phones were smashed or cut at once.` → `…compasses, voice tubes and wires were smashed or cut at once.` |
| F4 | L83 | **FLAG (identity unknown).** "Among them" ties the chief recorder to the five men with fractures. The report does not name him. | p. -4-/-5-: "the Chief Recorder on the bridge was one of the badly wounded and his records ended with the hit and part were lost in the blast" | `Among them, the chief recorder was badly hurt; his log stopped at the hit, and part of his notes vanished.` → `The chief recorder was among the badly wounded; his records ended with the hit, and part were lost in the blast.` |
| F5 | L37 | **Grammar.** The blind reader flagged it. The disclosure stays, per J7776 scope item 3. | n/a | → `Where Spear could not see—below decks, inside the towers, or after his watch—the Navy records of Captain Baker, Commander Jose Cabanillas and other officers fill in the story.` |
| F6 | L95 | **Timing unclear.** The blind reader flagged it. The report gives no time for the door damage. | p. -9-: "Nearly all the doors on midship main deck superstructure were warped by blast." | `Across the fight, the muzzle blast of her own heavy guns also warped nearly every midship superstructure door and gave two sailors concussions.` → `Over the whole action, the blast of her own heavy guns also warped nearly every door on the midship superstructure and gave two sailors concussions.` |

### Recommended, not required (from the blind reader; needs the Chief's call)

- R1, L5 (blind fix 1): `Three sections of steel floor blow four feet up under the crew's boots.` → `The bridge floor bursts upward under the crew's boots.` This keeps "four feet" fresh for L69.
- R2, L111 (blind fix 6): cut `Not a single pause.`
- R3, L107 (blind fix 7): `Captain Baker summed it up in one line:` → `Baker wrote:`. That leaves one "one line" lead-in.
- R4, L121 (the lost paint is told three times): `They believed it came from the twelve thirty-four near miss—the one called "no damage other than considerable lost paint."` → `They believed it came from the twelve thirty-four near miss.`
- R5, L53 (someone to follow; see the mark): `The wheel went hard right.` → `On Spear's bridge, the wheel went hard right.` Spear was OOD 12–16 and signed that log. Chronology 1312: "Rudder full right."
- **Rejected by Chief scope (J7776 item 6):** blind fix 8, cutting the explicit answer sentence, and blind fix 9, dropping the escape half of question 2. Both stay. The blind reader called the escape half a "fake cliffhanger". That is a real cost, and I'm recording it rather than hiding it. Blind fixes 4 and 5, compressing the layout and the pre-hit run, are optional tightening. No facts are at stake.

### Line-by-line facts (OK unless flagged above)

- L1–L3: 25 June 1944, the shell on the conning tower roof, skidded, burst beneath the bridge. OK: pp. -3-, -9-.
- L5: 4 ft floor plates (p. -4-, -9-). Director falls on the gunnery officer (p. -8-). 11 men hit (p. -12-: 10 injured + 1 died by enemy fire). OK, apart from F1.
- L11: Spear OOD (deck log signature 08–12, 12–16). Christensen QM3c, helmsman (p. -3- "including the helmsman"). OK.
- L13: flat sea, haze, Cherbourg smoke (p. -2-). Sheets of water over the bridge (p. -3-). Barton ahead (p. -2-). OK.
- L17: conning tower backup, FCT with periscopes, plot and CIC (p. -5-, -8-). Derickson Lt Cdr, gunnery officer (p. -12-). OK.
- L21: fire only on Army request or counter-battery (p. -2-). Held fire from 1000 to 1238, over 2 h. "Batteries … withheld fire until … well within effective range" (p. -10-). OK.
- L23–L27: 1229 Barton 500 yds; 1231 sweeper enveloped, port bow; third salvo across the bow; 45 s then 20–30 s; Arkansas "a fair share" (pp. -2-, -3-, -6-). OK.
- L29–L35: 1234 near miss abreast the bridge; AA crews under cover on the unengaged side; "complete lack of any enemy air activity" (p. -10-); quote exact (p. -3-); "lost paint" (p. -3-). OK.
- L39: full right rudder, "engines ahead standard (15 knots)" (p. -6-). Flashes at 198° below the Cape Levi radar; jammed in turns; smoke (p. -3-). OK.
- L41: 1238 Turrets 4 and 5 (p. -6-). Two-gun salvos to save ammunition. "Neutralization highly improbable … two-gun salvos while maneuvering radically" (p. -10-). OK.
- L43: 1241 checked fire; 1248/1252 to 270° with radar; 1257/1300 to 240° to close the sweepers; 1304 air spot on gun flashes (pp. -3-, -6-, -7-). OK.
- L47–L49: 1304 Turret 1 loaded and elevated, Turret 2 level for loading, right guns fouled; both guns of Turret 1 unloaded through the muzzle at the target (p. -8-, -7-). OK.
- L53–L55: offshore wind; 1314 ran through the screen; at least two batteries; 15–20 s; turn to the right; hit at 1316 (p. -3-, -7-). OK. The source times disagree (1308/1310/1316/1318). 1316 follows Baker.
- L57–L59: 280 mm AP from fragments; 5 ft to port of the centreline; small angle of fall (p. -9-, -3-). OK.
- L63–L69: periscope, adapter and retaining rings of Director #3 sheared; both Mk IV FCT periscopes demolished; director fell; gunnery officer plus talkers injured (FCT casualties = 4 per Cabanillas); strut of the bridge on the after edge of the CT; plating blown up 4 ft, hinged aft on the athwartship frame (p. -8-, -9-, -3-). OK.
- L73, L79: quotes exact (p. -3-, -4-). L75: see F3.
- L83: Christensen, left leg amputated. Saul, Apgar and Foyle: tarsals. Umholtz: tibia. Quigley: ulna and metacarpals (= legs, feet, forearm and hand). Anderson: right heel contusion (pp. -12-, -13-). OK, apart from F4.
- L85–L91: shock knocked men off their feet in the CT and on the flag bridge; "automatic" (p. -4-). Cabanillas quote exact (Enc. C p. -2-). Eddleman not on the 13-man list. Wounded removed from the pilot house and FCT at 1325 (deck log). OK.
- L93–L95: 1320 fantail fire, 40 mm ready racks, burning covers, broken lockers (p. -7-); ready boxes warped, doors (p. -9-); two concussions from own guns (p. -13-). OK, apart from F6.
- L101: control immediately taken over in the CT (p. -4-); course north and 045°, range to 18,000 yds (p. -4-, -7-). "Ship control never lapsed" rests on "at no time was ship or fire control lost" (p. -5-). OK.
- L105, L109: Plotting Room Officer, radar, CIC and Plotting Room navigational plot (p. -5-). Quote exact (p. -4-). OK.
- L113: 1316 → 1500 is about 1 h 44 min. 206 × 14-inch (p. -4-, -8-). Plane spot hits, exact damage unknown, guns kept firing (p. -9-). OK.
- L117–L127: 1435 course 240°; 1444 two splashes close aboard on the port bow, back in the 280 mm arc (deck log); 1447 Central Station report (p. -4-); Room No. 4, Warrant Officers' Country (Cabanillas); port half-deck (deck log); believed from the 1234 salvo, time unknown (p. -4-); 240 mm HE, ricochet at 45°, base first, nose down, 3 × 2 ft hole 16 ft up at Fr 19, wardroom deck buckled, knee bracket Fr 20, did not explode (p. -9-). OK.
- L129–L135: 1455 heavy crossfire, rudder full right, flank speed, destroyers' smoke (p. -7-). The p. -4- narrative says 1447 for the crossfire, and the chronology's 1455 is the better source. Quote exact (p. -4-). 117 rpm (deck log). Retire 1500 by CTF 129 (Deyo) to Portland; fire ceased (p. -4-, deck log). OK.
- L139–L147: starboard CT periscope destroyed (p. -9-); column astern of Arkansas at 1630 (deck log); 1517 quote exact (deck log). OK.
- L153: 13 = 11 enemy fire + 2 own guns (p. -12-). OK.
- L155: 1600 GQ secured; 1635 Christensen died while conforming to the swept channel (deck log); five to the USA 50th Field Hospital, Portland, and Derickson retained (p. -12-). OK, apart from F2.
- L159–L165 (Sturdevant, 25 Mar 2001, private copyright, short attributed quote): early hours of 26 June at anchor; crew sleeping on deck because that side was evacuated; small boat; met by Lt (jg) Ford and the XO; Ford/Baker no-intelligence exchange; quote exact; sling, passageway, hatchway, small boat; fuze found loose en route and removed; "striker had impinged the primer at some point". OK. Note that Sturdevant calls it "240mm armor piercing" while Baker calls it 240 mm HE/H.C. The narration follows Baker. OK.
- L171: the next-film tease (Liberty ships, four days, cracking hulls) is a real channel film (WW2 012). OK.

## Title and question (locked by 2027-01-01_RULINGS.md, not changed)

- **The title's promise is about experience** ("What It Was Like When the Shell Hit"). L57–L91 carry it: the skid, the director dropping, the floor and rivets, the wounds, the first aid under fire. The blind reader confirmed it "delivers on the title".
- **The question is about operations** ("how did they keep the ship fighting, and get her out?"). It is answered in parts: the CT backup wheel (L101, 58.8%), the Plotting Room takeover (L105), flank speed and retirement (L129–L135), and the telephone conn (L141–L147). Then comes the explicit answer at L149 (84.5%). The late telephone passage does **not** answer everything alone. The "keep fighting" half is answered at 59%.
- **Question 2** (escape plus the near miss) starts at 56.9%, before the first answer at 58.8%. The blind reader rated the lost-paint payoff as "the strongest moment".
- **Named people stay consistent:** Spear (L9, L11, L87–L91, L135, L141–L147, L167), Christensen (L11, L83, L155, L167), Derickson (L17, L65, L103, L155), Baker, Cabanillas, Moody, Eddleman (identified as Will, the wartime record's name, with no interview material), Ford, Sturdevant, Deyo. No one is renamed or merged.
- **Source and diagram for each beat:** SCRIPT.md gives each beat a picture row and a source row. I spot-checked beats 2.2, 3.2 and 6.6. The archive was not re-verified in this job.
- **Padding:** none found beyond R2 and R4.

## Counts, hash and timings (v04 as is)

- 2,336 words. 13,738 characters (13,772 UTF-8 bytes), well under the 19,500 limit. SHA-256 `9826b666…c6c8`. These match V04_CHANGES.md.
- Runtime: 17:58 at 130 wpm, 16:41 at 140, 15:34 at 150.
- Locked question: starts at word 82 and ends at word 99. That is 0:37.8/0:45.7 at 130, 0:35.1/0:42.4 at 140 and 0:32.8/0:39.6 at 150. It finishes inside 45 s at 140 and 150. At 130 it is 0.7 s over.
- Spear named at word 99 (0:42 at 140). Hit at word 781 (33.4%, 5:35 at 140). Question 2 at word 1329 (56.9%, 9:30). First answer at word 1374 (58.8%, 9:49). Dud found at word 1574 (67.4%). Explicit answer at word 1973 (84.5%, 14:06 at 140), inside the 75–87% window. Sturdevant section at 89.0%. Title echo at 96.0%.
- **First 300 words** end at "…moving so fast that she could". They cover the cold open, the locked question, Spear and Christensen in their seats, the view, the armoured-room plant and the rules of engagement.
- **First 1,200 words** end in L89–L91, the Cabanillas first-aid quote and Eddleman. The hit lands at word 781.
- The fixes change the counts by only a few words. Timings move by less than 2 s.

## Marks (after F1–F6; each fix only corrects wording)

**First score: 10/10.** Topic 6/6 (scores.json WW2:035 and the scorecard README): search 45,745 a month (2), competition 50 (2), busy 0.7 a day with no 100k+ channel (2); lane green; gap weak 6 of 10. Audience: `topMarkets` is "none", but the basis is US vidIQ volume of 45,745, far above US ≥3,000. The Chief should confirm `usMonthly` is recorded. The `note` in scores.json still says "Told by bugler John Eddleman", which is out of date after the rulings. Title 2/2: it names the ship and the event plainly, and the hook is the experiential promise. Thumbnail idea 2/2: "BRIDGE GONE" on the shell-burst-beside-Texas frame tells the same story as the title.

**Script mark: 7/8 (passes ≥6, no zero).**
- Opening 2: ship, date and hit in L1–L5. The locked question is finished by 0:42 at 140.
- Question held 2: question 2 comes before the first answer, there is a partial answer at 59%, and the full answer is at 84.5%. The blind reader identified the question unprompted.
- Someone to follow 1: Spear is placed at 4% and returns for first aid and the telephone conn. But he is absent from about L37 to L87, the whole run-up and the hit (about 1,000 words), where Baker and the ship carry it. The blind reader named no person followed. R5 is the cheap fix. I'm not raising the mark on the strength of R5.
- Planted and paid off 2: the armoured room (L17) pays off in the backup wheel (L101). The lost paint (L35) pays off in the live shell (L119–L127). The telephone link ends in the 1517 quote. The title is echoed at L167.

**Stranger with a phone:** I'd most likely leave during L39–L43 (radar jamming, checking fire, course changes). The blind reader found the same stretch.

**Blind second opinion:** 7/10, up from 6/10 on v03. It is within 2 of the marks, so no trust-the-lower rule is triggered. Its fixes 2, 3 (grammar part), 6, 7 and 10 are covered above. Fixes 8 and 9 conflict with Chief scope. Fixes 1, 4 and 5 are optional.

## Back to the elected Chief

The Chief locks the exact version: v04 plus F1–F6, with R1–R5 at the Chief's choice. The Chief also decides the SOURCES.md S4 header correction. No voice-over, merge, generation or spending was done by this job.
