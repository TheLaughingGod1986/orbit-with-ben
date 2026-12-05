# J4396 — built candidate and final crop repair, 2 December 2026

Codex covering. Still 2/4: the combined build/check step is not complete. No Short PASS, UAT, upload, scheduling or spend. Elected Chief confirmed by relay before the editorial decision.

The prior Charon selection fails the question and early-subject rules. EDITORIAL_run3.md authorizes a different, grammatical clause lift from the locked 064 recording: why Uranus rolls sideways, its size comparison, then the uncertain ancient-collision explanation. E1_run3.json records 25.833 s, 56 expanded spoken words, onset 0.06 s, surprise onset 1.38 s (end 2.10), first cuts 2.5/4.5, possible-collision answer 20.44 s > 70% at 18.08, last word 25.14 and 0.693 s tail. Source speech coverage PASS; no hearing or motion perception claimed. Preserve “possibly”.

v06 exists at `/Volumes/MiniWork/scratch/J4396_064_v06/exports/`: MP4, isolated stems, metadata, cut list, source hashes, custom cover, contact sheet and seven reports. **All seven automatic checks PASS**, recorded in GATES_v06.json. However its opening retains too much empty sky (the pre-grade cover measured 45% near-black). Chief editorial verdict is **FIX**, not a waiver or final PASS. Do not send v06 to UAT/upload.

## Resume exactly here

One detached render/check pipeline is running: **tmux J4396-v07**.
- log: `/Users/benjaminoats/_desk/logs/J4396-v07.log`
- completion exit code: `/Users/benjaminoats/_desk/logs/J4396-v07.done`
- outputs: `/Volumes/MiniWork/scratch/J4396_064_v07/exports/`
- builder: `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short04_uranus_sideways/build_v07.py`
- checks: `jobs/reviews/J4396/check_candidate.py`

Missing .done means still running: never launch a duplicate. v07 tightens the opening/loop to 1.95 base crop, uses a continuous clear pan plus a smaller continuous zoom within 2.35x, and retains the existing light sweep. Verify the actual frame-zero sky share/subject size and motion; do not assume the tighter crop passes. It reuses the identical cached v05 calibrated audio/stems (fallback builds from the locked source when absent).

After .done: read actual gate_results.json and every failure/warning, inspect opening/full-size flagged frames, verify crop/upscale and loop, and complete any remaining repair. v06's only automatic warnings were expected 25.83 s duration versus newer 16–19 band; the explicit job asks for a 22–27 s lift. Parent 064's title is exactly “Every Planet Explained in 12 Minutes (Mercury to Neptune)”, shown at 9–14 s. One own per-row angle render is materialized with its original NASA/ESA plate recorded, not a gate waiver. The smooth PIA18182 was replaced in the angle graphic with the Webb plate; source PIA21046 was inspected and excluded because it is Saturn. Earth footage with registration failures was replaced with the long's high-resolution Blue Marble plate; two adjacent crops are one appearance, followed by one later appearance. All sources already occur in the locked long. Prior failed reports are preserved, not waived.

Only after actual checks and editorial requirements pass: hash-copy final + stems + reports to the film's NAS Short folder, verify hashes and record canonical NAS paths, post cut/contact sheet/gate on the studio thread, then park for the independent Short PASS per brief. No YouTube/Buffer operation is authorized.

Publish: branch `codex/j4396-short`, own worktree `/Volumes/MiniWork/scratch/J4396-wt`. A previous run's checkpoint push was refused by automatic review. Do not retry a push and do not park this unfinished job for publishing: finish locally first, then standing Claude Code publication route. Intermediate builders are retained outside git at `/Volumes/MiniWork/scratch/J4396_diagnostic_builders/`; all media stays outside git. Render scratch offload found nothing eligible. The parent long edit status remains done; its temporary assembly claim is released when this run stops. No Ben hold or capability hold is appropriate.
