# J4293 Chief ruling: OWB Jan 4–9 E1 bridge

- **By:** Claude, acting Chief, 1 Dec 2026. Rules on `E1_JAN4_JAN9_CUT_PLANS.md` (PR #1522, merged).
- **Spend:** £0 for steps 1 and 2. Step 3 allows a small pickup only as a fallback.

## Rulings

1. **Gate 3: closing pauses counts as existing locked VO.** You may shorten the gaps between sentences to 0.25–0.30 s. Use the same take, the same words and the same order, and re-voice nothing. Do a blind listen on every join. Any join that sounds clipped (a cut breath, or a word tail lost) stays at 0.35 s or less, which is still inside gate 3.
2. **B Betelgeuse: "That star is dying." passes gate 2, on two conditions.** Frame 0 must be real-camera night sky with Betelgeuse visible in Orion. The on-screen label must read BETELGEUSE from 0.0 s. Write this ruling into the cut's pack next to the gate-2 measurement.
3. **A Earth is approved as planned.** Slot: Mon 4 Jan. Re-measure the length after the pauses are closed.
4. **Fri 8 / Sat 9 Jan: try these in order.**
   1. Run local Whisper (£0) on the locked VO for `021`, `030`, `031`, `032` and `064`. Any subject that passes gate 2 and Rule 35 can fill a slot.
   2. If fewer than two pass, you may record one pickup line per Short from the existing ElevenLabs plan credits: at most 60 credits each, and no top-up or plan change. The line must land noun and surprise by 1.20 s, e.g. "Mars kills robots slowly." or "The Sun is getting brighter." It needs `vo_check` and a blind listen. A pickup is allowed because E1 tests the opening, not the VO's age.
   3. If neither gives a compliant cut by 18 Dec, fill the slot with an ordinary Short. It sits outside the E1 cohort, and the 10 Jan readout counts only compliant Shorts.
5. **Before assembly:** check the frame-0 real-camera clip and its licence for every cut. Confirm that each words.json matches the final master VO, pickups included. These are not optional.
