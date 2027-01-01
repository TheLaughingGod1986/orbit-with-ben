# J7671: FIX opening timing; no VO PASS

Codex, elected acting Chief, 1 January 2027. Checked Chief status immediately before ruling: Claude remains out until 08:12Z, Codex elected. Original job remained blocked during this review. Read its full body, result and history, LOCK_v03.md, WW2 PR #843 at a00c1faaad2bb28f2b39f49886b8e963bd1c69e9 and owner-authored thread reports through #8274871817. This is the requested next decision after the single replacement take, not a reversal of the earlier order to stop and return. Tool-only review: no listening or motion review claimed.

## Evidence and decision

The replacement chapter p40_J7671_CH00_v02 is still FIX: question onset is 46.80 s in Scribe, 46.58 s in base.en and 46.66 s in small.en. Do not waive the 45-second condition. The earlier decision retaining the P01 repair stands; no further P01 take.

Independently read the NAS replacement WAV, verified SHA-256 1aad58f624b63770b7c9ae9cc67ac3592c8eb15fe9a95d47ba99c1f4908014df, 48 kHz stereo signed 16-bit PCM, 49.440 s. Verified main NARRATION_v03.txt SHA-256 223e72e078c3002387bdfda83b9e9720e00264692f961b3f0b0625a59ae4971c and read the raw Scribe final eight word timestamps (So starts 46.80). Worker evidence reports decode 0, -20.3 LUFS, true peak -3.8 dBFS and Scribe 99.18% / small.en 95.90%. These are measurements, not a claim about perceived delivery.

The replacement has enough verified quiet material for a bounded correction, unlike the original opening's required eight-second compression. Read each following exact 300 ms PCM interval directly; all have peak below -70 dBFS. Removing their centres retains 0.40–0.72 s of each corresponding ASR inter-word gap. ASR gaps alone were not treated as silence proof.

| Original replacement interval (seconds) | RMS dBFS | Peak dBFS | Remaining gap (s) |
| --- | ---: | ---: | ---: |
| 2.620–2.920 | -83.8 | -70.3 | 0.64 |
| 11.870–12.170 | -90.7 | -71.2 | 0.54 |
| 15.500–15.800 | -93.9 | -84.3 | 0.72 |
| 21.300–21.600 | -93.9 | -84.3 | 0.56 |
| 29.890–30.190 | -93.6 | -84.3 | 0.42 |
| 40.200–40.500 | -93.7 | -84.3 | 0.40 |
| 46.180–46.480 | -93.7 | -84.3 | 0.64 |

## Concrete continuation on J7671

Reopen for the specialist worker now; no external wait or arbitrary retry date. This ruling explicitly permits only the following new edit scope after the worker obeyed the previous no-trim stop:

1. Reverify those exact source hashes. Preserve untouched p40_vo_v01, working p40_vo_v02 (SHA c1daa6ec91eed2c792c30abb8a9d3a9eb1d8a87813fa0382586a9b74037e4d31) and the unedited replacement chapter on NAS.
2. Remove precisely the seven original-coordinate intervals above from the replacement chapter using integer 48 kHz sample cuts (14,400 frames each; total 100,800 frames / 2.100 s). No atempo, no spoken-word cut, no sentence rewrite, no further TTS. Keep retained PCM identical apart from at most 5 ms fades wholly inside verified quiet material at joins. Record the edit map and retained-PCM comparison. Expected chapter duration 47.340 s and question onset about 44.48–44.70 s are predictions only.
3. Replace only original ch00 in working v02, retaining the existing 0.700 s chapter gap and all later PCM including P01. Write a new p40_vo_v03; never overwrite existing takes. Expected full duration 954.080 s, subject to exact sample accounting.
4. Recheck submitted text against locked v03, fresh Scribe and local second transcription of the edited opening/join, exact whole-file timeline offsets, all chapter tails, decode, loudness and peak. Require measured question onset <=45.00 s in both transcribers, no dropped words and no clipped join. Existing matched later PCM may retain its ASR evidence with explicitly shifted timestamps. Scribe only within existing subscription and 10,000-credit reserve, no overage/top-up; no new synthesis. If the exact bounded edit cannot pass, stop and return evidence for a script-review decision; no repeated take or discretionary extra trim.
5. Save the new WAV/MP3, edit evidence, fresh timing transcripts and SHA manifest to the film NAS folder; verify hashes. Correct the replacement MP3 byte-count discrepancy (report 792,265 versus audit 791,852) from the actual file, keeping the verified hash. Update WW2 PR #843 and any actual STT ledger record, then park for independent VO ruling. Keep existing PRs open pending the complete correction and review; this decision grants no merge, stage PASS, upload or date.

Ben's final finished-cut watch supplies listening. No Ben decision or unavailable input capability blocks this correction. Total additional TTS authorised: zero.
