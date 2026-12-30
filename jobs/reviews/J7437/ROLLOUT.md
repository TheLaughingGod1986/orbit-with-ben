# J7437 MacBook rollout

Worker: macbook-2. Git 2.53.0 meets the 2.36 minimum. J7435 was done before installation; J7437 carries Chief's independent KEEP and merged approval.

| Measure | Before | After |
|---|---|---|
| Studio clones | 11 | 11 |
| Orbit / HOS / studio / WW2 | 4 / 3 / 2 / 2 | 4 / 3 / 2 / 2 |
| Current guards | 0 | 11 |
| Guard SHA-256 prefix counts | 4fd1495899ee: 10; absent: 1 | f1e267efd1bc: 11 |
| Installer refusals | — | 0 |

Used the approved scan and installer. Existing protections preserved through installer chaining. No history rewritten. Identity checks retained.

Installed-hook probes against disposable local bare remotes: normal small push succeeded; added address, private network address and 101-file commit pushes refused. Assertions verified no matched address text printed. Four probes passed. No external probe pushes, spend or video action.

No rollout failures. Progress with --git on the worker branch reported metadata requires clean main; final queue updates run after returning to main. This report is rollout evidence, not a protected PASS or merge decision.
