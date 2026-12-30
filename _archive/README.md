# Archive

Superseded material, moved here on 25 Sep 2026 when the repo was cleaned up. **None of it is in force.** The docs in force are listed in `AGENTS.md`.

Files keep their original paths under `_archive/` (for example `_archive/00_Brand/Channel-Setup/ORBIT_HOUSE_AND_UAT_BIBLE.md`), so `git log --follow` still shows their history.

| What | Replaced by |
|---|---|
| `cursor-rules/` (26 old `.mdc` rules, renamed `.md` so Cursor never loads them) | `.cursor/rules/` (6 rules) + `AGENTS.md` |
| House/UAT bible, Omni long-form playbook, long-form story/VO gate, Moon Leaving v04 lock, Growth System v2, retention lock, publishing/cadence/schedule docs, release checklist, package template, Shorts funnel doc | `00_Brand/Channel-Setup/STUDIO_PLAYBOOK.md` |
| `00_Brand/CHANNEL_BUILD_SYSTEM.md` | `AGENTS.md` |
| Week plan of 23 Sep | `FAMILIAR_DANGER_STRATEGY.md` (the week-one scripts moved into their project folders) |
| One-off Studio/CDP scripts (`scripts/`, `Channel-Setup/_*.py`), result JSONs, old audits and their fix scripts | Nothing. They were single-use. Current audits stay in `Channel-Setup/audits/`. |
| `02_Video-Projects/007_Neutron-Star/` (empty scaffold) | `02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/` |
| Old `README.md` | `README.md` + `AGENTS.md` |
| `00_Brand/Channel-Setup/{Meta,Threads,TikTok,social}/` (Mac LaunchAgents, Chrome/CDP posting scripts, posted ledgers, TikTok pause file), archived 27 Sep 2026 | The Buffer mirror: `STUDIO_PLAYBOOK.md` §12, `07_Content-Ops/scripts/buffer-mirror.ts`, `00_Brand/Channel-Setup/social/BUFFER_*.json`. The Shorts caption library moved to `00_Brand/Channel-Setup/tools/onscreen_captions.py`. |
| `07_Content-Ops/docs/{META,TIKTOK,X}_CONNECTION_SETUP.md`, `THREADS_PUBLISHING_ASSESSMENT.md` | Buffer |
| `07_Content-Ops/` web app, retired 27 Sep 2026 (Vercel project orbit-content-ops): `src/app`, middleware, publishing worker, Prisma schema and migrations (Neon database), platform adapters, OAuth, affiliate `/go/` redirect and tracking, the daily Vercel Buffer cron, their tests, docs and DB scripts | The local CLIs in `07_Content-Ops/` (no database). YouTube login in `.env` via `npm run youtube:auth`. Buffer record in `social/BUFFER_POSTS.json`. Daily Buffer check via LaunchAgent `dev.orbit.buffer-check`. Affiliate links paused (`STUDIO_PLAYBOOK.md` §11). `07_Content-Ops/vercel.json` tells Vercel to skip every build until the project is disconnected. |
| `05_Analytics/kanban/video_tracker.html`, `board_site/tracker_app.js` and their tests `scripts/test_tracker_activity.cjs`, `scripts/test_board_activity.py` (the per-video board page at `/board`), retired 10 Nov 2026 | The Studio app: `05_Analytics/kanban/studio_app.html` + `board_site/studio_app.js` (Videos and Review tabs). `/board` redirects to `/`. |
| **Old plans, cleared out on 30 Dec 2026** (Ben: *"Any plans in the studio that are now legacy plans and not used, let's go through and clean them out"*): the October handover and November pickup note, the monetisation, multi-platform and content-workflow plans, the publish schedule and film backlog of August, the September housekeeping list, the sleep and every-planet film plans, the November repackaging plan, the collab shortlist, the crossover proposal | `AGENTS.md`, `HANDOVER.md`, `studio/plan.json`, `05_Analytics/LEARNINGS.md` |
| `02_Video-Projects/ideas_2026/` (49 Orbit film ideas, 035–063 and 068–087: topic checks and draft scripts, nothing voiced or filmed) | The search-led topic check (`studio/RULES.md`). An idea comes back only by passing it |
| `studio/plan_longs-2026-11.json` (the finished November plan and its three format tests) | `studio/plan.json`; readings in `05_Analytics/tests/FORMAT_TESTS_READOUT_2026-12.md` |
| `studio/plan_2026-12-30_before_trim.json` (every plan with its finished steps, before the 30 Dec trim) | `studio/plan.json` |
| `AGENTS_2026-12-30.md`, `HANDOVER_2026-10-12.md`, `FAMILIAR_DANGER_STRATEGY_2026-09-23.md` (full copies from before the trim) | The current files |
| `jobs/backlog_paused_2026-12-30.json` (fill-in jobs that had been paused for weeks) | `jobs/backlog.json` |

To bring something back, `git mv` it out of `_archive/` and add it to the docs in force in `AGENTS.md`.
