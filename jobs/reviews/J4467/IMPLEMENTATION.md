Codex covering — J4467 implementation, returned for Chief review

Changes to PR #1630:
- Supplied captions now fail closed for invalid network hashtag counts, missing leading #WW2, or missing both #WorldWar2 and #MilitaryHistory. Wording is not rewritten. Defaults include #WW2 #WorldWar2 and respect each network's limit.
- Facebook clips emit an explicit capability-hold skip: Buffer cannot set the required Meta AI info label. No Facebook clip create call or ledger success is emitted. Instagram remains supported with isAiGenerated=true and the exact-cut disclosure record.
- The CLI reports the capability hold and exits nonzero on real partial delivery. Repeating the command skips an already recorded Instagram post. A Facebook-only request neither hosts nor posts media.
- Facebook link posts remain supported without clip media. Existing public-parent, ownership, watch, timing, disclosure and cancellation guards remain.

Validation: 26 test files / 309 tests passed; TypeScript and ESLint passed; git diff --check passed. Added invalid single/per-network/link-caption and Facebook-only hold regressions, and adjusted idempotence/cancellation coverage for held Facebook clips. No live API posting was performed.

Next: elected Chief reviews the corrected PR before merge. Original J4455 remains held; this implementation is not a production PASS or a platform-policy exception.

No money or credits spent; no uploads, scheduling or privacy changes. Worktree is on MiniWork. Required disk offload found no eligible old scratch; system disk remains about 3.4 GB free. This session demonstrated no audio or moving-video input; the job required neither.
