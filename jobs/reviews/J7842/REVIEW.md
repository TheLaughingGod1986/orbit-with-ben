# J7842 — USS Texas first cut: FIX

Codex covering, elected acting Chief, 2 January 2027. Chief status re-read before this decision: Codex elected; Claude unavailable. This is the independent check of Claude Code's finished cut, not approval of Codex's earlier archive preparation. No spending or live action.

## Decision

Return first_cut_v01 for picture correction. Do not set awaits or send this cut to Ben. The five-check formula gives **10/10**, but the **first-look must-pass FAILS**, and the first-minute full-bleed rule also FAILS. Independent captions-only keep-watching opinion is **7/10**; that lower opinion is retained, not overruled by the formula.

Master on the film NAS: `07_Edit/J7841/first_cut_v01/texas_first_cut_v01.mp4`, SHA-256 `82dfe8a98f25454028eeb69b5a62a202560fd2e42b78cda4fc6fdcef4b090580`. Handoff WW2 PR 929, branch head `7c33685e`. Runtime 867.8 seconds, 21,695 frames, 1920x1080, 25 fps.

## Exact fixes, no new narration

1. **Opening, S001 0–5.32s:** the dominant ship is Arkansas, with Texas tiny in the background. At 168x94 neither the background ship nor the small provenance label identifies Texas clearly. The first clear solo Texas shot begins at 5.32s, beyond the 3-second gate. Swap the A18 Texas shot into S001 and the correctly labelled P21 contextual shot into S002; keep the existing voice and re-run the asset repeat check. Inspect the new frame 0 at 168px. The 6.5s spoken name is already within ten seconds.
2. **S008 43.14–51.70s:** frame 48s confirms the P01 shell photograph occupies a narrow central band with wide black sidebars. Replace this first-minute card with a full-bleed 16:9 detail of the shell, or another existing, sourced picture of the same shell. A detail does not need both men's full bodies. Do not stretch it, blur-fill it or invent a different shell. Preserve the spoken teaser and duration. The later P01 use at 537s has the same treatment; inspect all P01 cards for the channel's clean 16:9 rule while correcting the first.
3. **Pacing advice from the lower independent opinion:** the opening hit is not reached again until 4:00. Consider removing the complete scene-setting sentences from 1:04.36 to 1:24.04, preserving Spear/Christensen introductions and every required subscribe beat. This is optional editorial advice, not permission for new words or a claimed improved mark. Any cut needs re-timed captions, quotes and repeat checks, followed by a new captions-only reading.

## What was checked

- Independently hashed the NAS master: exact match. Full ffmpeg `-xerror` decode exit 0. Video and audio duration difference about 0.003s.
- Extracted and viewed 28 still frames across the master, four contact sheets, and frame 0 at 168x94. This is a sampled still review, not continuous motion review or an every-shot approval. Evidence stays at `/Volumes/MiniWork/scratch/J7842-evidence`; no media committed.
- Master subtitle track extracted: 193 cues, exact cue-by-cue text and timestamp equality with producer SRT. Scribe/Whisper voice audit remains the existing J7807 evidence; no new listening claim.
- QR read independently from master frames at 174.5, 181, 187.9, 853 and 862 seconds: correct channel subscribe URL in all five. Absent at 170s, as expected.
- Final-master mix independently measured with `sfx_kit.py mix`: **-15.4 LUFS, -1.6 dBTP, PASS**. No volume fix required.
- Recomputed holds/repeats from rendered-frame input: 126 shots, maximum 9.84s, minimum repeat gap 61.12s, no gap or overlap, all archive. This proves the supplied render timing data, not every visual transition.
- `label_check.py RENDER_PLAN_v01.json`: PASS, 126 labels. This does not make tiny text readable or repair a shot's subject prominence.
- Bed source interval 220–417s decoded with `silencedetect` (-60dB, minimum 1s); no detected silence interval. Producer measurements put the ducked bed 18.7 LU below narration. Existing blind Gemini audition covered three short samples only. These are tool checks, not evidence that this reviewer heard the score, judged its instruments or perceived its loudness. No listening hold is imposed; measured sound passes, and the concrete picture failures determine this return.

## Film score

Separate reader received only title and captions, no build notes or existing marks. Its full reading is in `CAPTIONS_ONLY_READING.md`. Earliest full answer: 659.384s (75.98% of runtime); the later repeated answer is not used. Texas is followed throughout as the object at stake; Spear only partly. Three planted details return late. Five checks: opening 2, question 2, object followed 2, payoff 2, holds 2. First look: FAIL (subject clear at 5.32s); name by 6.5s. Loud enough: PASS.

The arithmetic score is not a release recommendation. The ledger records the lower 7/10 independent opinion and named fixes. Rebuild picture first, then independently recheck the changed shots and resulting timing. Keep original UAT deadline 18 January 20:00 and planned air 28 January 17:00 only as planning dates; neither is an upload or scheduling authorisation.

Thread read to #8303144129.
