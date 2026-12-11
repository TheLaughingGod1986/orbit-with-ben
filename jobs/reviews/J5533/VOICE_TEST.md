# J5533 Voice Test Report

**Date:** 2026-12-11 (UTC)  
**Worker:** `gemini`  
**Voice & Model (locked):** `Ben Orbit Narrator` (`kDch6ACCIpqgQ0NsU9kk`, Instant Voice Clone) on `eleven_v3` via ElevenLabs API only, one take at a time under `desk-lock elevenlabs`.

## 1. Live Account Balance, Spend & Open HOS VO Reserve

- **Before J5533 (live `/v1/user/subscription`):** Creator plan, `65,724 / 128,179` used (`62,455` remaining), `can_extend_character_limit: false`, £0 overage, resets `2026-12-30T01:01:43Z`.
- **Budget cap:** max `8,000` characters (`--floor 54455` enforced on every call).
- **Actual J5533 spend:**
  - Raw input characters across 9 new takes: **`6,230` characters** (0 retakes needed; 0 dropped/changed words).
  - Billed ElevenLabs TTS credits (`character-cost` header & `/v1/history` delta): **`2,740` credits** (`eleven_v3` `character_cost_multiplier: 0.5` + tag pricing).
  - Total live account delta including 9 Scribe v2 checks: `65,724 -> 68,601` (**`+2,877` credits**).
- **After J5533 (live `/v1/user/subscription`):** **`59,578` credits remaining**.
- **Open HOS VO reserve kept (measured directly from locked scripts):**
  - `J3670` (`HOS:128` Edison vs Tesla v03): `9,030` spoken chars (1,370 words, 6 chapters)
  - `J3678` (`HOS:136` Trinity Test v02): `7,734` spoken chars (1,240 words, 5 chapters)
  - `J3739` (`HOS:137` Accidental Inventions v02 long + S01/S02 Shorts): `7,888` long chars + `~600` Shorts chars (2 × 42 words) = `~8,488` chars
  - **Total open HOS VO estimate:** **`~25,252` raw characters**.
  - **Remaining headroom:** `59,578` credits remaining — **>2.3×** the full raw character estimate of all three open HOS voice-overs.

## 2. ElevenLabs `eleven_v3` API Settings Behaviour (Sent vs Applied)

Inspected via `GET /v1/models` and `GET /v1/history/{history_item_id}`:

- `/v1/models` for `eleven_v3` reports `can_use_style: false`, `can_use_speaker_boost: false`, `character_cost_multiplier: 0.5`.
- `eleven_v3` uses three discrete TTD stability modes: **`0.0` (Creative / most expressive)**, **`0.5` (Natural)**, and **`1.0` (Robust)**.
- Existing production takes sent `stability: 0.34, similarity_boost: 0.78, style: 0.42, speed: 1.04, use_speaker_boost: true`; `/v1/history` recorded **`{"stability": 0.5}`** (snapping `0.34 -> 0.5`).
- In this test:
  - **Storyteller (`storyteller`)** sent `stability: 0.0, similarity_boost: 0.78, style: 0.55, speed: 1.00, use_speaker_boost: true` + inline v3 audio tags (<=1 per sentence from `[curious]`, `[thoughtful]`, `[quietly]`, `[warmly]`, `[serious]`, `[short pause]`). API `/v1/history` recorded **`{"stability": 0.0}`**.
  - **Natural (`natural`)** sent `stability: 0.5, similarity_boost: 0.78, style: 0.30, speed: 0.98, use_speaker_boost: true` (no tags). API `/v1/history` recorded **`{"stability": 0.5}`**.
  - **Warm and slower (`warm_slower`)** sent `stability: 0.5, similarity_boost: 0.78, style: 0.30, speed: 0.95, use_speaker_boost: true` (no tags). API `/v1/history` recorded **`{"stability": 0.5}`**.
- **Empirical pacing observation:** Although `/v1/history` stores only `stability` on `eleven_v3` (and omits `speed`, `style`, `similarity_boost`, `use_speaker_boost`), `warm_slower` (`speed: 0.95`) ran consistently longer than `natural` (`speed: 0.98`) on all three channels: FOH `48.96 s` vs `46.16 s` (+6.1%), OWB `50.88 s` vs `45.12 s` (+12.8%), HOS `50.16 s` vs `47.28 s` (+6.1%). `eleven_v3` also exhibits take-to-take prosody variation, so Ben's blind listening pick is the decisive check.

## 3. Excerpts Selected (Verbatim, Zero Word Changes)

| Channel | Source Film | Locked Script | Script SHA-256 (prefix) | Excerpt | Plain Words / Chars | Tagged Chars | Control Stem Cut |
|---|---|---|---|---|---:|---:|---|
| FOH | WW2:006 De Havilland Mosquito | `mosquito_plywood_bomber_script_master_v01.md` | `bfb85fdb3e6b` | Opening 2 paragraphs (5 sentences), `0.00-48.20 s` | 105 w / 648 c | 705 c | 0 credits |
| OWB | OWB:064 Every Planet Explained | `every_planet_explained_script_master_v04.md` | `556f3c8df68e` | Mercury opening 2 paragraphs (4 sentences), `0.00-49.70 s` | 103 w / 654 c | 696 c | 0 credits |
| HOS | HOS:011 Surgery Before Anaesthesia (most recent recorded HOS long, 6 Nov 2026) | `surgery_script_master_v02.md` | `f304d0e83814` | Opening 4 paragraphs (10 sentences), `0.00-47.55 s` | 138 w / 712 c | 801 c | 0 credits |

## 4. Per-Take Results (Settings Sent & Applied, Credits, Scribe, Loudness, Hashes)

| Channel | Variant | History ID | Sent (`stab/style/spd`) | API Applied | Chars / Billed | Dur (s) | Raw LUFS | Norm LUFS / TP | Scribe Match (Spoken Accuracy) | Audio SHA-256 (prefix) |
|---|---|---|---|---|---:|---:|---:|---|---|---|
| FOH | `control` | *(existing stem)* | `0.34 / 0.42 / 1.04` | `{'stability': 0.5}` (historical) | `0 / 0` | 48.20 | -19.5 | `-14.6 / -1.5 dBTP` | 98.1% (0 word errors; formatting only) | wav `104c1d6513e8` |
| FOH | `storyteller` | `qjGAj1frxcw67iqyNRwl` | `0.0 / 0.55 / 1.0` | `{'stability': 0.0}` | `705 / 310` | 50.16 | -19.9 | `-14.5 / -1.5 dBTP` | 97.14% (0 word errors: `eleven`->`11`; `thirtieth`->`30th`; `ten`->`10`) | mp3 `122755dd41fa` |
| FOH | `natural` | `FaN8T3FOvv0VSwcicXKt` | `0.5 / 0.3 / 0.98` | `{'stability': 0.5}` | `648 / 285` | 46.16 | -18.7 | `-14.4 / -1.5 dBTP` | 97.14% (0 word errors: `eleven`->`11`; `thirtieth`->`30th`; `ten`->`10`) | mp3 `efa4512751c4` |
| FOH | `warm_slower` | `j8KW9mQQN8BroqwZScGj` | `0.5 / 0.3 / 0.95` | `{'stability': 0.5}` | `648 / 285` | 48.96 | -20.0 | `-14.4 / -1.5 dBTP` | 97.14% (0 word errors: `eleven`->`11`; `thirtieth`->`30th`; `ten`->`10`) | mp3 `870452549b4c` |
| OWB | `control` | *(existing stem)* | `0.34 / 0.42 / 1.04` | `{'stability': 0.5}` (historical) | `0 / 0` | 49.70 | -20.2 | `-14.2 / -1.5 dBTP` | 99.09% (0 word errors; formatting only) | wav `812cb4d89fb1` |
| OWB | `storyteller` | `VfWtAgPUf2XFO26hoT9V` | `0.0 / 0.55 / 1.0` | `{'stability': 0.0}` | `696 / 306` | 53.60 | -21.0 | `-14.3 / -1.5 dBTP` | 98.18% (0 word errors: `kilometres`->`kilometers`; `1965`->`nineteen sixty five`) | mp3 `b11455d897c5` |
| OWB | `natural` | `oL0OBk6cvgN1TfiRW0rD` | `0.5 / 0.3 / 0.98` | `{'stability': 0.5}` | `654 / 288` | 45.12 | -21.1 | `-14.1 / -1.5 dBTP` | 99.09% (0 word errors: `kilometres`->`kilometers`) | mp3 `46da0be16265` |
| OWB | `warm_slower` | `PbMDZP0kU2TuAoE3EJiM` | `0.5 / 0.3 / 0.95` | `{'stability': 0.5}` | `654 / 288` | 50.88 | -20.6 | `-14.2 / -1.5 dBTP` | 99.09% (0 word errors: `kilometres`->`kilometers`) | mp3 `6a182bff4b85` |
| HOS | `control` | *(existing stem)* | `0.34 / 0.42 / 1.04` | `{'stability': 0.5}` (historical) | `0 / 0` | 47.55 | -20.1 | `-14.3 / -1.5 dBTP` | 95.71% (0 word errors; formatting only) | wav `c6937339484d` |
| HOS | `storyteller` | `BHKbytZg9PlLZkRlT5pz` | `0.0 / 0.55 / 1.0` | `{'stability': 0.0}` | `801 / 352` | 58.24 | -20.5 | `-14.2 / -1.5 dBTP` | 95.71% (0 word errors: `eighteen forty six`->`1846`; `eighteen forty six`->`1846`) | mp3 `3694b9cc46e1` |
| HOS | `natural` | `yaLJDGKxG4Gr9PCPooIY` | `0.5 / 0.3 / 0.98` | `{'stability': 0.5}` | `712 / 313` | 47.28 | -19.9 | `-14.3 / -1.5 dBTP` | 95.71% (0 word errors: `eighteen forty six`->`1846`; `eighteen forty six`->`1846`) | mp3 `d2709b85d83a` |
| HOS | `warm_slower` | `9dgMjpGmTRmYMzrtrZeB` | `0.5 / 0.3 / 0.95` | `{'stability': 0.5}` | `712 / 313` | 50.16 | -20.1 | `-14.2 / -1.5 dBTP` | 95.71% (0 word errors: `eighteen forty six`->`1846`; `eighteen forty six`->`1846`) | mp3 `fc7d2662dc85` |

**Scribe verification note:** Every mismatch across all 9 generated takes and 3 control slices is strictly numeral/orthography normalization (`eleven`->`11`, `thirtieth`->`30th`, `ten`->`10`, `kilometres`->`kilometers`, `1965`->`nineteen sixty five`, `eighteen forty six`->`1846`). Zero dropped words, zero substituted words, zero retakes required. All 12 normalized clips sit at `-14.1` to `-14.6 LUFS` with true peak `-1.5 dBTP` (no clipping).

## 5. Ben's Blind Watch Cards (NAS Media — Never in Git)

Each MP4 plays 4 level-matched samples (`A` -> `B` -> `C` -> `D`) back to back with `1.0 s` of silence between samples, plain dark backdrop, channel name at top, large letter `A`-`D`, and zero variant hints. Shuffle key is stored exclusively in `jobs/reviews/J5533/VOICE_KEY.json`.

| Channel | Watch Card Path (NAS) | Duration (Audio / Video) | Card Loudness / True Peak | Card SHA-256 |
|---|---|---|---|---|
| Field Order History (`FOH`) | `/Volumes/data/studio-live/orbit-with-ben/voice_test/J5533/cards/J5533_FOH_voice_test_v01.mp4` | `196.480 s / 196.500 s` | `-14.5 LUFS / -1.3 dBTP` | `c2bbf62285044b5c6de1e6ca09441971a9ba50ed40dae4e7131f5ad31e2854bd` |
| Orbit With Ben (`OWB`) | `/Volumes/data/studio-live/orbit-with-ben/voice_test/J5533/cards/J5533_OWB_voice_test_v01.mp4` | `202.300 s / 202.292 s` | `-14.2 LUFS / -1.3 dBTP` | `a365db5e541ae130eaf01f7965887e0421380f409fc05870059c26e1d85508df` |
| History of Science (`HOS`) | `/Volumes/data/studio-live/orbit-with-ben/voice_test/J5533/cards/J5533_HOS_voice_test_v01.mp4` | `206.230 s / 206.250 s` | `-14.3 LUFS / -0.8 dBTP` | `b458df3ec14790a57618cef64e2ad0ad40272b8952aea330fc3afeb2ec254656` |

## 6. Code & Test Changes

- `04_Audio/tools/orbit_voice.py`: Added `V3_STABILITY_VALUES`, `V3_AUDIO_TAGS`, and `SAMPLE_PRESETS` (`control`, `storyteller`, `natural`, `warm_slower`). Production `VOICE_ID`, `MODEL_ID`, and `VOICE_SETTINGS` remain untouched.
- `04_Audio/tools/vo_take.py`: Added `--sample <preset>` sampler mode (voice ID locked, refuses any path inside `02_Voiceover`, routes output to `voice_test/`, strips inline v3 audio tags before Scribe word diff, queries `/v1/history/{history_item_id}` to record `settings_applied` alongside `settings_sent`, logs to `04_Audio/elevenlabs_ledger.jsonl` and `ai_spend.py`).
- `04_Audio/tools/test_vo_take.py`: Added `SamplerMode` test suite covering preset lock, `02_Voiceover` refusal, `voice_test/` routing, tag stripping, and `settings_sent`/`applied_settings` recording with retry on transient 400 (`14/14` unit tests PASS).
- `04_Audio/elevenlabs_ledger.jsonl`: 9 sampler take entries appended by `vo_take.py`.

## 7. Next Step (Follow-Up Job After Ben Picks)

Ben listens to the three blind cards on his watch board (`jobs.py awaits` on `J5533`) and picks the best letter per channel (or says `none`). A separate follow-up job by the Chief will lock the winning settings per channel for new voice-overs only.
