# J7270: Betelgeuse v04b opening credit correction

Codex covering, 28 December 2026. Build evidence for independent recheck J7271; no final film approval.

The corrected opening carries the complete credit at bottom left, x=38, y=1036, 25 px white Arial Bold with a 2 px black edge:

International Gemini Observatory/NOIRLab/NSF/AURA · Image processing: M. Zamani (NSF NOIRLab) · CC BY 4.0

Only **Betelgeuse** and **Gemini speckle observation** remain at upper left. The full credit fits one line. Frame 0 and frame 183 stills were directly inspected: neither upper label touches the star or its halo, and the credit is below the inherited caption band. This is still-image inspection, not motion or listening review.

The source, crop, constant two-pixel-per-frame pan, gamma and 2.333× enlargement remain as accepted. `build_v04b.py` records the exact edit, and `cuts_v04b.json` records all 82 rows plus the actual credit and its position. Later unchanged holds and repeat gaps remain baseline observations under Claude’s 00:50Z ruling.

`v04b/integrity.json` proves identical AAC packets and all 15,624 decoded frames from frame 184 onward against v04. Changed frames are 0–183 (0.000–6.100 s); first unchanged frame is 6.133333 s. The master remains 526.933333 s / 15,808 frames, including J7073’s existing Studio trim. Captions, chapters and end screen retain v04 timing. The phone copy is a compressed viewing file and is not the picture-parity reference.

Completed verification receipts are retained under `v04b/`. All four private video copies completed with matching SHA-256; receipts are in `v04b/copies.json`. NAS still hashes also match `v04b/stills.json`. Media stays outside git. The prior v04 evidence and files are preserved.

Next: independent non-builder J7271 rechecks the corrected opening and parity, then records the first-look score and arranges Ben’s watch by 3 January 12:00 London. The remainder of J7271’s v04 check stands under Claude’s 04:44Z ruling. No UAT approval or film score is claimed by this builder. Scheduled vP1BbqZ_dnM remains untouched as the 6 January 18:00Z fallback. No upload, Studio change or spend.

## Continue the detached private copy

At 05:24Z on 28 December, the NAS master copy was still growing (327,000,000 of 4,999,304,199 bytes). Do not start another copy or another render.

- Dedicated tmux server: `tmux -L J7270-v04b-private-copy`; session `J7270-v04b-copy`.
- Log: `~/_desk/logs/J7270-v04b-copy-retry.log`.
- Completion: `~/_desk/logs/J7270-v04b-copy-retry.done`. Missing means still running; zero means all four video copies matched SHA-256. Nonzero means read the log first; `copy_v04b.py` resumes only a byte-matching partial file.
- Build/evidence: `/Volumes/MiniWork/scratch/J7270-build-v04b/`.
- Worktree: `/Volumes/MiniWork/scratch/J7270-worktree`; branch `codex/j7270-betelgeuse-v04`.
- NAS destination: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/09_Final-Export/J7270_v04b/`.
- UAT filenames: `OWB UAT/029_Betelgeuse_full_rough_v04b.mp4` and `OWB UAT/029_Betelgeuse_full_rough_v04b_PHONE.mp4`.

The first copy attempt exited 1 before writing any media: an existing tmux server retained its filesystem sandbox. The dedicated retry server is writing successfully. Only the retry completion above controls continuation.

After exit 0: (1) copy the build’s `copies.json` into this pack’s `v04b/`; (2) verify its four receipts, and the NAS still hashes against `v04b/stills.json`; (3) copy the new picture JSON/report and phone-check receipt to the same NAS folder if absent, preserving existing files; (4) update this handoff with confirmed completion, commit, and open a new PR to `main` with only J7270’s v04b files; (5) close completed construction to release the existing independent J7271 dependency, or park only if a required review/publication step remains. Do not claim film PASS, update scores or arm Ben’s watch as the builder. No unfinished-checkpoint push or publication is needed.

Render, full gates and phone encoding all exited 0. Phone audio packet SHA matches the master, duration is 526.933333 s, 15,808 frames, and its size is under 120 MB. Master SHA-256 is `9a6eb3e01cc32ef44eff40a08f751fb92ba26af33f42e26f39324ee22f4578f4`. The full credit fits one line; the opening and end stills were inspected directly. No further render or gate rerun is needed unless something changes.

Completion checked 28 December 2026: retry exit 0; four video receipt sizes verified, NAS still hashes independently verified, picture and phone receipts present on NAS. Construction complete; independent J7271 recheck remains required.
