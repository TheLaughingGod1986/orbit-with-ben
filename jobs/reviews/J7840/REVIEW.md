# J7840 — C-47 first-cut independent review

Codex covering, 2 January 2027. **Return for fixes. No UAT or film PASS.** Chief status rechecked: Codex elected, Claude unavailable.

Candidate: NAS `ww2/02_Video-Projects/036_C-47-Skytrain-On-D-Day/07_Edit/J7839/first_cut_v01/c47_first_cut_v01.mp4`, SHA-256 `530fa60cdd5394c304102197fc35d2b8c31875d1999d856b28fe1c9eb3c58a1a`, independently recomputed. 781.96 seconds, 1920x1080, 25 fps, AAC and mov_text.

## Result and scope

Five-check rubric: **10/10**, 2 each for opening, question, followed person, payoff and picture hold. First look passes (C-47s visible and natively labelled at frame 0); loudness passes (-15.4 LUFS, -1.5 dBTP, independent previous checkpoint). This numeric rubric measures hold duration, not factual picture correctness. The fixes below remain blocking under the channel rules. The job brief's >=8 watch handoff does not waive those failures; keep `awaits` unset until the repaired cut is checked. The scorer may print `ready`; that is its numerical result, not a Chief approval.

Review is independent of the picture/edit producers (Claude Code and Gemini). Captions-only narrative reading, no producer marks or viewer results used: main questions at 49.64 and 53.10s; general answer at 649.638s, personal knowledge answer at 708.138s, reinforced at 731.198s. Airgood is followed; tanks and steeple are planted and paid off. This session reviewed all 187 captions and compared quotation punctuation with locked NARRATION_v06.txt.

## Verified

- Full ffmpeg video/audio decode with `-xerror`, exit 0. File hash matches receipt. Muxed subtitles equal sidecar text/times for all 187 cues.
- Extracted and inspected one midpoint frame from each of 119 shots (six sheets), additional native-size frames at 0/75/190/207/212/216/562/568s, and frame 0 at 168x94. No motion-perception claim; still review cannot establish smooth playback.
- Re-ran the inspected repeat/hold checker on actual PIECES: 175 pieces, contiguous 19,549 frames; 418.08s stills (53.47%); 89.01% combined archive; no consecutive diagrams; minimum still/drawing repeat gap 74.68s and same footage-window gap 68.04s. Source-window check is not a full pixel-repeat search.
- Shot 34 spans 12.32s but its rendered diagram visibly switches navigation/formation light states (207, 212, 216s). Longest unchanged visual span is 11.32s, not the total diagram-shot span. Diagram stages were checked in rendered frames.
- Independently re-ran QR decoding from nine master frames using zxing-cpp: six positive reads give the exact Field Order History subscribe URL, three negative controls give none. Both windows work. See qr.json.
- Sound check is tool-only; no listening claimed. Prior independent loudness result carried forward against the same verified hash. Full decode and silence scan completed in this session; no interval at or below -50 dB lasting at least one second was detected. Ben's final watch remains the listening, after repairs.

## Required fixes — no new narration

1. Correct the airborne-aircraft label in shot 12 (74.88-80.56s): replace taxiing/evening with C-47s in flight (USAAF film). Inspect each M_0841/M_0853 occurrence before retaining taxiing or evening; the source window changes within the shot.

2. Replace the invasion-ships label on M_1307 shots 31 (189.20-195.60s) and 74 (477.92-482.40s) with an accurate source-checked label for the aircraft/coastal-water view, or choose an existing interval that actually shows ships. Do not label aircraft as ships.

3. Correct caption quotation boundaries: close Airgood quote immediately after float in cue 100, remove the closing quote after itself in cue 101; close Prindible quote after visibility in cue 130, remove quotes around narrator sentence in cue 131. Restore the other direct-quote boundaries from locked NARRATION_v06.txt; fix in land to inland (cue 10) and Wingman to Wingmen (cue 81). Remux and compare all 187 cues.

4. Move the existing subscribe sentences at 421.678-431.158s and their 14-second QR window before halfway (390.98s), without new VO. Suggested whole-sentence insertion: after 3:59.86, before Then he flew into cloud. Preserve a clean breath, re-time pictures/captions/chapters/quotes and remeasure repeat gaps, mix and QR from the new master.

The frame at 75s clearly shows aircraft airborne, not taxiing. The 190s frame is water/coast; shot midpoint 192.4s and repeated 480.16s show an aircraft, not the promised ships. Do not globally relabel every taxiing shot as airborne: other sampled portions show the airfield and must be checked individually.

The subscribe change follows current WW2 rule 4 and SUBSCRIBERS_2027-01-02.md (from Avenger onward, before halfway). Current cue starts at 7:01.678 of 13:01.96, after halfway. Preserve every spoken word, use a new version, and recheck joins, caption timing, QR, source repeats and mix. All other edits are label/subtitle corrections.

## Handoff

Queue one assembly repair with these exact fixes, then independent delta review and updated score. Keep planned air 30 January 17:00 and Ben-watch due 18 January 20:00 as targets only. Do not publish, schedule, spend or record Ben approval. Review artifacts/screens remain under `/Volumes/MiniWork/scratch/J7840-complete/`; no media committed. GBP 0, no new narration, no live changes.
