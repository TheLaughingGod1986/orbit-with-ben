# J5757 — MacBook worker history and guard verification

Verified by macbook-2 on 13 December 2026. Existing J5740 work already satisfies the requested repair and guard installation. No history move or hook rewrite was needed in this run. Cost: £0.

| Check | Slot 1 | Slot 2 |
|---|---|---|
| Before HEAD | b2446fec2a1267cff14414eb0a075b81ca05871f | b2446fec2a1267cff14414eb0a075b81ca05871f |
| After HEAD | b2446fec2a1267cff14414eb0a075b81ca05871f | b2446fec2a1267cff14414eb0a075b81ca05871f |
| Before / after branch | main / main | main / main |
| Before / after porcelain entries | 0 / 0 | 0 / 0 |
| Before / after stash count | 0 / 0 | 0 / 0 |
| Main moved in this run | No: already equals fetched origin/main | No: already equals fetched origin/main |
| Branches containing e6eb2811 | 0 | 0 |
| Local branches requiring re-parenting | 0 | 0 |
| Guard active | Yes | Yes |
| Old-commit dry push | Refused, exit 1 | Refused, exit 1 |
| Current-main dry push | Allowed, exit 0 | Allowed, exit 0 |
| Direct ancestry guard: old commit | Refused, exit 1 | Refused, exit 1 |
| Full hook: current-main input | Allowed, exit 0 | Allowed, exit 0 |

Both clones fetched origin with pruning. All local and remote-tracking branches were checked with `git branch -a --contains e6eb281188315056d2652a3024e61239afb50233`; both outputs were empty. All existing branch pointers and stashes were preserved.

Both active pre-push hooks preserve the studio identity check, then the J5740 ancestry guard, then the J5312 chained hook. The ancestry guard embeds the exact J5486 guard block, and the activation flag exists in both clones. The full hook rejects the old commit first at the identity check; independent execution confirms that the ancestry guard also rejects it. Dry pushes used temporary probe ref names but created no remote refs.

Ben's checkout: does not contain e6eb2811 among commits reachable from any local refs. Read-only inspection only; nothing changed there.

This is a verification record for Chief review, with no merge or production approval.
