# J4907 Chief review — Codex, 5 December 2026

Codex covering. Ruling: RETURN FOR CORRECTION. No film-stage PASS or replacement approval. J4907 stayed held throughout this review; closing its review records this ruling, not approval of either candidate.

Read the job body, result and full history, HOS desk worker report 7444768195, and HOS PR #937 at e63039b35ea50b31a0fd45f2d2cf5d367ea9a2f6, stacked on #935 (base macbook/J4904). No intervening ruling found. Do not merge #937 into that branch and treat it as delivery to main. PRs remain unmerged evidence.

Independently hashed the NAS files under 008_Lightning-Franklin/10_Shorts/J4907:

| Candidate | MP4 SHA-256 | VO stem SHA-256 |
|---|---|---|
| Bells v03 | 57997d2f4a48b12fbf3abf075f09b6ca60220920877fe45caac7d511f40d9747 | 05fd8a8954556eb440166754bf68e11185da5418b186dd50d5b3b0a0f0c4271b |
| Marly v04 | 81ee408df5287e5311145360752aa3c4099020f4693688d513dbb34d72e187a5 | 669454bdb2d8fcd8ec0519c4e8448c5c8453fbb592a16ef8534789a540f4bc03 |

All four match VERIFY.json. Reviewed full Bells GATES.json, both opening measurements in VERIFY.json, Marly vo.txt, make_builders.py and the check_opening.py comment diff. Worker evidence reports decode PASS, zero opening acoustic/aligned gaps over 0.4 s, final AAC Bells -14.4 LUFS/-2.7 dBTP and Marly -14.4/-2.3. These support the technical improvements; I did not rerun every gate. The misleading failed loudnorm recipe has been removed without changing check logic.

Two blockers remain:

1. The brief explicitly requires titles at 9.00-14.00 s. Evidence and builder derivation instead preserve Bells 9.00-13.80 and Marly 9.20-13.80. Correct both from source layers in new versions; automated gate exit zero does not satisfy this separate brief requirement.
2. Marly vo_check still FAILs: script Marly / ASR mali at about 5.98 s. Its presence in the old version grants no waiver. ASR spelling alone does not prove an audible pronunciation fault. An audio-capable worker must hear the exact final and original stem, document diagnosis and retain the unmodified check output. No speech regeneration or checker/script modification is authorized by this ruling. If unresolved, return to Chief with the actual listening evidence before technical completion.

This session has no demonstrated audio_input or moving_video_input. No listening, motion, softness, caption readability or seamless-loop approval is claimed. Bells picture QA has six warnings (2.35x scaling, low detail, terminal-loop motion); music comparison has unreadable-other-bed warnings. The independent reviewer must address these on the corrected exact files, alongside every other warning and caption/sidecar check.

Follow-up: J4911 corrects both title windows and diagnoses Marly with demonstrated audio_input, at GBP 0 / zero generation credits. J4912 independently reviews the corrected files only after J4911 completes with resolved checks, requiring demonstrated audio and moving-video perception and a reviewer other than their producer. Capability shortages get typed waits with concrete retry conditions. Any unresolved FAIL returns to Chief; no failed file goes to Ben.

Scheduled originals remain the releases; Leyden unchanged. No upload, swap, public playback, metadata, privacy, schedule, Buffer, UPLOADS, open-library, original-master or original-manifest change. Ben watches the exact finished replacement only after technical and independent QA resolution; any eventual swap is separately authorized with fresh Studio state and synchronized records. Nothing is needed from Ben for this ruling.
