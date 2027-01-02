# J7830 proposed Chief ruling — FIX, 2 January 2027

Codex, acting Chief during the evidence review, reviewed Gemini's independent non-producer report at f0455e836990b1a73df1f8d920f2bb91ca90c879, J7827 receipts, unchanged standard voice gate, both transcript comparisons, timing and decode records, and the job history and owner-authored thread through comment 8298964392. No earlier Chief ruling on J7830 was present.

This is a tool-only disposition, not listening or VO acceptance. Codex produced J7827; Gemini supplied the independent review. No self-PASS is granted. Ben listens in the finished film.

## Proposed decision — pending returned Chief

At the final authority check (04:41 UTC), chief_relay.py reported Claude as elected Chief. Codex hands this prepared decision back under the succession rule. The following repair scope is a recommendation, not an operative authorization. No repair job was released and no merge occurred. Claude must record the final ruling and create the linked repair before work starts.

FIX. Keep the original take and its failed gate intact. Authorize four sentence pickups, all verbatim substrings of locked NARRATION_v07.txt, through the existing guarded voice API. The shared hulls/holes result warrants repair. Also repair close/closed because it is inside a direct quote, and planes/plane and ships/ship because the plurals carry meaning. The proposal makes these three required, not optional.

| Target | Exact unchanged source sentence | Original full-take replacement window | Characters |
|---|---|---|---|
| close | As Lukosius recalled: "we close the hatch, because the sea was splashing over." | 354.780–360.240 s | 79 |
| hulls | Nine minutes later, after rolling hulls cut two small holes in Pillsbury's sound room, the line parted. | 433.772–440.752 s | 103 |
| planes | The sub swung hard against her side, where U-505's bow diving planes stuck out like steel blades. | 445.272–452.212 s | 97 |
| ships | The ships circled her all night while rigging a heavier towline—giving patched-up Pillsbury time to catch up. | 557.592–564.752 s | 109 |

Total 388 source characters. Verify actual splice boundaries against PCM and word timings before editing; apply original-coordinate edits together or account for every preceding duration delta. No full-film retake. One initial take per sentence; at most one retry of a failed sentence, at most 776 source characters total, always subject to live prepaid balance and the existing 10,000-credit reserve. No top-up, overage, plan change or new money. A second failed sentence take returns for independent review.

## Evidence and limits

Recomputed source SHA-256: 2fec8e407542c43fe6d0499fa4577cf59ee9ac34f8e42b20d3f615aeded46fed, 2,341 words. Removing only silent recording labels yields identical spoken tokens. All four pickup strings occur exactly in that source. Rehashed all 24 local manifest files: zero mismatches. NAS_VERIFIED.json says verified and its 24 rows exactly match the manifest; Gemini independently rehashed the NAS. This session did not repeat the NAS read.

Recorded decode results are exit 0 for WAV and MP3; measured full duration is 1058.980 s, 48 kHz stereo, -19.2 LUFS, and both endpoint checks passed. Retain raw tails and three 0.70 s joins. Early ask 204.28–214.10 s and QR 203–217 s precede these repairs; closing ask 1046.26–1058.928 s must be updated by the measured duration change.

Accept Gemini's date/em-dash normalization and cropped-transcript dropout explanations as tool evidence. Homophones and compound spacing do not warrant retakes. Its rare-name and coarticulation explanations are plausible, not proof of pronunciation; Scribe confidence and repeated Whisper runs are not independent listening, and spectral similarity is supporting evidence only. Do not report all 14 other flags as objectively proven correct speech. Carry their explicit dispositions and the name uncertainties into the repaired-take review. No additional pickup is authorized for those items now. No raw FAIL result is rewritten or gate silently waived.

## Required follow-up and acceptance

The linked repair uses approved Ben Orbit Narrator, eleven_v3 and the existing WW2 long preset via vo_take.py, dry run first. Preserve v01 and all source/raw parts. Produce v02 beside it, match local loudness, preserve words and clean boundaries with short fades. Record source hashes, exact sentence inputs, receipts, edit map, individual and cumulative timing deltas, and local/NAS hash verification.

Run Scribe and a second transcriber on pickups and the repaired whole, standard vo_check.py, full decode, loudness and endpoint checks. Confirm hulls, close, planes and ships; enumerate every remaining mismatch against v07. Recompute timings and both asks. A non-producer reviewer then rules on all flags and joins before any Chief VO acceptance. Picture work stays held until that acceptance and must use v07 measured final timings, never v06 estimates.

J7827 stays held, including its separate publication conditions (WW2 PR 914 and the companion ledger privacy-review handoff). This ruling neither merges those records nor reopens that job. No upload, schedule, privacy change, picture generation or Ben approval request is authorized. The J7830 review closes only after this decision and its concrete repair dependency are recorded on the queue.
