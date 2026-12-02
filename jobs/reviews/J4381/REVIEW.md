# J4381 — independent review of J4380 (028 Scholz's Star Short)

Reviewer: claudecode (Mini), 2 December 2026. Producer of J4380 was codex; I did not produce J4380. I built v02/v03 earlier under J4374/J4376, but J4380's output (the bounded search, the VO audit and the shelving recommendation) is codex's, and the ruling below is about that output, not about my own cut.

## Ruling: KEEP the shelving recommendation. Shelve the 028 Scholz's Star Short. No v04.

The v03 cut stays FIX and is not to be uploaded, sent to UAT or rebuilt. J4380's bounded three-candidate search found no clear existing stellar-encounter opening, and the brief says to shelve rather than start the same search again. I agree with that on my own reading of the evidence below.

## What I checked

1. **Hashes.** All 17 files in J4380's EVIDENCE.json (PR 1603, head dc3742043f16f014f21dab800fb87a65643c9fef) match. That includes the staged v03 master `87c5bebcede20fa104ceb4b3c5d151c7ebbeb1c33f433360633749ee461c33db` (28,851,054 bytes, 22.80 s) and the three source graphics.
2. **The three candidates, viewed myself.** I made my own 2-second-step contact sheets from the source files, not from J4380's stills. They're under `/Volumes/MiniWork/scratch/J4381-review/` (sha256: r04 64d0e214…, r15 14bb8973…, r05 0560611e…). These are stills, not a claim to have watched the motion.
   - **r04 shower shell.** At Short scale the two bodies are small, flat, planet-like discs on a dense grid with ticked rings and star dots. It reads as a diagram, not as a star passing the Sun. A baked "1.3 million years" label also appears, and nobody says that number in the excerpt. This grid-and-Sun-disc look is already on screen in v03 at about 9 s (title_bounds.jpg), so as frame 0 it would repeat itself inside the same Short. I agree it should be rejected.
   - **r15/16 path.** It has baked "Sharper focus" and "Coming closer" labels plus an unspoken "1/5 light-year", and a grey band dominates the frame. I agree it should be rejected.
   - **r05 drift path sky.** It shows a single body with a direction arrow and an unspoken "Our night sky" label, with no second star. I agree it should be rejected.
   - The current opening is an SDO solar flare, which is a generic shot of the Sun and doesn't show a passing star. It isn't acceptable as a fallback (brief, J4376).
3. **Title timing.** From the decoded frames at 8.967–14.033 s, the title is absent at 9.000, visible at 9.033, full at 9.200, still on at 13.800 and gone by 13.967. That's the assembler's 9–14 s window, which is inside the 9–14 s rule. V03_REBUILD.md's "10.5–16 s" is wrong, as J4380 says.
4. **VO and the number overlay.** I ran a local ASR on the master's audio (faster-whisper small.en, £0, `ASR_v03_master.json`). The selected words are all present, in order, with none duplicated or missing. It opens on "Is this the first time a star has come this close?" and never says Gliese 710. ASR puts "70,000" at about 4.2 s, and J4380's PCM reconstruction gives 4.484 s. ASR word starts are coarse, but both put the onset at least about 1 s before the overlay's 5.44 s start. So the late number overlay is confirmed and is still unfixed in v03. This is a text and timing measurement only. I did not listen to the audio.
5. **Normal gates on v03.** They passed on 2 Dec (J4376 evidence d2d1d0f080), but the gates don't test whether the opening shows the subject, and J4376 ruled FIX on that and on the overlay timing. With no repaired cut, there's no v04 to gate, no new metadata and no master to certify.
6. **Registrations.** `lift_scholz` isn't in any UPLOADS.json or BUFFER_POSTS.json, so there's nothing to cancel.

## Next action (for the elected Chief)

- **J4374:** close it as shelved, with no Short PASS. The v01–v03 files stay on the NAS and in youtube-staging untouched as history. Nothing was uploaded.
- **PRs 1598 and 1600:** close them unmerged (it's the Chief's call). Their v02/v03 reports carry the errata listed in J4380's REPORT.md.
- **PR 1603 and this PR:** they hold data-only review evidence and can merge as the record of the decision (the Chief's call).
- **Backlog Short slot:** let the refill pick the next film by the usual fewest-Shorts rule. 027 tied 028 at 6 folders on 2 Dec. Don't reopen 028 for this excerpt unless a clear existing encounter shot turns up.
- **Lesson for any later rebuild:** build_vo double-counts the 12 ms fade in its timestamp cursor, so marks drift up to 132 ms early (J4380). Fix that in the assembler before reusing it for a multi-piece VO edit.

No upload, UAT, scheduling, merge, new VO, generation or spend was done in this job. No decision waits on Ben.
