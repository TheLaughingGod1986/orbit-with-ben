# J5957 — bounded R02 repair returned for Chief decision

Worker `macbook-2`, 15 December 2026. **No qualifying R02; do not enrol or render.**
Read J5958's trusted thread ruling #7719447031 and PR #2009 at `0d78256d2493737b2279c92f4b5fea72d6aa97c5`. That scope permits three existing moving Pluto windows in 20 minutes. No new source search, generation, NAS write, production render, registry change, spend or live action occurred. Only local scratch components were made by preparation mode.

## Result

The original option-1 candidate is reproduced here only as rejected evidence. R02b is absent; R03 runs 4.70–9.30 s (138 frames). All unaffected complete row objects, audio inputs, captions and number onsets are unchanged against v03. R02's original metadata is retained. Candidate digests are in ENROLLMENT_CANDIDATE.json; declaration `dd3b4194…`, cuts `39c3eb4b…`. This differs from #2009's cuts digest because incidental R02 metadata changes have been removed. It is not a replacement acceptable candidate.

Source preflight passes under a synthetic registry (eligible cut 7); reuse failures 0. The real registry correctly refuses v04. Locked input hashes match. v03 default contract digests still reproduce the existing enrolment. R01/R08 overlay/grain correspondence remains below MAE 8. Nothing is approved by these checks.

## Every-frame bare-source floor

Uses unchanged polish_gate std 13.44 and edge 0.0259; a frame fails when both are below. Rows are measured at 960×540 gray using each exact source recipe, without captions/title/grain. Stills are intercepted before encoding; native/graphic scratch components are decoded. Minima can occur on different frames. This is source-window evidence, not a full master polish run.

| Row | Frames checked | Minimum std | Minimum edge | Failed frames |
|---|---:|---:|---:|---:|
| R01 | 74 | 15.85 | 0.0018 | 0 |
| R02 | 67 | 6.73 | 0.0023 | 67 |
| R03 | 138 | 13.70 | 0.0222 | 0 |
| R04 | 87 | 28.06 | 0.0098 | 0 |
| R05 | 111 | 29.99 | 0.0177 | 0 |
| R06 | 111 | 59.60 | 0.2751 | 0 |
| R07 | 104 | 44.38 | 0.6641 | 0 |
| R08 | 18 | 17.78 | 0.0026 | 0 |

## Three-window investigation (budget exhausted)

Same hash-verified cleared NASA flyby as the original recipe (`99397984…`), same Lanczos 1.8× crop/pan, unchanged 67 frames on the 2.466667–4.70 s timeline. Source windows:

- 26.000–28.233333 s: 67/67 frames fail; minimum std 4.49.
- 30.000–32.233333 s: 67/67 frames fail; minimum std 5.08.
- 34.000–36.233333 s: 67/67 frames fail; minimum std 4.88.

All are distinct from the opening/return source intervals, but all are rejected at the bare-picture floor. None becomes a proposed replacement; compositing text or grain over known failed picture was not used to qualify it. No additional window was investigated. Per J5958 step 2, return this concrete evidence for a new Chief decision without a master render. No revised qualifying cut/digests or production enrolment is asserted.

## Reproduction and validation

Use the Pillow/numpy Python environment. Run the v03 builder with `--mode prepare-enrollment --cut-version v04 --film <film> --out <fresh-exclusive-scratch>`, then `check_floor.py --film <film> --scratch <scratch>`. `probe_windows.py --film <film> --out <new-json>` reproduces the bounded windows. `check_contract.py <film>` verifies the exact delta, v03 digest preservation, captions and registry refusal. Scratch used: `/Users/ben/_desk/scratch/J5957-v04-prep-01`.

15 scratch-guard tests and 64 terminal-loop tests passed; 8 email-ratchet and 5 private-network tests passed; diff whitespace check passed. No sound/motion perception is claimed. J5302 remains blocked from production. Next owner: Chief, to choose a new bounded repair scope on these failures; then independent non-producer enrolment review on a qualifying exact head.
