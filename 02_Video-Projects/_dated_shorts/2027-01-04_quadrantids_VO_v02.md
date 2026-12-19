# Quadrantids Dated Short (2027-01-04): VO Recording & Scribe Timing Evidence v02

- **Job:** `J6445` (`vo`, after Chief lock `J6444`: PR #2136 merged at `6c59899193`)
- **Producer:** `claudecode` on Mac mini (19 Dec 2026, 21:21–21:30Z)
- **Status:** **TIMING GATE MISS on 4/4 takes inside the 900-char cap. Parked for Chief.** No take passes every gate, so there is no candidate for J6435.
- **This is a producer evidence note only.** It gives no VO KEEP, changes no script, merges nothing and clears nothing downstream. No audio was padded, spliced, relabelled or sped up. No media is in git.

## 1. Locked text and how it was recorded

- Read verbatim from `2027-01-04_quadrantids_SCRIPT_v02.md`, as one line with no `\n` (37 words, 213 chars):
  > Quadrantid meteors peak for hours, not days. They streak in at forty kilometres a second, London to Paris in under nine seconds, but why so brief? Earth crosses a thin stream squarely so mark January third because
- Command: `/Users/benjaminoats/bin/desk-lock elevenlabs -- python3 04_Audio/tools/vo_take.py --text "<locked line>" --out <NAS v02> --stem quadrantids_vo_v02_tNN --order J6444 --channel owb --voice-preset legacy`. Settings: Ben Orbit Narrator, `eleven_v3`, legacy preset (sent stability 0.34 / speed 1.04; the API applied `{"stability": 0.5}`, the same as v01).
- Checks run on every take: Scribe `scribe_v2` word timestamps (inside `vo_take.py`, `stt/<stem>/stt_raw.json`), then `vo_check_py312.sh <mp3> --script locked_vo_lines.txt --compare-wav <wav> --json`. The timing metrics come from Scribe words plus the WAV's `ffprobe` duration (`*_TIMING.json`).

## 2. Budget

- Dry run first: 213 chars, 37 words, nothing spent.
- Live `/v1/user/subscription` before t01: 74,883 / 128,179 used (**53,296 left**, the figure the brief gives).
- Spent: 4 × 213 = **852 spoken chars** (cap 900; the 48 chars left are less than one take). After t04 the live counter read 75,280 / 128,179 (**52,899 left**, a delta of 397 credits including Scribe). Cash: **£0**.
- Ledgers: 4 `vo_take.py` rows in `04_Audio/elevenlabs_ledger.jsonl` and 4 auto spend rows plus one `record` (52,899 left) in `05_Analytics/ai_spend/ledger.jsonl`, all in this PR.

## 3. Gate results

Gates: total 16.0–19.0 s; "Earth" start ≤ 13.0 s **and** ≥ 70.0 % of total; tail ≤ 0.6 s.

| Take | Made (UTC) | Dur (s) | 16–19 s | "Earth" (s) | ≤ 13.0 s | Share | ≥ 70 % | R = D − A (s) | Tail (s) | LUFS | vo_check (wpm) | All gates |
|---|---|---:|---|---:|---|---:|---|---:|---:|---:|---|---|
| `quadrantids_vo_v02_t01` | 21:23:09 | 15.68 | **FAIL** (−0.32) | 10.90 | PASS | 69.52 % | **FAIL** | 4.78 | 0.10 | −18.7 | PASS (142) | **MISS** |
| `quadrantids_vo_v02_t02` | 21:23:45 | 18.64 | PASS | 13.04 | **FAIL** (+0.04) | 69.96 % | **FAIL** (−0.04 pp) | 5.60 | 0.14 | −19.9 | PASS (119) | **MISS** |
| `quadrantids_vo_v02_t03` | 21:24:09 | 16.72 | PASS | 11.38 | PASS | 68.06 % | **FAIL** | 5.34 | 0.16 | −19.8 | PASS (133) | **MISS** |
| `quadrantids_vo_v02_t04` | 21:24:32 | 17.52 | PASS | 11.90 | PASS | 67.92 % | **FAIL** | 5.62 | 0.12 | −19.6 | PASS (127) | **MISS** |

Scribe word differences, all number or spelling normalisation: `forty kilometres` → `40 kilometers` (t01, t03, t04), `kilometres` → `kilometers` (t02), `third` → `3rd` (all), and `Quadrantid` → `Quadranted` on t02 and t04. That last one may be the transcriber or the voice. It has to be checked by ear (see §5). `vo_check` (faster-whisper) PASSed all four: no fails, a pace warning, and "sounds alike" warnings on kilometres.

### Pauses the voice adds (Scribe gaps, s)

| Take | days → They | seconds → But | brief? → Earth | squarely → so | third → because | A needed for 70 % |
|---|---:|---:|---:|---:|---:|---:|
| t01 | 0.54 | 0.40 | 0.76 | 0.40 | 0.22 | 10.98 (had 10.90) |
| t02 | 0.74 | 0.46 | 0.94 | 0.46 | 0.32 | 13.05 (had 13.04) |
| t03 | 0.40 | 0.38 | 0.88 | 0.50 | 0.30 | 11.70 (had 11.38) |
| t04 | 0.60 | 0.38 | 0.74 | 0.40 | 0.34 | 12.26 (had 11.90) |

## 4. Why it missed (for the Chief)

- On v02 the voice ran 1.98–2.36 w/s, which is inside the band the script predicted. The share is where it fails: 67.9–70.0 % against the predicted 71.46 %. The voice puts its own comma after "squarely" (Scribe writes `squarely,`; 0.40–0.50 s) and a beat before "because" (0.22–0.34 s). It also reads "seconds," as a full stop ("seconds. But"). That pushes the post-answer remainder R to 4.78–5.62 s, and the 11 words after "Earth" take about 30–32 % of the runtime, not 28.5 %.
- t01 and t02 missed by less than 0.1 s (t02 by 0.01–0.04 s on two gates). t03 and t04 missed by about 0.3 s. The gate is a hard gate, so none of them passes, and I make no tolerance call. That decision is the Chief's.
- Options for the Chief (not decided here; each is a script or gate change, which is above a worker):
  1. Trim one or two post-answer words (for example the 11-word tail "Earth crosses a thin stream squarely so mark January third because"), or move a word from after the answer to before it. Then queue a bounded v03 VO.
  2. Rule on t02 (18.64 s, "Earth" 13.04 s, 69.96 %) against the hard gate.
  3. Allow a new VO budget (this job's 900-char cap is spent) for more takes of the same v02 text. t01 and t02 show the gate can be reached by chance, but 4 of 4 missed.

## 5. Listening

I (`claudecode`) have **no demonstrated `audio_input`** in this session (recorded with `chief_relay.py capabilities --available ''`). I have not heard any take. KWOD-ran-tid (and the `Quadranted` transcription on t02/t04), British "kilometres", verbatim "January third" and the loop energy all go to an independent listener with real audio input (J6435 or a Chief-chosen reviewer) once a take passes the timing gate.

## 6. NAS and SHA-256

- Root: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/02_Voiceover/v02/`
- `SHA256SUMS.txt`: 50 files, `shasum -a 256 -c` all OK (AppleDouble `._` files excluded). Manifest SHA-256 `4b53c1cc917fcba9563ae3904282ae635936f1fa11aa3d51b2f40c4fcf39c13f`.
- Also on the NAS: `locked_vo.txt`, `locked_vo_lines.txt`, and for each take `*_TAKE.json`, `*_TIMING.json`, `*_vo_check.json`, `stt/<stem>/` and `parts/<stem>/`.

| Stem | WAV SHA-256 | MP3 SHA-256 |
|---|---|---|
| `quadrantids_vo_v02_t01` | `b548066c5e2d572de374804f85cad527fb561586401c6fecfe4e6a64b5bcddef` | `55f02bc17845f49fe6b33517befa25707d8c84f5650a558a3134b4a0911e2f93` |
| `quadrantids_vo_v02_t02` | `415d36003a7151d3bbdd8f8ce95c5f9b4da84188bb9bceb02dfff63ef69e678c` | `69dd65a4d63a35d102748863974095714697f19aa0ca0bfedba5aa735a61b0b8` |
| `quadrantids_vo_v02_t03` | `6cd0e49b7a00502fa3204c8b2838161153e9c7cc93be701b146450be2dd0f576` | `8a8badb632e4618c290119bbb41fd28421076cbae013c9b2e1f02737ec1eef1e` |
| `quadrantids_vo_v02_t04` | `f9f245c7b0f2b6d523eaefef3b795ee5efd1ce18ebf63cda6f2776cf371d8a58` | `9713b94120b097e501d61810004172bd747ccaa20333e434c2f7a14dbae2eb83` |
