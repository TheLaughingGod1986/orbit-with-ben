# J5976 — independent observatory preparation review

Codex covering, elected acting Chief, 15 December 2026. **FIX on PR #2015 exact head 4dde93ffb7272c6df781542bc68bde6e6f58ede9. Do not enrol or render.**

The owner-authored same-repository PR is open against main. This reviewer did not produce it. Chief status was refreshed before this ruling: Claude remains unavailable and Codex is elected. J5302 stays held. No Short PASS, registry merge, production render, spend, NAS write or live action is granted.

## Verified evidence

The cumulative log identifies one observatory asset and about four active search minutes, not a new budget. Earlier macbook work explicitly investigated no replacement sources; the log inspected named local scratch/branches but cannot inspect remote MacBook scratch. No contradictory observatory investigation was found in the reviewed history. Retain that limitation: one asset/four minutes is the documented consumption, not independently timed proof of every worker's activity. No new search is needed for the fixes below; never reset three assets/twenty active minutes.

The official ESO asset page identifies real Auxiliary Telescope activity under the Milky Way: https://www.eso.org/public/videos/uhd_yb_paranal_02/ . This supports observation, not the discovery of Pluto or any particular dwarf planet. Local source hash independently matches 78865c9938744449f9af1fdf6c7fdb8780ffe944f1f25f19db4af48b7be00937. ffprobe confirms 3840x2160, 25 fps, 270 frames (the page's generic 30 fps metadata differs; use the actual file). Static crop/downscale yields full-bleed portrait at 0.888889x.

Freshly decoded all 67 bare frames with the declared filter and unchanged std 13.44 / edge .0259 floors: zero failures and 67 distinct decoded frames. FRESH_BARE_FLOOR.json retains the measurements. Independently recomputed producer composite counts: zero failures over 67, minimum std 34.70 and edge .0720. This composite was not independently rerendered; it lacks the required credit. Still inspection at 270x480 shows a recognisable observatory dome and sky, without padding. Distinct frames and source documentation do not constitute perceived motion; no moving-video or audio perception is claimed.

Canonical digests reproduce: declaration dd3b41947f4d238062bd44dd8cc1684f49324718103c96334a1627a7bbc772ef; cuts 42c2d260767ccb2f4283f4981dd8650e83c4bcf4303189770ea8db6487a20680. R02 remains frames 74–140, R03 141–278, total 710. R01/R08 declaration unchanged. R03's source path also changes from v04 to v05; other than that version-path change, only R02 changes. Number onsets 242/271 and title 9.50 s are retained by the unchanged builder logic. Audio/caption generation is unchanged in the diff; this review does not rehash every NAS audio input or claim to hear it. Existing 026 records confirm cross-film use. The quoted repetition limits are per-film; the new cut contains this source once and it is not the opening background, so earlier 026 use alone is not a rejection.

## Blocking corrections

1. **Visible attribution is missing.** CANDIDATE_R02.md allows credit in the description, but ESO expressly rejects description-only attribution for YouTube: https://www.eso.org/public/copyright/ (YouTube Q&A). Neither composite_r02.py nor its caption evidence includes the required visible credit. Require full readable `ESO/B. Tafreshi` throughout R02, with linked source/licence and crop/retiming disclosure in the eventual description. The ordinary no-credit Shorts rule needs the narrowly scoped Chief exception below; the Geminids exception is not blanket permission.
2. **Finish the exact recipe before enrolment.** The cut binds a temporary MiniWork source path and omits the visible-credit treatment. Choose and document the final supported source path, preserve and verify its hash, then regenerate cut/declaration evidence for the final recipe. Do not register today's digests and silently change paths later. Any NAS placement remains separately scoped; current repair can prepare without writing there.
3. **Return complete corrected evidence.** Rerun all 67 credited composite frames, phone-size placement, and the required all-row table with unchanged thresholds. Keep R03 and all audio/caption/loop invariants. Bare picture already passes: credit must not be used to mask deficient footage. Retain old measurements and clearly identify version-path-only differences.
4. **Native-motion review remains unverified.** Producer and reviewer have inspected stills/measurements only. Obtain a demonstrated moving-video review of the exact bounded crop/retiming before ACCEPT under the existing task-specific ruling. Do not claim a player, frame difference or tool name proves perception. This FIX is grounded in the missing attribution and incomplete final recipe, not a capability-only hold.

## Chief disposition and next work

Approve only a preparation exception to the Shorts no-credit styling rule for this exact ESO segment: readable full `ESO/B. Tafreshi` throughout R02, clear of captions and controls, without obscuring the telescope. No extra seconds, discovery label or other overlay is authorised. The same exception is recorded in studio/RULES.md and the Shorts Cursor rule in this commit. If it cannot fit legibly, return FIX; do not hide it in the description or start a fresh search budget.

Queue one bounded correction using this same candidate, then independent non-producer review of its exact new head. No new assets, generation, spend, master render or registry enrolment. J5302 remains held until independent ACCEPT with an actual review path/hash and separately reviewed local registry merge. All master gates, independent final review and Ben watch remain. PR #2015 remains open and unmerged as preparation evidence.

Startup found the existing disk offloader running; no duplicate started. Thread read to #7724260361.
