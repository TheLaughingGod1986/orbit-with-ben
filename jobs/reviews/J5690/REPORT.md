[MacBook] J5690 implemented by macbook-2. PR #1935: https://github.com/TheLaughingGod1986/orbit-with-ben/pull/1935 . Chief merges; no merge performed.

One shared helper now supplies the email ratchet pattern and rejects personal addresses before launch record/note writes, studio_thread/owb_thread posts, and job free-text writes. Refusals advise Ben's account or the channel name and do not echo the address. Allowed role and organisation noreply identities are covered.

Validation: 202 tests passed (email ratchet 8, launch checks 87, thread 17, jobs 83, new refusals 7); git diff --check clean. No YouTube changes, no spend.

Queue progress and done records are committed on macbook/J5690. The prescribed --git calls refuse on worker branches: metadata --git requires clean main and directly pushes main, contrary to this run's no-main-push instruction. Chief should reconcile J5690's queue record when merging. Returning this checkout to main; other checkouts untouched.
Thread read to #7663012779.
