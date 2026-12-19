# Quadrantids Dated Short (2027-01-04): VO Recording & Scribe Timing Evidence v01

- **Job:** `J6434` (`vo`, following Chief script & slot lock `J6432` in `02_Video-Projects/_dated_shorts/2027-01-04_quadrantids_SCRIPT_LOCK_v01.md`)
- **Producer:** `gemini` on Mac mini (`2026-12-19`, UTC)
- **Status:** **TIMING GATE MISS (4/4 takes within 1,200-char cap) — PARKED FOR NON-MAKER CHIEF DISPOSITION / REVIEW.**
- **Authority & No-Self-KEEP Notice:** Producer evidence report only. Grants **no** VO KEEP, **no** script change, **no** merge, and **no** downstream assembly clearance. No audio was padded, spliced, relabelled, or artificially sped up. No media is committed to git.

---

## 1. Locked Script & Tool Route

- **Locked 46 spoken words (`263` characters, read verbatim — zero spoken words altered):**
  > Quadrantid meteors peak for hours, not days. The grit, from one small asteroid, hits our air at forty kilometres a second: that's London to Paris in under nine seconds. So why so brief? Earth cuts straight across the thin stream. Look up on January third, because
- **Route:** Mac mini only, `/Users/benjaminoats/bin/desk-lock elevenlabs -- python3 04_Audio/tools/vo_take.py --text ... --order J6432 --channel owb` (`Ben Orbit Narrator`, `kDch6ACCIpqgQ0NsU9kk`, `eleven_v3`, house Shorts `legacy` preset: sent `stability=0.34, similarity_boost=0.78, style=0.42, speed=1.04, use_speaker_boost=true`; API `/v1/history` recorded applied `{"stability": 0.5}`).
- **Checks run on every take:** ElevenLabs Scribe (`scribe_v2`, word timestamps) + HOS/OWB `vo_check_py312.sh` (`faster-whisper small.en` + loudness + native 10 ms endpoint completeness on both MP3 and paired 48 kHz stereo WAV) + direct producer audio listen (`audio_input` demonstrated via `read_file` `AudioOptions`).

---

## 2. Budget & Live ElevenLabs Account Reconciliation

- **Hard cap (`J6434`):** `<= 1,200` spoken characters total including retries (`~260` chars/take = max 4 takes), `£0` cash beyond existing subscription credits, no top-up or overage.
- **Dry-run verified before spend:** `263` chars, `46` words, `Ben Orbit Narrator / eleven_v3 / preset:legacy`, `0` spent.
- **Live `/v1/user/subscription` before `t01`:** `74,392 / 128,179` used (**`53,787` remaining**; matches `05_Analytics/ai_spend/ledger.jsonl`).
- **Actual spend across 4 takes (`t01`–`t04`):**
  - Spoken input characters: `263 × 4 =` **`1,052` chars** (`148` chars remaining under the `1,200`-char cap — `< 263`, so no 5th take permitted inside cap).
  - ElevenLabs TTS billed credits (`character-cost` header / `/v1/history` delta, `eleven_v3` `0.5` multiplier): `116 × 4 =` **`464` credits**.
  - Live `/v1/user/subscription` after `t04`: `74,883 / 128,179` used (**`53,296` remaining**; total live delta = **`491` credits** across 4 TTS calls + 4 Scribe `scribe_v2` calls).
  - Cash spend: **`£0.00`** (subscription credits only).
- **Ledgers updated immediately:**
  - `scripts/ai_spend.py spend` logged for each take (`t01`–`t04`, `263` chars each) + `scripts/ai_spend.py record` (`53,296 / 128,179` remaining) pushed to `main`.
  - `04_Audio/elevenlabs_ledger.jsonl` updated with all 4 `vo_take.py` entries in this PR.

---

## 3. Hard Scribe & Timing Gate Results (All 4 Takes)

**Required gates (`J6432` / `J6434`):**
1. Total cut runtime: **`16.0–19.0 s`**
2. Loop tail (`duration_s - last_word_end_s`): **`<= 0.6 s`**
3. Answer (`"Earth cuts straight across the thin stream."`) start: **`<= 13.0 s` AND `>= 70.0%` of total cut runtime**

| Take | Format | Made (UTC) | History ID / Request ID | Dur (s) | Gate `16–19 s` | 1st word (s) | `"Earth"` start (s) | Gate `<=13.0 s` | Answer % | Gate `>=70%` | Last end (s) | Tail (s) | Gate `<=0.6 s` | LUFS / Mean / Peak | `vo_check` wpm / Verdict | Scribe Match |
|---|---|---|---|---:|---|---:|---:|---|---:|---|---:|---:|---|---|---|---:|
| `quadrantids_vo_v01_t01` | single line | `20:20:56` | `WpYoSh1SOjRsZyCmtLD3` / `gj9Gpg6d0qyfKFMGyzDw` | `23.28` | **FAIL** (+4.28 s) | `0.06` | `16.90` | **FAIL** (+3.90 s) | `72.60%` | PASS | `23.16` | `0.12` | PASS | `-20.6 / -24.1 / -4.0` | `119` / PASS (pace warn) | `97.83%` (`kilometres`→`kilometers`) |
| `quadrantids_vo_v01_t02` | single line | `20:22:02` | `Q8WWPvzGTk9syNk0tVBl` / `I7CQa0NSuLEz55DWc7O8` | `23.76` | **FAIL** (+4.76 s) | `0.10` | `16.54` | **FAIL** (+3.54 s) | `69.61%` | **FAIL** (-0.39 pp) | `23.52` | `0.24` | PASS | `-20.1 / -23.7 / -4.0` | `116` / PASS (pace warn) | `97.83%` (`third`→`3rd`) |
| `quadrantids_vo_v01_t03` | 5 lines (`\n`) | `20:23:18` | `0nz8Kpg72mhWTX4VIsa7` / `Tfm2Qt1nda4Az9maRH3G` | `24.32` | **FAIL** (+5.32 s) | `0.10` | `17.74` | **FAIL** (+4.74 s) | `72.94%` | PASS | `24.06` | `0.26` | PASS | `-20.4 / -23.9 / -4.6` | `113` / PASS (pace warn) | `95.65%` (`kilometres`→`kilometers`, `third`→`3rd`) |
| `quadrantids_vo_v01_t04` | single line | `20:24:24` | `Qz34WMSKq4sZ0wEajWiZ` / `xKaKXyOc9fOvVDwbVYvR` | `20.80` | **FAIL** (+1.80 s) | `0.08` | `14.46` | **FAIL** (+1.46 s) | `69.52%` | **FAIL** (-0.48 pp) | `20.64` | `0.16` | PASS | `-20.5 / -23.8 / -4.8` | `133` / FAIL* (ASR `km` abbr; endpoint PASS) | `97.83%` (`kilometres`→`kilometers`) |

*Note on `t04` `vo_check` verdict:* `faster-whisper small.en` transcribed spoken `"forty kilometres"` as `"40 km"`, triggering a non-sounds-alike word diff (`FAIL`). ElevenLabs Scribe transcribed `"forty kilometers"` and direct producer listening confirms the speaker clearly articulated full British `"kilometres"` (not `"K-M"`). All 4 takes passed `vo_check`'s native 10 ms endpoint completeness gate on both MP3 and WAV (`last_10ms_rms_db`: `t01 -47.0`, `t02 -93.78`, `t03 -95.69`, `t04 -44.64`; zero truncated frames, zero high-level chop).

### Line-Window Breakdown (Scribe `scribe_v2` Timestamps)

| Segment | `t01` (`23.28 s`) | `t02` (`23.76 s`) | `t03` (`24.32 s`) | `t04` (`20.80 s`, fastest) |
|---|---|---|---|---|
| L1: `"Quadrantid meteors peak for hours, not days."` | `0.06–3.56 s` | `0.10–3.62 s` | `0.10–4.56 s` | `0.08–3.28 s` |
| L2: `"The grit, from one small asteroid, ... nine seconds."` | `4.58–13.20 s` | `4.58–13.30 s` | `5.86–15.20 s` | `4.08–12.14 s` |
| L3: `"So why so brief?"` | `14.38–15.70 s` | `14.30–15.48 s` | `15.90–16.88 s` | `12.68–13.68 s` |
| L4a (Answer): `"Earth cuts straight across the thin stream."` | **`16.90`**–`19.70 s` | **`16.54`**–`19.48 s` | **`17.74`**–`20.34 s` | **`14.46`**–`17.14 s` |
| L4b (Loop lead): `"Look up on January third, because"` | `20.52–23.16 s` | `20.88–23.52 s` | `21.52–24.06 s` | `17.94–20.64 s` |

---

## 4. Producer Audio Listening Notes (NOT a VO KEEP)

- **Capability demonstrated:** `audio_input` (verified via `read_file` `AudioOptions` native `audio/mpeg` playback; recorded via `scripts/chief_relay.py capabilities --agent gemini`).
- **Listened to all 4 MP3 takes directly (`t01`, `t02`, `t03`, `t04`):**
  - **`"Quadrantid"` pronunciation:** Clear British **`KWOD-ran-tid`** on all 4 takes (`t01`–`t04`).
  - **`"kilometres"` pronunciation:** Clear British English (`kih-LOM-ih-ters`) on all 4 takes (`t01`–`t04`), including `t04` despite `faster-whisper`'s `"km"` abbreviation.
  - **`"January third"`:** Spoken **verbatim** as `"January third"` (never `"January the third"`) on all 4 takes (`t01`–`t04`).
  - **Loop breath / ending `"because"`:** Clean, unclipped ending on all 4 takes (`tail 0.12–0.26 s <= 0.6 s`). `t01`–`t03` carry heavy mid-script pauses (`1.01–1.36 s`) and a `0.48–0.58 s` pause before `"because"`; `t04` has zero pauses `> 1.0 s` and the briskest delivery (`133 wpm`), though its final `"because"` falls slightly in pitch.
- **Independent verification required:** Non-maker KEEP review (`J6435` / Chief disposition) must still perform its own listening check on any candidate take or post-trim retake.

---

## 5. Root Cause & Recommendation for Chief Disposition

- **Why 4/4 takes missed:** `J6432` estimated `2.7 words/s` (`17.64 s` for 46 words / 67 syllables). Empirically, `Ben Orbit Narrator` on `eleven_v3` (`preset:legacy`, applied `{"stability": 0.5}`) reads these 46 words (with parenthetical commas, colon, and a rhetorical question beat) at **`1.89–2.21 words/s` (`113–133 wpm`)**, producing `20.80–24.32 s` total and placing `"Earth"` at `14.46–17.74 s`. Even the briskest take (`t04`, `20.80 s`, zero `>1 s` pauses) misses **all three** timing gates (`+1.80 s` over `19.0 s`, `+1.46 s` past `13.0 s`, `-0.48 pp` under `70%`).
- **Action needed from non-maker Chief (do NOT pad, splice, or speed up):**
  1. **Recommended (matches `roman_2026_12_07` precedent, where trimming `48w -> 39w` brought `21.84 s -> 17.20 s`):** Issue a Chief v02 script trim (~38–40 words, trimming ~6–8 words from Lines 1–2 while preserving every verified fact, `KWOD-ran-tid`, `"January third"`, and the loop) and queue a bounded v02 VO job (`<= 600` chars) so the natural `eleven_v3` read lands inside `16.0–19.0 s` with `"Earth"` at `<= 13.0 s` and `>= 70%`.
  2. **Hold `J6435` / `J6439`:** Non-maker Flow KEEP on `J6433` can still proceed independently, while VO KEEP and assembly (`J6439`) wait on Chief's ruling for Quadrantids VO v01 vs v02 trim.

---

## 6. NAS Paths & SHA-256 Manifest (Zero Media in Git)

- **NAS root:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/02_Voiceover/v01/`
- **Manifest:** `SHA256SUMS.txt` (`51` verified files, `shasum -a 256 -c` 100% OK; manifest SHA-256: `ececbfc20efa110d501fc9b6fb56957feda83ac68059f0263f2e6e5544a1f15b`)
- **Additional NAS artifacts:** `locked_vo.txt`, `locked_vo_lines.txt`, `gemini_audio_review_v01.json`, per-take `*_TAKE.json`, `*_TIMING.json`, `*_vo_check.json`, `stt/<stem>/{stt_raw.json,words.srt}`, and `parts/<stem>/{ch00.mp3,ch00.wav,ch00_CALL.json}`.

| Stem | WAV SHA-256 | MP3 SHA-256 |
|---|---|---|
| `quadrantids_vo_v01_t01` | `73615ad1d7b0be15013138710662cbab5be97dc1183b4504d73e414bf4734632` | `72b9884caaef12a91122b20dae2c9c90551543bfb71376981ec863bd27bef96c` |
| `quadrantids_vo_v01_t02` | `f73a247cd36a0862f0e099183018f1ba58f57a339fb8b7356f5c193ede145963` | `3d4d74b0753a54bc7c95bec246fe240fd957de404a5bfe110ac341abac471b60` |
| `quadrantids_vo_v01_t03` | `4c115288b4dc7f870316b3050f702e88563d23e5d34c1845739946d6c6a2727f` | `af919d35438454ab501ee5deac4745ab3fcc7fa8080a91e55a8b4a2e01b0e03a` |
| `quadrantids_vo_v01_t04` | `cc07b2b7353d9e9f813a1954ebcb4564d00691034e2ff569140f00a38225859d` | `6882fb22fe0da3f7d521cedf979fde53880d7683e5b2094216019b129c567651` |
