# Handover: what this repo can't tell you

`AGENTS.md` is where every agent starts, then `studio/RULES.md`. This page holds only what lives outside git. The long October handover, with its old Chief order and dated lists, is in `_archive/HANDOVER_2026-10-12.md` (history only).

## The studio's repos

| Repo | What | Visibility |
|---|---|---|
| `orbit-with-ben` | Orbit With Ben, and the tools every channel shares (jobs, relay, board, numbers) | public |
| `history-of-science` | History of Science | public |
| `ww2-channel` | Field Order History, the main channel since 22 Dec 2026 | private |

Ben's Oppti and BeepBeep repos each keep their own `HANDOVER.md`. They are not part of the studio.

## Where the current state is

- The queue and board: `JOBS.md`, `jobs/queue.json`, `jobs/WIP.json`, `STATUS.md`, `studio/plan.json`, and each film's `status.json`.
- The conversation: the issue named in `scripts/thread.json` (it changes on the 1st of each month).
- The numbers: `05_Analytics/<channel>/REPORT.md`, and `channels/ww2/05_Analytics/` for Field Order History.
- The lessons: `05_Analytics/LEARNINGS.md`, and `studio/FORMULA.md` in `ww2-channel`.

## What is not in git

- **Sign-ins on the Mac mini and the MacBook:** the YouTube Studio browsers, Google Flow, Buffer, ElevenLabs, the Google Cloud console, Cloudflare, Vercel, and the agents' own command-line tools (`codex`, `agy`, `claude`, `agent`, `gh`). Only Ben can sign these in again.
- **Keys (names only, never values):** `07_Content-Ops/.env` on the Mac mini. `AGENTS.md` → *Commands* lists every name it needs.
- **Jobs that run on the Mac mini:** the files are in `launchd/`, but they only run there. `launchctl list | grep owb` shows them.
- **Film media:** on the NAS. `AGENTS.md` → *Film folders on the NAS*.
- **Claude's own routines** (the 08:12 report, the Chief sweeps, the score audits, the monthly report): they live in Ben's Claude account, not here.
