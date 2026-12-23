# J6814 — HOS 011 P3:08b v06 take 2

**Verdict: FIX.** Reviewed by Codex (non-maker), 23 December 2026. The high white collar is repaired, but the required fully hidden face is not. The foreground framing also exceeds the prompt's small peripheral figure.

## Exact evidence inspected

- Source records: [HOS PR #1252](https://github.com/TheLaughingGod1986/history-of-science/pull/1252), immutable head `d4ea3a9abcc8bc5350c6685c866a5aacc6635a66`; `jobs/reviews/J6046_v06_rear_gallery/PROMPT_v04.txt`, README's Take 2 section and `evidence/t2.receipt.json`.
- Actual NAS still: `011_Surgery-Before-Anaesthesia/04_Generated-Clips/J6046_p3_08b_v06_rear_gallery/P3_08b_start_v06_t2.png`, 1376 × 768.
- Recomputed SHA-256: `cc1f6f7db60ac342f4f1dd25e3e45186cb1cc8f05ca5c14a32b11ee501596496`, matching the brief and receipt.
- Viewed the actual full still through the session's image input. This is a still review only; no motion or audio review is claimed. Maker notes were not treated as approval.
- Locked line checked: “When it was over, Warren is said to have turned to the packed room and told them: Gentlemen, this is no humbug.”

## Findings

| Check | Result | Visible evidence |
| --- | --- | --- |
| J6796 fault 1: no face, cheek, jaw or profile edge | **FIX** | At the right edge of Warren's foreground head, his ear, pale sideburn and a strip of cheek descending to the jaw are visible (approximately x=300–380, y=190–375 in the original). His head is turned enough to reveal its side. This fails the explicit rear-only condition even though no eye is visible. |
| J6796 fault 2: high white collar clearly reads | **KEEP** | A broad, bright, upright white collar visibly separates the neck from the dark coat. This previous fault is resolved. |
| Small cropped figure at the extreme left | **FIX** | Almost the whole back of his head and a substantial shoulder/upper torso occupy roughly the left third, extending to the lower edge. He reads as a large foreground figure, not the small cropped head, neck and upper shoulder specified. |
| Grey-white hair and dark charcoal period coat | **KEEP** | Both are clearly present. |
| Packed gallery and restrained reaction | **KEEP** | Rising curved wooden tiers hold many adult male spectators looking towards Warren, with raised brows, parted lips and restrained attentive poses. No applause or theatrical celebration is visible. The gallery fills the majority of the image. |
| Patient and operation excluded | **KEEP** | Neither patient nor operating area is visible; the foreground rail screens the lower area. No reflected operation is visible. |
| Period setting and house look | **KEEP** | Warm wooden amphitheatre, tall windows, period coats and cravats, rounded stylised faces and finished cloth support the HOS 3D reconstruction look and the reaction beat. This is visual prompt compliance, not independent architectural authentication. |
| Forbidden content | **KEEP** | No visible women, children, modern medical objects, readable text, Explorer, robot, blood or gore. |

## Required correction and handoff

The face must be entirely hidden, and Warren must become a genuinely small cropped figure at the extreme left. Preserve the now-readable high white collar and the successful restrained gallery reaction. Do not paint-patch this still or treat animation as a way to repair it.

Both authorised takes are used. This FIX does **not** authorise another take or release J5668; the KEEP-dependent closure of J5924 and J6044 does not apply. The existing Chief scope requires a new recorded Chief decision before any further generation. The next framing proposal should follow the playbook's two-failure rule: change the framing or start frame rather than merely strengthening the same prompt again.

J6814's review deliverable is complete. No generation, spend, merge, media alteration or production-stage approval was performed.
