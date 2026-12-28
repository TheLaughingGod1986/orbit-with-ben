# Can we pick the better thumbnail blind? (J7265, December 2026)

- **Job:** `J7265`, read only, £0, no vidIQ credits, no video played, no YouTube search pages.
- **Sheets built by:** `claudecode` (Claude Opus 5.5). **Markers:** Gemini (`agy`, `gemini-4-neon-high`) and Codex (`codex exec`, `gpt-6.3-astra`). Neither built the sheets. Each marked in its own fresh session, with no views, channels, ids or the other marker's answers.
- **Result: FAIL. The check is dropped.** Best score was 37 of 70; the pass mark fixed in the brief was 44 or more of 70 for one version on both markers.

## Method

1. **Pairs** (`thumbnail_lineup_2026-12/pairs.py`, seed `20261228`, fixed before any picture was opened): `BREAKOUT_SCORE_2026-12.json`, the 14 outside channels (own channels left out). For each channel I sorted its long videos by views, took the top third and the bottom third, and kept only pairs where the top video had at least 4 times the views of the bottom one and their ages were no more than 60 days apart. I drew 5 pairs per channel with no video used twice. The draw was retried with the same seeded generator until 5 separate pairs came out; WW2 Escape Stories only has 5 videos in each third. All 70 pairs met the 60-day rule. Left and right were set at random (the higher-view video is on the left in 38 pairs), and the pair order was shuffled across channels. 30 pairs come from the six held-out channels.
2. **Sheets** (`sheets.py`): thumbnails are `i.ytimg.com/vi/<id>/mqdefault.jpg`, shrunk to 168 × 94. There are 7 sheets of 10 pairs, marked A (left) and B (right), with no channel, views or id shown. There are two versions: thumbnail only, and thumbnail with its title under it. The sheets are on the NAS at `studio-live/orbit-with-ben/05_Analytics/J7265_thumbnail_lineup_2026-12/` (images stay out of git).
3. **Marking:** the prompts are `prompt_thumb.txt` and `prompt_titled.txt`. Each marker chose the one a stranger would click and gave one short reason. Each version was a separate session, so the thumbnail-only marks were not seen alongside the titles. Codex got the 7 images attached with `-i`. Gemini opened them from its folder. Its reasons describe what is in each picture (for example soldiers in P01 B, a Stalin map in P02 A), which points to it having seen the sheets.
4. **Scoring:** `score.py` gives `marks_scored.json` (every pick and reason, with right or wrong).

## Results (right answers out of 70; chance is 35)

| Version | Gemini | Codex | Both agree | Right when both agree |
|---|---|---|---|---|
| Thumbnail only | **37** | **30** | 55 | 26 / 55 |
| Thumbnail with title | **34** | **37** | 55 | 28 / 55 |

**Held-out channels** (6 channels, 30 pairs; "better than half" means 16 or more):

| Version | Gemini | Codex |
|---|---|---|
| Thumbnail only | 19 / 30 | 17 / 30 |
| Thumbnail with title | 18 / 30 | 23 / 30 |

**Training channels** (8 channels, 40 pairs): thumbnail only, Gemini 18 and Codex 13; with title, Gemini 16 and Codex 14. Both markers did worse than chance here.

**Pass test:** 44 or more of 70 on one version for both markers. Best was 37 (Gemini thumbnail only; Codex with title). No version reached 44 on either marker, let alone both. The held-out part was above half in every cell, but the brief needs both parts, so it is a **fail**.

When the two markers agreed, they were right about half the time (26/55 and 28/55). Agreeing did not make them more accurate.

### By channel (right of 5)

| Channel | Split | Gem thumb | Codex thumb | Gem titled | Codex titled |
|---|---|---|---|---|---|
| @arthursphysics | train | 3 | 0 | 1 | 1 |
| @BluntlyExplained | train | 1 | 0 | 1 | 0 |
| @dummyology | holdout | 4 | 2 | 3 | 4 |
| @infinitephysics-c3l | holdout | 4 | 4 | 5 | 5 |
| @ironbehemoth | train | 4 | 3 | 4 | 3 |
| @lightboundspace | holdout | 3 | 4 | 3 | 4 |
| @OkeanosHistory | train | 3 | 3 | 3 | 4 |
| @scienceretold | train | 0 | 0 | 1 | 0 |
| @shiptaleschannel | holdout | 3 | 3 | 2 | 2 |
| @steelatwar | train | 2 | 1 | 2 | 2 |
| @thecandlelithistory | holdout | 3 | 2 | 3 | 5 |
| @TheCosmographer-l4j | train | 2 | 2 | 1 | 1 |
| @TheSleepySpaceChannel | holdout | 2 | 2 | 2 | 3 |
| @WW2EscapeStories | train | 3 | 4 | 3 | 3 |

## Notes for reading the result

- Both markers may already know some of these videos or channels. That bias would push scores up, and they still stayed near chance.
- The training channels (where our existing score rules came from) scored worse than chance and the held-out ones scored better. With 40 and 30 pairs that gap is within noise, and the brief says not to read it as a rule.
- Pairs come from inside each channel: same style, same audience. On these pairs a stranger-click judgement at 168 px did not separate the hits from the flops. Clicks here seem to depend on things outside the picture, such as subject demand, timing and how YouTube pushed the video.

## Proposal

None. The test failed, so the line-up check (our thumbnail and title against eight recent ones on the same subject, picked in the first three by both markers) is **dropped** and does not go into the first score. No score, thumbnail or film was changed. The Chief rules.

## Reasons that went with right and wrong answers

Listed as given, not turned into rules.

#### Thumbnail only: reasons given with right answers

**gemini** (37):

- P01 Brighter background, larger legible text, and immediately recognizable soldiers pop better.
- P02 Larger bold headline and higher-contrast map deliver an instant curiosity hook.
- P05 Striking visual comparison and centered bold text beat A's dark, understated composition.
- P06 Unusual action scene in color creates an immediate 'how did that happen' hook.
- P07 Sleek jet with glowing afterburners against crisp blue sky reads cleaner than muddy tank.
- P08 Black hole visual and direct question create a stronger curiosity gap than generic atom.
- P09 Dramatic snowy escape visual and huge '13 escape attempts' hook grab attention faster.
- P10 Dramatic Earth horizon and mysterious 'never return' text create stronger emotional curiosity.
- P11 Instantly recognizable historical figure and bold red arrow make the WWII question compelling.
- P12 Iconic Titanic silhouette, ticking-clock headline, and red arrow create irresistible suspense.
- P14 Clean layout and mind-boggling glowing '10^120' number trigger immediate curiosity.
- P17 Bright sky and intriguing glowing interior cutaway spark more curiosity than standard tank explosion.
- P20 'Most disturbing theories' triggers stronger dark curiosity with intriguing multi-topic visual teasers.
- P23 Higher-contrast readable text and epic glowing ringworld structure beat A's dim lettering.
- P24 Bold paradox about solid floors is more readable and relatable than B's smaller subtext.
- P25 Larger, cleaner question text and brighter glowing core read better at phone size.
- P27 Vibrant speedometer graphic, mysterious '137', and 'light speed?' hook grab more attention.
- P28 Magical golden city rising from a book and clearer text create immediate intrigue.
- P29 'Hitler's U-Boat' carries much broader historical intrigue than an obscure modern ship.
- P32 Atmospheric 1700s ship in stormy seas has broader appeal than a hop farm.
- P34 Iconic mushroom cloud and bold 'Tsar Bomba' text deliver instant scale and recognition.
- P35 Black hole, planet lineup, and 'you' arrow create a clearer, more exciting cosmic hook.
- P39 Provocative 'time doesn't exist' claim and clever visual diagram spark stronger curiosity.
- P41 Cleaner composition, 'you' arrow through Earth's core, and '38 minutes' hook spark curiosity.
- P44 'Faster than light' is a far more exciting mainstream hook than textbook-like 'photon energy?'.
- P45 Dynamic color plane takeoff and self-explanatory 'flying escape' hook require no prior history knowledge.
- P47 Sharper headline contrast and cozy, inviting inn scene feel more intriguing than a loom.
- P51 Glowing neon diner and nostalgic 1950s mood pop much better than dark Victorian alley.
- P55 Dramatic fiery warship and 'sunk by its own navy?' mystery outperform ordinary-looking ship.
- P56 Sleek, unusual experimental aircraft against bright blue sky sparks more curiosity than standard tank.
- P58 Iconic bright Saturn rings and crisp contrast vastly outperform murky, dark brown Titan.
- P62 Surprising US-Mexico question and brighter, cleaner map contrast create stronger curiosity.
- P64 Clear 'WW2 sniper rifle' topic and clean layout beat A's unlabeled, mismatched items.
- P65 Clear, exciting 'first Mars colony' concept and glowing domes have broader immediate appeal.
- P66 Clever submerged-Everest visual and bold headline communicate awe instantly, unlike generic '7 myths'.
- P69 Universally understood 'Earth crashing' premise and fiery impact beat niche 'TON 618' name.
- P70 Impressive battleship lineup and broader 'only 8 survived?' mystery beat niche ship name.

**codex** (30):

- P01 Three distinct uniforms and bold yellow text make the comparison instantly understandable.
- P02 Stalin’s expressive face and the bold territorial boundary create immediate curiosity.
- P04 The enormous timescale makes the mysterious spacecraft immediately intriguing.
- P05 The dramatic difference between two suns makes the comparison visually compelling.
- P06 A man clinging to an aircraft promises an extraordinary escape story.
- P08 The glowing black hole and curved trajectory illustrate a compelling question.
- P09 Thirteen escape attempts and a fleeing prisoner establish immediate stakes.
- P10 The ominous message against a beautiful Earth creates an emotional mystery.
- P11 Hitler’s recognizable profile and the transatlantic arrow communicate a dramatic confrontation.
- P23 The illuminated orbital structure gives the mysterious headline a striking focal point.
- P25 The simpler question and brilliant central energy burst are easier to absorb.
- P28 The golden city emerging from a book makes an unusual, recognizable visual.
- P29 The enormous exposed submarine and Hitler connection add historical intrigue.
- P30 The spectacular near-collision creates an immediate question about what happened.
- P34 The enormous mushroom cloud and recognizable bomb name promise spectacular destruction.
- P35 The black hole and personalized arrow turn cosmic danger into an immediate scenario.
- P39 The provocative claim challenges a familiar assumption and demands an explanation.
- P44 Faster-than-light travel is a provocative idea reinforced by a dynamic visual.
- P45 The low-flying aircraft and fleeing figures promise a dramatic escape.
- P47 The glowing inn entrance and bold headline invite viewers into another era.
- P49 The unexpected disguise creates a more unusual and memorable wartime story.
- P51 The glowing neon diner creates a distinctive, nostalgic destination at a glance.
- P54 The enormous galaxy and staggering distance create an accessible sense of cosmic scale.
- P55 The burning warship and apparent friendly-fire mystery create immediate dramatic stakes.
- P56 The unusual aircraft silhouette stands out sharply against the clean blue sky.
- P58 Saturn’s enormous rings and the tiny falling figure create spectacular scale.
- P62 The surprising suggestion that America left Mexico creates a clear historical puzzle.
- P66 A submerged Everest gives viewers an instantly understandable and astonishing scale comparison.
- P69 Earth crashing into a giant planet delivers spectacular destruction and recognizable stakes.
- P70 The fleet and tiny survivor count immediately raise questions about what happened.


#### Thumbnail only: reasons given with wrong answers

**gemini** (33):

- P03 Planes show a clearer size progression and more distinct silhouettes than similar-looking guns.
- P04 Simulation-escape hook has broader curiosity appeal and brighter cyan visuals stand out more.
- P13 Brighter glowing megastructure and sharper 'nobody gets out' text stand out over dark A.
- P15 Brighter map contrast and broader mainstream curiosity around WWII beat niche Cuba topic.
- P16 Clear 'worst to best' ranking and yellow banner beat confusing '#1 beats #2'.
- P18 Vibrant energy visual and bold 'hotter than stars' hook far outperform plain sepia scene.
- P19 Iconic Einstein portrait, black hole visual, and bold distance text easily beat cryptic B.
- P21 Universal space question with bold yellow highlight has broader appeal than abstract magnet.
- P22 Clear levitating object and simple 'it floats?' question create instant visual intrigue.
- P26 Dramatic 'terrifying' hook and glowing fiery telescope mirror create stronger contrast and intrigue.
- P30 Burning bomber amidst flak tells an immediately clear, high-stakes survival story.
- P31 Striking capsized shipwreck and 'hidden' mystery hook feel more intriguing than 'start again?'.
- P33 Larger, higher-contrast 'too early' text and sparkling space imagery read cleaner at phone size.
- P36 Intriguing 'before time' mystery and larger, clearer panels beat B's overcrowded tiny grid.
- P37 Richer starry blue contrast and evocative Ancient Egypt setting stand out over foggy B.
- P38 Golden sunset lighting and 'unexplained megastructures' mystery beat murky, low-contrast A.
- P40 Larger, more distinct panels and 'most disturbing' hook beat A's cramped 15-box grid.
- P42 Bright colors and dramatic giant wave dwarfing a tiny figure grab instant attention.
- P43 Explicit 'every WW2 handgun' label and recognizable pistols make the premise instantly clear.
- P46 Clear 'moon? planet?' question and bold question mark are far more accessible than B.
- P48 Visceral, expressive astronaut faces on bright white background pop dramatically at phone size.
- P49 Dramatic tank column and 'from D-Day to the Red Army' promise an epic story.
- P50 Bold red '16th escape' hook and clear fleeing-prisoner action create immediate suspense.
- P52 Specific, universally curious question about Swiss neutrality beats vague 'why America held back'.
- P53 Bright cannon scene and accessible 'sound lags!' text beat intimidating thermodynamics equation.
- P54 Cinematic desert scale and experiential 'falling into Arrakis' hook beat generic galaxy fact.
- P57 Stunning 'what if' view of Jupiter looming over a lake beats dim cosmic web.
- P59 Vibrant blue-and-gold Constantinople skyline looks more epic and visually unique than dark tavern.
- P60 'What's inside a black hole?' is a universally irresistible question with slightly larger panels.
- P61 Vivid red sun, blue beam, and eerie 'strangers' hook create stronger sci-fi intrigue.
- P63 Dramatic smoky Pearl Harbor scene and 'why beached?' mystery beat placid docked ship.
- P67 Cinematic lighting and intriguing 'the compass moved' story hook beat dry 'quarks' label.
- P68 Striking golden space pyramid and suspenseful 'only one survived' hook beat dim landscape.

**codex** (40):

- P03 Distinct aircraft silhouettes are easier to recognize against the colorful backgrounds.
- P07 Flying mud and the exposed tank interior deliver more dramatic visual action.
- P12 Two enormous colorful tornadoes and a frightened character instantly convey danger.
- P13 The threatening headline and enormous illuminated structure suggest an irresistible mystery.
- P14 A recognizable face and provocative claim make the physics controversy accessible.
- P15 The familiar historical figure and promise of a hidden explanation broaden appeal.
- P16 Three separated vehicles and clear ranking language establish exactly what viewers will get.
- P17 The exploding tank creates immediate danger, movement and visual drama.
- P18 The explosive experiment and bold yellow claim make the discovery feel extraordinary.
- P19 Einstein, colliding black holes and a huge distance create an intriguing combination.
- P20 Three vivid cosmic objects remain individually recognizable at phone size.
- P21 The universal question and expansive galaxy imagery communicate an immediately fascinating subject.
- P22 The visibly floating object demonstrates a surprising phenomenon before viewers even click.
- P24 The million-dollar prize gives an unfamiliar scientific problem instantly understandable stakes.
- P26 The fiery cosmic imagery and terrifying premise provoke stronger emotional curiosity.
- P27 The human figure and contrasting clocks make the personal consequences immediately clear.
- P31 The rusting submerged wreck makes the hidden-warship mystery visually convincing.
- P32 Warm doorway light and clear typography make the historical setting inviting.
- P33 The bold warning and circled galaxy suggest a discovery that challenges expectations.
- P36 Six larger illustrations remain readable while the premise promises a fascinating mystery.
- P37 The illuminated silhouette against deep blue creates a distinctive, atmospheric historical scene.
- P38 The towering sunlit structure makes the ancient mystery immediately tangible.
- P40 Six larger cosmic anomalies and an unsettling headline are easier to process.
- P41 The colorful lineup of unusual tornadoes promises variety and dramatic discoveries.
- P42 The enormous curling wave dwarfing a person communicates danger and scale instantly.
- P43 Recognizable pistols and explicit WWII ranking text make the subject immediately clear.
- P46 The large question mark and contrasting labels establish a straightforward astronomical mystery.
- P48 The grotesque astronaut faces immediately dramatize what different planets could do to you.
- P50 The sixteenth escape suggests astonishing persistence and raises questions about previous attempts.
- P52 Swiss neutrality is a recognizable historical puzzle supported by dramatic battlefield imagery.
- P53 The firing cannon and startled figures make an abstract principle entertaining.
- P57 A giant Jupiter above a familiar landscape makes the hypothetical scenario irresistible.
- P59 The luminous golden city against blue skies creates a captivating historical destination.
- P60 The black hole question offers a compelling mystery with larger, vivid illustrations.
- P61 The enormous red star and ominous message suggest an intriguing human story.
- P63 The beached battleship and Pearl Harbor reference immediately establish danger and mystery.
- P64 Bright ranking colors and varied weapons communicate the comparison almost instantly.
- P65 The enormous numerical comparison and strange cosmic formation provoke immediate curiosity.
- P67 The scientist’s reaction and moving compass suggest a discovery unfolding before us.
- P68 The enormous golden pyramid and survival claim create a striking unanswered question.


#### Thumbnail with title: reasons given with right answers

**gemini** (34):

- P01 Infantry loadouts have broader appeal and cleaner, more readable figures than flamethrowers.
- P03 Machine guns have broader appeal and cleaner, uncropped silhouettes inside the tier columns.
- P04 Cleaner generation-ship cutaway and punchier premise beat the wordier simulation scenario title.
- P05 Bright Mercury-versus-Pluto split creates instant visual contrast and broader universal curiosity.
- P06 Absurd real-life wing-clinging escape with colorful action thumbnail beats a dark prison photo.
- P07 Sleek stealth jet flying sideways offers a stronger hook than a lesser-known tank.
- P08 Black holes and the massless-light paradox create broader curiosity with a clearer diagram.
- P09 Thirteen escape attempts and a tense snowy fence beat an unfamiliar German name.
- P11 Hitler's baffling decision to fight America creates stronger historical curiosity than American independence.
- P12 Putting a dummy on the Titanic is a more unique, darkly intriguing hook.
- P20 Disturbing space theories trigger stronger emotional intrigue than replacing the sun with stars.
- P21 Clean magnet graphic and an everyday physics paradox beat a generic universe-size question.
- P24 Relatable everyday paradox about solid floors hooks general viewers faster than math equations.
- P25 Ultimate origin-of-energy paradox and clearer thumbnail text outperform gravity's energy question.
- P28 Stunning golden city rising from a book and lost-world mystery beat A's unreadable text.
- P30 Dramatic fighter-jet action shot and why NATO feared it beat a standard bomber.
- P31 Restarting giant battleship engines promises a sharper engineering payoff than visiting a wreck.
- P32 Stormy 1700s ship life is far more evocative and appealing than Victorian hop farming.
- P34 World's biggest nuclear bomb and dramatic mushroom cloud create an unbeatable curiosity hook.
- P35 Falling into every planet and a black hole has grander scale and cleaner visuals.
- P39 Fresh light-and-time paradox with a clean custom diagram beats B's generic glow and capitalization.
- P41 Falling through Earth's center is a classic thought experiment; B is a sequel.
- P44 Claiming physicists broke light speed is far more sensational than technical photon energy.
- P45 Stealing an enemy fighter jet in full color sounds more thrilling than cycling away.
- P47 Cozy glowing tavern with big legible text and clear sleep framing beats A's loom.
- P51 Warm glowing 1950s neon diner feels far more inviting than a dark Victorian alley.
- P52 Why America didn't nuke the USSR carries massive Cold War stakes and broader appeal.
- P56 Bizarre Mach 3 jet and a specific pilot-visibility mystery beat a familiar Sherman tank.
- P58 Bright Saturn rings and astronaut falling POV feel far more dramatic than hazy Titan.
- P61 Cleaner generation-ship arrival hook aligns better with its thumbnail than B's cryptic caption.
- P62 Why America never annexed Mexico is a punchier, more surprising question for general viewers.
- P67 Mysterious subatomic quarks and crisp particle graphics feel fresher than textbook electromagnetism.
- P69 Fiery planetary collision and punchy title have broader appeal than niche TON 618.
- P70 Dramatic fleet shot and broad battleship preservation question beat one obscure destroyer's cost.

**codex** (37):

- P01 Three distinct soldiers make the equipment comparison instantly understandable and broadly appealing.
- P02 Stalin's face and the highlighted border create a compelling historical mystery.
- P04 The enormous ship and 2,000-year confinement make survival feel genuinely fascinating.
- P05 The dramatic difference in sunlight promises an immediately rewarding visual comparison.
- P06 The officer clinging to the wing makes this extraordinary escape irresistible.
- P07 A sleek fighter jet flying sideways creates an intriguing engineering question.
- P08 The glowing black hole makes the apparent contradiction about massless light visually compelling.
- P11 Hitler's recognizable face and seemingly disastrous decision create immediate historical curiosity.
- P12 The Titanic and prominent countdown give the experiment recognizable stakes and suspense.
- P13 The mysterious ruins and suggestion of nonhuman predecessors invite provocative speculation.
- P21 A familiar magnet becomes mysterious through a simple question about seemingly endless energy.
- P24 The empty-space statistic makes an everyday experience feel unexpectedly impossible.
- P25 The glowing energy source reinforces a fundamental question almost anyone can understand.
- P26 The detailed Martian city invites viewers to imagine themselves living there.
- P31 The enormous horsepower figure makes restarting an old battleship feel particularly exciting.
- P32 The stormy deck and warm lantern promise an atmospheric nighttime adventure.
- P34 The enormous mushroom cloud gives the world's biggest nuclear explosion unmistakable visual impact.
- P35 Falling through every planet and finally a black hole promises escalating spectacle.
- P37 The silhouetted stationmaster and glowing train create an inviting, immersive Victorian scene.
- P39 The bold claim about time creates immediate tension with the familiar behavior of light.
- P41 The Earth cutaway and precise journey time instantly explain an irresistible hypothetical experiment.
- P43 Unusual weapon shapes and vivid ranking columns invite viewers to compare unfamiliar designs.
- P44 The faster-than-light claim challenges a famous scientific limit in instantly understandable terms.
- P45 Stealing an enemy fighter to escape captivity promises an exceptional wartime adventure.
- P47 The warmly illuminated inn offers a cozy setting perfectly suited to bedtime history.
- P49 An American pilot escaping in disguise delivers a surprising and memorable story premise.
- P51 The bright neon diner evokes recognizable nostalgia and a welcoming late-night atmosphere.
- P52 The nuclear war question carries enormous stakes and promises a consequential historical explanation.
- P54 The spectacular galaxy and enormous distance promise a visually impressive cosmic journey.
- P56 The unusual aircraft design makes the pilot's visibility problem immediately intriguing.
- P58 Saturn's enormous rings and the falling astronaut promise a dramatic first-person experience.
- P59 The glowing tavern offers an intimate, cozy escape into a winter evening.
- P61 The approaching spaceship and direct question build anticipation around humanity's eventual arrival.
- P62 The familiar US-Mexico border makes this alternative historical outcome immediately accessible.
- P66 The tiny dummy beside submerged Everest communicates terrifying depth in a single glance.
- P69 Earth visibly colliding with Jupiter promises immediate destruction and escalating planetary spectacle.
- P70 The battleship fleet and surprising survival ratio create a compelling question about lost history.


#### Thumbnail with title: reasons given with wrong answers

**gemini** (36):

- P02 The surprising plan to partition Japan creates a stronger curiosity gap than Finland.
- P10 Scary alien megastructures and a glowing Dyson sphere align better than A's confusing text.
- P13 Brighter sci-fi megastructure and bold text beat A's dim ruins and hard-to-read caption.
- P14 Timely AI Nobel Prize controversy and a recognizable face beat niche particle physics.
- P15 Why Hitler really lost WW2 has far broader appeal than Guantanamo Bay history.
- P16 Crisp white-background layout and clearer title beat B's vague thumbnail text and halftracks.
- P17 Explosive muzzle blast and wild ten-minute reload stat create an immediate curiosity hook.
- P18 Vibrant plasma visual, bold text, and surprising temperature question beat a plain painting.
- P19 Einstein and colliding black holes look far sharper than B's muddy image and phrasing.
- P22 Floating magnet visual and a bold paradox title beat a standard historical lesson.
- P23 Global flood mystery shared across ancient cultures hooks curiosity harder than planetless civilizations.
- P26 Webb telescope visual and eerie early-universe mystery create stronger intrigue than Martian daily life.
- P27 Surprising personal fact about your head aging faster is instantly clearer than Feynman's 137.
- P29 Retiring a five-year-old warship raises a bigger mystery, with much larger thumbnail text.
- P33 Recent James Webb discovery of impossible galaxies feels more exciting than textbook atomic physics.
- P36 Before-the-Big-Bang mystery in nine minutes feels far more approachable than a one-hour marathon.
- P37 Ancient Egypt under a starry Nile sky offers warmer contrast and broader fascination.
- P38 Crisp golden ancient monument and unexplained megastructures read far clearer than A's murky forest.
- P40 Larger readable panels and disturbing space anomalies feel broader and eerier than black holes.
- P42 Towering bright blue wave and mega-tsunami stakes pop much harder than purple tornadoes.
- P43 Iconic WW2 pistols on a crisp white background have broader appeal than anti-tank weapons.
- P46 Clean minimalist visual and impossible exomoon hook require less technical context than superconductors.
- P48 Vivid melting and freezing faces on bright white pop dramatically against A's crowded grid.
- P49 American POW fighting for the Red Army is epic, with a clearer tank image.
- P50 Spy escaping after fifteen failures with bold red text creates a stronger curiosity gap.
- P53 Playful cannon visual and bold text are far more inviting than a physics equation.
- P54 Visiting Dune's iconic Arrakis feels fresher and more atmospheric than another Andromeda journey.
- P55 Floating concrete ships trigger an instant everyday-physics curiosity gap with punchy thumbnail text.
- P57 Giant Jupiter filling Earth's sky is instantly awe-inspiring compared to B's mostly black frame.
- P59 Illuminated Hagia Sophia under starry skies looks clearer and grander than B's cluttered tavern.
- P60 What's inside a black hole is a bigger mystery with larger, more vibrant panels.
- P63 Pearl Harbor escape mystery creates real historical drama versus another museum-ship reactivation.
- P64 Exotic German secret weapons and bold four-color panels spark more curiosity than sniper rifles.
- P65 Mind-blowing 160-Milky-Ways scale appeals broadly, while B targets viewers wanting sleep audio.
- P66 Testing deadly survival myths with dynamic disasters feels more entertaining and practical than places.
- P68 Iconic glowing pyramid and ancient wonders mystery are razor-sharp compared to A's murky scene.

**codex** (33):

- P03 Recognizable aircraft silhouettes and vibrant ranking colors make the comparison immediately clear.
- P09 Two prisoners stealing an enemy aircraft is an extraordinary, easily understood escape premise.
- P10 The glowing alien structure promises spectacular discoveries with an unsettling sense of danger.
- P14 AI winning a physics Nobel raises an accessible and controversial question.
- P15 Hitler's defeat is widely recognizable, and the title promises a surprising turning point.
- P16 Three distinct vehicles and bold labels communicate the complete ranking at a glance.
- P17 The explosive image and extreme reload time make this weapon sound extraordinary.
- P18 The blazing experiment and hotter-than-stars claim make extreme temperatures feel spectacular.
- P19 Einstein and colliding black holes give the discovery an impressive cosmic scale.
- P20 Three vivid skies immediately demonstrate the consequences of replacing our Sun.
- P22 The visibly floating object makes an unfamiliar scientific concept instantly intriguing.
- P23 Submerged ruins and worldwide flood accounts suggest a tantalizing shared historical mystery.
- P27 The two clocks make a surprising effect on your own body immediately understandable.
- P28 The dazzling cosmic imagery and ten paradoxes promise a mind-bending exploration of time.
- P29 A modern warship retired after just five years raises an obvious, compelling question.
- P30 The burning bomber surrounded by aircraft conveys immediate danger and wartime action.
- P33 The James Webb discovery and bold warning suggest a challenge to cosmic history.
- P36 Six readable illustrations and a nine-minute runtime make an enormous mystery approachable.
- P38 The enormous sunlit structure gives prehistoric mysteries a striking, tangible focal point.
- P40 Six larger images make the disturbing space phenomena easier to distinguish on mobile.
- P42 The tiny dummy facing an enormous colorful wave makes the danger immediately apparent.
- P46 The oversized question mark and mysterious celestial object make the discovery accessible.
- P48 The gruesome astronaut faces make planetary survival feel personal and immediately dramatic.
- P50 Fifteen failed attempts create immediate suspense about what finally made escape possible.
- P53 The firing cannon illustrates a familiar phenomenon without requiring viewers to understand equations.
- P55 A floating concrete ship presents a surprising engineering puzzle anyone can appreciate.
- P57 Jupiter dominating Earth's sky makes the hypothetical scenario instantly vivid and relatable.
- P60 The central black hole question and colorful possibilities promise answers to a famous mystery.
- P63 The dramatic beaching scene and Pearl Harbor setting create an urgent historical puzzle.
- P64 Secret weapons and dramatically different designs promise surprising discoveries throughout the ranking.
- P65 The 160 Milky Ways comparison makes an unimaginable galactic scale instantly compelling.
- P67 The moving compass offers a concrete mystery behind a familiar scientific discovery.
- P68 The iconic pyramid and lone survivor claim create a clear historical mystery.

## Appendix: every pair

Right = the side with the higher-view video. ✓/✗ = that marker's pick.

| Pair | Channel | Split | Views ratio | Age gap (days) | Right | Gem thumb | Codex thumb | Gem titled | Codex titled |
|---|---|---|---|---|---|---|---|---|---|
| P01 | @steelatwar | train | 8.2 | 60.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P02 | @OkeanosHistory | train | 6.8 | 9.0 | A | A ✓ | A ✓ | B ✗ | A ✓ |
| P03 | @steelatwar | train | 23.7 | 30.0 | A | B ✗ | B ✗ | A ✓ | B ✗ |
| P04 | @TheSleepySpaceChannel | holdout | 6.1 | 30.0 | A | B ✗ | A ✓ | A ✓ | A ✓ |
| P05 | @lightboundspace | holdout | 104.5 | 9.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P06 | @WW2EscapeStories | train | 4.0 | 7.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P07 | @ironbehemoth | train | 84.3 | 16.0 | A | A ✓ | B ✗ | A ✓ | A ✓ |
| P08 | @infinitephysics-c3l | holdout | 130.7 | 0.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P09 | @WW2EscapeStories | train | 4.3 | 0.0 | B | B ✓ | B ✓ | B ✓ | A ✗ |
| P10 | @TheSleepySpaceChannel | holdout | 15.0 | 30.0 | A | A ✓ | A ✓ | B ✗ | B ✗ |
| P11 | @OkeanosHistory | train | 29.3 | 18.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P12 | @dummyology | holdout | 11.7 | 20.0 | B | B ✓ | A ✗ | B ✓ | B ✓ |
| P13 | @TheCosmographer-l4j | train | 12.9 | 9.0 | A | B ✗ | B ✗ | B ✗ | A ✓ |
| P14 | @arthursphysics | train | 130.4 | 60.0 | B | B ✓ | A ✗ | A ✗ | A ✗ |
| P15 | @OkeanosHistory | train | 30.8 | 0.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P16 | @steelatwar | train | 92.9 | 60.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P17 | @ironbehemoth | train | 51.0 | 9.0 | B | B ✓ | A ✗ | A ✗ | A ✗ |
| P18 | @scienceretold | train | 21.3 | 0.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P19 | @scienceretold | train | 19.8 | 48.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P20 | @BluntlyExplained | train | 23.3 | 30.0 | B | B ✓ | A ✗ | B ✓ | A ✗ |
| P21 | @infinitephysics-c3l | holdout | 417.3 | 23.0 | B | A ✗ | A ✗ | B ✓ | B ✓ |
| P22 | @scienceretold | train | 8.2 | 46.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P23 | @TheCosmographer-l4j | train | 6.7 | 39.0 | B | B ✓ | B ✓ | A ✗ | A ✗ |
| P24 | @arthursphysics | train | 9.3 | 30.0 | A | A ✓ | B ✗ | A ✓ | A ✓ |
| P25 | @infinitephysics-c3l | holdout | 264.6 | 8.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P26 | @TheSleepySpaceChannel | holdout | 18.7 | 2.0 | A | B ✗ | B ✗ | B ✗ | A ✓ |
| P27 | @arthursphysics | train | 176.0 | 23.0 | A | A ✓ | B ✗ | B ✗ | B ✗ |
| P28 | @TheCosmographer-l4j | train | 14.1 | 17.0 | B | B ✓ | B ✓ | B ✓ | A ✗ |
| P29 | @shiptaleschannel | holdout | 39.1 | 2.0 | A | A ✓ | A ✓ | B ✗ | B ✗ |
| P30 | @ironbehemoth | train | 45.7 | 9.0 | A | B ✗ | A ✓ | A ✓ | B ✗ |
| P31 | @shiptaleschannel | holdout | 39.2 | 5.0 | A | B ✗ | B ✗ | A ✓ | A ✓ |
| P32 | @thecandlelithistory | holdout | 171.8 | 60.0 | B | B ✓ | A ✗ | B ✓ | B ✓ |
| P33 | @arthursphysics | train | 111.9 | 30.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P34 | @ironbehemoth | train | 58.4 | 16.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P35 | @dummyology | holdout | 33.3 | 30.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P36 | @BluntlyExplained | train | 13.0 | 60.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P37 | @thecandlelithistory | holdout | 27.9 | 30.0 | B | A ✗ | A ✗ | A ✗ | B ✓ |
| P38 | @TheCosmographer-l4j | train | 14.1 | 0.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P39 | @infinitephysics-c3l | holdout | 5.9 | 2.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P40 | @BluntlyExplained | train | 29.1 | 30.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P41 | @dummyology | holdout | 35.5 | 39.0 | A | A ✓ | B ✗ | A ✓ | A ✓ |
| P42 | @dummyology | holdout | 236.5 | 39.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P43 | @steelatwar | train | 18.2 | 30.0 | A | B ✗ | B ✗ | B ✗ | A ✓ |
| P44 | @infinitephysics-c3l | holdout | 93.7 | 9.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P45 | @WW2EscapeStories | train | 22.8 | 0.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P46 | @arthursphysics | train | 339.6 | 30.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P47 | @thecandlelithistory | holdout | 18.5 | 60.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P48 | @BluntlyExplained | train | 24.9 | 60.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P49 | @WW2EscapeStories | train | 48.0 | 7.0 | A | B ✗ | A ✓ | B ✗ | A ✓ |
| P50 | @WW2EscapeStories | train | 123.6 | 9.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P51 | @thecandlelithistory | holdout | 5.5 | 0.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P52 | @OkeanosHistory | train | 37.3 | 0.0 | B | A ✗ | A ✗ | B ✓ | B ✓ |
| P53 | @scienceretold | train | 6.4 | 30.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P54 | @lightboundspace | holdout | 69.2 | 17.0 | A | B ✗ | A ✓ | B ✗ | A ✓ |
| P55 | @shiptaleschannel | holdout | 12.8 | 30.0 | A | A ✓ | A ✓ | B ✗ | B ✗ |
| P56 | @ironbehemoth | train | 43.6 | 23.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P57 | @lightboundspace | holdout | 45.4 | 7.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P58 | @lightboundspace | holdout | 528.2 | 18.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P59 | @thecandlelithistory | holdout | 11.8 | 60.0 | B | A ✗ | A ✗ | A ✗ | B ✓ |
| P60 | @BluntlyExplained | train | 4.7 | 16.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P61 | @TheSleepySpaceChannel | holdout | 16.8 | 60.0 | A | B ✗ | B ✗ | A ✓ | A ✓ |
| P62 | @OkeanosHistory | train | 18.5 | 9.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
| P63 | @shiptaleschannel | holdout | 441.0 | 30.0 | B | A ✗ | A ✗ | A ✗ | A ✗ |
| P64 | @steelatwar | train | 77.7 | 30.0 | B | B ✓ | A ✗ | A ✗ | A ✗ |
| P65 | @TheSleepySpaceChannel | holdout | 29.2 | 30.0 | B | B ✓ | A ✗ | A ✗ | A ✗ |
| P66 | @dummyology | holdout | 35.5 | 46.0 | A | A ✓ | A ✓ | B ✗ | A ✓ |
| P67 | @scienceretold | train | 11.7 | 30.0 | A | B ✗ | B ✗ | A ✓ | B ✗ |
| P68 | @TheCosmographer-l4j | train | 14.1 | 2.0 | A | B ✗ | B ✗ | B ✗ | B ✗ |
| P69 | @lightboundspace | holdout | 632.9 | 22.0 | B | B ✓ | B ✓ | B ✓ | B ✓ |
| P70 | @shiptaleschannel | holdout | 37.1 | 0.0 | A | A ✓ | A ✓ | A ✓ | A ✓ |
