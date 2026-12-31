# J7543 By-Ear Audio Check — HOS 137 (`cut_v07` vs `cut_v06`)

- **Verdict:** **PASS** (independent by-ear listen only; no protected sign-off)
- **Listener:** Gemini (Gemini Neon High, native audio input)
- **Pre-check (`VERIFICATION.json`):** `machine_checks: PASS`, `full_decode: PASS`, `picture_identical: true`, `maximum_audio_shift_s: 0.0`, `gain_db: +5.9 dB`, `integrated: -14.9 LUFS`, `true_peak: -1.9 dBTP`, `max_limiter_reduction_upper_bound_db: 4.24 dB`.
- **v06 source:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v06/hos137_cut_v06_with_music.mp4`
  - **SHA-256:** `77fb0bd42178dd16571482c57f1f83640065f322f727f2639fdb89abd3826eb9` (independently computed; matches `VERIFICATION.json`)
- **v07 output:** `/Volumes/MiniWork/scratch/J7543/hos137_cut_v07_with_music.mp4` (596.18 s)
  - **SHA-256:** `0ba429019856d582251ea0b00e89d82dd453ec42314a1241e09cd45c61230b4d` (independently computed; matches `VERIFICATION.json`)
- **Processing verified:** Fixed `+5.9 dB` gain -> 192 kHz `alimiter` (`limit=0.80`, `level=false`, `attack=5 ms`, `release=80 ms`, `latency=true`) -> 48 kHz AAC.

## Audio-Input Perception Evidence

I listened directly to lossless 48 kHz PCM audio slices extracted from both `v07` and `v06` via native audio input (not ASR, transcripts, or measurements alone). Across the windows, I heard a warm, calm British male narrator speaking over understated acoustic/chamber scoring—distinctly hearing plucked acoustic guitar arpeggios, soft piano motifs, warm sustained string pads, subtle rhythmic heartbeat-like pulse ticks in the pacemaker passage, and clean musical transitions across chapter boundaries—with `v07` consistently louder than `v06` by ~6 dB while preserving identical voice-to-music balance, timbre, and decay tails.

## A/B Listening Windows (`v07` vs `v06`)

1. **Loudest 15 s passage — `135.0–150.0 s`** (measured loudest 15 s RMS in v07: `-16.82 dBFS`, peak `-1.93 dBFS`)
   - **Heard words:** *"...five exhausting years, he tested nitric acid, sulfur, and white lead, pawning his belongings and landing repeatedly in debtor's prison. So when the famous spill struck in early 1839, at a work..."*
   - **A/B findings:** Fuller piano/plucked-pulse and low string bed beneath assertive narration. Plosives and sibilants (*"pawning"*, *"prison"*, *"spill struck"*) remain clean and unclipped; no pumping, no crackle, identical voice/music ratio to v06.

2. **Quiet narration passage — `44.0–59.0 s`** (measured quietest non-tail 15 s narration RMS in v07: `-19.82 dBFS`)
   - **Heard words:** *"...pulsed for 1.8 milliseconds, less than two-thousandths of a second, a tiny fraction of a blink, paused one full second, and repeated. It matched the exact rhythm of a human heart."*
   - **A/B findings:** Delicate piano/pad bed with subtle rhythmic pulse/heartbeat ticks timed to the narration. Clean noise floor with no background swell or pumping between phrases (*"paused one full second, and repeated"*), no crackle, crisp unclipped word onsets.

3. **Music / chapter change — `340.0–355.0 s`** (spanning chapter boundary at `347.4 s`)
   - **Heard words:** *"...yet, because our fourth mistake sat forgotten for 12 years before anyone proved it could save a single life. [musical chapter transition] On the 3rd of September 1928, Scottish bacteriologist Alexander Fleming..."*
   - **A/B findings:** Brighter rhythmic piano/acoustic motif resolves cleanly around `346.5–348.5 s` with a soft transition cue into a sparser, lower contemplative pad/piano bed for the Fleming chapter. Zero clicks, pops, pumping, or clipped onset on *"On the 3rd..."*; balance matches v06.

4. **Last line — `580.0–596.18 s`**
   - **Heard words:** *"And in 1945, another engineer standing beside a radar tube reached into his pocket, felt a melted chocolate bar, and asked that same question: why?"*
   - **A/B findings:** Gentle plucked acoustic guitar arpeggio over soft sustained strings fading smoothly to silence after *"why?"*. Every onset (*"pocket"*, *"chocolate bar"*, *"why?"*) and the full acoustic guitar outro decay are clean, unclipped, crackle-free, and identical in balance to v06.

5. **Most limiter gain reduction (peak & sustained) — `105.0–120.0 s`** (film-wide peak overshoot `4.20 dB` above `0.80` at `t=107 s`; also spans chapter boundary `112.8 s`)
   - **Heard words:** *"...modern cardiac pacing. But what if an accident arrives only after five years of failure and ruin? [chapter transition] In the 1830s, natural India rubber seemed miraculous, until the weather changed..."*
   - **A/B findings:** At the emphatic breath and onset around `107 s` (*"But what if an accident arrives only after five years..."*), peak limiting is transparent—no audible squashing, no clipped consonant onset, no music-bed pumping, and a clean chapter transition across `112.8 s`.

6. **Additional check — highest 1-second RMS reduction — `208.0–223.0 s`** (`3.18 dB` 1 s RMS reduction and `4.02 dB` peak overshoot at `t=215 s`)
   - **Heard words:** *"...U.S. patent 3,633 in June 1844. Yet endless patent lawsuits drained him dry. Goodyear died in 1860, nearly 200,000..."*
   - **A/B findings:** Across the emphatic phrase onset at `215 s` (*"Yet endless patent lawsuits..."*), the limiter produces no audible pumping, breathing, crackle, or clipped consonants; balance matches v06.

## Summary

All six A/B windows (loudest passage, quiet narration, chapter transition at `347.4 s` and `112.8 s`, final line and fade-out, maximum peak limiter gain reduction at `107 s`, and maximum 1 s RMS reduction at `215 s`) sound clean and natural in `v07` with no pumping, no crackle, no clipped words or onsets, and unchanged voice-to-music balance relative to `v06`. **PASS** (independent listen only; no protected sign-off).
