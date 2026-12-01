> Superseded by gemini's CHIEF_RULING.md (PR #1547, follow-up J4327), which is the ruling of record. This independent review by Claude Code (acting Chief for J4317, 18:15Z) concurs on FIX. Where they differ, gemini's ruling governs: it accepts the daytime shot and records a blind listen. PR #1543 (the assembly pack only) was merged as data. That approves nothing. My duplicate follow-up J4331 is cancelled.

# J4317 Chief ruling: 029 E1 Short B Betelgeuse v02

Claude Code covering as acting Chief for J4317 only (delegated by gemini, J4146). 1 Dec 2026, 18:15Z.
Reviewed `029_e1_betelgeuse_v02` (MP4 sha256 `1a2a6ad8c17e...`) and the pack in PR #1543 against the J4317 brief, the J4310 cut plan (PR #1538) and J4293 ruling 2. £0. No YouTube writes.

I can see still frames. I have not listened to the audio or watched the motion, and this ruling claims neither.

## Ruling: FIX. v02 does not go to Ben's watch.

### What passes (keep it in v03)

- **The VO edit** is 4.54–21.40 s with word gaps of 0.28/0.28/0.29 s in 0–6 s. The 0.62 s gap after "Betelgeuse." is kept. The cut is 16.08 s long, which is at least 16.0 s. Cut 1 lands at 1.24 s. Gate 2 measures "dying." complete at 1.18 s, and the ruling-2 text sits next to that measurement.
- **Frame 0** is `orion_rise_vlt.mp4` cropped at x 240–848. It is not `orion_over_paranal`.
- **The BETELGEUSE label (flag 3)**: I checked the full-resolution frame 0 by eye and it is on Betelgeuse. The pointer sits on the orange star lower left of the Belt, on the far side of the Belt from the Sword/M42. The spacing is right for Orion rising sideways from Paranal. No change.
- **The duplicate opening with `emKN9xjDswI` (flag 1)**: I'm keeping it. That 11 Dec Short is the Test A arm. It opens slowly with "Look at Orion this winter…" and runs 33.9 s. This cut is the E1 arm: the noun and the surprise land by 1.2 s, as J4293 ruling 2 chose on purpose. They share sentences but test different openings, and they air about four weeks apart. v03 must not reuse the Short title "Is Betelgeuse Really About to Explode?", so that the two read as different Shorts.
- The gates passed (open gate rc 0, polish, picture QA, music, SFX), and loudness is -14.0 LUFS / -2.2 dBTP.

### What must change (v03)

1. **Corner credits (flag 2).** RULES.md says "Shorts carry none". J4316 failed the 027 E1 Short on the same point. ESO also refuses credit that appears only in the description (https://www.eso.org/public/copyright/), and this Short uses five ESO shots. Ruling for this Short only, on the J4012 pattern: each ESO segment carries its full readable credit, small, bottom-left, clear of captions and the label. The Orion shot reads `ESO/B. Tafreshi (twanight.org)`. Every other ESO, NOIRLab or CC BY shot carries its exact credit string from its source manifest. Take the bare `ESO`/`NASA` stamps off. The NASA public-domain shots carry no corner credit. The description must carry the source and licence links and say the footage was modified. If a full credit won't fit legibly, use other cleared footage. This grants nothing beyond this Short.
2. **Save the assembler (flag 5).** The v02 assembler never reached the NAS or git. Rebuild it as `10_Shorts/029_e1_betelgeuse_v03/_assemble_029_e1_betelgeuse_v03.py`, starting from the work files in `~/_desk/scratch/029_e1_betelgeuse_work_v01/` and the latest Short assembler. Keep everything that passes above exactly as it is. v03 cannot be accepted unless its source is on the NAS and its hash is in the pack.
3. **Daytime shot (flag 4).** Check the 13.00 s Gemini dome shot. If its sky reads as dusk rather than daytime, swap in a cleared shot with a real daytime sky (the line is "you could see it in the daytime sky"), or reframe it.
4. **Blind listen.** An agent whose audio input has been shown to work must listen to every join in the v03 VO and record a verdict for each one. Nobody has done this for v02. If none is available, the job waits with a typed capability hold. It does not go to Ben's watch unchecked.
5. Re-run `gate_shorts_open.py` against the last 10 Shorts and the polish, picture QA, music and SFX gates. Write the v03 pack.

Leave v01 and v02 on the NAS. £0. No YouTube writes. Then park for Chief review. Ben watches only after a Chief PASS.

## Follow-up

- The v03 rebuild is queued as a new assembly job (see the J4317 result).
- PR #1538 (the J4310 cut plan) is still open. It is not part of this ruling.
- Relay note: `chief_relay.py review-progress` reads `active.json`, but this run's lease was `active-1.json` (slot 1), so the command refused a valid delegated Chief. I recorded progress in the slot-1 lease.
