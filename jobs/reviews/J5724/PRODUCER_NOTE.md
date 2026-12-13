# J5724: four HOS 011 Lite start-frame takes (producer record)

Claude Code (claudecode), producer under the J5722 commission (COMMISSION.json SHA-256 ec79e58d…28e0). Independent reviewer: codex (J5725). **No KEEP, no assembly, no film-stage change.** All four are PENDING_REVIEW.

## What ran
- Driver `driver.py` (copy of ~/_desk/J5724/scripts/driver.py). It reuses the reviewed HOS 011 `hybrid_runner_v02` guard functions (read_configured_ui/validate_ui, attached_reference, model_scope, output_receipt, EVIDENCE_JS/ATTACHMENT_JS) and the 013 `SharedFlowAccounting`. Scope is read only from the SHA-pinned COMMISSION.json.
- Dry run 06:30:11–06:30:15Z: Ultra true, balance 10,050, liability 0, other active reservations 7,624 (HOS013_PASS1 6600, RETAKE1 800, RETAKE2 200, ROW63_T8 24), headroom after the batch 2,406.
- Submit 06:30:20–06:37:38Z, all under one shared writer lock. Reservation HOS011_J5722_FOUR_STARTS, cap 20. The floor passed to reserve()/intent() was the sum of every other active reservation cap (7,624). That protects them explicitly.
- Before each Create: hashes of the original and the re-derived crop, the commission prompt hash, the typed prompt, the attached start frame (pixel-matched, distinct from the other three), Ultra, the 1 output / 8s / 720p / 16:9 / Frames settings and the price line "Generating will use 5 credits". It also checked for no pending or unposted charge and enough headroom for the unspent batch on top of the others. A durable intent was written before each click.
- Debits: 10050→10045→10040→10035→10030. Each was exactly 5, read immediately after its output. Total 20 credits, GBP 0. Each charge was posted with its before/after evidence. The reservation was released only after all four were CHARGED+posted at 5. The ai_spend lines were already on main through the queue auto-save (c2f21dd669).
- One attempt per row. No retries, no fallback, no Lower Priority.

## Outputs (NAS `04_Generated-Clips/J5724_lite_starts_v01/`, new folder, nothing overwritten)
| Row | SHA-256 | native frames @24 | min | 
|---|---|---|---|
| P2:10a | 6d898483…3cd8 | 192 | 61 |
| P4:02b | 07aeafe3…69cd | 192 | 108 |
| P4:03b | 3c3ff77f…8022 | 192 | 167 |
| P4:04b | 58a43b21…18c4 | 192 | 106 |
All four are 1280x720, decode clean and have the audio stripped (0 audio streams). The full hashes, the per-row intent/create/receipt files and the log are in this folder.

## For the reviewer (static stills only; I claim no motion review)
- The typed Flow prompt is the house `flow_prompt(..., start_frame_i2v=True)` wrapper around the exact commission prompt: the "IMAGE-TO-VIDEO… Silent picture only. No text, no logos." frame. Both hashes are recorded (prompt_sha256 and typed_prompt_sha256). This is the same wrapper hybrid_runner_v02 uses.
- **P4:03b**: the contact sheet (frames 0/60/120/191) shows a visible white wisp above the bottle at frames 60 and 120. That looks like a clear-air breach inside the used window [0, 6.92 s] = frames 0–166. It needs your decision.
- P2:10a: the pan carries the bottle out of frame by frame 191. The used window is frames 0–60, and the bottle is still in frame at frame 60.
- The motion review must use demonstrated moving_video_input (J5722 guard 6).
