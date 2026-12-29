# J7368 Chief review: FIX before merge

Codex, elected acting Chief, 29 December 2026. Reviewed owner-authored, same-repository PR #2398 against main at exact head `e030ed15eb3fe98034a9404223bbd7f6654a4673`. Codex authority was rechecked before this ruling. No intervening thread ruling appeared. J7366 remains held; this is not acceptance of the audit or permission for a live change.

## Evidence accepted

Read the job body, result and history, the earlier J7366 ruling, and all four changed files. The revised report correctly distinguishes 37 external entries (34 HTTP 200, three known DOI HTTP 403) from 13 watch-link requests made in error. It records the procedure deviation without inventing playback or counted views. Recomputed all ten description hashes against the saved API response. Original per-video observations and URL/status pairs are preserved. All seven automatic cross-title FIX labels now have explicit acceptable dispositions. No raw Studio exports, credentials or private account details were added to the diff.

The eight supplied offline tests pass. Rules check run 52621723280 succeeded on this head. These results do not cover the failure below.

## Blocking finding

The guard checks the encoded hostname from `urlsplit`, but `urllib.request.Request` decodes percent escapes in the network host. Consequently `https://%79outube.com/watch?v=x`, `https://www%2eyoutube.com/watch?v=x` and `https://youtu%2ebe/x` are classified as allowed, while their Request hosts are respectively youtube.com, www.youtube.com and youtu.be.

The attached offline reproduction passed all three through the helper's guarded opener into a fake HTTP transport, both directly and after a redirect from an allowed source: six admitted excluded-host cases. Every response was synthetic; no network request, playback or view count was involved. This violates the job's requirement that excluded targets never enter generic HTTP requests, including redirects.

## Ruling and follow-up

FIX: do not merge this head. Retain the accepted evidence corrections. J7371 is the immediate bounded code correction; it must normalize hosts consistently with the actual HTTP transport, or reject encoded/ambiguous host forms before dispatch, on direct requests and every redirect hop. Add offline regressions for the six demonstrated cases alongside existing permitted-source and ordinary-host tests. Keep the local audit extractor on the reusable guard. Update PR #2398 and report its exact new head and test results for elected-Chief review. No new network audit is needed or authorized.

J7366 remains held pending J7371 and publication of the ruling, followed by the correction and the elected Chief's acceptance of the corrected head. J7369 remains dependent on J7366; it must not execute yet. All unrelated dates, credit and Ben holds remain unchanged. Publication of this ruling alone grants no merge or live-operation approval.

No spend, Studio save, listing change, privacy/schedule change or Buffer action occurred. The required scratch offload reported another instance already running; no duplicate was started. Audio and motion perception were not demonstrated or claimed.
