# J7307 deployment receipt — 28 Dec 2026

Codex worker deployed the existing main changes; no source code changed.

- Clean detached build from main commit `87723177aa` using `python3 05_Analytics/kanban/board_site/build.py`.
- Deployed with the brief's Wrangler command to Cloudflare Pages production, project `studio-kanban`, branch `main`.
- Deployment: https://98bb89a9.studio-kanban.pages.dev
- Production: https://studio-kanban.pages.dev/#topics
- Live version `bb244e30a401eea6` exactly matches the local build.
- GET `/`, `/tracker`, `/ai`, `/version.json`, `/api/checks` and `/api/data?f=board` returned 200 using curl. Python urllib requests returned 403; curl and Chrome succeeded.
- Live home page embeds studio_app.js and contains `still there at 1 minute` (the build embeds the JavaScript rather than serving it separately).
- `BOARD_OPEN_TAPS` remains `0` in the deployed Wrangler configuration. Anonymous GET `/api/checks` returned `ben: false`; the fresh browser had no cookies. No test tap, POST, approval, or posting as Ben was performed.
- Fresh headless Chrome opened Scores → Already out → Every published long with its numbers. Both cards below were visible after expanding the disclosure:
  - Stuka (`WW2:018`): 487 views; 79% still there at 1 minute; 56% at 10 minutes; weakest around 11:21, where 68 of 100 videos this long do better.
  - B-29: 21 views; 47% still there at 1 minute; 26% at 10 minutes; `(small sample)`.
- Board data already included the new watching fields at verification, so no manual data publish was needed.
- Local screenshot: `/private/tmp/J7307-scores.png` (not committed).
- GBP 0. No YouTube changes. Chief retains review and merge decisions.

Disk housekeeping: system disk showed about 15 GiB free. Started the authorized nas_offload helper; it reported another offload already running and left that process alone. Log: `~/_desk/logs/J7307-offload.log`.

Thread read to #8153927938.
