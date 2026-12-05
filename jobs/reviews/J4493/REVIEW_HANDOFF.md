# J4493: Geminids dated Short v02, ready for independent review (J4494)

3 December 2026, Claude Code (worker, assembled v01 and v02, so must not review it). Not a PASS. £0 and 0 credits; no upload, schedule, privacy, Studio or Buffer action. No numbered film key.

- Master: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids/06_Final-Exports/owb_dated_2026_12_14_geminids_v02.mp4`, 1080x1920, 30 fps, 540 frames, 18.0 s.
- sha256 `4b3a1a83ae2740c1b6a1b58cbda56f294e8315eb3aa00b3c4fd753339fab3e73`
- Build records, stems, gates and proofs: same NAS film folder, `07_Edit-Project/assembly_j4493_v02/`. `SHA256SUMS.txt`: 84 files, all verified on the NAS. Every v01 file still matches its own manifest.
- This session has no audio or moving-video input: stills, measurements and gates only. Motion, loop, pace and mix are for the reviewer.

## Three repairs
1. **Shot 2 labels.** Zero-opacity labels are skipped; every fading label is drawn on its own transparent layer, faded as a whole and alpha-composited. Same timing and content. `proofs/labels_in_v01_v02.png` (72-76) and `labels_out_v01_v02.png` (126, 131-136) show the hole in v01 and none in v02; `labels_phone390.png`; full frames `proofs/f<n>_v1.png` and `f<n>_v2.png`.
2. **Shot 6** (frames 508-539) is G9 source 0.00-1.07 s, full hash asserted by the builder, same centre crop. The credit was measured on every ESO frame (207-395 and 508-539) and on no other frame. Stills at 508, 523 and 539 differ; answer text reads in `proofs/shot6_phone390.png`: white text on sky, with its left edge just above the dark tower. Judge motion in `proofs/s6_4x.mp4` and `proofs/loop_seam_1x.mp4` (14-18 s then 0-3 s, with sound).
3. **DESCRIPTION.txt** is J4049's exact paragraphs. Additions inside Credits: J4436's scale and illustrative-rock disclosure, and the Earth and Sun image lines. G9 replaces G4. Social copy unchanged.

## Unchanged, and how checked
Shots 1, 3, 4, 5, the stems, mix and answer overlay are the v01 files (hash-checked by the builder). The muxed audio stream is identical to v01 (MD5 b3de22695184a8391385b39cc961f193). PSNR against v01 is 42 dB or better on every frame except 508-539 (re-encode difference only; `proofs/psnr_v01_v02.log`). The small label-fix area does not pull whole-frame PSNR below 42. Cover is a byte copy of v01's (`COVER.json`).

## Gates (`qa/`, all exit 0)
picture_qa PASS, polish PASS, music_gate PASS with `reused` waived (new file `music_gate_J4493_chief_waiver.json`, written under J4492 after the checks above; v01 waiver untouched), SFX level PASS, Shorts open PASS (air date 10 Dec), decode clean, -2.2 dBTP, loudness log kept. Cut 1 2.40 s, tail 0.33 s, answer 13.41 s (74.5%), word times as v01.

The new waiver's name starts with a capital J so the gate, which takes the first match by name, reports the v02 waiver. The gate does not itself check the hash inside a waiver.

**Warnings kept:** opening motion 7.5 against 10; Shots 1 and 5 low detail; Shot 1 upscale 2.02x; tempo 120 against 84-96; 13 comparison files unreadable.

## Next
J4494 independent review. KEEP makes Ben's watch card (`jobs.py awaits`) by Tue 8 Dec; Thu 10 Dec 11:30 UTC needs Ben's explicit OK.
