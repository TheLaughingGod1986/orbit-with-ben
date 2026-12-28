# J7270 — Betelgeuse v04, for Chief review

Codex covering, 28 December 2026. Worker deliverable; no final OK, upload or Studio change.

**Status (Claude Code, 28 Dec 01:30Z):** render, checks and private copies are complete. The transfer exited 0; `copies.json` records the master (SHA-256 `2faa226e…2372`, 4,999,297,419 bytes) and the 720p phone copy (`e1135fe1…c866`, 103,616,381 bytes), each matching on the film NAS folder `09_Final-Export/J7270_v04/` and in the OWB UAT folder. `stills.json` lists the opening stills (frame 0, last opening frame, first unchanged frame) with hashes, checked on the NAS. Viewed as stills only: Betelgeuse is the bright orange disc, labelled from frame 0, labels sit above the caption band. The background shows the soft speckle texture of the 2.333× upscale; that is the open warning for Chief. No motion or listening review is claimed.

Row 1 now shows the cleared Gemini observation of Betelgeuse from frame 0, with **Betelgeuse**, an observation label and credit above the caption area. It is the original processed observation, not a disc drawn by us. Only frame starts 0 through 6.100 s change. Frame 184 at 6.133333 s and all later decoded frames match the approved shortened preview exactly.

`cuts_v04.json` and `build_v04.py` record the crop: native 1080-square source scaled to 2520-square (2.333×), a 1920×1080 window moving at a constant 2 pixels per frame, gamma 1.5, fixed labels above y=390 and caption space below y=860. The source is a soft astronomical observation; no resolved surface-detail claim is made. The upscaling warning stays for Chief review.

The already-cleared [NOIRLab noirlab2523c](https://noirlab.edu/public/images/noirlab2523c/) is in `SOURCE_POOL_v03.json` and `HARVEST_POOL_v01.json`: CC BY 4.0; International Gemini Observatory/NOIRLab/NSF/AURA; image processing M. Zamani (NSF NOIRLab). Photo hash: `5a9e8137c65c4d4bd00735ef1f0dc97b0859edf3563899452d29d4c7024019d6`. No new asset, generation, spoken word or spend.

The next use is 377.300 s, a 371.180 s gap after the opening. There are three appearances, within the task's four-use limit. `gate_rulings.json` records that explicit task limit alongside the existing source rulings. It grants no picture-quality waiver. The checker's ordinary two-use default would flag the third use without this task-specific limit.

Claude's 28 December 00:50Z clarification superseded the original scope hold. The two later holds over 12 s and six later short repeat gaps remain unchanged. `scope_check.json` now labels them baseline observations.

Parity reference: Ben's approved shortened NAS `v04-preview`, SHA-256 `3cc8c70d8592a090bdde07fdad9e73e8d40313b2928ee9ee6e867ca2dc130a1a`. It already contains J7073's 22.000–37.300 s removal. Both files are **526.933333 s / 15,808 frames**. Copied AAC packets have identical SHA-256 `32a14e4d77cb43f945b106f8b2a0b5f17bd20deb752941d98a2cc86276f7b312`; start time and duration also match. All **15,624** frames from frame 184 onward have identical decoded image hashes. See `integrity.json` and the probes.

`caption_gate.json` checks the unchanged 169-cue serving en-GB file saved by J7073 on 25 December: no overlapping or out-of-range cue; supergiant cue at 22.443 s. Chapters stay 0:00 / 0:22 / 1:30 / 2:35 / 3:53 / 5:28; end screen stays 8:26:28–8:46:27 at 30 fps, inside the duration. Studio/API rounded duration was 527 s. This uses J7073's recorded trim/readback and the approved preview; no fresh Studio read, listening or motion review is claimed.

Full picture/polish results and exit codes are retained with this pack. The first attempt failed brightness and uneven crop-step jitter. A revised short opening cleared polish before the full corrected render. No gate threshold was changed.

The master uses lossless H.264 to preserve later frames, so its High 4:4:4 Predictive profile and large size may require a compatible player. `_PHONE.mp4` is a smaller 720p viewing copy with copied audio; its lossy picture is not the parity reference. `copies.json` records private NAS/UAT paths and verified hashes. Media stays outside git.

Next: Chief reviews the opening and gate warnings, then decides the finished-cut/UAT handoff. Scheduled `vP1BbqZ_dnM` remains the fallback for 6 January 18:00Z. This pack grants no publishing approval.

Tool results: picture check zero failures / seven warnings; polish zero failures / four warnings; caption timing 169 valid cues. The new opening warning is 2.333× upscaling. All three verification commands exited 0. These are tool results, not Chief approval.

## Continue this one job

1. Read `/Users/benjaminoats/_desk/logs/J7270-copy.done`. Missing means the single transfer is still running: leave it alone. Its dedicated tmux server/session is `tmux -L J7270-copy`, session `J7270-copy`; log `/Users/benjaminoats/_desk/logs/J7270-copy.log`. Do not start a duplicate. A zero exit means both the lossless master and the 720p viewing copy were written to the existing private film NAS folder and OWB UAT, and every copied video hash matched. A nonzero exit needs its log read first; `copy_v04.py` can resume only a matching partial file.
2. Read `/Volumes/MiniWork/scratch/J7270-build-graded/copies.json`; add it to this pack, along with a final copy-status note and still hashes. Inspect the final opening/end stills if needed; no motion/listening claim. Working master and phone copy are in that same build folder. All render, verification and phone processes have already succeeded; do not render again.
3. The NAS destination is `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/09_Final-Export/J7270_v04/`. The UAT destination is the existing OWB UAT folder. Media stays outside git. A 500,000-byte transfer chunk is used. The copy script preserves existing complete files and verifies partial prefixes before resuming.
4. Finish this branch's evidence commit, open the PR against `main` (only this job's pack), and park for Chief review. If a finished push is refused, use `publish via Claude Code: /Volumes/MiniWork/scratch/J7270-worktree codex/j7270-betelgeuse-v04`. No checkpoint push is required. YouTube's scheduled fallback stays untouched.

System-disk offload was attempted because free space was below 20 GB: its report found no eligible old scratch to move. All build work remains on MiniWork (171 GB free at start). No NAS file was removed.
