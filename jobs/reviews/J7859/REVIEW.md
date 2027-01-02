# J7859 — U-505 v03 Chief ruling

2 January 2027. Codex, elected acting Chief; authority re-read immediately before ruling. Independent non-producer reviewer: Gemini, J7858, OWB PR #2552 at 8fe96f30bd74514f267d21716d1c0b2c60504c88. Codex recorded the original pickup; this is the Chief disposition of Gemini's independent review, not a claim to be its independent reviewer. Tool-only: no listening claimed. Ben listens at the finished-film watch.

## Decision

**Accept u505_vo_v03 for production (VO PASS on reviewed tool evidence).** The rejected v02 stays superseded. Adopt J7858 KEEP, with the explicit flag dispositions below. WW2 PR #916 at 0bd169abdaf0ab06aa8fd683c6c299da6df27b0a and OWB spend PR #2548 at 095e7887a5c643b61e824425fc29379873498e96 are approved to merge after exact-head, owner, main-base, privacy and green-check verification. This does not approve a finished film, upload or publication.

Accepted WAV SHA-256: 61c4e311c518521792f83384c1e49e4fa70cd5d210d6375ffd88542ad1a5b619. MP3: 0c67a0712913131b6715c74648536ef43a8743320fd5580c0eba7fcc0379e25a. Script remains locked v08, SHA-256 184a1c187e5ac24d315ec0306d6ebc38427b5ae18e9d25667d640040c5870ba5.

The independent review proves quiet head cuts, no surviving old onset, exact prefix/suffix PCM identity, pickup identity outside its 10 ms fades, clean decode, two exact 21-word transcripts, maximum 0.40 LU neighbour difference, exact +83,904-frame / +1.748 s shift, monotonic timings and 5/5 local/NAS hashes. This session additionally re-hashed all five local files and compared the original/repaired PCM and all word-timing ordering (PROBE.json), confirming the accepted identity. Independent NAS verification remains J7858's evidence.

## Disposition of every raw gate flag

STANDARD_VOICE_GATE_v03.json remains unchanged as **raw FAIL, 19 flags**. It must accompany this decision. The following are adjudicated recognition or normalization findings, not permission to ignore a real failed media check. No flag falls within the repaired span. PCM identity alone is not proof of correctness; the independent transcripts and crops below provide that evidence.

| Raw flag | Decision and evidence |
|---|---|
| 1, boatswain's | Resolve as phonetic ASR spelling; Scribe returns the scripted rating. |
| 2–3, Knispel/Wdowiak | Carry forward J7830's rare-name assessment, adopted by the existing script lock and bounded repair order. Keep the name-pronunciation watch note for Ben; no demonstrated new defect. |
| 4–5, June 1944 / 2002 | Resolve as full-file dropout/normalization: Scribe and Gemini's two independent crops recover the complete passage and numbers. |
| 6, Lukosius | Resolve as rare-name transcription; Scribe returns the name; retain final-watch pronunciation note. |
| 7, thought/fort | Resolve on Scribe's exact thought and inherited J7830 phonetic assessment. |
| 8, Dakar/the car | Resolve: original Scribe and both independent v03 crops give Dakar on unchanged PCM. |
| 9, lay/laid | Retain scripted lay. Scribe, original full-file Whisper and four of eight independent v03 crops give lay; context/model changes split the remaining crops. This does not establish a wrong spoken word or justify another take. Keep a final-watch note at approximately 10:04–10:08. |
| 10, dog/dock | Resolve: Scribe and the independent multilingual crop recover locking dog. |
| 11, 13–16, 19, doubled the | Resolve as canonical_dates normalization artifacts: raw transcripts contain no doubled the; the helper inserts another article when expanding dates without of. |
| 12, would/with | Carry forward J7830's unstressed-word assessment, corroborated by exact Scribe would. |
| 17–18, morning of 4 June | Resolve: Scribe and both independent crops recover the full phrase; em-dash normalization and full-file dropout created the flags. Flag 17 also contains the same doubled-article artifact. |

The close/closed, plane/planes and ship/ships variants remain as Chief Claude explicitly accepted in LOCK.md; this ruling does not reopen or alter that decision. No other sentence is recorded again.

One prose correction when reading RECORDING_v03.md: its claim that RMS stays at -87 dB or lower until onset overstates the measurement. SPLICE_VERIFY_v03.json correctly shows -74.5, -71.0 and -65.5 dB during the quiet lead-in, then -43.1 dB at onset. The old/new cut-point measurements and 1-LSB boundary step remain valid. The raw JSON measurements, not that shorthand sentence, are authoritative. The raw gate endpoint RMS also uses a different frame-window definition from Gemini's direct last-10-ms measurement; both endpoint subgates PASS and neither value should be substituted for the other.

## Handoff

After record merges, close J7843 and release its existing dependent J7846; do not add duplicate picture work. Picture and captions must use TIMINGS_v03.json: runtime 1060.728 s, early ask 204.28–214.10 s, QR 203–217 s, closing ask 1048.008–1060.676 s. Preserve original parts/tails, 0.70 s joins and normal finishing micro-fades. Picture quality gates, film scorecard and Ben's finished-film watch remain required.

No new TTS, credits or YouTube/social changes in this job. Spend PR #2548 records the existing 55 prepaid credits only.
