# Production checklist — Orbit With Ben

**Episode:**  
**Date:**  
**Script review score:** ____ / 100 (must be 90 or more)

Rules: `00_Brand/Channel-Setup/STUDIO_PLAYBOOK.md` · `FAMILIAR_DANGER_STRATEGY.md` · `THUMBNAIL_AND_TITLE_RULES.md`

---

## Topic and script

- [ ] Familiar thing in danger. No existing public long on this subject. Competition check done. Ben picked it.
- [ ] Pre-build vidIQ audit signed off
- [ ] First 3 s of picture = the danger. Sentence one = the promise. Payoff named by 30 s.
- [ ] 4–6 acts told as cause and effect. The world does the science. Orbit in 1–2 beats only.
- [ ] Picture change about every 4–6 s. Every number sourced. No goodbye line. The last line hands off to the next film.
- [ ] One `[SUBSCRIBE BEAT]` after the first payoff (25–50%), a line from `templates/SUBSCRIBE_BEAT_LINES.md` not used in the last four longs
- [ ] Runtime 8–9 min (about 1,200–1,300 words)
- [ ] `npm run review:script` 90 or more · `npm run gate:episode` PASS

## Voice and picture

- [ ] Ben Orbit Narrator only. Speech around −19 to −28 dB mean. No silent stretches.
- [ ] AI Studio: Veo world, Omni only for Orbit. Veo/Omni audio stripped.
- [ ] Picture matches every sentence (mute test). Orbit on-model (one face, cream eyes with pupils, one underside glow).
- [ ] No reused cutscenes, scenery loops, slow-mo, freeze-pads or Ken-Burns text

## Assembly

- [ ] Inputs normalised to 1920×1080 stereo. A/V durations match after concat.
- [ ] Remint = picture only (original part audio kept)
- [ ] Chapter cards: soft starfield, about 1.5 s breath lead-in, music continues under the card
- [ ] End hold 15–20 s, music fades over about 10 s, picture fades to black over the last 2 s. No silent hold.
- [ ] Ocean/shore POV: no Earth globe in the sky. One Earth + one Moon at most (mid-plate frame checked).
- [ ] 4-second lower-right subscribe cue under the beat, with the picture still moving
- [ ] Watched once on a phone with the sound on

## Shorts (3 a week)

- [ ] 22–27 s. First-two-seconds rules. Orbit not at frame 0.
- [ ] `gate_shorts_open.py check` PASS for each export
- [ ] Exact live film title on screen at 9–14 s. Last 4 s loop to the opening.

## Packaging and Studio

- [ ] Title: one of the six shapes. No hashtags, suffix, hedged claim or repeat title.
- [ ] Thumbs: 2–4 words, readable at 168×94 (`thumb_preview.py`), add to the title, no Orbit. 3 variants for the long.
- [ ] Description (`templates/LONG_DESCRIPTION_TEMPLATE.txt`): 2–4 sentence scene-first opening (search phrase naturally in lines 1–2) · `Watch next:` (1–2 public films, no `/go/`) · story-beat chapters · comment question (matching pinned comment) · `Sources:` block (4–6 plain lines) · licence-required image credits grouped by agency · honest how-it-was-made line · 1–3 hashtags
- [ ] Upload private with `publishAt`. Long = normal publish, Sunday 18:00 UK (no Premiere). Altered content: yes.
- [ ] Long: one thumbnail, the strongest of three · end screen (best related long + Subscribe) · captions auto-synced · pinned comment posted with `update-pinned-comment.ts --create` and pinned in Studio
- [ ] Shorts: Related → the long each promotes · no new pin · zero `/go/`

**Ship only when every box is ticked and Ben has signed off.**
