# Quadrantids Dated Short (2027-01-04): VO Recording & Scribe Timing Evidence v03

- **Job:** `J6453` (`vo`), after the Chief lock in `J6452` (PR #2140 merged at `354f94c921`; cap ≤ 1,100 chars / 5 takes, £0 cash).
- **Producer:** `claudecode` on the Mac mini (19 Dec 2026, 22:07–22:10Z).
- **Status:** **TIMING GATE PASS on take 4 (`quadrantids_vo_v03_t04`).** Takes stopped at the first clean pass, as the brief asks. t01–t03 missed one gate each ("Earth" after 13.0 s).
- **This is a producer evidence note only.** It gives no VO KEEP, changes no script, merges nothing and clears nothing downstream. No audio was padded, spliced, relabelled or sped up. No media is in git.

## 1. Locked text and how it was recorded

- Read verbatim from `2027-01-04_quadrantids_SCRIPT_v03.md` §1 (exact string match checked in code), as one line with no `\n` (36 words, 210 chars):
  > Quadrantid meteors peak for hours, not days. Their thin stream hits at forty kilometres a second, London to Paris in under nine seconds, but why so brief? Earth crosses it squarely so mark January third because
- Command: `/Users/benjaminoats/bin/desk-lock elevenlabs -- python3 04_Audio/tools/vo_take.py --text "<locked line>" --out <NAS v03> --stem quadrantids_vo_v03_tNN --order J6452 --channel owb --voice-preset legacy`. Settings: Ben Orbit Narrator, `eleven_v3`, legacy preset (sent stability 0.34 / speed 1.04; the API applied `{"stability": 0.5}`, the same as v01 and v02).
- Checks run on every take: Scribe `scribe_v2` word timestamps (inside `vo_take.py`, `stt/<stem>/stt_raw.json`), then `vo_check_py312.sh <mp3> --script locked_vo_lines.txt --compare-wav <wav> --json`. The timing metrics come from the Scribe words plus the WAV's `ffprobe` duration (`*_TIMING.json`, made with `~/_desk/J6445/tools/timing.py`).

## 2. Budget

- Dry run first: 210 chars, 36 words, nothing spent.
- Live `/v1/user/subscription` before t01: 75,280 / 128,179 used (**52,899 left**, the figure the brief gives).
- Spent: 4 × 210 = **840 spoken chars** (cap 1,100; the original 900 cap would also have held). After t04 the live counter read 75,671 / 128,179 (**52,508 left**, a delta of 391 credits including Scribe). Cash: **£0**.
- Ledgers: 4 `vo_take.py` rows in `04_Audio/elevenlabs_ledger.jsonl`, and 4 auto spend rows plus one `record` (52,508 left) in `05_Analytics/ai_spend/ledger.jsonl`, all in this PR.

## 3. Gate results

Gates: total 16.0–19.0 s; "Earth" start ≤ 13.0 s **and** ≥ 70.0 % of total; tail ≤ 0.6 s.

| Take | Made (UTC) | Dur (s) | 16–19 s | "Earth" (s) | ≤ 13.0 s | Share | ≥ 70 % | R = D − A (s) | Tail (s) | LUFS | vo_check (wpm) | All gates |
|---|---|---:|---|---:|---|---:|---|---:|---:|---:|---|---|
| `quadrantids_vo_v03_t01` | 22:07:30 | 18.24 | PASS | 13.46 | **FAIL** (+0.46) | 73.79 % | PASS | 4.78 | 0.16 | −20.0 | **FAIL** (118) | **MISS** |
| `quadrantids_vo_v03_t02` | 22:07:58 | 18.16 | PASS | 13.54 | **FAIL** (+0.54) | 74.56 % | PASS | 4.62 | 0.12 | −19.6 | **FAIL** (119) | **MISS** |
| `quadrantids_vo_v03_t03` | 22:08:20 | 18.32 | PASS | 13.62 | **FAIL** (+0.62) | 74.35 % | PASS | 4.70 | 0.12 | −19.6 | PASS (118) | **MISS** |
| **`quadrantids_vo_v03_t04`** | 22:08:45 | **16.96** | PASS | **12.00** | PASS (−1.00) | **70.755 %** | PASS (+0.755 pp) | 4.96 | **0.22** | −20.3 | **PASS** (127) | **PASS** |

- t04's share margin is +0.755 pp: a pass on the hard 70.0 % gate, but well under the +2.5 pp margin the v03 model aimed for. Its post-answer remainder R (4.96 s) is the longest of the four, because the voice slowed on `January` (0.52 s word slot, 14.82 → 15.34 s).
- **Scribe differences:** `kilometres` → `kilometers` on t01–t03 (spelling normalisation; t04's Scribe wrote `kilometres`); `Quadrantid` → `Quadranted` on t03 and **t04**. As on v02 t02/t04, that may be the transcriber or the voice. It has to be checked by ear (§5). `third` came through as `third` on all four (no `3rd`).
- **vo_check (faster-whisper):** t04 PASS with no fails. t01 FAILed on `kilometres` heard as `km` and `mark` heard as `march`; t02 FAILed on `kilometres` heard as `40km`. Both are misses on timing anyway.
- **End of take (the J5677 check):** t04's last 100 ms sit at −75 to −84 dBFS in both the MP3 and the WAV, so the take decays to silence and does not end mid-sound. (t01–t03 end at −36 to −45 dBFS; not relevant, as they missed.)

### Pauses the voice added (Scribe gaps, s)

| Take | days → Their | second → London | seconds → But | brief? → Earth | squarely → So | third → because |
|---|---:|---:|---:|---:|---:|---:|
| t01 | 0.72 | 0.56 | 0.54 | 1.14 | 0.46 | 0.48 |
| t02 | 0.70 | 0.64 | 0.46 | 1.16 | 0.50 | 0.22 |
| t03 | 0.90 | 0.64 | 0.40 | 1.00 | 0.50 | 0.44 |
| t04 | 0.58 | 0.48 | 0.46 | **0.60** | 0.40 | 0.28 |

- On t01–t03 the voice turned the comma after `second,` into a full stop (Scribe `second. London`) and held 1.00–1.16 s after `brief?`, against 0.74–0.94 s on v02. That put "Earth" 0.46–0.62 s past the 13.0 s ceiling. t04 kept the pre-answer pauses short (0.60 s after `brief?`).

## 4. For J6435 Part 2 and J6439

- **Candidate take for the independent listener:** `quadrantids_vo_v03_t04` (WAV and MP3 below). Word times are in `quadrantids_vo_v03_t04_TIMING.json` (Scribe): `Quadranted`@0.16, `days.`@2.84, `Their`@3.92, `London`@7.62, `seconds.`@9.32 (ends 9.88), `But`@10.34, `brief?`@10.96, **`Earth`@12.00**, `So`@13.98, `January`@14.82, `third`@15.34, `because`@16.08 (ends 16.74); WAV 16.96 s.
- Against §4 of the script, "Earth" at 12.00 s is earlier than both modelled profiles (12.04 / 12.74 s), so s03b (from `seconds` end + 0.10 s to 12.00 s) is about 2.0 s, and every shot stays ≤ 4.0 s. The cuts lock to these real timestamps at assembly, not to this note.

## 5. Listening

I (`claudecode`) have **no demonstrated `audio_input`** in this session (recorded again with `chief_relay.py capabilities --available ''`). I have not heard any take. These go to the independent non-maker listener in `J6435` Part 2: British KWOD-ran-tid (Scribe wrote `Quadranted` on t04), British "kilometres", verbatim "January third", and the loop energy from `because` back into `Quadrantid`.

## 6. NAS and SHA-256

- Root: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/02_Voiceover/v03/`
- `SHA256SUMS.txt`: 54 files, `shasum -a 256 -c` all OK (AppleDouble `._` files excluded). Manifest SHA-256 `6a4e523f28a3c789ed1a3853b2022be1bbc4f6ae017b58cdc60afd99086bd013`.
- Also on the NAS: `locked_vo.txt`, `locked_vo_lines.txt`, and for each take `*_TAKE.json`, `*_TIMING.json`, `*_vo_check.json`, `*_vo_check.err` (stderr log), `stt/<stem>/` and `parts/<stem>/`.

| Stem | WAV SHA-256 | MP3 SHA-256 |
|---|---|---|
| `quadrantids_vo_v03_t01` | `7fb9652483a38fda7693d0ecdf918dbfeadd94e6c783f2a87ad20bcb2cfac45b` | `c286e54977342aa706a2e2aa68fa04157822a6e891b138d5703e0c61ee06e669` |
| `quadrantids_vo_v03_t02` | `18ecd74d5098da8233e1962c9998cbc2c5d99265d8153e58f28429c9efa1509f` | `69b25082927e9e53e14c40ccff565a032a7945161f2cbd4cb019e15778e65430` |
| `quadrantids_vo_v03_t03` | `e1961ea9509b3e455bae3184c12137daffe00ee005b91df16cd3d7cfb610a080` | `698c06e6f4460c78e1595e2fadf4f3d2e3bbbd38293265204d1a70243bededc3` |
| **`quadrantids_vo_v03_t04`** | **`a722904528aeaec49f7ac66ac90fb318fd9fec058090579babeeeb38cf3e45fe`** | **`785a4690c635b80532a2fb07285d97c16eb2d9d538bece791310de536c536da7`** |
