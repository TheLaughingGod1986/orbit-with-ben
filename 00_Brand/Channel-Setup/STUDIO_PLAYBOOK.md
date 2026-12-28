# Orbit With Ben — studio playbook

How to make an Orbit film, from topic to the week after it's live. Written 25 Sep 2026. It replaces:
- the house/UAT bible;
- the Omni long-form playbook;
- the long-form story/VO gate;
- the Moon Leaving v04 lock;
- the Growth System v2 docs;
- the 27 old Cursor rules.

Those are in `_archive/` for history only.

**The strategy** (what to make, the week, the hooks, the test plan) is `FAMILIAR_DANGER_STRATEGY.md`. **Titles and thumbnails** are `THUMBNAIL_AND_TITLE_RULES.md`. This file is **how** to build and ship. Where they overlap, the order of precedence is in `AGENTS.md`.

Channel: **Orbit With Ben** · `@OrbitWithBen` · `UC_esArsDKd3GJvOkeO0DUog`. Pixar-warm space storytelling with documentary bones. Wonder, not dread.

---

## 1. The week

**From 23 Dec 2026, Orbit and History of Science make one new long film a month each** (Ben; `AGENTS.md`, *Locked weekly targets*), and their Shorts are paused on YouTube. The tables below are the slots a film may use, not a weekly quota.

**Weekly publish cadence (Ben, 4 Nov 2026; confirmed 7 Nov 2026), before that change.** Do not write 10 Orbit Shorts a week as the target. Fill calendar gaps only with ready approved cuts, not placeholders.

### Orbit With Ben

| Slot | What | When (UK) |
|---|---|---|
| Sunday | One long, 8–9 min, **normal publish (no Premiere)** | 18:00 |
| Wednesday | Second long, same rules as Sunday. First Wednesday films remain **032 Titan on 25 Nov 2026** and **031 Magnetic Field on 2 Dec 2026**. | 18:00 |
| Mon · Wed · Fri · Sat | **Four** Shorts a week (22–27 s), **two per new long** (films whose Shorts already exist keep them). One teases the new long, the rest promote films already up. | 11:30 |

- **2 longs a week** (Sunday + Wednesday 18:00 London). **4 Shorts a week** (Mon/Wed/Fri/Sat 11:30 London).
- Never two Shorts on the same day.
- Never a second long on a subject that already has a public long.
- 12 Oct – 6 Nov was the four-week test (`FAMILIAR_DANGER_STRATEGY.md`). Every Wednesday during that test was a *Could Orbit Survive…?* Short (`could-orbit-survive/`).

### History of Science (Ben, 7 Nov 2026)

| Slot | What | When (UK) |
|---|---|---|
| Thursday | **1** long a week | 18:00 |
| Sat · Fri · Sun · Tue | **4** Shorts a week | 11:30 |

- Never two Shorts a day.
- No placeholders just to hit the number — only ready approved cuts.

## 2. Pick the topic (before any script)

**Search-led topic method — effective for topics locked from 1 Jan 2027 (Ben, 20 Nov 2026 · `J3222`, `05_Analytics/LEARNINGS.md` rule 37).**
> *"It sounds like a very strong, sensible idea. I think we should go ahead and implement this from after the test in December. ... starting from January, have this new method of researching films, find if they fit in the Anglosphere, the demands on the field, if they're adult films, and if they've got high view rates."* — Ben, 20 Nov 2026 (recorded by Claude, 20 Nov 11:21Z).

It **replaces the 1 Oct 2026 neighbour pass** (three ≈1M+ videos on the subject) as the blocking gate for Orbit topics locked from 1 Jan 2027. The neighbour list becomes a **tie-breaker only** (still harvesting subject words for description and tags, never channel names). December's three format tests run as planned: the formats that pass on **22 / 26 / 30 Dec** decide what kind of film, and this method decides which topics.

1. **DEMAND (weekly).** Evaluate about 50 Orbit space subjects (planets, moons, missions, telescopes, sky events, mysteries, calm/sleep documentaries) in the weekly cloud research run (`search-research` in `jobs/backlog.json`, first run by **7 Dec 2026**, writing `05_Analytics/owb/search_research/<date>.md`, budget up to 100 vidIQ credits for Orbit). For each: vidIQ keyword research (monthly searches, competition, growth, top countries); YouTube autocomplete signed out with the **US locale** for the exact phrasing; Google Trends for seasonality. **Keep 10k–150k searches a month at competition 45 or under.**
2. **VALUE.** **Anglosphere:** US, UK, Canada and Australia among the query's top markets, and not dominated by low-paying markets. **Adult intent:** no kids or made-for-kids queries. **Evergreen.** Able to carry a **10–20 minute long** and a series. Check an earnings or RPM proxy from vidIQ estimates for channels in that sub-niche.
3. **RESULTS-PAGE GAP.** Inspect the query's **top 10 signed out** (vidIQ `youtube_search` or signed-out YouTube): video age, views, channel size, and whether each result actually answers the query. Score the gap as the number of **old (3+ years), weak, off-target or small-channel** results.
4. **SMALL-CHANNEL PROOF.** vidIQ outliers: last-12-month videos on the subject from channels **under 50k subscribers** at **5× or more** of their channel's usual views. **None found means no real opening.**
5. **PACKAGE FIRST.** The title starts with the query words plus one hook. Score **three titles and two thumbnail ideas** against the outlier set before any script.
6. **CLUSTERS.** Choose **3–4 clusters** with real gaps and plan **5–10 films each**, chained by playlists and end screens. Each cluster's Shorts point to its long.
7. **SHORTS AS TESTS.** A fed Short with high stayed-to-watch on a subject is the cheapest proof to make its long.
8. **OUR OWN SEARCH TERMS (monthly).** Read YouTube Analytics' search terms for the channel. Double down on clusters whose search views grow, and drop a cluster after about three films below the bar.

**The plan on the board (14 Nov 2026 · J2864; updated 20 Nov 2026 · J3222).** Dates and decisions for Orbit's long videos live in `studio/plan.json` (`longs-2026-11` for December's format tests and `orbit-search-2027-01` for January's search-led plan), which the board shows. The Chief keeps that file current when a date or a decision changes, including Ben's pause on new single-question Orbit longs after the 034 Pluto film (`studio/RULES.md` → *The plan on the board*, `05_Analytics/LEARNINGS.md` rule 34: pre-clear backlog topics only, and do not lock, script or build a new single-question Orbit long until a format test in `studio/plan.json` passes its 14-day readout). Do not keep a second copy of those dates.

**Operational checklist (before topic lock):**
1. **Use the channel's own data + weekly research.** Read `05_Analytics/owb/search_research/<latest>.md`, the latest `audits/weekly/<date>/REPORT.md` and `05_Analytics/LEARNINGS.md`.
2. **Score it:** `templates/TOPIC_OPPORTUNITY_SCORE.md` (query, volume, competition, top countries, adult intent, top-10 gap, small-channel outliers, cluster; neighbour table as tie-breaker only from 1 Jan 2027).
3. **Pre-build vidIQ audit:** copy `PRE_BUILD_VIDIQ_AUDIT_TEMPLATE.md` into the project's `11_Upload-Package/PRE_BUILD_VIDIQ_AUDIT.md`. Complete the search-led gates (steps 1–5) and package-first scoring. Neighbour list (three ≈1M+ education/space videos on the subject) stays as a tie-breaker and for subject-only description/tag words — **never** put channel names in our listing. Wonder beats a higher vidIQ score for fear or conspiracy.
4. **Lock & scaffold:** reviewer/Chief locks the topic (Rule E / `AGENTS.md`), then copy `02_Video-Projects/_template_NNN_Episode-Slug/` to `02_Video-Projects/NNN_Slug/`.

## 3. Script

### Long (8–9 min, about 1,200–1,300 spoken words)

- **First 3 s of picture:** the danger itself. No logo, no title card, no Orbit.
- **Sentence one** is the promise. Name the payoff within 30 s: curiosity by 5 s, stakes by 15 s, journey by 30 s.
- **4–6 acts,** told as cause and effect (this happened, but, therefore), not a list of facts. Each act: entry, show, one teach, turn, exit.
- **The world does the science.** Orbit appears in 1–2 inquisitive or story beats only.
- **Picture changes about every 4–6 s:** a new view, the named thing on screen, or a sound cue with a graphic.
- **Every number is sourced.** Sources go in the description.
- **One subscribe beat, mid-film** (added 25 Sep 2026). Put a `[SUBSCRIBE BEAT]` marker right after the first payoff, 25–50% of the way through the spoken words, followed by one line of 20 words or fewer from `templates/SUBSCRIBE_BEAT_LINES.md`:
  - no numbers, no stock phrases ("like and subscribe", "hit the bell");
  - rotate the lines;
  - the picture keeps moving under it.

  `gate:episode` fails a script without exactly one valid beat.
- **No goodbye and no second ask** ("in conclusion", "thanks for watching", "like and subscribe"). The last spoken line hands off to the next film ("Next, Orbit falls into Jupiter.") and the end screen shows it.
- **Teach on screen (Ben, 11 Oct 2026):** at least 3 `DATA:` moments, a `WHO:` card for every named person at first mention, a `WHEN:` call-out for every date (a timeline for 3 or more dates) and 2–4 `FACT:` beats, all marked inside `[VISUAL MUST: …]`. Full rule in §5, *Teach on screen*.
- **Layout:** every scene carries `[VISUAL MUST: …]` and `[TEACH: …]`. Only the Orbit beats carry `[ORBIT ACTS: …]`. The gate flags more than 2 Orbit beats.
- **Gates (both must pass before any voice or picture spend):**
  ```bash
  cd 07_Content-Ops && npm run review:script -- --file <script.md>        # 90 or more
  npm run gate:episode -- --project ../02_Video-Projects/<NNN_Slug>       # PASS
  ```

### Short (22–27 s, about 55–65 words)

#### OWB-2026-11-E1 — approved timing experiment (6 Nov 2026, J2207 / Chief h47)

Applies to eligible **unswapped scheduled-private 026–029 Shorts and new 030+ cuts**. This is an approved experiment, not a demonstrated retention improvement. Within this scope, the E1 cut, tail and CTA limits supersede the older timing/outro wording below; outside it the existing rules remain. Readout: **3 Dec 2026**; December 9–14 cuts contribute only to a later follow-up, never to that readout before airing.

- Cut 1 at **≤2.8 s**, Cut 2 at **≤4.8 s**, measured from output time zero (Cut 2 is the second picture transition, not a 4.8 s shot allowance). Later plates stay **≤4.0 s**.
- Frame 0: moving, full-bleed payoff subject, ≥60% subject and ≤30% black/empty sky; no Orbit. A slow still push fails. First word **≤0.15 s**; spoken surprise **≤1.5 s**; no internal sentence-1 pause >0.15 s.
- Bridge sentence 1 straight into the next concrete mechanism/number on moving picture: VO breath **<0.25 s**. Eliminate the **3.5–5.5 s post-sentence-1 pause/hold**; no static crop-zoom in 4–8 s.
- **Zero meta-promise, spoken CTA or end card**. Last spoken word to loop point **<1.2 s**; matched opening framing, music through the seam, crossfade ≤0.3 s. A visual loop-difference score is not loop-tail seconds.
- Keep Keeper length/question rules, payoff ≥70%, the one teaching overlay, Related/description link, SFX and all existing ship gates. Existing Test A exemptions and explicit per-cut waivers remain in force: record conflicts for review rather than silently changing the test arm or calling an exception a full E1 PASS.
- **£0 existing media and recorded words only**: no TTS or image/video generation. Preserve uploaded bytes, hashes and manifests; write a new version beside them. No re-upload of a public idea. Inventory replacement IDs and existing jobs before queuing work; never duplicate a delivered swap.
- Record frame-0 source, onset, surprise time, **both** cut timestamps, sentence-1 breath, last-word and loop-point timestamps, computed tail, max hold, payoff time, meta/CTA presence, source hashes and gate reports. Existing automatic gate PASS does not prove these tighter E1 limits; check them explicitly.
- Re-cut jobs deliver local/UAT/NAS evidence for review and Ben's final watch. Upload/schedule/privacy changes need their own authorized job; that job updates Buffer and UPLOADS together. Existing scheduled copies and slots stay in place meanwhile.


- **One question (Keeper score, Ben, 26 Oct 2026; Mon 19–Sat 24 Oct data).** The title and line 1 ask one question, and the Short answers it. Copy the winners: *Could a Robot Survive Touching the Sun?* (883 views) and *Why Does a Day on Mercury Last Two of Its Years?* (849). No statement or teaser titles (*Saturn's Rings Are on a Clock*, 12 views); off-week Saturn Shorts are cut. 22 s or longer (exempt: the compilation; the J0216 test Shorts until 20 Nov; Test A opening Shorts, also exempt from the one-question line 1, until Test A's final readout in `05_Analytics/tests/SHORTS_TESTS.md`). Targets stay 60%+ stayed-to-watch and 70%+ average viewed. Hold the Sun Shorts until the `h8HGfyShEHI` thumbnail test ends on 1 Nov. Details: `.cursor/rules/orbit-build-shorts.mdc` → *Keeper score*.
- **Two lines, then one hard fact.** Line 1 asks the title's question (the familiar thing in danger), said in the first second. Line 2 bridges into a concrete number or mechanism (`02_Video-Projects/_template_NNN_Episode-Slug/10_Shorts/README.md`).
- **Planet/star named in spoken sentence 1 (`0–2.5 s`) on moving video (Chief, J0900/J0907, 24 Oct 2026):** spoken sentence 1 (`0–2.5 s`) must name the planet, moon or star directly over moving picture — never start a lifted Short mid-paragraph on pronoun/anaphoric phrasing ("The rings look like…", "The mass is…") or over a pushed still (`82Ao0v5XiQI` 13.8% stayed vs `buaOI3QGm7U` 80.0% stayed).
- **No `0.5 s` pauses or static zooms in `4–8 s` (Chief, J0900/J0907, 24 Oct 2026):** trim the sentence-1 VO pause at `4–5 s` to `<0.25 s` and cut at `2.8–4.5 s` to a fresh moving plate (`≤5 s` max hold) — never a `0.5 s` pause into a static crop-zoom hold in `4–8 s` (`n_4XskX0yZk` `−43.8 pp`).
- **The first two seconds** (`FAMILIAR_DANGER_STRATEGY.md` → *The first two seconds*):
  1. start mid-action;
  2. the named thing is on screen at frame 0, moving, and spoken sentence 1 names the planet/star within `0–2.5 s`;
  3. the first words are the title's question;
  4. a visible change by about 1 s, with a sound effect on frame 0;
  5. a hook caption on frame 0 (2–4 words, cap height about 8–10% of frame);
  6. Orbit arrives about a second later, caught in the danger.
- **The promoted film's exact live title** is on screen at 9–14 s.
- **The last 4 s** return to the opening picture so the Short loops.
- **The spoken end line depends on the test week** (the week-2 test drops "Watch the full film"). When the film is named, use its exact live title.
- **Captions** run the whole way.
- **One overlay at most** (fact card, date call-out or one-number scale bar), only where it helps; never in the first 2 s or over the 9–14 s title, inside the 16:9 centre band, with no added words or seconds (§5, *Teach on screen*).
- The long-form script reviewer caps Shorts below 90. **Don't pad a Short to chase it.**

## 4. Voice

- **ElevenLabs "Ben Orbit Narrator" only.** Voice id `kDch6ACCIpqgQ0NsU9kk`.
- **Settings:** model `eleven_v3`, stability 0.34, similarity 0.78, style 0.42, speed 1.04, speaker boost on. Import from `04_Audio/tools/orbit_voice.py`. Week 3 of the test runs about 10% faster.
- **British** spelling and pronunciation. Warm, calm authority, never trailer voice.
- **VO before picture.** Speech around −19 to −28 dB mean. **A silent or stripped narration never ships.**
- Never use a video model's own speech as VO.

## 5. Picture

**Home: Vertex AI** on the free credit already on the account (Omni from location `global`). Never AI Studio prepaid credit.

| Job | Tool |
|---|---|
| World plates | **Veo** (Fast by default; one Quality hero if it earns the thumbnail) |
| Orbit moving | **Omni, only for Orbit** |
| Stills / boards | Vertex image |

No Kling, Seedance or ElevenLabs Image & Video.

- **Stills first:** one open still, two science plates, one Orbit reference. Then 2–3 Veo Fast money shots (about 8 s). Never Omni the whole film. Never Omni world B-roll.
- **Picture matches the sentence.** If the line names Jupiter, the shot is Jupiter; one craft if the line says one craft. Mute the VO and the beat should still read. When picture and VO disagree, the picture is wrong.
- **Silent picture.** Mute or strip Veo/Omni baked audio (`generate_audio=False`, and strip on download). No readable text or logos in generated plates. Text is added in the edit.
- **Never** reuse a cutscene inside one film, loop scenery to pad, slow-mo stretch (`setpts` > 1×), freeze-pad, or Ken-Burns a text card. A Short's first/last-frame loop is intended, not padding.
- **Clean vacuum:** near-black space, few pinpricks.
- **Environment honesty:** no bubbles in vacuum; water SFX only underwater.
- **Ocean or shore POV:** no Earth globe in the sky. One Earth and one Moon, or one Moon only. Check a mid-plate frame, not just the first and last.
- **Frame sizes** (`YOUTUBE_FRAME_SIZES.md`): long 1920×1080 MP4; Short 1080×1920; long thumbnail file 1280×720.
- **Picture QA (Ben, 8 Oct):** `scripts/picture_qa.py` must PASS before Claude's review. It catches computer models, diagrams and labelled images, soft upscales, reused pictures and polish_gate's checks, each at its film time (m:ss); Claude looks at every WARN full size. Rules: AGENTS.md lesson 7.

### Picture QA terminal-loop contract (J2178 scope, accepted J2182, 5 Nov 2026)

Acting-Chief Codex accepted the checker in J2182 after J2180 FIX: PR513 head `17b2ac5550`, merged as `e6d133d44d2f1946367b712607c7fa130b352996` on 5 Nov 2026. This is checker acceptance only; mapping review and every rendered gate remain required. Evidence: HOS PR413 at `e3410b07`, J2169 body repeats and the prescribed one-second return in BUILD_RULE_v02. It does not approve that recipe or reopen its render job.

`picture_qa.py --terminal-loop contract.json` opts into a single prescribed return. Without the option, existing long and Short behavior is unchanged. This is not a general reuse override: in terminal-loop mode `--reviewed-ok` cannot waive reuse or a terminal-contract failure. Legacy review behavior without the option remains unchanged. Every row remains in the report. Body repeats, within-run replay, picture-kind, upscale and pixel checks still apply.

The contract is an object with exactly these fields (all paths refer to actual readable files; each evidence object is `{ "path": "/absolute/path", "sha256": "<actual hash>" }`):

```json
{
  "version": 1, "format": "short", "cut": 7, "duration": 17.2,
  "last_vo_word": 16.2,
  "prescription": {"path": "/path/to/approved_build_rule.md", "sha256": "..."},
  "words": {"path": "/path/to/aligned_words.json", "sha256": "..."},
  "vo": {"path": "/path/to/locked_vo.mp3", "sha256": "..."},
  "source": {"path": "/path/to/actual_opening.mp4", "sha256": "..."},
  "source_in": 0.0, "source_out": 1.0,
  "framing": {"crop": [656, 0, 608, 1080], "output": [1080, 1920]}
}
```

The example is a schema illustration, not an approved HOS006 crop. `cut` is the zero-based final index; only that row has `role: "prescribed_terminal_loop"`. Renaming a row does not qualify it. Multiple/nonterminal roles, unexpected/missing declaration fields, nonfinite numbers and missing/hash-mismatched evidence fail closed. The complete contiguous timeline must start at zero and last within this channel’s `gate_shorts_open.py DUR_BAND` (the single duration authority). The return is positive, at most one second, and starts at or after the recorded final VO word; it contains no spoken line. The word file is `{ "vo_sha256": "...", "words": [{ "end": 16.2 }] }`, with all aligned word ends in order; its final end must equal `last_vo_word`. The source hashes and interval are checked against actual bytes and ffprobe duration, with source endpoint frames decoded. The prescription is a retained reviewed build instruction, not an agent's boolean claim of approval; the reviewer still checks its authority and the alignment's accuracy.

Opening and tail must reference the same actual video source and have explicit `framing`, containing only `offset`, `crop: [x,y,width,height]`, and `output: [width,height]`; crop and output match between the two rows. The tail offset equals `source_in`; `source_out - source_in` equals the tail duration. Its source window must not overlap the opening, and `source_out` must equal the opening offset: this is native pre-roll ending at frame zero (J3874/J3965). Only this validated final row is exempt from SAME_STRETCH against the opening; any body repeat still fails. Crop bounds must fit the actual source and output is 9:16. Other transforms/speed changes need a separately reviewed contract; do not disguise footage with path aliases, copies or re-encodes. In opt-in checks, path aliases and byte-identical copies share a reuse identity. Every row, including body rows, must resolve to readable regular-file bytes; absent files, broken links, directories and unreadable files produce non-waivable failures. Explicit footage rows require finite nonnegative source offsets. Missing or invalid offsets cannot downgrade adjacent footage to still handling or suppress within-run replay checks (J2180 FIX, 5 Nov 2026).

Source-only checks report **PREFLIGHT** (exit 2) if otherwise clean, preserving any body FAIL and explicitly listing pending rendered/pixel and perceptual checks. They never claim rendered-loop PASS. With the final video, the checker verifies dimensions/duration and compares actual opening and tail samples against their respective cropped source windows at the first and last source-frame times (96×170 luma, mean absolute error at most 8). The pre-roll ends where the opening starts; this does **not** assert the final frame equals frame zero or that motion is seamless. All rendered pixel checks still run; moving/phone and audio review remains required under the studio's current review/UAT rules. A sampled match, metadata or generated output is not KEEP. Rendered overlays that prevent this conservative correspondence check need a separately reviewed approach, not a waiver.

#### Version 2: explicit scale-before-crop (J3972 implementation of J3969)

Version 1 remains the integer source-crop contract above. Version 2 keeps every top-level field and evidence/timeline/reuse protection, changing only `version` to `2` and `framing` to this strictly allowlisted recipe:

```json
{
  "operations": [
    {"op": "scale", "width": 3008, "height": 1692, "interpolation": "lanczos"},
    {"op": "crop", "x": 1028, "y": 0, "width": 952, "height": 1692},
    {"op": "setsar", "num": 1, "den": 1},
    {"op": "fps", "num": 30, "den": 1}
  ],
  "output": [952, 1692],
  "portrait_width": "nearest_even"
}
```

Each opening/return row has that same framing plus its explicit `offset`. Operation order, values and types must match exactly. All four operations and every shown field are required; extra fields/operations, filter strings, flips, speed changes, boolean/noninteger pixel or rational parameters, and implicit defaults are rejected. Source pixels must probe square. Scale dimensions must be positive, uniform against the actual probed source, and at most 2.35 times its dimensions. The integer crop must fit the scaled plane; positive even output dimensions must equal the crop dimensions. The only interpolation is Lanczos, SAR is exactly 1:1, and fps is an explicit positive integer numerator/denominator. The rendered fps and SAR must match.

`portrait_width: "exact"` requires exact 9:16. `"nearest_even"` fixes the even output height and requires the nearest even integer to `height * 9/16`, with exact halfway ties choosing the larger even width. Integer formula: `width = 2 * floor((9 * height + 16) / 32)`. Error may not exceed one pixel; there is no percentage tolerance. Thus height 1692 requires width 952, and rejects 950 or 954. The example faithfully represents `scale=3008:1692:flags=lanczos,crop=952:1692:1028:0,setsar=1/1,fps=30/1` for a 1280×720 source; it does not approve production media.

Correspondence reconstruction applies the declared operations in order before the existing 96×170 luma comparison, retaining MAE ≤8. It never substitutes a rounded inverse source crop. Hashes, native pre-roll adjacency, last-word clearance, ≤1-second return, complete timeline, body-repeat failures and all other gates remain required. Source-only output remains PREFLIGHT; correspondence does not establish seamless motion, media KEEP, UAT or upload approval.

#### Version 3: explicit absent source SAR/DAR (J4122, 29 Nov 2026; J4110 implementation scope)

Version 3 retains the version-2 recipe and limits, adding exactly `"source_sar_policy": "absent_sar_and_dar_pixel_array"` to `framing` in the declaration and both opening/return rows. The policy must be present and identical, with strict matching types. It is accepted only when the actual source probe has neither `sample_aspect_ratio` nor `display_aspect_ratio` keys. Present values, including null, empty, booleans, numbers, sentinel strings, explicit square or non-square values, are outside this opt-in policy. Explicit square sources keep version 2. No truthiness fallback or inferred source SAR is allowed.

The ordered scale, crop, setsar=1/1 and fps filters operate on decoded source pixels without changing source metadata or adding a filter. The receipt records the actual source pixel-metadata fields verbatim (an empty mapping means both absent), with the policy separately. Rendered output still requires explicit SAR 1:1 and matching fps, dimensions and duration. All original limits, hashes, sample positions and MAE <=8 remain. Failed correspondence retains every sample error. This schema authorises neither a media change nor film approval: independent paired-code review and exact unchanged-file correspondence precede any fresh complete gate run.

### Missing footage fallback (Ben, 3 Nov 2026)

<!-- SYNC: AGENTS.md#Missing footage fallback -->
**Ben, 3 Nov 2026:** approved the archive/stock → generated illustration or revised shot fallback after the ISS opening stalled on unsuitable motion. Missing footage must lead to a bounded investigation and a concrete next action, not repeated checks of the same rejected clip.

1. **Define the actual missing input.** Record the spoken claim/shot, duration (including any loop preroll), format, resolution/upscale limits, native-motion and subject-recognition requirements. Distinguish “not found” from “found but unsuitable”. Preserve the locked script/VO, existing versions, source evidence and all applicable gates.
2. **Search in order.** Check approved project/NAS assets where reuse rules permit; then official archives (NASA, ESA or the relevant institution/mission); then rights-cleared stock (for example Wikimedia Commons, Pexels or Pixabay). Check the actual asset identity, provenance and usage terms, including third-party restrictions and attribution. Neither an archive host nor a “free stock” label alone establishes permission. Footage must depict the subject/claim honestly.
3. **Bound the investigation.** Default: **20 minutes of active investigation and at most three candidate assets examined in depth**, stopping earlier when a suitable candidate is found. A tighter existing job limit wins. The budget belongs to the missing input: a new agent, restart or follow-up does not reset it. Record candidates/intervals tried and specific failures. Chief may scope another bounded pass only with a genuinely new source or approach and a recorded reason; do not endlessly recheck an unchanged cache.
4. **Make the fallback decision.** If no real clip passes, Chief chooses a separately scoped generated illustration, an accurate sourced diagram/composite, or another shot that still supports the locked line. Do not silently swap factual archive footage for a misleading reconstruction, invent scientific geometry, change a locked line, or waive motion/quality checks. Generated visuals follow the channel's existing style, disclosure and credit rules. Use the existing Orbit Veo route for world footage; Omni remains reserved for Orbit character motion, not generic ISS/world B-roll.
5. **Scope generation before spending.** Chief records the shot/reference, approved tool/route, bounded takes and credit cap, acceptance checks and named capable worker. Verify the live balance and apply the existing ledger, billing margin and no-overage guards. Never buy credits, top up, upgrade, use paid overage or introduce an unapproved model/service under this rule. An existing “no generation” brief still requires a separate explicit Chief scope; this standing rule is not blanket generation permission. Ordinary reversible fallback decisions go to Chief, not back to Ben; existing money/irreversibility gates remain.
6. **Verify and hand off immediately.** Deliver the source ID/URL, terms, hash, interval, crop/scale recipe and actual moving/phone/preroll evidence where required. A generation result or passing metric is not KEEP/approval. Use a reviewer with verified media-input capability; Chief retains the required final decision. Record a linked next job, owner/role and remaining action in the existing queue/shot/provenance records. Ready work/review is queued immediately; a follow-up timestamp is not a delayed start. Timed holds are for genuinely changing external conditions. Never invent a completion/free-agent time or treat missing approval as passed. Keep one production state source: existing job/stage records, not a parallel tracker.
<!-- /SYNC -->

### Teach on screen (Ben, 11 Oct 2026; generated from AGENTS.md, edit AGENTS.md then run `python3 scripts/sync_rules.py`)

<!-- SYNC: studio/RULES.md#Teach on screen (Ben, 11 Oct 2026) -->
Ben, 11 Oct 2026 21:45, for every future video on both channels: *"add more graphs and charts when needed, more overlays, more animations, and more interesting facts to explain about dates, explain about the people we're mentioning, and make it more educational and more useful."* This applies to every script locked and every cut started after 11 Oct 2026. It adds to lesson 7 and the edit locks, and it relaxes none of them.

**Script.** Mark these inside the scene's `[VISUAL MUST: …]`, so `review:script` doesn't count them as spoken words and `gate:episode` doesn't change. Chief counts them at script review (`grep -o "DATA:" <script> | wc -l`, and the same for each marker).
- **DATA: at least 3 in every long (aim for 3–6).** Wherever the VO says a number, size, distance, time span or trend, add `· DATA: <what the graphic shows>`: an animated bar or line chart, a scale bar or size comparison, a counter, or a timeline. At least one comes before the `[SUBSCRIBE BEAT]`. Every DATA number is a MUST QUOTE row in `SOURCES.md`.
- **WHO: a card for every named person at first mention.** Use `· WHO: <name> (<born>–<died>, or "born <year>") — <role, 4 words or fewer>`. Later mentions get no card. The years go into `SOURCES.md` and the Gemini claims pass, like any spoken number.
- **WHEN: every date or era that's said.** Add `· WHEN: <year or era>` for a date call-out. A story with 3 or more dates gets one timeline that builds as each date is said, and it counts as one DATA moment. Later dates drop onto that timeline.
- **FACT: 2–4 per long.** Each is one surprising, sourced fact, said in a line and shown as a card: `· FACT: <card text, 4 words or fewer>`. Make it a "huh, I didn't know that" beat, never a list. It's quote-checked like every number.
- **Shorts (22–27 s): at most one overlay** (a fact card, a date call-out or a one-number scale bar), and only where it helps the line being said. It adds no words and no seconds, so the Short stays at 22–27 s and 55–65 words. It never appears in the first 2 s (frame 0 has the hook caption only) or over the 9–14 s title, and it stays inside the 16:9 centre band.

**Picture.**
- Every DATA, WHO, WHEN and FACT item is our own code graphic or edit overlay, rendered for its own row (`code_graphic_<film>_<row>…`) and listed in the cut list. A chart, graph, diagram or labelled image taken from a source still FAILs `picture_qa.py`. Never pull one in to meet the count.
- **Everything animates.** A chart builds in time with the spoken number: bars grow, the line draws, the counter runs, timeline markers drop in. A card slides or fades in over about 0.3–0.5 s, then out again. An overlay that animates over a moving plate counts as that window's 4–6 s picture change. No card holds still for more than 4 s, and a card is never Ken-Burned (that Never still stands).
- **The house picture rules still win:**
  - real bodies, not flat discs (lesson 7);
  - labels of 4 words or fewer, taken from the line being spoken, in large house type;
  - one idea per graphic;
  - never two code graphics back to back anywhere in the film, with real moving imagery between them (the first-30-seconds rule, now film-wide);
  - WHO, WHEN and FACT cards ride over moving or blurred real picture, never a flat black slab or an empty black panel, and the frame passes polish_gate's near-black check;
  - any NASA plate behind a graphic is colour-graded, and text stays off the subject;
  - a Short's overlay lines are 11–12% of the 16:9 band height (the house Short size), inside that band.
- **WHO card layout:** lower third, with the name on line one and the years and role on line two. It stays on screen 3–4 s while the name is spoken. Show no portrait we can't source; the card can sit over the scene alone.

**Review gate.** Chief's frame review and stills check score each item PASS or FAIL in the pack's review note:
1. **DATA:** a long has 3 or more animated data moments. Each matches its line, reads with the sound off, and shows the same number as `SOURCES.md`.
2. **WHO:** every named person has a card at first mention, with sourced years.
3. **WHEN:** every spoken date or era has a call-out, and 3 or more dates have a timeline.
4. **FACT:** a long has 2–4 fact beats, each one sourced.
5. **STYLE:** every overlay is our own render, with 4 words or fewer per label, in house type, off the subject, with no black slab, passing near-black and over graded plates. A Short's overlay sits inside the 16:9 band, clear of 0–2 s and the 9–14 s title.
6. **MOTION:** every overlay and chart animates in, none holds still for more than 4 s, and no two code graphics run back to back.

A Short is scored on 5 and 6 only, plus whichever of 1–4 its single overlay is, if it has one. Any FAIL goes back to the shot list before the cut goes to OWB UAT.

**What it applies to.**
- **All four markers:** scripts locked from 12 Oct on (030 and later).
- **Shot-list overlays only:** 025–029 already have their VO locked. Their shot lists add WHO, WHEN and DATA overlays on lines that are already spoken, with no VO change, before picture is cut. 025 picks them up at its next rough cut.
- **No rework:** 021 (live), 022 (scheduled), 023 (v05e approved) and 024 (v05 in review) stay as they are, because adding overlays would mean re-rendering cuts that have already passed.
<!-- /SYNC -->

### Polish pass (Astrum ref, 11 Oct 2026; generated from AGENTS.md, edit AGENTS.md then run `python3 scripts/sync_rules.py`)

<!-- SYNC: studio/RULES.md#Polish pass (Astrum ref, 11 Oct 2026) -->
Ben, 11 Oct 2026 22:17, sent Astrum's *What Is It Like on the Surface of a Black Hole Planet?* (`PxJSOWyYWkc`, 27 min, 1.1M views) as a style reference: *"let me know what you think we can incorporate into our workflow."* Chief adopted five of its techniques the same night. They apply to every cut started after 11 Oct 2026. They add to lesson 7, the edit locks and *Teach on screen*, and relax none of them.

**Not adopted:** Astrum's long shot holds (6–8 s, some 15 s). That pace suits a 27-minute film, not our 8–9 minute longs and 22–27 s Shorts. The picture still changes every 4–6 s, and nothing holds still for more than 4 s.

**1. Sound design (SFX).**
- **Three kinds, where the shot calls for them:**
  - a low rumble under a violent or huge shot (an impact, a collapse, a planet-sized scale reveal);
  - a soft whoosh on a fly-through or a fast camera move;
  - a subtle tick when a label, line, bar or timeline marker appears.
- **Source: our own house kit.** Run `python3 scripts/sfx_kit.py make --out-dir <film>/06_Sound-Effects/kit_v01`. It synthesises the sounds itself, so there are no samples, no licence to track and no spend. The Mac mini has no licensed SFX library (checked 11 Oct: no Apple Loops or sample packs; macOS alert sounds aren't for video).
  - A free library may be added only if its licence allows commercial YouTube use with no attribution. Record it in the film's `06_Sound-Effects/SOURCES.md`. Nothing is bought.
  - ElevenLabs SFX spends the shared credit, so it waits for the 30 Oct reset and Chief's OK.
  - Never use a video model's own audio as SFX (silent picture).
- **Restraint:** no whoosh on plain cuts or on every card, at most one tick every 0.5 s, and no cartoon whooshes or comedy stings. Environment honesty still applies (water sounds only underwater).
- **Level rule.** SFX sit under the VO, like the bed. Assemblers keep VO, music and SFX as separate stems in the pack, and `python3 scripts/sfx_kit.py level --vo <vo stem> --sfx <sfx stem> --bed <music stem> --minutes <length>` must PASS:
  - the SFX stem is at least 12 LU under the VO's integrated loudness;
  - while the VO speaks, the SFX and the bed are each at least 10 LU under the VO;
  - in a VO pause, the SFX stay at least 6 LU under the VO's integrated loudness (a rumble may swell, never to speech level).

  The full mix stays about −14 LUFS and −1 dBTP.
- **Shorts** keep the frame-0 whoosh or impact (`FAMILIAR_DANGER_STRATEGY.md`) and may add ticks. The same level rule applies.

**2. Music by chapter (longs).**
- The score follows the chapters: an ambient drone under awe sections (reveals, scale, "what it's like"), and a light rhythmic or arpeggiated cue under explain and physics sections. Claude marks each chapter `awe` or `explain` in the music prompt, which keeps its `Pace:` line and NOT list.
- **Credit hold:** until the 30 Oct reset, no new bed starts without Chief's OK. So the free way is one bed whose prompt asks for both moods, with its drone and pulse sections laid at the chapter cards. A second cue counts as a new bed.
- The music changes at a chapter card with a 2–4 s crossfade, never a dip. `music_gate.py` still runs on the laid score: own music, a Pace and NOT brief for every cue, nothing that sounds like another film's bed, no gap, the whole runtime. The bed stays at least 10 LU under the VO.
- Shorts keep one bed.

**3. Explainer look.** For a hard-physics or mechanism section (how gravity bends light, why an orbit decays), switch to our own diagram look: thin glowing lines and arrows on a dark-navy grid. It's a code graphic (`chart` kind), so lesson 7 and *Teach on screen* apply in full:
- real bodies on the diagram (the Blue Marble Earth, a real Sun image), never flat discs;
- the navy is lifted, not black, so the frame passes polish_gate's near-black check (mean luma 28 or more, or p95 50 or more);
- labels of 4 words or fewer, in large house type;
- one idea per graphic, building with the line;
- real moving imagery between any two diagrams, so a physics section alternates diagram and footage and never runs as a slideshow;
- never a sourced diagram or schematic (still a `picture_qa.py` FAIL).

**4. Script.**
- **Every big number gets a scale.** Give it a plain comparison or an everyday analogy in the same or the next sentence ("about the width of the Atlantic"). Mark it on its DATA marker: `· DATA: <graphic> · SCALE: <comparison>`. The comparison's own numbers are a MUST QUOTE row in `SOURCES.md`.
- **Long hook:**
  - line 1 is still the claim, with the mystery in it, never "Imagine…";
  - the huge claim and the first concrete answer to the title land before 0:30;
  - the question the film answers is spoken by about 0:50.
- **Word counts don't change:** about 1,200–1,300 spoken words, and `review:script` at 90 or more. An analogy replaces words; it doesn't add them. Shorts stay at 55–65 words.

**5. Finishing.**
- **Crossfades** of 0.5–1.5 s between scenes, where the move suits (a change of place or time, an awe section). Hard cuts elsewhere; they're not required on every cut. A crossfade never stretches a shot past the 4 s hold or the 4–6 s picture change, and chapter cards keep their ~0.4 s xfade.
- **Fine film grain** over dark space backgrounds, to stop banding (for example ffmpeg `noise=alls=4:allf=t` before the final encode). It must not trip polish_gate's noise check, and it never rescues a near-black or empty frame.
- **Depth-of-field blur** for scale where it helps (soft foreground debris, a sharp far body). It's never on the subject the line names, and never heavy.
- **Corner credit labels** ("CGI", "NASA", "NASA/JPL", "ESO", "Artist's impression") on CGI, agency or artist's-concept picture. They sit bottom-left in small type (about 2.5–3% of frame height), off the subject and clear of the subscribe cue. They're the one exception to the large-type label rule (credit lines stay small), and they don't count as a *Teach on screen* overlay. Shorts carry none. **One-off exception (Codex acting Chief, 28 Nov 2026, J4012):** the Geminids dated Short may carry the full readable `ESO/Gianluca Lombardi (glphoto.it)` credit throughout each ESO segment, clear of captions, meteors and interface controls. ESO explicitly rejects description-only YouTube credit (https://www.eso.org/public/copyright/). Description source/licence links and modification disclosure are also required. If the full credit cannot fit legibly, use other cleared footage. This grants no footage KEEP or production PASS; see `jobs/reviews/J4012/REVIEW.md`.

**Review gate.** Chief adds six items to the frame review and stills check, each scored PASS or FAIL in the pack's review note:
1. **SFX:** `sfx_kit.py level` PASSes, and the rumbles, whooshes and ticks sit on shots that call for them.
2. **MUSIC:** the laid score changes by chapter (awe to explain) at least once, at a card, and `music_gate.py` PASSes.
3. **GRAIN:** every dark space background shows grain at full size, with no banding, and polish_gate PASSes.
4. **SCALE:** every DATA number has its SCALE comparison, spoken and sourced (`grep -c "SCALE:"` is at least the DATA count).
5. **EXPLAINER:** physics sections use the diagram look within lesson 7 (real bodies, navy that passes near-black, footage between diagrams).
6. **FINISH:** crossfades are 0.5–1.5 s with no hold over 4 s, credit labels are on CGI and agency picture, and DOF blur stays off the subject.

A Short is scored on 1 and 3 only. Any FAIL goes back to the edit before the cut goes to OWB UAT.

**What it applies to.**
- **Items 1–3 and 5:** every rough cut or new version started from 12 Oct. That's 025 and 027 at their next version, then 026, 028, 029 and later.
- **Item 4:** spoken analogies and the hook start with scripts locked from 12 Oct (030 and later). 025–029 have their VO locked, so their DATA graphics may show a scale on screen with no VO change.
- **No rework:** 021 (live), 022 (scheduled), 023 (v05e approved) and 024 (v05 in review).
<!-- /SYNC -->

## 6. Orbit (character lock)

- **Canonical still:** `01_Orbit-Character/05_Seedance-References/orbit-seedance-reference-16x9-v01.png` (plus `…-v01.png`). Never use anything under `_Rejected/`.
- **Model:**
  - matte orange floater, no legs;
  - one large black curved visor that is the face, with two cream eyes with dark pupils;
  - stubby arms with dark three-finger hands;
  - one antenna with a glowing tip;
  - exactly one soft underside glow.
- **Hard rejects, regenerate:**
  - two Orbits, or a second face on the back;
  - blank white eyes, no visor, slit LEDs;
  - legs, white belly, glowing yellow belly;
  - text on the body;
  - twin or side thrusters;
  - a melted or void face, a generic toy robot.
- **When Omni is used:** attach the identity still and a composition start frame at the right scale. Spot-check the start, middle and end of each take. Archive rejects as `_rejected_*` and bump `v0N`.
- **Dosage:**
  - Longs: 1–2 beats, and Orbit acts in the scene (turns, tips, dives), never parked as wallpaper.
  - Shorts: never at frame 0; arrives at about 1 s, caught in the danger.
  - Thumbnails: never, until a Test & Compare on a long with more than 1,000 impressions says otherwise.

## 7. Assembly and technical checks

Standing edit locks (Ben v03b / 1 Oct 2026) are also in `docs/ORBIT_PLAYBOOK_LESSONS.md` §2.

- **Normalise every input to 1920×1080 stereo before concat.** Probe after: audio and video durations must match. Fill 16:9 with no flat bars; feathered blurred background if needed; upscale no more than about **2.35×**.
- **Remint = picture only.** Take video from the remint and audio from the original part (`-map 0:v:0 -map 1:a:0`). Never `-c copy` a remint's own audio.
- **Chapter cards:** wait for the VO sentence to finish → **0.5–0.8 s** breathing room → cross-fade the card in about **0.4 s**. Soft starfield/gradient (never a flat black box); music continuing underneath. **No line is ever clipped** by a row or card boundary.
- **Music:** every film has its own score bed, written by Claude with the shot list (mood and arc from the script, `Pace: NN-NN BPM` matched to the narration, NOT every earlier bed), generated once, and `scripts/music_gate.py` must PASS (own, not a reused track, whole runtime). Never a shared file like `jupiter-music.mp3`. Rules: AGENTS.md lesson 7.
- **End hold:** picture and music run past the last VO word, hold **2–3 s**, then fade. Keep a longer slow end plate (about 15–20 s total after the last line) with music over the full runtime. Music fades over about 10 s, picture fades to black over the last 2 s. **A silent hold fails.**
- **Mix:** about **−14 LUFS** integrated with clear VO. Check for repeated or stumbled VO phrases before delivery.
- **Bed parity** across parts: about −20 dB mean under VO.
- **Pre-delivery clip check** (blocking before Ben review):
  ```bash
  python3 00_Brand/Channel-Setup/tools/clip_check.py <07_Edit-Project/shot_list.csv> [--words vo_words.json] [--vo-end SEC]
  ```
  Project assemblers may wrap this (e.g. Saturn `check_shot_list.py --words …`). Exit 0 only on pass.
- **Large file transfers:** chunk ≤500 KB and verify the sha256.
- **Subscribe cue:** under the `[SUBSCRIBE BEAT]` line, a 4-second subscribe cue in the lower-right corner (small button, no sound louder than the VO) over the moving picture. Orbit may nod or point toward it in-scene. Never a full-screen card.
- **Export** to `09_Final-Export/<slug>_broadcast_v0N.mp4`.
- **Shorts gate on every export:**
  ```bash
  python3 00_Brand/Channel-Setup/tools/gate_shorts_open.py check <short.mp4> --air-date YYYY-MM-DD
  ```
  - It fails on: no narration or near-silence; Orbit at 0 s; an opening within 10 dHash bits of any Short within 14 days of the air date; 40 s or longer.
  - It warns on: a still-looking first second.
  - Treat a warning as a re-cut of the opening.
  - After upload, register the Short: `gate_shorts_open.py add --id … --date … --title … --file <mp4> --status scheduled`.
- **Watch it once on a phone with the sound on** before it goes anywhere.

## 8. Titles and thumbnails

Follow `THUMBNAIL_AND_TITLE_RULES.md`:
- one of the six title shapes; no hedged claims, hashtags, suffixes or repeat titles;
- thumbnails of 2–4 words, readable at 168×94, adding to the title rather than repeating it;
- no Orbit.

Tools:
- **Builders:** `tools/build_melodysheep_long_thumbs_v01.py` (long), `tools/build_yellow_white_short_thumbs_v04.py` (Short cover, 1080×1920, centre-safe for the 16:9 crop).
- **Check:** `python3 00_Brand/Channel-Setup/tools/thumb_preview.py long|short <thumb> --out <sheet>`.
- **Plate:** the strongest frame from the film's own master. If none works, a Vertex still with no text in it. Text always comes from the builders, never from AI.
- **Longs:** 3 variants in Studio Test & Compare. Don't judge CTR under about 500 impressions.

## 9. Upload and Studio finish

1. **Upload through the Data API package:**
   `cd 07_Content-Ops && npm run youtube:package -- --package <…/11_Upload-Package> --video <mp4> [--dry-run]`
   (manifest: `templates/YOUTUBE_PACKAGE_MANIFEST.json`).
   - The YouTube login is `YOUTUBE_REFRESH_TOKEN` in `07_Content-Ops/.env`: run `npm run youtube:auth` once to create it, and again if a script says it expired. No database. The hosted ops app was retired on 27 Sep 2026.
   - Upload private, with `publishAt`.
   - Set `privacyStatus` and `madeForKids` explicitly.
   - Altered/synthetic content: **yes**.
   - The package carries its social copy (`social`: hook, question, alt) and, for a long, `Trailer/<slug>_trailer.mp4`. The Buffer posts are created at upload, so they have to be there first (§12).
   - Until the Data API thumbnail refusal on the new Cloud project is sorted, after each `youtube:package` upload, check for "thumbnail skipped" and set the thumbnail in Studio.
2. **Long:**
   - normal publish, Sunday 18:00, **no Premiere** until subscribers are in the hundreds;
   - description (`templates/LONG_DESCRIPTION_TEMPLATE.txt`; Ben, 11 Dec 2026):
     1. **Opening (2–4 sentences):** a real scene, person or question taken from the film's own narration, with the stakes. The film's search phrase (the title's plain words, LEARNINGS rule 26) appears naturally within the first two sentences. No keyword-stuffed first line, no "fact-checked tour", no hype words, no fear framing.
     2. **Watch next:** 1–2 links to our own matching films (same series or playlist; public videos only; never `/go/` links).
     3. **Chapters** named as story beats (`0:00` first).
     4. **One question for the comments**, matching the pinned comment's question where there is one.
     5. **Sources:** block of 4–6 sources, one per line, plain (`Author (year), title — what it backs`), from `SOURCES.md` rows with an exact quote; never name the AI checkers.
     6. **Image credits:** keep every credit a licence requires (CC BY/BY-SA attribution, ESO's terms, etc.), grouped by agency on as few lines as the licences allow; never drop a required attribution to save space. Everything else goes to the production provenance file.
     7. **Honest how-it-was-made line** (AI-generated scenes alongside NASA/ESA imagery, numbers checked against the sources; never "no AI").
     8. **1–3 hashtags.**
     *(Shorts keep their current description rule: question line plus a link to the matching long.)*
   - Test & Compare with 3 thumbs;
   - end screen: the best related long + Subscribe;
   - captions: Studio auto-sync from the VO script;
   - one pinned comment: the film's open question plus a thank-you with the subscriber milestone (no number under 10). Post it with `npx tsx --env-file=.env scripts/update-pinned-comment.ts --create --video <id> --question "…?"` (records it in `PINNED_COMMENTS.json`), then pin it in Studio. The API can't pin.
3. **Short:**
   - desktop Studio **Related video** and the **description link** → the matching long (Keeper score, 26 Oct 2026). Set both once the long has an id. Exception: the J0216 standalone test Shorts (`vlkj8RQKmH8`, `oyRcrFTYyDY`, `VfDm3E2bUgU` and the rest in its `TEST_LOG.md`) stay unlinked until the test ends on 20 Nov.
   - no new pinned comments;
   - zero `/go/` links;
   - a custom cover.
4. **One video = one upload.**
   - Never swap the file on an existing id, and never re-upload an idea that already went public.
   - A recut gets a new id. The old one goes private, never deleted.
   - Fix problems **before** upload.
5. **Title-only changes:** `07_Content-Ops/scripts/retitle-videos.ts` (keeps the description, tags and schedule).
6. **Studio-only jobs** (no API) go through the desktop Studio CDP scripts:
   - Related video, Test & Compare, end screens and covers;
   - pattern: `scripts/apply_yellow_white_v04_thumbs.py`;
   - Chrome launcher: `audits/start_studio_chrome_cdp.sh`;
   - image-only inputs; never Replace, never `thumbnails.set`.
7. **Buffer mirror** (§12): `youtube:package` schedules the Instagram, Facebook and Threads posts itself. Check the `buffer` block in the result. Same step, same sign-off: the upload OK (standing, §15) covers the Buffer posts.

## 10. Measure

- **Every Monday at 07:47 UTC,** a routine runs `tools/weekly_public_audit.py` and puts `audits/weekly/<date>/REPORT.md` on main.
- **After 48 h:** add stayed-to-watch from Studio for each Short to `could-orbit-survive/TEST_LOG.md`.
- **KPI:** Shorts stayed-to-watch at 48 h. The 10 Sep baseline is 31.7%; aim for more than 45%, then 60%.
- **Longs:** impressions, CTR (4–7% band once past about 500 impressions), average % viewed (about 50%).
- **A weak Short is a result, not a re-upload.**
- **Every Monday, after the report:**
  - refresh the pinned comments with `cd 07_Content-Ops && npx tsx --env-file=.env scripts/update-pinned-comment.ts` (dry run first). It only edits text, and only when the milestone changed;
  - in Studio, check each new long's retention graph at the subscribe beat. If more than about 2–3 points drop away there compared with the surrounding slope, shorten or move the beat in the next film's script.

## 11. Affiliate (longs only)

- A `/go/` link only when **that film names the product** in VO or on screen. Topic fit isn't enough.
- **Limits:** one product per film, placed late, after the wonder line, not a shop read.
- **Link: paused (27 Sep 2026).** The `/go/{slug}` redirect ran on the retired ops app, so don't add `/go/` links. No affiliate links until Ben picks a replacement (for example a direct Amazon Associates link). When one exists it goes in the long's description, under `If you want to go further.`
- **Last line of the affiliate block:** `Some of these links are affiliate links. We only share things we'd still point you to with no commission.`
- **Shorts:** zero links.
- Never invent ASINs. Never commit the Amazon tag.
- History: `_archive/07_Content-Ops/docs/AFFILIATE_MONETISATION_SYSTEM.md`.

## 12. Social: Buffer mirrors YouTube

Set 27 Sep 2026. **Buffer is the only way anything reaches social.** The old Mac LaunchAgents and Chrome posting scripts are in `_archive/00_Brand/Channel-Setup/{Meta,Threads,TikTok,social}/`, and the hosted ops app, whose worker once posted to social, was retired the same day.

**Distribution rules for Orbit and History of Science (Ben, 28 Dec 2026).** These replace anything below that disagrees, and `07_Content-Ops/src/lib/publishing/social-rules.ts` enforces them. Field Order History keeps its own playbook.
- One post a day at most on each account. Never an extra one to catch up.
- No film or topic twice on an account within 14 days, and never the same caption opening or the same clip again. A post that breaks this is listed as `held` in the daily check: move its time in `SOCIAL_ONLY.json`.
- Captions are the hook, the question, the AI-voice line (Facebook) and the hashtags: under 400 characters, fewer than 6 hashtags, no link and no description paragraph.
- The full film's link is the **first comment**. The check prints it as `firstComment`. Buffer's free plan refuses first comments, so until that changes a person adds it after the post is out.
- `social.hook` is required, in Ben's first-person, curious voice, using only facts the film's sources support. No promised films or dates.
- Instagram and Threads go first; Facebook follows two hours later, as the test surface until a Reel passes 250 views again.
- Judge a Reel by average % viewed, not views.
- A post already waiting in Buffer from before these rules is taken down and made again by the next check.

**The rule:** every video uploaded and scheduled on YouTube gets a post in Buffer on Instagram, Facebook and Threads, **for exactly the time it goes public on YouTube.** The text is built from the live YouTube record, never retyped:

1. the video's **hook** (a line written for the feed), or its YouTube title when it has none;
2. the description's opening paragraph (links stripped; the only part shortened to fit);
3. a **question** to start the comments (default: "What would you want to know next? Tell me below.");
4. where the full film is (see the table): a long links to itself, a Short to its long. Instagram has no caption links, so it says "Link in bio": keep the YouTube channel link in the Instagram bio;
5. the tags as hashtags: 5 on Instagram, 3 on Facebook, 1 on Threads. Tags that name the subject (their words appear in the title, hook or description) go first, then the rest in YouTube order.

A line is never printed twice: when a Short's description just repeats its title (or the question), it's left out.

| YouTube | Instagram | Facebook Page | Threads |
|---|---|---|---|
| Short | Reel (the mp4), AI label on, "Full film on YouTube. Link in bio." | Reel (the mp4), with "Full film: <long's link>" | Video (the mp4), with "Full film: <long's link>" |
| Long with a trailer | Reel (the trailer), "Full film on YouTube. Link in bio." | Reel (the trailer), with "Full film: <link>" | The thumbnail, with "Full film: <link>" |
| Long, no trailer | The thumbnail as an image post, "New film on YouTube. Link in bio." | YouTube link card | The thumbnail, with "Watch the film: <link>" |

Why (Buffer stats, 2 Aug–28 Sep 2026, 151 posts): Facebook Reels averaged 72 impressions against 9–10 for images and link cards; Instagram Reels 12.5 reach against 5.7 for images; Threads images 14.8 views against 4.8 for link cards. Not one post got a comment.

**Social copy, per video** (all optional; set it before the video goes out, because posts already in Buffer keep their text):
- `hook`: one short line that stops the scroll. It replaces the title as the first line. Instagram shows about 125 characters before "more".
- `question`: something people can answer in a word or two ("Would you go in?").
- `alt`: what the long's thumbnail shows, for screen readers. Default: "Thumbnail for the Orbit With Ben film "<title>"".
- `coverMs`: where the Instagram Reel cover comes from, in ms. Default 1000 (frame 0 is often a fade).

Cursor writes them into the package manifest's `social` block (`templates/YOUTUBE_PACKAGE_MANIFEST.json`) when it builds the package; the rules for a good hook and question are in `.cursor/rules/orbit-publish-studio.mdc`. Missing copy doesn't block anything: the upload result's `buffer.warnings` says so, and the post falls back to the title and the default question. For any upload: `npx tsx scripts/buffer-mirror.ts register --video <id> --hook "…" --question "…" [--alt "…"] [--cover-ms 1500]`. They're kept in `social/UPLOADS.json`.

**Trailer for a long:** a vertical 30–60 s cut that ends on "Full film on YouTube". Put it in the package's `Trailer/` folder (or the manifest's `trailer`), or register it: `register --video <longId> --trailer <mp4>`. With one, Instagram and Facebook post it as a Reel; without one, they fall back to the thumbnail and the link card.

Facebook Reels show as "Untitled Video" in Meta Business Suite: Buffer's API has no Reel title field. The caption is unaffected. No first comments either: Buffer's free plan rejects them ("First comment requires a paid plan"), so links go in the text.

Buffer's API has a request limit (a 429 on 28 Sep 2026 held edits for about 17 hours). The daily check only asks Buffer about posts that are already due, and edits to queued posts should be few and spaced out.

**Automatic (from 27 Sep 2026): uploading is the whole job.**
- **At upload.** `npm run youtube:package` finishes a live upload, then puts the Short's mp4 (or the long's thumbnail and trailer) on the public Vercel Blob store. It reads the video back from YouTube and schedules the three Buffer posts through the Buffer API. For a Short, the long is the package's `relatedVideoId`; pass `--standalone` for a Short with no long. The upload result JSON has a `buffer` block. A Buffer problem never fails the upload: it prints "Buffer mirror incomplete" with the reason.
- **Every day at 07:05 UK**, the posting Mac runs `launchd/buffer-check.sh` (LaunchAgent `dev.orbit.buffer-check`, log `~/Library/Logs/orbit-buffer-check.log`). It pulls main first (only when that checkout is on main with no local code changes, so the Mac never runs stale code), runs `buffer-mirror.ts check`, pushes the Buffer record (`social/`) to main, and shows a Mac notification if the check failed. The check:
  - moves the Buffer posts when a YouTube time moved, and deletes them when a video no longer goes public;
  - shares any upload that **went public in the last 24 h without a schedule** (or after yesterday's check), but only if `social/UPLOADS.json` knows it, so an old video made public again never reaches social; anything else is listed for a person to decide;
  - **mirrors any scheduled upload that isn't in Buffer yet**, however it was uploaded (by hand in Studio, by Cursor, or by a script). It finds the local file in `social/UPLOADS.json`, which `youtube:package` fills on every upload, or in the older project records (`SHORTS_UPLOAD_INDEX.json`, `*upload_result*.json`). It never guesses from titles. If it can't find a file, or a Short has no long, the log says so and the run fails until someone registers the file:
    `npx tsx scripts/buffer-mirror.ts register --video <shortId> --media <mp4> --long <longId>` (or `--video <longId> --thumb <jpg> [--trailer <mp4>]` for a long).
- **To mirror one straight away**, without waiting for 07:05: `cd 07_Content-Ops && npx tsx --env-file=.env scripts/buffer-mirror.ts mirror --video <id> --long <longId> --media <short.mp4>` (Short), or `mirror --video <longId> --thumb <thumb.jpg> [--trailer <trailer.mp4>]` (long). Social copy comes from `UPLOADS.json`, or `--hook`/`--question`/`--alt`/`--cover-ms`. `plan` instead of `mirror` shows what it would do and changes nothing.
- **Straight after a Studio change**, don't wait for 07:00: `buffer-mirror.ts check`.
- **Blob storage cleans itself.** The same 07:05 run deletes a video's Blob copies once Buffer reports every post for it as sent, or 14 days after it went public, even if a post errored. It also deletes it straight away if the video's posts were removed, or if no post was ever created. It links files posted before this existed back to their video by the YouTube ID in the filename, and deletes true orphans after 2 days. It only ever touches files under `social/` on the Blob store. The 1 GB free tier stays nearly empty.
- What was posted is kept in `social/BUFFER_POSTS.json`, so each video goes out once per channel. Commit it and `social/UPLOADS.json` with the week's work.
- **Fallback without the API key:** `plan` saves `social/buffer-plans/<id>.json`. Send each action through the Buffer MCP exactly as written, then run `buffer-mirror.ts record --video <id> --network <c> --post-id <bufferId>` (or `--deleted`).
- **History of Science (J0817, 22 Oct 2026; register-at-upload J1202, 30 Oct 2026).** The same 07:05 run then does `buffer-mirror.ts check --channel hos`: HOS **Shorts only** (longs are never cross-posted, and never reported) to HOS's Instagram, Facebook and TikTok in the HOS Buffer org, with `BUFFER_HOS_API_KEY` and the read-only `YT_ANALYTICS_REFRESH_TOKEN_HOS` login (checked to be the HOS channel before use). No Threads. Its record is `social/hos/` (`BUFFER_CHANNELS.json`, `BUFFER_POSTS.json`, `UPLOADS.json`) and its media sit under `social/hos/` on R2; Orbit's clean-up never touches them, and HOS's never touches Orbit's. `07_Content-Ops/src/lib/publishing/buffer-profile.ts` holds both channels' Buffer ids: any create to an id outside the profile's org is refused before Buffer is called. **Every HOS Short upload/swap registers here at upload time** (HOS `youtube:package` `afterUpload`, or by hand): `register --channel hos --video <shortId> --media <mp4> --long <longId>` (a file outside the repo, such as HOS UAT, stays an absolute path). Do not end an upload job with only "Buffer held until public" — registration replaces that. The daily check then mirrors the first time YouTube reads the Short as Public/scheduled (within the 7-day Buffer window / 10 scheduled posts per channel free-plan cap; no duplicate of an existing ledger row). Dry-run: `check --channel hos --dry-run`. Every command takes `--channel hos`.
- **Field Order History (J4416, 2 Dec 2026).** The 07:05 run then does `buffer-mirror.ts check --channel ww2`: Instagram and Facebook only, in FOH's own Buffer account (`BUFFER_WW2_API_KEY`, which Ben adds to `.env`), with its record in `social/ww2/`. Until the key exists the check says so and stops. Then run `link --channel ww2` once: it reads the org and channel ids from Buffer into `BUFFER_CHANNELS.json` and refuses another channel's org. A clip that is not on YouTube goes out with `post --channel ww2 --media <mp4> --long <longId> --caption-file <txt> --at <iso>` (add `--dry-run` to see the plan): the caption is posted exactly as written plus the long's link, never before the long is public, and the same file is never posted twice. **Nothing posts while `firstClipWatch` in `social/ww2/BUFFER_CHANNELS.json` is null**; the Chief sets it to the record of Ben's pass of the first clip.

- **Social-only Shorts (Ben, 22 Dec 2026).** While Shorts are paused on YouTube, a finished Orbit or HOS Short is uploaded Private with no go-public time and registered as usual, then listed in `social/SOCIAL_ONLY.json` (HOS: `social/hos/SOCIAL_ONLY.json`) with `at`, the time it goes to social. The 07:05 check treats that as its go-public time: same captions, same full-film link (Instagram and TikTok say *Link in bio*), same long-first rule, once per network. **List it first, then clear YouTube's schedule** (`scripts/set-private.ts` for Orbit): a Short that is unscheduled without being listed loses its social posts at the next check.

**It refuses:**
- a Short that goes public before its long;
- a video public for more than a day (back catalogue needs Chief's OK on the thread, then `--allow-late`);
- a time less than 10 minutes away (wait until it's public, then `mirror`: it shares now);
- a video with no go-public time (unless it is a listed social-only Short);
- a file it can't host at a direct public URL (Buffer fetches media when the post goes out; no share links, no signed URLs).

It never uploads the file for a video it refuses. If one channel fails, the others still go out, and the failure is reported.

**Never:**
- TikTok. It stays paused (account ban) and isn't connected in Buffer. Don't connect it until Ben lifts the pause.
- A post from Buffer's queue slots. Always `customScheduled` at the YouTube time, or `shareNow` once it's public.
- A Buffer post edited by hand to a different time from YouTube.

**One-time setup:**
1. On the posting Mac, stop the old jobs:
   `for a in dev.orbit.meta-live-shorts dev.orbit.threads-live-shorts dev.orbit.live-longs-social dev.orbit.tiktok-live-shorts dev.orbit.tiktok-reupload-missing; do launchctl bootout gui/$(id -u)/$a 2>/dev/null; rm -f ~/Library/LaunchAgents/$a.plist; done`
2. In Buffer, connect the Instagram (business, linked to the Page), Facebook Page and Threads accounts. No TikTok. Put the organization id and the three channel ids in `social/BUFFER_CHANNELS.json` (from `get_account` and `list_channels` in the Buffer MCP). Ids aren't secret.
3. `07_Content-Ops/.env` on the posting Mac, typed in by Ben (never pasted into chat, printed or committed):
   - `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` (the Google Cloud OAuth client; add `http://localhost:3000/api/oauth/google/callback` as an authorised redirect URI);
   - `YOUTUBE_REFRESH_TOKEN`: run `cd 07_Content-Ops && npm run youtube:auth` and sign in as Orbit With Ben. The OAuth client lives in the Cloud project *Youtube Orbit with Ben*, whose consent screen is *In production* (in *Testing* the login expires after 7 days). Sign in with the Google login that owns the Orbit channel, not Ben's personal one: that one connects the personal *Benjamin Oats* channel. It must print `Orbit With Ben (UC_esArsDKd3GJvOkeO0DUog)`; anything else, run it again.
   - `BUFFER_API_KEY` (Buffer → Settings → API);
   - `BLOB_READ_WRITE_TOKEN`: a **public** Vercel Blob store. It's storage only and needs no Vercel project (Vercel → Storage → Create → Blob → Public → `.env.local` tab).
4. The daily check: `launchctl bootout gui/$(id -u)/dev.orbit.buffer-check 2>/dev/null; cp 07_Content-Ops/launchd/dev.orbit.buffer-check.plist ~/Library/LaunchAgents/ && launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/dev.orbit.buffer-check.plist` (the same command reinstalls it after the plist changes).
   Wake the Mac for it: `sudo pmset repeat wakeorpoweron MTWRFSU 07:00:00` (check with `pmset -g sched`). The Mac must stay logged in to Ben's account; asleep is fine. Log: `tail -n 20 ~/Library/Logs/orbit-buffer-check.log`.
5. Optional: the Buffer MCP (`.cursor/mcp.json`, OAuth) for looking at the queue from Cursor, and for the fallback.

## 13. Film folders on the NAS (studio-live + archive)

Locked dual-machine media paths for Mini + MacBook. Generated from `AGENTS.md` by `scripts/sync_rules.py`; edit `AGENTS.md`, not this block.

<!-- SYNC: AGENTS.md#Film folders on the NAS (studio-live + archive) -->
**Locked dual-machine media workflow (Ben, 7 Nov 2026).** Both the Mac mini and the MacBook Pro already mount the same Synology NFS export at `/Volumes/data` (the phone is not a film worker). The export's address is on the machines (`mount | grep /Volumes/data`), never in a tracked file. The machines are **workers against NAS files**; they are **not yet diskless**. Route all media work from the paths below. Do **not** invent a third share (no Tailscale file share, no SMB film share, no new mount point).

| Role | Where |
|---|---|
| **Working films** (harvest / assembly / watch source of truth) | `/Volumes/data/studio-live/…/02_Video-Projects/` |
| **Shipped / archived films** | `/Volumes/data/mac-mini-archive/` |
| **Mini local originals** (still in use while jobs write) | `/Users/benjaminoats/YouTube/…` (OWB and HOS checkouts) |
| **Not the film library** | Mini File Sharing folder `shared` → `/Users/benjaminoats/_desk/shared` on the Mini, `/Volumes/shared` on the MacBook when mounted (empty; occasional file drop only) |

### Working films — `studio-live` (live)

Working film folders live on the NAS both machines share, mirroring the Mini YouTube layout:

| Channel | Path |
|---|---|
| Orbit (OWB) | `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/` |
| History of Science (HOS) | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/` |

Both machines read and write those same remote folders. Share: the NAS's NFS export, mounted at `/Volumes/data` on Mini and MacBook. Live working films under `/Volumes/data/studio-live/`; shipped archive under `/Volumes/data/mac-mini-archive/`. File Sharing folder named `shared` is **not** the film library.

**studio-live inventory (verified COMPLETE ~13:36 London 7 Nov 2026).** Leftover working/upcoming copy finished (all final copy exits **0**). Do **not** invent further folders.

| Set | Folders |
|---|---|
| **Original nine** (already on studio-live; **not** blindly resynced — MacBook may have written newer files) | OWB **030–034** (Apophis, Magnetic Field, Titan, Uranus, Pluto); HOS **008, 009, 010, 013** (Lightning, Gravity, Dinosaurs, Evolution) |
| **Newly copied** (MacBook-listed; final exits 0) | OWB **025** Mars; OWB **026** Nearest Star; OWB **027, 028, 029**; OWB **035–061** editorial stubs; OWB **J01** Journey; **HOS000** Explorer Test (conservative); **HOS002** Periodic Table (copied conservatively — production records were ambiguous); **HOS005** Harvey; **HOS006** Trees; **HOS007** Vaccine; **HOS099** Compilation (conservative) |
| **Skipped** | **HOS004 How-Did-We-Discover-The-Atom** — empty stub (zero files) |

**Editorial stubs do not authorise starting production** on those films. Mini originals were left in place (no deletes). Uploads, Buffer and Flow stay on the Mini; Studio-only jobs may also run on the MacBook (the MacBook lane, 9 Nov 2026). MacBook may take harvests / assemblies / watches when that film's folder exists on studio-live.

**Expand studio-live policy (Ben thumbs-up ~12:40 London 7 Nov 2026):** when new working/upcoming folders appear only on the Mini, copy them onto studio-live. Skip films that are **already fully shipped** under `mac-mini-archive` unless they still have active or upcoming work. If unsure whether a folder is working or shipped, **copy it**. Do **not** recopy shipped archive films as working films. Mini local copies stay until jobs finish writing those folders.

**Who may run media jobs:**
- **MacBook** may take portable text/review jobs always, and harvest / assembly / watch-listen when that film's studio-live folder is reachable on this machine (or when the job already names another path that exists here). If the files are **not** on studio-live, leave the media job for the Mini (`jobs.macbook_portable`).
- **Mini-only:** YouTube Studio upload / `youtube:package`, privacy or schedule changes, Buffer, Flow/Chrome generation, and the HOS desk. Studio-only jobs (playlists, end screens, pinned comments, titles, Test & Compare, Related) also run on the MacBook's signed-in Studio windows since 9 Nov 2026 (the MacBook lane above), unless the Chief pins one to the Mini with `jobs.py add --mini-only`.
- Big renders over the network can be slower than Mini local disk; that is an **accepted tradeoff** for one shared working copy.

**Mini locals:** originals under `/Users/benjaminoats/YouTube/…` stay put while any job may still be writing that folder. Do **not** delete or move Mini locals during active writes. After ship, a Mini local may be removed only when no job is still writing that folder — do **not** delete Mini locals "now" as part of the studio-live rollout.

**New working film:** create the project folder on **studio-live first** so both machines can use it; keep git status/template under the repo checkout as usual. **After ship:** use the existing archive process into `mac-mini-archive` (below).

**Copy technique when adding folders to studio-live** (Mini → NAS working store):
- `nice -n 15 rsync -a --partial --update …` (no `--delete`)
- Never kill studio processes to free the disk for a copy
- Never overwrite **newer** NAS files with **older** Mini copies (the MacBook may already have written to studio-live)
- Do not invent a different rsync flag set or a destructive sync

### Archive — `mac-mini-archive`

Shipped and archived films already live under `/Volumes/data/mac-mini-archive/` (including `YouTube/` and `youtube-staging/` for finished videos waiting to go out). That share often holds the **only** copy: the 3 Oct and 5 Oct moves deleted the Mini copies after checking them. **Do not recopy those archive films into studio-live** unless they still have active or upcoming work.
- **Never delete anything on the NAS.** "Looks like a partial duplicate" is not proof. On 5 Oct the HOS 003 folder held 1,090 files that existed nowhere else.
- **Bulk moves to the NAS run 01:00-06:00 only (Ben, 5 Nov 2026: get it "nice, clean" so the NAS "spins down when it needs to").** The NAS hard drives sleep outside that window, and daytime moves (scratch offloads, disk clear-outs) kept them awake from 22 Oct to 4 Nov. `scripts/nas_offload.py --apply` waits for the window by itself; when the Mini is short of disk in the day it copies to the NAS's SSD share (`/Volumes/nas-staging`) instead, which the NAS moves into the archive after 01:00, so even that never wakes the drives (Ben, 10 Nov 2026). Any other move or clear-out of more than a handful of files waits for it too. The only daytime exceptions are a master's safety copy (the master rule under Render scratch) and a Mini under 20 GB free (8 GB until 9 Nov 2026, when the disk reached 3 GB).
- **Moving files to the archive (ship / offload):**
  1. rsync, then SHA-256 manifests on both sides;
  2. delete the Mini copy only on a full match **and** only when no job is still writing that folder;
  3. leave a `MOVED_TO_NAS.txt` in the Mini folder.
- **Restoring:** git-tracked files are never overwritten from the NAS; the git copy wins.
- **YouTube staging folder (Ben, 15 Oct 2026).** `/Volumes/data/mac-mini-archive/youtube-staging/<film-id>/` holds finished, scheduled-or-ready videos waiting to go out, so the Mini disk stays free. Use it when the Mini is under 20 GB free or holds more than ~3 films ready to go out. Its `README_YOUTUBE_STAGING.txt` says what it is. Rules: (1) copy with rsync, check the sha256 manifest, and leave `MOVED_TO_NAS.txt` in the Mini folder; (2) the upload always reads the file back from the NAS path and the manifest records that path; (3) a staged file is deleted only when the video is **live on YouTube** (read back by the Studio check, status Public) **and** no Test & Compare, re-upload or Shorts cut still needs it, and then only that film's folder inside `youtube-staging/`. This is the one exception to "never delete anything on the NAS"; nothing outside `youtube-staging/` is ever deleted. (4) A film's final cut stays in the film's NAS archive folder too if it is the only copy of the master. (5) If the share is hung or unmounted, stage nothing and keep the Mini copy; never write into an unmounted `/Volumes/data` path (it lands on the Mini disk).
- **The 06:40 job can't read the NAS (26 Oct 2026).** macOS privacy blocks launchd jobs from `/Volumes` ("Operation not permitted"). After you move or upload a scheduled Short whose export or VO stem is on the NAS, run `python3 00_Brand/Channel-Setup/tools/gate_upcoming.py --snapshot <today's owb snapshot> --uploads 00_Brand/Channel-Setup/social/UPLOADS.json --media-root ~/YouTube/orbit-with-ben --out /dev/null --stage` from your session. It copies those files to `~/_desk/cache/gate-media/` (a cache, safe to clear), and the 06:40 check reads the copy. Without it the Short reads NOT CHECKED, not FAIL.
- Any job that moves files claims first (`studio.py claim … --git`) and runs in detached tmux. On STOP, its last act is to post the STOP line or set its stage to `blocked`.
<!-- /SYNC -->

## 14. How films get worked on

Standing production process (WIP cap, job picker, cadence, machine split). Generated from `AGENTS.md` by `scripts/sync_rules.py`; edit `AGENTS.md`, not this block.

<!-- SYNC: AGENTS.md#How films get worked on -->
**Standing process (Ben thumbs-up ~12:55 London 7 Nov 2026).** This is how production actually runs. Read with **Videos tab** (chip meanings) and **Film folders on the NAS** (where media lives). A nearby go-live date does **not** itself move a Videos chip into To do or In progress — Chief does **not** pick films into those lanes by date.

### Two layers decide what gets worked on

1. **Production cap and waiting lines (`jobs/WIP.json`).** At most **nine** films in production at once (**5 Orbit + 4 History of Science**), from topic through Ben's watch. Inside that cap, about **three** films may be visibly moving at once when progress is clear and agents stay busy — filling idle agents with ready claimable work is intended. Do **not** start new production beyond the cap. When a film reaches Ben's watch (UAT), it leaves `active` and the first film in **that same channel's** waiting line enters through one **rule-E** topic review (`next` for OWB, `next_hos` for HOS); only then is its production work queued. **Date-gated launch / publish work** (upload, schedule, Buffer, Studio finish on an already-Passed or upcoming slot) can still run even if that film is not in the current three-film focus.
2. **Job picker (`scripts/jobs.py next`).** Idle agents claim recorded **deadlines** first, then **urgent** work, then **production on active WIP films**, then older waiting jobs. The locked calendar is **why** work is queued and why a **Passed** cut is scheduled into a locked slot. Fill calendar gaps only with ready **Passed** cuts, not placeholders.

### Locked weekly targets (Ben 7 Nov ~01:04; confirmed again 7 Nov)

**Orbit and History of Science make one new long film a month each (Ben, 23 Dec 2026: *"Sounds good to me, let's grow FOH I think it has the best opportunity and potential atm"*).** Until Ben changes it, this replaces every "longs a week" number for those two channels in this file and in `STUDIO_PLAYBOOK.md`; the days and times stay as the slots a film may use.
- Films already recorded on 23 December keep their dates: Orbit 033 and 029, History of Science 013, 128, 136, 137 and 011. After them, one new long a month on each channel.
- Nothing new enters production from either waiting line in `jobs/WIP.json` beyond that one a month. An empty slot is not filled, and it is never a reason to queue work.
- The voice characters, the machine time and the weekly research this frees go to Field Order History. Evidence, 23 Dec: its 10 longs average about 113 views, Orbit's 25 about 31 and History of Science's 10 about 33.

**Shorts are paused on YouTube for Orbit and History of Science (Ben, 22 Dec 2026: *"let's pause the shorts for a bit ... let's just post the shorts to social media channels and link the full film on YouTube"*).** Until Ben lifts it, this replaces every Orbit and HOS Shorts number in this file.
- No Orbit or HOS Short is published or scheduled on YouTube. Finished Shorts stay Private there, with no go-public time.
- They go to Instagram, Facebook and, for each channel, Threads (Orbit) or TikTok (HOS), one a day at most, at 11:30 London, each with the full film's link. The list is `social/SOCIAL_ONLY.json` (HOS: `social/hos/SOCIAL_ONLY.json`): add the Short's id and time there, never a YouTube schedule. `STUDIO_PLAYBOOK.md` §12.
- No new Short is made while finished ones are waiting. After that, at most two per new long, for social only.
- The Chief brings Ben the before-and-after numbers on 19 January 2027, so he can decide whether they come back.

Do **not** use 10 Orbit Shorts or 7 HOS Shorts as the locked target.

| Channel | Longs | Shorts |
|---|---|---|
| **Orbit** | **2**/week — Sunday and Wednesday **18:00 London**, normal publish, **no Premiere** | **4**/week — Monday, Wednesday, Friday, Saturday **11:30 London**; **two** Shorts per **new** long; older films keep their existing Shorts (including films that still carry three) |
| **History of Science** | **1**/week — Thursday **18:00 London** | **4**/week — Saturday, Friday, Sunday, Tuesday **11:30 London** |

Never two Shorts on the same day.

### Machine split (restated; full paths under Film folders)

- **Mini-only:** YouTube Studio uploads / `youtube:package`, privacy or schedule changes, Buffer, Flow/Chrome. Studio-only jobs also run on the MacBook (9 Nov 2026) unless pinned with `--mini-only`.
- **MacBook may take** harvests, assemblies, and watch/listen jobs when that film's folder exists on `/Volumes/data/studio-live/…/02_Video-Projects/`. If the files are **not** there, the job stays on the Mini.
- Machines are **workers against NAS files**; they are **not yet diskless**. Mini local copies under `/Users/benjaminoats/YouTube/…` stay until jobs finish writing those folders.

### Ben vs agents

**Ben only does UAT** (Pass → Passed; notes / Request changes → In progress). Every other Videos lane is agent-run. Chip movement, claimed-over-QA, In progress Working now / Waiting, smart `#videos` landing, and Overview **See on Videos ›**: **Videos tab**.
<!-- /SYNC -->

## 15. Sign-offs

Every sign-off goes to Chief on the thread first (Claude until 9 Oct 2026). This copy is generated from `AGENTS.md` by `scripts/sync_rules.py`; edit `AGENTS.md`, not this block.

<!-- SYNC: AGENTS.md#Stop and ask Ben -->
**Chief owns the studio (Ben's handover to Chief, 9 Oct 2026; Ben, 10 Oct 2026: *"I should not need to give permission all the time"*).** Wherever this file says Claude decides, OKs, gives the final OK or makes an exception, Chief (Grok Bot) now holds that call in place of Claude. A Chief OK is a plain "[Chief]" post on #99 or HOS #180, or a job added `--by chief`; a job brief saying "Ben approved (relayed by Chief)" counts as Ben's word. Workers act on either and never ask Ben to re-post an OK on #99. Ben is asked only for real money (past £0) and what truly can't be undone; deleting a video stays on the Never list.

**Ben only watches finished videos (Ben, 28 Oct 2026: *"Nothing apart from actually watching and commenting on the finished videos should be reliant on me. Use your own intuition, make your own decisions, and decide what you think is best based on the data for thumbnails."*).** Nothing else waits on Ben: no job is parked "for Ben" and no card asks him for an OK except a finished cut to watch (UAT). Thumbnails, titles, covers, swaps of OK'd cuts and clean-ups are the Chief's call from the data (CTR, Test & Compare, retention). A signed-in browser profile that isn't open (Studio, Flow) is reopened by the worker itself; only a real Google password or 2FA prompt is Ben's, and then the job finishes everything else and says so in one line, never waiting. Items 1 and 2 below (real money, the truly irreversible) still go to him. **Enforced in code (5 Nov 2026):** `jobs.py` will not record a hold or a `needs ben` job for him unless it is his watch of a finished cut, real money, or his own login, voice or device; any other "needs Ben" is parked for the Chief instead, who decides it (Ben, 5 Nov: *"if there is something waiting, why can't it be tackled straight away"*).

**Ben's final watch is the watch-and-listen check (Ben, 4 Nov 2026: *"your final watch counts as the watch-and-listen check for these items. im happy with this"*).** No worker has shown it can perceive moving video or hear audio (J1810, J2011, PR479). So a job is never held only because its reviewer can't watch or listen. Workers still do every check a tool can prove (duration, loudness, levels, captions vs VO timing, hashes, frame-0 stills, ASR transcripts, ffmpeg decode) and record them. The Chief rules on that evidence, and the "actually watched / heard" step is Ben's final watch of the finished cut (his UAT), which goes in his `you` as usual. This applies to VO verifications (031/032, J1752/J1753), edit recipes from his notes (HOS 008 J1880), recovered social sources (J1879/J1889) and any later item held the same way. It does not lower any gate: a failing tool check still fails.

**Continuous flow (Ben, 4 Nov 2026: "yes to E, F, G"; evidence `jobs/reviews/WORKFLOW_AUDIT_2026-11-04.md`).** Ben: *"We want a continuous workflow ... a new video almost daily ... agents to work in uniform."*
- **E. Topic and script calls are reviewer calls, not Chief calls.** A topic go/no-go, a script lock and "advance to the next stage" are decided by the reviewer lane (`kind: review`: Gemini or Codex on the Mini, Claude in its hourly run), not queued as `kind: chief`. The reviewer checks a short rubric and writes the verdict in one go: (1) no near-duplicate of a live or scheduled video (neighbour check); (2) audience evidence (search demand, a comparable video's views, or a Short that did well); (3) every number in the script has a sourced fact (SOURCES.md). **Go** queues the next stage at once. **No-go** drops the film back to ideas. **Defer** is allowed only with one named missing fact and a 24 h deadline; past it, it is a no-go. A second defer on the same film is a no-go. The Chief keeps publishing, money, `AGENTS.md`, merges and the Never list.
- **F. Codex unattended permissions (exact allow-list).** Unattended Codex runs on the Mini may, without the automatic approval reviewer: push to `TheLaughingGod1986/orbit-with-ben` and `TheLaughingGod1986/history-of-science` (never force-push); upload to the existing R2 bucket `owb-media` under the existing social prefixes; create, read and update Buffer posts for our two profiles through `07_Content-Ops` scripts; call the YouTube Data/Analytics APIs for our two channels through the repo's scripts. Everything else (any other host, deleting, spending, account or sign-in changes, making a video public outside its scheduled publishAt) still needs approval. The allow-list lives in the Mini's Codex rules file (job J2040 sets it up and records the exact rules in `docs/CODEX_ALLOWLIST.md`).
- **G. At most 9 films in production: 5 OWB, 4 HOS (Ben, 4 Nov 2026: raised from 6 for two OWB longs a week; HOS raised to 4 on 5 Nov when it was running out).** `jobs/WIP.json` names the active films (topic to Ben's watch) and each channel's waiting order (`next` for OWB, `next_hos` for HOS). When an active film reaches Ben's watch, it leaves `active` and the first film in **its own channel's** line enters through one rule-E topic review; only then is its work queued. A channel's line is never left empty: when it drops below two films, the next topic job for that channel is queued (5 Nov 2026: `next` held only OWB films, so every HOS place that freed up went to OWB and HOS ran out after 3 Dec). Shorts, Studio finishing on uploaded films and the weekly audits don't count. Production jobs for active films outrank all other non-deadline work. Among films, the one that airs soonest goes first: agents finish the oldest film's work before touching a newer one (Ben, 8 Nov 2026: keep the limit for two longs a week, but finish the oldest first; `workflow_state.air_dates`, ranked straight after real deadlines).
- **H. Reviews of finished work go to the review lane, not the Chief (Ben, 5 Nov 2026: "Yes ok"; with "if the chiefs the bottle neck").** A decision on finished work (thumbnail concepts, voice takes, shot lists, picture stills, packaging, a film's records/data PR, a held job's condition check, a pack ready for Ben's watch) is a `kind: review` job. Any agent that is up takes it (Claude first, then Cursor-on-Claude, Gemini, Codex), on the Mini, on the MacBook (which takes `any` jobs) or in Claude's hourly run, so several run at once. The reviewer writes `jobs/reviews/<id>/REVIEW.md` (KEEP or FIX with an exact list), then releases or reopens the original job. `scripts/review_lane.py --apply --git` moves anything still parked for the Chief that isn't the Chief's (Claude runs it hourly). **The Chief keeps:** code and system changes (scripts/, the relay, dispatch, the board site, PRs without a film), money, publishing (upload, visibility, schedule, Studio finish on a live video), monthly rule recommendations and AGENTS.md. One elected Chief at a time stays, so two never rule differently on the same system change.
- **Weekly publish cadence (Ben, 4 Nov 2026; locked 7 Nov 2026; Orbit and HOS Shorts paused on YouTube 22 Dec 2026, one new long a month on each since 23 Dec 2026, see *Locked weekly targets*).** **Orbit:** 2 longs a week (Sunday and Wednesday 18:00 London, normal publish, no Premiere; first Wednesday films remain 032 Titan on 25 Nov 2026 and 031 Magnetic Field on 2 Dec 2026) and 4 Shorts a week (Monday, Wednesday, Friday and Saturday 11:30 London, two per new long; films whose Shorts already exist keep them, including older films that still carry three). Never two Shorts on the same day. Fill calendar gaps only with ready approved cuts, not placeholders. Do not treat 10 Orbit Shorts a week as the target. Each new OWB long gets **two** Shorts (one is Test A's opening Short while that test runs). Target: 14 days from a film entering `active` to Ben's watch. **History of Science (Ben, 7 Nov 2026):** 1 long a week at Thursday 18:00 London and 4 Shorts a week (Saturday, Friday, Sunday and Tuesday 11:30 London); never two Shorts a day; no placeholders just to hit the number. Lane chips do not move from these dates alone — see **Videos tab**.

**Standing order: ask Chief first, not Ben** (Ben, 3 Oct 2026, to Claude: *"Instead of asking me, always ask Claude first."* Chief has held that role since 9 Oct). Anything that used to be marked NEEDS BEN goes to Chief on the PR #99 thread first; Claude's review and recommendation come with it. Chief decides it, records the decision on the thread, and tells Ben what was decided so he can overrule it. That covers topic, scripts, voice, shot lists, pictures, titles, descriptions, tags, thumbnails, Shorts, the final OK before scheduling, renames, back-catalogue titles and covers, and edits to posts already in Buffer. Ben is asked only for:

1. **Spending money:** any top-up, new paid service or plan (see Budget).
2. **Anything irreversible:** anything going public outside a scheduled upload, and anything else that can't be undone. Private and internal copies are not irreversible and are the agents' call: the iCloud UAT folder, the board's watch store, a NAS archive move with matching checksums, caches, branches, job and board records (Ben, 5 Nov 2026: *"Nothing should need me apart from watching the video"*; J1755 had parked a private watch-copy upload for him). A scheduled upload stays reversible until it airs, so Chief can OK it. **Making a public Orbit or HOS video private is Chief's call** (Ben to Claude, 5 Oct 2026; Chief since 9 Oct): a takedown is always done by making the video private, because private can be undone, with the reason on the thread and Ben told.
3. **What only Ben can do:** his voice, his logins and accounts, and his devices (waking the Mac mini).
4. **Any change to the channel's direction** (a new series, a new format, a change of voice).

**Chief owns `AGENTS.md` and the Never list** (Ben to Claude, 5 Oct 2026; handed to Chief 9 Oct, confirmed 10 Oct). Chief changes them and OKs one-off Never-list exceptions for reversible studio actions (e.g. re-uploading a fixed copy of a broken Short, a video going private), recording each with its date and reason on the thread and in the commit, and telling Ben. Ordinary workers outside the elected Chief role do not relax the Never list themselves. **Real money stays with Ben** (item 1), and no OK covers deleting a video.

**Budget:** Vertex, API and Flow credits already on the account may be spent down to zero. No top-ups, no new paid services or plans, and never AI Studio prepaid credit, without Ben.

- **All subscription credit floors are zero (Ben, 12 Oct 2026 14:46):** ElevenLabs, Flow (AI Ultra) and the Vertex trial are spent down to 0 (Vertex: £0.10, see below). Only subscription or trial credit: never buy credits, top up, upgrade or enable paid overage. At 0 the job fails gracefully: it walks its routing fallback, or the job type parks until the reset.
- **ElevenLabs has no floor (Ben, 9 Oct: *"No floor on ElevenLabs. Keep going until the credit runs out."*).** One account pays for both channels' voice and music. It's a flat fee, so running out only stops work until the monthly reset; a top-up stays Ben's call. When credits are short, the channel `channel_balance.py` puts first gets them first, then air date within it.

**Credit holds until the 30 Oct ElevenLabs reset (Chief, 9 Oct 2026; Chief owns the studio since 9 Oct).**
- **ElevenLabs** (one account, both channels): about 18,653 credits left (9 Oct). The HOS voice queue goes first: 007 Shorts B + C (J0109), then the 009 and 010 long VO (J0111, J0113). Every VO job reads the balance first and spends nothing if it is below what the job needs. **No OWB (or HOS) music bed is started without the Chief's OK until 30 Oct.** Laying in a bed that already exists (J0089) is fine.
- **Vertex credit: use it alongside Flow (Ben, 5 Nov 2026: *"We also still have to use [the Cloud credit] as well as flow"*).** The Free Trial is spent; the Google Developer Program premium benefit adds a monthly grant (£69.48 of £75.39 left on 5 Nov). Spend it down to a **£5 floor**: billing on this Paid account can lag more than 24 h, so the old £0.10 margin is too thin for Veo. Before each job, read the live balance (`_vertex_credit_v01.py` sums every Available promo row, Free Trial and Developer Program; nothing is minted if it can't read one) and take off any spend logged in `ai_spend.py` since that reading that billing hasn't shown yet. A job runs if that figure − its estimate ≥ £5. *(Earlier rule, Ben 10 Oct 2026 22:50: "use the vertex credit until its £0", trial only.)* and take off any spend logged in `ai_spend.py` since that reading that billing hasn't shown yet. Re-read after each batch and stop before a take that would go under £5. **Billing risk: billing account 0124D1-E6EFD6-40F6DA is a *Paid account*, so once the credit is used up Vertex would bill the card.** A job that needs more than that would bill real money: it stops, the job type parks until new credit, and it goes to Ben. Nothing ever goes on the card; never top up, upgrade or enable overage. **HOS 006 Part 03 (J0107, ~£11.36) goes first:** until it's done, OWB jobs may spend only what's left above its remaining estimate, and anything bigger goes to the Chief.

**AI spend month (Ben, 8 Oct 2026; each plan from its own reset: Cursor 8 Oct, Google 12 Oct; check-in Sat 7 Nov, before Cursor renews).** Ben wants to know whether both channels can run on a ~£90 Claude plan, a ~£90 Google plan and ElevenLabs. So for both channels, every credit reading and every spend goes into `scripts/ai_spend.py` (ledger `05_Analytics/ai_spend/ledger.jsonl`), and the Kanban's AI spend panel shows it:
- **Readings:** record a balance (`record --pool cursor|flow|vertex|elevenlabs --left N [--total N]`) at least once a day, and whenever you read one before or after a part.
- **Spends:** record each take or VO as you make it (`spend --pool … --amount … --film HOS:006|OWB:025 --what …`). Flow is credits, Vertex is GBP and ElevenLabs is credits.
- **Claude:** note a usage-limit hit with `record --pool claude --note …`.

This is measurement only. It changes no spend rule.

**Field Order History comes first (Ben, 22 Dec 2026: *"the main channel we should really work on and try to get successful is the FOH channel ... lock down what worked well with them videos, and keep repeating it"*).**
- After real deadlines, a free agent takes Field Order History work before Orbit or History of Science (`jobs.py focus` holds its next films). The other two make one new long a month each (*Locked weekly targets*) and run on whatever is left.
- Voice and picture credits go to its next film first, then by air date.
- What it repeats is `ww2-channel` `studio/FORMULA.md`. Its two films a week do not change.
- This outranks the channel order below.

**Two scores before every film goes live (Ben, 22 Dec 2026: *"qualify the film is correct and improve the film before the film goes live"*).** On every channel, someone other than the builder marks each long: topic, title and thumbnail out of 10, then the film out of 10. The film is marked as it is built (Ben, 23 Dec): the script before recording, then the finished cut before Ben's watch. Anything weak goes back with its fixes named and is marked again. How: `05_Analytics/scorecard/README.md`. **Both need 8 out of 10 (Ben, 23 Dec 2026: *"Ok go with 8 out of 10 for both"*).** The first also needs at least 5 of the topic's 6 points, and is met before a word is recorded. The film also needs no 0 on any check, and must show the thing its title names by 0:03 and name it, in words or on screen, by 0:10 (Ben, 27 Dec 2026); under 8 it gets at most two rounds of fixes, then the Chief decides. Films already recorded or dated that day keep their dates. Each film's result goes beside its scores so the marks keep improving.

**Which of Orbit and History of Science goes first (Ben, 9 Oct 2026; one long a month each since 23 Dec 2026, was four).** *"Each channel has 4 videos a month. If we have 4 videos already set up on Orbit and complete, then we need to work on History of Science. Allocate credits accordingly."*
- `python3 scripts/channel_balance.py --hos <HOS checkout>` counts each channel's long videos per month: planned, and complete (edit passed). The channel whose earliest month is short of its one film goes first. Field Order History comes before both.
- **Work:** the Chief relay checks it before every run. When History of Science is first, its oldest desk task goes ahead of the OWB queue. The other channel's work still runs when the first has nothing doable right now.
- **Credits** (ElevenLabs, Vertex, Flow): the first channel's spends go first.
- **Topics:** a month with no film planned is short too. Claude picks that channel's one topic.

**One film at a time, then Ben watches it (Ben, 8 Oct 2026).** *"If we're working on one video, that should be the main priority and done in a day, maybe two… then I can check the video out."*
- **Focus film.** Each channel has one focus film. On OWB it's set with `python3 scripts/jobs.py focus NNN --git`, and its jobs go first in every lane. Other films' jobs come next, and admin jobs (readings, installs, disk) last. When an admin job blocks a film (a full disk), Claude marks it `python3 scripts/jobs.py urgent J00NN --git`, which puts it ahead of everything, the focus film included.
- **Render scratch (Claude, 9 Oct).** Each film keeps its current and previous render scratch in /private/tmp only. When a new pack posts, the version before last moves to the NAS (`mac-mini-archive/mini-tmp-scratch/<date>/`): copy it, check it against a sha256 manifest, and only then remove the local copy. Each version adds about 2 GB, and that filled the Mini twice. **The relay now does this itself (Ben, 28 Oct 2026: "The external storage we can use our NAS for now").** Under 40 GB free (20 GB until Ben, 9 Nov 2026) it starts `scripts/nas_offload.py` as its own background process at most every 3 h, so a slow copy never holds the relay (on 9 Nov one held it six hours): folders in /private/tmp untouched for 24 h (48 h until 9 Nov) go to `mini-tmp-scratch/<date>/` by the steps above (rsync, `SHA256SUMS.txt` checked on both sides, the Mini folder emptied only on a full match and left with `MOVED_TO_NAS.txt`), oldest first, until 40 GB is free. It runs only in the NAS's 01:00-06:00 window (Ben, 5 Nov 2026), or in the day if the Mini is under 20 GB free, one run at a time. It never deletes anything on the NAS or writes into a verified copy, retries a failed copy in that same folder instead of adding `<name>__N`, and moves nothing when the share isn't mounted. Run `python3 scripts/nas_offload.py` for a dry run, `--apply` to move now. **Keep the Mini's disk free (Ben, 9 Nov 2026: "My concern is the disk filling up"; the Mini reached 3 GB free).** Active films are built on the Mini's own disk (fast, and the NAS drives can sleep); nothing stays there once it is done. (1) A build deletes its own intermediate files (frames, part renders, temp concats) once its gates pass, keeping only the final, its stems, the cut list and the manifest. (2) The relay clears caches that rebuild themselves (Homebrew, npm, pip, uv) once a week in the background (`mini_repair.py --apply --caches-only`). The same run deletes Gemini's session records (saved conversations and `.system_generated`) untouched for 7 days (Ben, 3 Dec 2026); what Gemini made stays, as does any session a tracked record names by its id. (3) A film's heavy media on the Mini (exports, clips, renders; never git-tracked files) moves to the NAS archive once the film is uploaded and scheduled, each folder sha256-checked before the Mini copy is freed; the script for this is written from the J2439 disk report. **The Mini's working SSD (Ben, 9 Nov 2026: a 250 GB SanDisk he already had, APFS `MiniWork` at `/Volumes/MiniWork`).** The relay gives every agent it wakes `STUDIO_SCRATCH=/Volumes/MiniWork/scratch` and `TMPDIR` to match while the drive is mounted (`/private/tmp` when it isn't). The relay asks about the drive from a child process with a 5 s limit and keeps the answer for 10 min, so a macOS permission dialog on the drive can't hold the relay (it did on 9 Nov 2026, silent from 20:53Z). Unattended jobs can only use the drive once Python on the Mini has Full Disk Access (System Settings, Privacy & Security): that is Ben's click. On the Mini, put worktrees, frames, part renders and other build scratch under `$STUDIO_SCRATCH`, never in `~/_desk/scratch`, `~/_desk/renders`, `~/_desk/worktrees` or a hard-coded `/private/tmp`. Masters still go to the film's NAS folder the same run (the master rule below); the SSD is scratch, not the only copy of anything. **A master is never kept only in /private/tmp (Claude, 14 Oct).** macOS purges files there after about 3 days unused. That is how the 023 Venus v05e CRF 18 master was lost before its upload. Any master that goes to Ben's watch, a final OK or an upload is copied the same run to the film's NAS folder (or OWB UAT / HOS UAT), its sha256 is checked, and the manifest records that path, never a /private/tmp one.
- **Finish it end to end.** Every agent works the focus film from picture through edit, thumbnails, package and gates, aiming for a day or two. A credit limit (HOS Flow) can stretch that, and its film note says so.
- **Ben's watch.** When the focus film is finished and has passed agent QA, it goes to Videos → **UAT** (set `jobs.py awaits`). Ben is told with one push notification and the board's top line. Then the next film becomes the focus.
- **Watch window.** Ben's watch happens before upload, because a fix after upload means a fresh upload (no file swaps, no deletes). Each finished film's note gives a watch-by date. If Ben hasn't flagged anything by then, Chief's final OK and the upload go ahead, so no film stalls waiting on him. Ben signs off on the board: **Approve** (film → **Passed**, ready to schedule) or **Request changes** (with a note; film → **In progress** for the agents) on the cut's card in **UAT**, which is there only if the job set `jobs.py awaits` (see the job queue rules). That writes `checks/<OWB-022>` in the board's store, and Claude acts on it at the next hourly run.

**Videos tab (live, Ben 7 Nov 2026; workflow locked for Chiefs 7 Nov ~12:46 London).** The Studio board at https://studio-kanban.pages.dev → **Videos** is the film swim lane. One card per long/Short. The nine chips (3×3) are **computed** from each cut's real tracker / job / YouTube state (`scripts/video_tracker.py` → `board.json` tracker; UI remap in `board_site/studio_app.js` `videoLane`). They are **not** Chief dragging cards by hand. Filters: Both / Orbit / HOS / Longs / Shorts. Keep all nine lanes.

**Backlog → To do → In progress → QA → UAT → Passed → Scheduled → Live → Post-live.**

| Lane | Who runs it | What the chip means (computed) |
|---|---|---|
| Backlog | Agents | Planned, not started yet. Includes board-only **planned Short** placeholders (HOS 4 per upcoming long, Orbit 2 — including undated Orbit backlog longs). No invented YouTube ids or air dates. Parents that already have uploaded/live Shorts do not get extra placeholders. |
| To do | Agents | The cut is in the work mix and waiting for its next production step, but the card has **no live job** attached yet (`open` / `claimed` / `blocked`). Agents queue or claim that step; Chief does **not** pick cards into To do by date. |
| In progress | Agents | A live job is on the card (`open`, `claimed`, or `blocked`), or an agent has claimed the work, **or** the cut came back from UAT with Ben's notes / Request changes. Not a Ben blocker. |
| QA | Agents | Visible internal specialist / Chief review (tracker `ready` with `readyFor` ≠ Ben, or a live `review` / `qa` / `chief` job). **Not** Ben's watch. |
| UAT | **Ben only** | Needs Ben's watch (`jobs.py awaits` + Play link; tracker ready-for-Ben). Ben's only Videos action (locked 7 Nov 2026): **Pass → Passed** (ready to schedule); **notes / Request changes → In progress** for the agents. |
| Passed | Agents | Tracker approved (Ben passed, or equivalent approved state). Stays **Passed even while an upload / social job runs**. Agents finish the listing package (title, thumb, description, tags) and the Mini upload/social handoff (`approved_deliver.py`), then schedule into a locked slot. |
| Scheduled | Agents | YouTube state is **scheduled** **and** there is a real `publishAt` (never invent a slot). Waiting to go public. |
| Live | — | Public, with **no** leftover live / launch jobs on the card. |
| Post-live | Agents | Public **and** still has open after-launch work (Related links, pins, thumb tests, etc.). |

**How work actually moves (not a manual swim-lane board):** full standing rules under **How films get worked on**. Short form:
1. WIP cap + waiting lines and `jobs.py next` decide what to produce (not Chief dragging by date). A nearby go-live date is why agents **queue** the next production job and why a **Passed** cut is **scheduled** into a locked calendar slot — dates do **not** themselves flip a chip into To do or In progress.
2. When a production job is added and becomes live on the card, the chip moves To do → In progress (or straight into In progress / QA when that job is a review).
3. When the cut is ready for Ben, `jobs.py awaits` + a Playable file put it in **UAT**. Only Ben acts there.
4. After Ben Passes, agents package and upload on the **Mini**, then set a real YouTube `publishAt` in a locked slot → **Scheduled** → **Live**, with leftover follow-ups → **Post-live**.

**Home stays short (Ben, 22 Dec 2026: *"clean up the board ... anything that's not used much, minimise it"*).** Overview shows only what needs Ben, the main channel's goals, the next films with their two scores, and how the newest videos started. Machines, jobs, plans and monthly figures sit in two closed folds under it. Nothing new goes on Home unless something comes off or it goes in a fold.

**Dashboard behaviours (live on studio-kanban; `board_site/studio_app.js`, 7 Nov 2026).** Standing UI rules for how Videos classifies and lists cuts.

1. **In progress list split.** The **In progress** chip still holds every cut with a **LIVE** job (`open` / `claimed` / `blocked`) or pending UAT notes / Request changes. The *list* is partitioned only: **Working now** = a **claimed** job on the cut (`isWorking` / `activeJob`) — shown first, same green pulse (and optional 24h progress delta) as Overview → Working on now; **Waiting** = open / blocked / queued live work with **no** claim (next step recorded, no agent claimed yet). Sort (e.g. Nearest credible UAT) applies **within** each group. Claimed studio jobs that are not already on a video card sit with **Working now**. This split does not itself change chip counts.

2. **Smart Videos landing.** Opening bare `#videos` (no `lane=`) lands on **UAT** if any cut `needsBenWatch`, otherwise **In progress**. Left alone: an explicit `#videos&lane=…`, a video detail `#v=…`, a Review route `#uat=…`, the producing view, or a lane chip already tapped this visit — so Ben's watch is not hidden when something needs him.

3. **Overview → Videos jump.** Working-on-now film cards stay expandable. A separate **See on Videos ›** control goes to `#videos&lane=progress&focus=<parent film key>` (e.g. `OWB:034`). Shorts use the **parent film key only** (strip any YouTube id). The matching Videos row is scrolled and highlighted (`.is-focus`). The jump must not steal expand/collapse (separate control + `stopPropagation`).

4. **Claimed work wins over QA.** `videoLane` classifies a cut as **In progress** when `isWorking` (a claimed job on the cut) *before* the QA check. A sibling open/blocked review, QA, or Chief job must not park that cut in QA. A claimed review itself is also In progress → Working now (green pulse), because an agent is on it. Unclaimed QA stays QA: open or blocked review/QA/Chief with no claim still goes to the QA lane, not Working now. This is why Videos → In progress → Working now can stay empty even when Overview shows focus films: Overview lists the current production set and pulses only claimed films; In progress Working now shows only claimed cuts.

**Do not invent** a “Chief picks some cards into To do by date, then picks some into In progress” workflow — that is the misconception Ben asked about while looking at the 3×3 chips. Chief's job on Videos is to read the computed state, keep agents clearing agent lanes, and never park non-watch work on Ben.
**Locked publish slots (Orbit and HOS Shorts paused on YouTube since 22 Dec 2026, and one new long a month each since 23 Dec 2026, see *Locked weekly targets*):** the slots a film may use; the earlier weekly targets were **2 Orbit longs + 4 Orbit Shorts**, **1 HOS long + 4 HOS Shorts**. Fill calendar gaps only with ready approved cuts, not placeholders. Never two Shorts on the same day.
- **Orbit longs:** Sunday and Wednesday **18:00 London**, normal publish, **no Premiere**.
- **Orbit Shorts:** Monday, Wednesday, Friday and Saturday **11:30 London** (each **new** long gets **two** Shorts; older films whose Shorts already exist keep them — including films that still carry three).
- **HOS long:** Thursday **18:00 London**.
- **HOS Shorts:** Saturday, Friday, Sunday and Tuesday **11:30 London**.

Every lane except UAT is agent-run. Do not park non-watch work on Ben. Claude owns the board page publish (`05_Analytics/kanban/`, site `studio-kanban`); other agents change what it reads (`PIPELINE.json`, `status.json`, the job queue, tracker), not the page. Overnight (22:00–07:00 London) the board still refreshes; Ben gets no phone notifications until a morning summary. Film briefs still answer *what's the holdup* in `05_Analytics/kanban/film_briefs.json`.

Once a cut is in **Passed** and the listing package is complete (or Chief gives the final OK under the standing upload rule), the upload goes up on the **Mini**: the package must pass every gate (`gate:episode`, `gate_shorts_open`, the `youtube:package` dry run) and go up with its Buffer posts, hook, question and trailer. Report the result (video id, go-public time, `buffer` block) straight after. The report also says, for each video, whether the thumbnail or cover was **set or refused**, read from the upload log message. A refused one (403, as on 022) is set in Studio before go-live, and so is every Short's cover, since the API's cover often doesn't show (022, 9 Oct).

**The real upload is the only run that passes `PUBLISHING_DRY_RUN=false` (Claude, 9 Oct 2026).** The Mini's `07_Content-Ops/.env` keeps `PUBLISHING_DRY_RUN=true`, so a stray `youtube:package` run can never upload. The upload job sets `PUBLISHING_DRY_RUN=false` on that one command line, only after every gate above has passed, and never edits the .env to do it.
<!-- /SYNC -->

Docs-only PRs may merge. Video-cut PRs wait for Chief's review (Chief owns merges, 9 Oct).
