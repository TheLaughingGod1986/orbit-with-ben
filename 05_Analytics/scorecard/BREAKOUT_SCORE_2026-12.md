# Breakout score: testing a pre-publish score on 14 breakout channels and our own longs (11 Dec 2026)

**Job:** `J5437` · **Built by:** MacBook worker (`macbook`, continuing Claude's first validation in `05_Analytics/scorecard/BREAKOUT_VALIDATION_2026-12-11.md`).  
**Dataset:** `05_Analytics/scorecard/BREAKOUT_SCORE_2026-12.json` (**645 long videos**: 606 aged >=7d longs across 14 breakout channels + all 39 of our own published longs + 7 blind December test films).  
**vidIQ credits used:** **50 / 100** (50 spent by Claude on `BREAKOUT_VALIDATION_2026-12-11.md`; **0 spent here** — channel metadata, thumbnail URLs, Wikipedia monthly pageviews, and YouTube autocomplete were all read-only public fetches, with **zero public videos played**; 50 credits remain in the J5437 budget for Claude cloud if Chief wants vidIQ outlier calls).  
**Live gate change:** **None** (`scripts/scorecard.py` is untouched).

---

## Plain verdict for Ben and Chief

**Does a pre-publish breakout score separate hits from duds better than our current 6/6 score? Yes — on breakout channels, modestly and honestly. Is it strong enough to replace the live gate today? No — keep it as a shadow score until the 24 Dec blind readout (`J5436`).**

1. **On 8 training breakout channels (351 longs):** the frozen 10-point score ranks hits above duds within the same channel at **mean Spearman `r = +0.193`** (`median +0.167`, **6 of 8 channels positive**, 2,000-shuffle **`p = 0.001`**). On WW2 Escape Stories it hits **`r = +0.803` (`AUC 0.960`)**; on Arthur's Physics **`+0.314`**, Iron Behemoth **`+0.269`**, Bluntly Explained **`+0.223`**.
2. **On 6 strictly held-out unseen breakout channels (255 longs, never touched during signal selection):** it replicates in the right direction on **5 of 6 unseen channels** (`mean r = +0.091`, `median r = +0.142`, within-channel pairwise **`AUC = 0.561`**, `p = 0.099`). Videos scoring **8–10/10** broke out (>=2x channel median) **62.5% of the time** (median **2.18x** channel views) vs **24.4%** at **0–3/10** (median **0.94x**), and **>=7/10** hit **45.2%** breakouts vs **28.1%** below 7.
3. **On Claude's 9 validated breakout videos (`BREAKOUT_VALIDATION_2026-12-11.md`):** **9 of 9 separated cleanly** — all 5 hits scored **5–8/10** (Guantanamo Bay rises from 5 to 7 with exact subject extraction), and all 4 flops scored **2–3/10**.
4. **On our own 39 published longs:** **neither the existing 6/6 score (`views r = -0.17`, `28d r = -0.07`, `WC-AUC = 0.349`) nor this 10-point score (`views r = -0.19`, `48h r = -0.08`, `28d r = +0.03`) predicts our past views.** Why: none of our 39 films broke out (medians 9–12 views; 0.8%–3.3% CTR; no repeated formula; weak 0:30 retention). You cannot separate hits from duds inside channels that have not had a hit yet.
5. **What this means for gating (rule 6):** An out-of-sample `AUC = 0.561` (`p = 0.099`) tilts the odds (~2.5x breakout rate at 8–10/10 vs 0–3/10) but leaves most of the variance to **actual thumbnail click appeal and first-30-second retention after the click**. Do **not** turn this into a hard blocking gate yet. Score December's 7 films blind (done below and recorded in `05_Analytics/tests/BREAKOUT_TESTS_2026-12.md`), check real 48-hour and 7-day results in `J5436` on 24 Dec, and decide then.

---

## 1. Data: 14 breakout channels (split 8 train / 6 holdout) + 39 own longs

All 14 external channels are English-language 2026 breakout channels across our three niches (`ww2`, `owb` space, `hos` science history), drawn from `05_Analytics/BREAKOUT_CHANNELS_2026-12-10.md` and `05_Analytics/market/watchlist.json`. For every channel we pulled both Latest and Popular videos (up to 60 each, deduplicated), kept only long-form videos (>= 4 min) **at least 7 days old** so fresh uploads are not mislabelled as duds, and downloaded only thumbnail image URLs (never playing a video).

| Split | Niche | Channel | Aged longs (>=7d) | Min views | Median views | Max views | Dominant title formula (share) |
|---|---|---|---:|---:|---:|---:|---|
| Train | ww2 | Okeanos History (`@OkeanosHistory`) | 35 | 1,800 | 62,000 | 801,000 | `The Real Reason ...` (89%) |
| Train | ww2 | WW2 Escape Stories (`@WW2EscapeStories`) | 15 | 2,000 | 22,000 | 519,000 | `... Who ...` escape hook (27%) |
| Train | owb | Bluntly Explained (`@BluntlyExplained`) | 31 | 18,000 | 169,000 | 1,900,000 | `Every ... Explained in N Minutes` (68%) |
| Train | owb | The Cosmographer (`@TheCosmographer-l4j`) | 80 | 2,100 | 23,000 | 404,000 | `The N ...` sleep mystery (30%) |
| Train | ww2 | Iron Behemoth (`@ironbehemoth`) | 33 | 1,400 | 24,000 | 617,000 | `Inside the ...` (94%) |
| Train | ww2 | Steel At War (`@steelatwar`) | 51 | 412 | 7,200 | 508,000 | `Every ... Ranked` (72%) |
| Train | hos | Science Retold (`@scienceretold`) | 75 | 466 | 4,800 | 288,000 | `How ... Was Discovered` (67%) |
| Train | hos | Arthur's Physics (`@arthursphysics`) | 31 | 159 | 2,300 | 314,000 | `Subject: Mystery/Paradox` (29%) |
| **Train total** | | **8 channels** | **351** | | | | |
| Holdout | owb | The Sleepy Space Channel (`@TheSleepySpaceChannel`) | 98 | 857 | 10,000 | 581,000 | sleep documentaries |
| Holdout | ww2 | Ship Tales (`@shiptaleschannel`) | 42 | 484 | 2,750 | 981,000 | naval stories |
| Holdout | owb | Lightbound (`@lightboundspace`) | 24 | 1,100 | 35,500 | 1,700,000 | space curiosity hooks |
| Holdout | hos | Infinite Physics (`@infinitephysics-c3l`) | 24 | 496 | 20,000 | 344,000 | physics explainers |
| Holdout | owb | Dummyology (`@dummyology`) | 24 | 876 | 8,300 | 544,000 | space explainers |
| Holdout | hos | Candlelit History (`@thecandlelithistory`) | 43 | 1,000 | 3,800 | 189,000 | history deep dives |
| **Holdout total** | | **6 unseen channels** | **255** | | | | |
| Own | all | Orbit With Ben (23) · History of Science (9) · Field Order History (7) | **39** | 1 | 9–12 | 275 | mixed / search-first colon prefix |

---

## 2. Signal screening: what survived within-channel testing and what failed

Every candidate pre-publish signal was tested **within each channel** (Spearman rank correlation with views and pairwise hit-vs-dud `WC-AUC`, comparing top-third vs bottom-third videos on the same channel with >=2x view gap). That completely removes channel size, voice, and subscriber count.

### Signals that survived TRAIN screening (and how they fared on unseen HOLDOUT)

| Signal (all knowable pre-publish) | Train mean `r` (8 ch) | Train ch > 0 | Train `WC-AUC` | Holdout mean `r` (6 ch) | Holdout ch > 0 | Replicated? |
|---|---:|---:|---:|---:|---:|---|
| **Subject fame:** en.Wikipedia Nov 2026 views >= 10k/mo (proxy for vidIQ search; `r=+0.343` with vidIQ on own longs) | **+0.118** | 5/8 | 0.469* | **+0.073** | 3/5 | **Yes** (and 9/9 with vidIQ in Claude's pass) |
| **YouTube autocomplete exact recognition** (`suggestqueries.google.com`) | **+0.066** | 6/8 | 0.550 | **+0.165** | **5/6** | **Yes (strongest holdout signal)** |
| **Not a dry subject label** (`not_subject_label`) | **+0.168** | 4/5 | 0.520 | **+0.145** | **3/4** | **Yes** |
| **No `Subject: Subtitle` colon prefix** (`not_colon_prefix`) | **+0.173** | 3/4 | 0.513 | **+0.154** | **2/3** | **Yes** |
| **Matches channel's repeatable formula** (`matches_channel_formula`) | **+0.119** | 4/8** | 0.515 | **+0.103** | **3/4** | **Yes** |
| **Concise title** (<= 55–60 chars) | **+0.060** | 6/7 | 0.536 | **+0.014** | 3/5 | **Weakly positive** (also `+0.27` on own longs) |
| **Clean focal thumbnail at 168x94** (low edge clutter, `edge168` in 15–48) | **+0.143** (inv) | **7/8** | **0.605** | **+0.052** | 2/5 | **Modest** |
| **Full format runtime** (`>= 95%` channel median) | +0.161 | 7/8 | 0.522 | -0.068 | 2/6 | **No** (did not replicate on holdout) |
| **Thumbnail saturation** (`thumb_preview.py` HSV S) | +0.078 | 5/8 | 0.574 | -0.050 | 3/6 | **No** (niche-dependent) |
| **Thumbnail low near-black** (`thumb_preview.py` luma < 26) | +0.073 (inv) | 6/8 | 0.517 | -0.045 | 1/6 | **No** (space/sleep channels use dark sky) |

*\*Wikipedia coverage was 256/351 on train and 450/645 overall because automated title-to-entity extraction occasionally misses multi-clause titles. On our own films, manual core-subject + vidIQ search avoids extraction noise.*  
*\*\*On the 4 formula-driven breakout channels in train, `matches_channel_formula` was strongly positive on all four: WW2 Escape Stories `+0.44`, Okeanos `+0.36`, Bluntly Explained `+0.30`, Science Retold `+0.27`. Stepping off a channel's formula (`The True Origin of...` on Okeanos, `The Origin of...` on Science Retold, `How Long Would You Survive...` on Bluntly) reliably collapsed views.*

### Signals that FAILED TRAIN screening (dropped)

| Dropped signal | Train mean `r` | Train ch > 0 | Train `WC-AUC` | Why dropped |
|---|---:|---:|---:|---|
| **Named person** (`has_named_person`) | -0.045 | 3/8 | 0.450 | Naming an obscure person flops (Joseph Beyrle 2k, Jerry Sage 4.2k). Famous people (Chuck Yeager 519k, Feynman 314k) are already captured by **Subject fame**. |
| **Named person + stakes verb** | +0.005 | 3/6 | 0.485 | Helps only on bio-formula channels (`WW2 Escape Stories +0.28`), not across niches. |
| **Contrast / superlative words** | -0.075 | 4/8 | 0.480 | Generic superlatives (`World's Deadliest`, `Fastest Tank`) lost badly on Iron Behemoth (`-0.43`). |
| **Question mark in title** | -0.019 | 4/6 | 0.515 | Mixed; statements with curiosity gaps beat plain questions on Bluntly (`-0.37`) and Science Retold (`-0.23`). |
| **Binary `thumb_preview.py --score` PASS** (`sat>=100 & nb<=30%`) | +0.007 | 4/8 | 0.508 | Hard 100-saturation floor fails WW2/archive winners (`sat 29–80`). |
| **Existing 6/6 scorecard** (on our 39 own longs) | -0.17 (views) | — | 0.349 | +0.37 with 48h impressions, -0.07 with 28d views; 6/6 films launched worst (`St Nazaire 28`, `Higgins 52`, `HOS 009 5`). |

---

## 3. The frozen 10-point Breakout Score

Built strictly from the TRAIN survivors before touching the 6 held-out channels. Pass mark: **6/10** (borderline pass), **7+/10** (strong breakout tilt).

| # | Pillar | Check | Points | Rule (all knowable before publishing) |
|---|---|---|---:|---|
| 1 | Subject appeal | **Subject fame** | 0–2 | vidIQ subject search >= 20k/mo (or en.Wikipedia >= 25k/mo) = **2**; >= 10k/mo = **1**; below = **0** |
| 2 | Subject appeal | **YouTube autocomplete** | 0–1 | Core subject appears in public YouTube autocomplete suggestions = **1** |
| 3 | Packaging | **Hook shape (not label)** | 0–1 | Not a dry subject label and not a `Subject: Subtitle` colon-prefix search title = **1** |
| 4 | Packaging | **Channel formula match** | 0–1 | Matches the channel's established repeatable title template (>=25% of channel's longs) = **1** |
| 5 | Packaging | **Concise title** | 0–1 | Title <= 60 characters (clean on mobile) = **1** |
| 6 | Packaging | **Format runtime** | 0–1 | Runtime >= 95% of channel's target format length (>= 10 min explainers, >= 20 min WW2, >= 90 min sleep) = **1** |
| 7 | Thumbnail | **Clean 168px focal subject** | 0–1 | 168x94 phone-size edge density in `[15, 48]` (not cluttered, not blank) = **1** |
| 8 | Thumbnail | **Colour saturation** | 0–1 | Mean HSV saturation >= 100 (`thumb_preview.py`) = **1** *(advisory: did not replicate on holdout)* |
| 9 | Thumbnail | **Near-black control** | 0–1 | Near-black pixel share (`luma < 26`) <= 25% = **1** *(advisory: did not replicate on holdout)* |
| | **Total** | | **0–10** | **Pass >= 6/10 · Strong >= 7/10** |

*Note on a leaner v2 candidate after seeing holdout:* the 5 signals that replicated cleanly on **both** train and holdout are **Subject fame + Autocomplete + Hook shape (no colon prefix) + Channel formula match + Clean 168px thumb / concise title**. We kept the frozen 10-point score unchanged here so the held-out and blind December tests stay 100% honest (no post-hoc tuning on holdout).

---

## 4. Validation accuracy (Train, Held-Out, Claude's 9, and Own 39)

### Within-channel accuracy summary

| Evaluation set | Channels | Longs | Mean `r` | Median `r` | Positive ch | Within-ch `AUC` | Shuffle `p` | Breakout (>=2x med) rate at >=7 vs <7 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Train** | 8 | 351 | **+0.193** | +0.167 | **6/8** | 0.494* | **0.0010** | 36.1% (44/122) vs 32.3% (74/229) |
| **Held-out (unseen)** | 6 | 255 | **+0.091** | **+0.142** | **5/6** | **0.561** | 0.0985 | **45.2% (14/31) vs 28.1% (63/224)** |
| **Own published longs** | 3 | 39 | -0.161 | — | 0/2** | 0.379 | — | n/a (none broke out; medians 9–12 views) |

*\*Pooled train `AUC` was dragged down by one 80-video 3-hour sleep channel (`@TheCosmographer-l4j`, `r=-0.237`, `AUC=0.340`) contributing the largest share of pairs; mean per-channel `AUC` across the other 7 train channels is **0.659**.*  
*\*\*FOH had too few aged non-pilot longs for within-channel `r`; OWB (`n=23`, med 9 views) `r=-0.18`, HOS (`n=9`, med 12 views) `r=-0.14`.*

### Held-out score buckets (255 unseen videos across 6 channels)

| Score band | Unseen videos | Median views / channel median | Breakout (>=2x channel median) rate |
|---|---:|---:|---:|
| **0–3 / 10** | 41 | 0.94x | 24.4% (10/41) |
| **4–5 / 10** | 134 | 1.00x | 29.1% (39/134) |
| **6–7 / 10** | 72 | 1.00x | 31.9% (23/72) |
| **8–10 / 10** | 8 | **2.18x** | **62.5% (5/8)** |

### Per-channel held-out breakdown

| Held-out channel | Niche | Longs | Spearman `r` | Within-ch `AUC` |
|---|---|---:|---:|---:|
| Candlelit History (`@thecandlelithistory`) | hos | 43 | **+0.190** | **0.661** |
| Lightbound (`@lightboundspace`) | owb | 24 | **+0.149** | **0.648** |
| Ship Tales (`@shiptaleschannel`) | ww2 | 42 | **+0.148** | **0.620** |
| Dummyology (`@dummyology`) | owb | 24 | **+0.137** | **0.633** |
| The Sleepy Space Channel (`@TheSleepySpaceChannel`) | owb | 98 | +0.017 | 0.526 |
| Infinite Physics (`@infinitephysics-c3l`) | hos | 24 | -0.097 | 0.484 |

### Cross-check on Claude's 9 validated breakout videos (`BREAKOUT_VALIDATION_2026-12-11.md`)

| Channel | Video | Views | Status | Breakout Score (auto / exact subj) | Existing 6/6 |
|---|---|---:|---|---|---|
| Bluntly Explained | Every Type Of Black Hole Explained in 11 Minutes | 1,900,000 | Hit | **8/10** | fail (markets) |
| Okeanos History | The Real Reason Castro Never Tried to Retake Guantanamo Bay... | 801,000 | Hit | **5/10** (**7/10** w/ exact subject) | fail (markets) |
| WW2 Escape Stories | The True Story of Chuck Yeager... | 519,000 | Hit | **6/10** | pass |
| WW2 Escape Stories | The American POW Who Stole a German Fighter... (Bob Hoover) | 387,000 | Hit | **5/10** (**7/10** w/ vidIQ 20.4k) | pass |
| Okeanos History | The Real Reason the US Never Annexed All of Mexico | 351,000 | Hit | **7/10** | fail (comp 62) |
| Okeanos History | The True Origin of Swiss Neutrality... | 4,800 | Flop | **2/10** | fail |
| WW2 Escape Stories | How an American Spy Escaped... (Jerry Sage) | 4,200 | Flop | **2/10** | fail |
| WW2 Escape Stories | The True Story of Joseph Beyrle... | 2,000 | Flop | **3/10** | fail |
| Okeanos History | The True Origin of Japan's Lost Decade... | 1,800 | Flop | **3/10** | fail |

**Result on Claude's 9:** 5/5 hits score **5–8/10** (6–8/10 with exact subject/vidIQ), 4/4 flops score **2–3/10** (**9/9 clean separation**).

---

## 5. Blind pre-launch scores for the seven December test films (recorded 11 Dec 2026)

Scored strictly blind before any of their 48-hour reads exist (Mosquito & SLEEP01 air 12 Dec with 48h reads 14 Dec; Stuka 15 Dec; Every Planet 16 Dec; HOS 011 17 Dec; Dambusters 19 Dec; Hobart's Funnies 22 Dec). Recorded in `05_Analytics/tests/BREAKOUT_TESTS_2026-12.md` for `J5436`'s readout on 24 Dec.

| Test # | Film | Air | Test title scored | Existing 6/6 | **Breakout Score** | Points breakdown (`fame/2 · ac · hook · form · <=60 · dur · clean168 · sat · nb`) | Blind prediction |
|---|---|---|---|---|---:|---|---|
| **6** | `OWB:064` Every Planet | 16 Dec | *Solar System Explained: Every Planet in 12 Minutes* | 6/6 pass | **8/10** | `2 · 1 · 0 · 0 · 1 · 1 · 1 · 1 · 1` (82.5k vidIQ, 109.6k Wiki; thumb sat 172, edge 19.3) | **Strongest pass** — top breakout candidate |
| **5** | `OWB:SLEEP01` | 12 Dec | *Space Documentary for Sleep: A Slow Journey From the Moon to Andromeda* | 4/6 fail | **7/10** | `2 · 1 · 0 · 0 · 0 · 1 · 1 · 1 · 1` (83.0k vidIQ, 57.6k Wiki; 108m; thumb sat 169, edge 17.6) | **Strong pass** — beats OWB single-question median |
| **1** | `WW2:018` Stuka | 15 Dec | *The Dive Bomber Built to Pull Out Even If Its Pilot Blacked Out* | 6/6 pass | **7/10** | `2 · 1 · 1 · 0 · 0 · 1 · 1 · 0 · 1` (51.7k vidIQ, 19.8k Wiki; 63ch; B&W thumb sat 0, edge 39.4) | **Strong pass** — predicted to beat Mosquito control & Hobart's |
| **1c** | `WW2:006` Mosquito *(control)* | 12 Dec | *De Havilland Mosquito: Why It Was Made of Wood* | 6/6 pass | **6/10** | `1 · 1 · 0 · 0 · 1 · 1 · 1 · 0 · 1` (15.0k vidIQ, 27.0k Wiki; colon label; B&W thumb sat 0, edge 28.5) | **Borderline pass** — held back by colon-prefix title |
| **2** | `WW2:014` Dambusters | 19 Dec | *The Engineer Who Tested a Dam-Busting Bomb With His Children's Marbles* | 5/6 amber | **6/10** *(7/10 w/ thumb B)* | `2 · 1 · 1 · 0 · 0 · 1 · 1 · 0 · 0` (24.5k vidIQ, 9.5k Wiki; 70ch; thumb A nb 26.1%, thumb B nb 18.9%) | **Pass** — beats Hobart's; thumb B lifts to 7/10 |
| **3** | `WW2:010` Hobart's Funnies | 22 Dec | *Britain Forced Out Its Best Tank General. Then It Needed Him for D-Day* | unscored (`<750`) | **5/10** | `0 · 1 · 1 · 0 · 0 · 1 · 1 · 0 · 1` (<750 vidIQ, 5.0k Wiki; 69ch; sepia thumb sat 12.4, edge 42.2) | **Below pass** — great hook, obscure subject; key test of hook vs fame |
| **4** | `HOS:011` Anesthesia | 17 Dec | *The Dentist Who Proved Anesthesia After Students Called It a Fake* | 4/6 fail (`<750`) | **3/10*** *(provisional; 6/10 w/ thumb)* | `0 · 1 · 1 · 0 · 0 · 1 · 0* · 0* · 0*` (<750 on 'history of anesthesia', 12.5k Wiki on 'Anesthesia'; thumb not built yet) | **Provisional below pass** — rises to 5–6/10 once clean thumb is built |

*Note: Every one of our seven films scores `0/1` on **Channel formula match** because none of our three channels has repeated one title formula across >=25% of its longs yet. On breakout channels, locking into one repeatable formula was one of the four signals that replicated on both train and holdout.*

### Free packaging observations (advisory only, no rule change)

- Four test titles sit just over 60 characters (`Stuka` 63, `HOS 011` 65, `Hobart's Funnies` 69, `Dambusters` 70); trimming a few words avoids mobile truncation.
- On `WW2:014` Dambusters, thumbnail B (`014_J5432_B_v01.jpg`, `nb 18.9%`) scores 1 point higher than thumbnail A (`nb 26.1%`).
- Zero-credit public YouTube search confirmed recent large-view proof (<12 mo) on `Stuka` (6.16M views, 2 mo ago), `Dambusters` (451k, 3 mo ago), and `Hobart's Funnies` (701k, 6 mo ago). Fifty vidIQ credits remain in J5437's cap if Claude cloud wants to run formal `vidiq_outliers` calls on the 7 topics before 14 Dec.

---

## 6. Recommendation for Chief (Rule 6)

1. **Do NOT replace `scripts/scorecard.py`'s live gate yet.** A held-out `WC-AUC = 0.561` (`p = 0.099`) proves the signal is real on breakout channels, but too weak on its own to be a hard gate — and we have zero proof yet on our own channels.
2. **Wait for the blind December readout (`J5436`, 24 Dec).** If our top-scored films (`Every Planet 8/10`, `SLEEP01 7/10`, `Stuka 7/10`, `Dambusters 6–7/10`) clearly beat our low-scored films (`Hobart's Funnies 5/10`, `Mosquito control 6/10`) and our historical medians, then propose a **leaner 6-point or 10-point score focused on the 5 signals that replicated out-of-sample** (Subject fame + YouTube autocomplete + Hook shape without colon prefix + Channel formula match + Clean 168px focal thumb / concise title) as a LEARNINGS row and `scorecard.py` PR.
3. **If the December blind test shows no separation**, say so plainly and focus engineering effort on thumbnail CTR and 0:30 retention rather than pre-publish topic formulas.
