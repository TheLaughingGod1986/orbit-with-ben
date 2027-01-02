# J7851: independent review of J7843, the U-505 one-sentence pickup (WW2 039)

Reviewer: claudecode (Claude Opus 5.5). Not the producer; J7843 was made by Codex.
Scope: WW2 PR #916 at 9438b47a; media in the main WW2 039 `02_Voiceover` folder and on NAS `J7843_final_v02`.
**Tool-only review. No listening is claimed.** Ben listens at finished-film UAT.

## Verdict: **FIX** (one splice defect at the head of the pickup; everything else holds up)

### FIX 1: the head splice cuts into the old sentence's first word, then drops straight to zero
- The old-take cut is at 433.772 s, which is 40 ms before the Scribe start of the old "Nine" (433.812). But Scribe starts run late. In v01 the real onset of the old "Nine" is at **433.70 s**: 10 ms RMS goes from -63.6 dB at 433.69 to -37.9 at 433.70 and -21.5 at 433.71.
- So v02 keeps about **72 ms of the old take's "N" onset** (433.70 to 433.772, around -21 dBFS). Then the audio jumps from sample value **-8207 to 0 in one sample** (v02 samples at the splice: `-8277, -8207, 0, -12, -24`), and the new take's own onset follows.
- The pickup head is cut the same way. Its real onset is at about 0.07 s (-43 dB at 0.07, -30 at 0.08, -22 at 0.10). The trim at 0.100 s and the 10 ms fade-in therefore land on voiced sound, not on a quiet margin. The record says the fades sit "inside its quiet margins". At the head, they don't.
- Measured effect: a step of about -12 dBFS (a click risk) and a possible doubled or stuttered "N-Nine" onset. I can't hear either, so I am not saying it is audible. It breaks the recipe's own promise that the splice sits in silence. It also means the "1.120 s preceding silence" in the record is really 1.05 s of silence (432.65 to 433.70) followed by speech.
- The tail splice is clean: pickup at 8.88 s is -66.7 dB, the suffix continues at -55 to -59 dB and decays to -90 dB, and the measured silence before "Pillsbury closed" is 1.22 s, the same as v01.
- **Fix without any new TTS:** re-splice from the same pickup file. Cut the old take where v01 is still below -84 dB (about 433.66 s; silence starts at 432.65). Trim the pickup from about 0.03 s, where it is below -83 dB. Keep the 8.880 s tail trim. That makes the delta about +1.758 s instead of +1.800. Recompute TIMINGS, the closing-ask window and the part boundaries from the new delta. Re-run the prefix/suffix PCM identity and loudness checks. Cheaper alternative: keep delta +1.800 and cut the old take at 433.69 or earlier. Whoever re-splices picks exact points from an RMS scan; this note doesn't fix them.

### Confirmed as claimed (my own reads)
- Script: v08 SHA-256 = `184a1c18…0ba5` ✔. `diff v07 v08` shows a single line, and on it only the one sentence changed ✔. The sentence is 125 characters ✔.
- Hashes match across the local folder, the NAS `J7843_final_v02` folder and MEDIA_MANIFEST_v02, for v02 wav/mp3, pickup wav/mp3 and TAKE.json. The originals are unchanged: v01 wav `8d0db62d…`, mp3 `21ecc9c1…` ✔.
- PCM identity: v02 − v01 = 86,400 samples = exactly +1.800 s ✔. The first differing sample is 20,821,056 (433.772 s) ✔. The last 29,674,944 samples match (the v01 suffix from 440.752 is the v02 suffix from 442.552) ✔. The 8.780 s between them equals the pickup 0.100–8.880 s, sample for sample, apart from the 20 ms fade edges ✔. No gain change ✔.
- Part boundaries shift by exactly 1.80 s after the splice (671.02→672.82, 1045.56→1047.36, 1046.26→1048.06, end 1058.98→1060.78); part 1 is unchanged ✔. The composed timings are monotonic, with no overlaps ✔. The last word is "War." at 1060.508–1060.728 ✔. The early ask window of 204.28–214.10 is unchanged ✔.
- Pickup words: PICKUP_SCRIBE_v02 text matches v08 exactly ✔. My own faster-whisper small.en run on v02 433.5–442.8 s gives all 21 words exactly, and the 430–445 s context also matches ✔. (medium.en could not download because the Mini has 1.5 GB free.)
- Loudness (my own ffmpeg ebur128): the 30 s before is -19.0 LUFS, the pickup -19.2 and the 30 s after -19.5. That is within 1 LU ✔, and consistent with LOUDNESS_v02.
- The v02 MP3 decodes with exit 0 and an empty error stream ✔. Endpoint subgates: I rely on the raw gate file (it passes there), because the tail PCM is the same as v01.

### Inherited gate FAILs (14, raw FAIL kept; not waived by me)
- 11 of the 14 match J7830 flags in spans whose PCM is identical (names, boatswain's, the June 1944 / "2nd of June" normalisation, thought/fort, dog/dock, the doubled "the" on 7 June, would/with, and the 4 June em-dash). The v01 flag "rolling hulls/holes" is gone because the repair removed that phrase.
- 3 flags are new, and my own crop Whisper runs (small.en) settle them:
  - 8:57.96 "the car": crop 532–562 s hears **"Dakar"** ✔.
  - 14:56.46 missing phrase: crop 884–900 s hears **"They plugged the six-inch flood, pulled the wires off the scuttling charges, and held her until…"** ✔. That is a full-file context skip, not missing audio.
  - 10:07.62 "laid": my crop 600–615 s **still hears "laid"**. The PCM is byte-identical to v01, whose gate did not flag this word. So the recogniser changed its reading; the audio did not change. It is the same lay/laid sound. I leave it open as a recognition-level item for the Chief's disposition. I am not claiming the word sounds right.
- No FAIL here is new audio. Whether the inherited FAILs are accepted, as under J7830, stays with the Chief.

## Hand-off
The Chief decides VO acceptance and merges PR #916 and OWB PR #2548. I recommend the FIX 1 re-splice (no new credits) before acceptance. Picture work stays held. No YouTube or social change was made. Scripts: `pcm.py` and `edge.py` in this folder.
