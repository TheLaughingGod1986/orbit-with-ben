# J4375: independent review of J4322 HOS 008 s06 v02 (PR875 @ 60fb0084)

Reviewer: claudecode (Claude Code, mini). Producer: codex. Done 2 Dec 2026. No spend, no upload, no rebuild.

## Verdict: KEEP. Asking the elected Chief to record final Short acceptance

The one VO gate FAIL (small.en hears "Marly" as "Mali" at ~6.18 s) falls under standing rule (d) as it already applies to the exact source take. The recut leaves the disputed phrase untouched, sample for sample. The raw small.en FAIL stays on record as is. No gate code, transcript or evidence was changed.

## 1. Marly / rule (d) evidence

- Source take: NAS `008_Lightning-Franklin/02_Voiceover/hos_008_part03_a_kite_in_the_storm_v01.mp3`, sha256 `94ca02f76daa22b3a138ecd0977f9e69cff2a71ca270f62b4962a8398758c086`. I recomputed this hash and it matches BUILD.json `vo_src_sha256`, VO_TAKES_KEEP.json Part 03 and TAKE.json `sha256_mp3`.
- Receipts on that hash:
  - TAKE.json Scribe transcript has "Marly," at 27.16-27.60 s (stt/…/stt_raw.json).
  - vo_check/part03_vo_check.json (faster-whisper small.en) gives the single FAIL at 0:26.62: Marly → Mali.
  - Cursor's clip re-check, desk comment 6036025459 (PR #180, 7 Oct), covers 25.0-30.0 s: Scribe "a garden at Marly", medium.en "in a garden at Marly near Paris.", small.en "Mali". Scribe for the whole part is 100.0%.
  - Ruling 6036029465: accept v01 and create rule (d). Confirmed by 6036046520. Both are `from=claude` desk messages posted through the owner account.
- Rule (d) has four conditions and all of them hold. The word is a proper noun (a place). Scribe and medium.en both match the script. Only small.en differs. Scribe is ≥99% for the whole part.
- The recut leaves the phrase intact. I decoded the source mp3 with ffmpeg to 48 kHz s16 stereo, the same settings as builder line 265. Then I compared it with the delivered stem `v02/stems/vo.wav` (sha256 `5afb8176…13a01e`, NAS copy):
  - Segment 2 sits at exactly source 23.62 s → output 3.24 s (offset 20.380 s, 0 samples off). Segment 1 sits at exactly source 36.08 s → output 0.00.
  - Output 3.261-15.684 s is bit-identical to the source decode, including all of "a garden at Marly, near" (5.9-7.6 s, 81,600/81,600 frames identical). Output words.json puts "Marly," at 6.78-7.22 s.
  - The only samples that differ fall inside the two 15 ms fades: 3.240-3.261 s and 15.685-15.720 s. Those edges are 3.54 s before and 8.5 s after the disputed word. Segment 1 is identical apart from its own fades.
  - The stem is a `-c:a copy` of the trim (builder line 303) with no gain or resampling step. The master mix applies only linear loudnorm.
- Conclusion: the disputed phrase in v02 is the same audio that was accepted under rule (d). The ruling covers it. The current gate still says FAIL, and that line stays visible in REPORT.md and GATES.json. This review supplies the documented rule-(d) exception for this cut. It is not a PASS from the gate.
- Missing evidence: medium.en has no raw JSON in git. The receipt is the 7 Oct desk report. No new run is needed: no model is cached, and a download plus rerun would not change the evidence chain.

## 2. Edit, warnings, gates

- Master on NAS `…/10_Shorts/J4322/v02/hos_008_s06_marly_lightning_v02.mp4`: sha256 `d59f517f…c2a43810` (recomputed, matches), 16.60 s, h264 952x1692 at 30 fps, aac. bed/sfx/vo stem hashes on NAS were recomputed.
- Hook: spoken "sparks" starts at 0.04 s and "rod." at 1.30-1.66 s. The ending "As a storm cloud passed," (13.72-15.24) leads into the opening on replay, so the loop sentence works as written. The former delayed-hook FIX is resolved on the source timings.
- Five unmodified gates exit 0: sfx, open, picture, polish, music. vo exits 1, on Marly only. I am keeping the exact results that REPORT.md/GATES.json record.
- I looked at stills only, at 0.0/0.3/1.4/2.5/3.5/5.0/8.0/10.5/13.5/14.5/15.5/16.4 s, plus Chief's 10-frame sheet:
  - **2.35x upscale WARNs (all 5 rows):** every plate is an approved 1280-wide 3D cartoon source scaled with lanczos. At sheet scale the frames read clean, with no blocking or ringing, and the soft cartoon style hides softness. Accept as a warning.
  - **13.5 s low-detail (marly_4, edge density 0.0475 vs p5 0.0483, 1.7% under):** this is the stormy sentry-box plate, with motion blur from rain and wind. It is a real subject, not an empty or broken frame. Accept as a warning.
  - **Terminal loop:** 16.4 s (spark plate, source ~1.0 s) and 0.0 s (same plate, source 1.1 s) match in framing and subject. The only change is the hook text appearing at frame 0. The gate says it is a prescribed return, not proof of seamless motion. That is left to Ben's watch.
  - **Captions:** box-free Didot italic, bottom third, readable, clear of faces. The hook card "France caught lightning / before Franklin's kite." sits at 0-2.25 s, top third, readable. Note: the spoken words "sparks jumped from the rod" (0.04-1.66) get no bottom caption, because captions start after the hook card (builder line 195). v01 used the same design and it does not block, but Chief may want it noted.
  - **WHEN card:** "Marly, France / May 1752" at 4.0-7.0 s, right side, clear of the figure. It is historically right: Dalibard's Marly-la-Ville trial was on 10 May 1752, before Franklin's kite in about June 1752.
  - **Parent title overlay:** "Full film / Benjamin Franklin's Kite Experiment Explained" (YqCWYlv_LCY) at 9.2-13.8 s, top, readable. The "Full film" label is small but legible.
- **Observation (no block):** the master is 952x1692, not the 1080x1920 the other HOS Shorts on the NAS use. It is a correct 9:16 native crop that avoids a further upscale, and v01 had the same size. Chief can decide whether it needs a 1080x1920 rescale at packaging.
- I make no claim of hearing or seeing motion. These checks come from stills, hashes and sample comparison only. Ben's final watch covers the perceptual check.

## 3. Next

Elected Chief: record the final Short acceptance for v02 under rule (d) on this evidence, then prepare Ben's watch. Do not upload or schedule. v01 and v02 are both kept on the NAS and in PR875.
