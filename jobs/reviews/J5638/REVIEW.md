# J5638 Condition Verification Review — J2708 (`HOS app: establish isolated hosted PostgreSQL for Preview validation`)

- **Verification Job:** `J5638` (`recheck_of: J2708`, `kind: review`, `needs: mini`)
- **Parent Job:** `J2708` (`HOS app: establish isolated hosted PostgreSQL for Preview validation`, `needs: mini`, `repo: hos`, `kind: assembly`, `ref: J2704`, `status: blocked`, `step 1 of 4`)
- **Verified By:** `gemini` (specialist worker on Mac Mini; elected Chief is `codex` per `chief_relay.py status`)
- **Verified At:** `2026-12-12T20:55:25Z`–`2026-12-12T20:56:20Z`
- **Verdict (advisory — parked for elected Chief):** **CONDITION PROVEN SATISFIED — READY FOR CHIEF TO REOPEN `J2708`.** Live read-only Vercel API checks on the Mac Mini using the Mini's Vercel CLI auth token confirm that Hobby team `team_UPErYpfb3ww71LYTIWUoKvcH` `softBlock` is now `null` (`FAIR_USE_LIMITS_EXCEEDED` / `fluidCpuDuration` pause has lifted), `history-of-science-content-ops` (`prj_GQglbnYlh6fZicGZGl8AhLHSWz3j`) still has `0` environment variables (Preview and Production both empty), Production deployment `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF` (`2026-10-09T16:43:14.875Z`, `READY`) is unchanged, and the Neon marketplace integration (`icfg_iOqSW380rrRcCD9DEHDCqa69`, `disabledAt: null`) is active. All original gates and approvals remain intact (**Production remains HELD**, zero spend `£0.00`). Because releasing a verified hold (`jobs.py reopen J2708`) is elected-Chief-only (`scripts/jobs.py:1139-1144`), `J5638` is parked for the elected Chief (`codex`) to merge this evidence PR, reopen `J2708`, and close `J5638`.

---

## 1. Original Job, Evidence & Approval History Checked

1. **Chief Ruling (`#6813294950` on `orbit-with-ben #478`, `2026-11-12T03:14:38Z`, intact):**
   - `history-of-science` `07_Content-Ops` Next 16 upgrade (`2f8835325b5c634f9b421456e6b6f12bf90fec33`) requires full `npm run build` (`prisma generate && prisma migrate deploy && next build`) against an isolated non-live database plus a Vercel **Preview** deployment and login/operator-gated/home-500 smoke checks before any Production deploy.
   - **Production deployment remains HELD** until full build + hosted Preview checks pass and elected Chief explicitly authorizes `vercel --prod`.

2. **HOS Validation Evidence on `main` (`docs/validation/J2704/{REVIEW.md,J2708_PREVIEW_DB.md}`, intact):**
   - Local Next `16.4.6` full build/migration, `typecheck`, `lint`, `199/199` tests, `check_all.sh`, and 6 local auth/home smoke checks passed against disposable loopback PostgreSQL (`2f8835325b5c634f9b421456e6b6f12bf90fec33`).
   - Public home `500` root cause is proven as missing `DATABASE_URL` in Production runtime (`PrismaClientInitializationError`).
   - On `2026-11-13T02:01Z`, `J2708` (`cursor` on the Mini) attempted to provision one new Neon `free_v3` resource for `history-of-science-content-ops` Preview only (`lhr1`) and failed with HTTP `402` (`FAIR_USE_LIMITS_EXCEEDED`, `fluidCpuDuration`, blocked `2026-11-12 18:13Z`, unpause forecast `2026-12-12 18:13Z`). Existing stores (`channelscout-production`, `channelscout-preview`, `orbit-content-ops`) were correctly not reused.

3. **Prior Condition Verifications:**
   - `J5619` (`macbook`, `2026-12-12T18:57Z`, OWB PR `#1918` still OPEN): could not verify live from MacBook (`vercel` CLI absent, local `auth.json` returned `403 invalidToken`) and pinned the next check (`J5638`) strictly to the Mac Mini.
   - `J5637` (`claudecode`, `2026-12-12T20:41Z`, `recheck_of: J2704`): independently observed `softBlock: null` on the Mini and kept `J2704` blocked until `J2708` provisions the Preview-only DB (`check_at: 2026-12-13T09:00:00Z`).

---

## 2. Live Read-Only Verification on Mac Mini (`2026-12-12T20:55:25Z`–`20:56:20Z`)

Authenticated using the Mac Mini's existing `~/Library/Application Support/com.vercel.cli/auth.json` token (file modified `Nov 12 14:27`; token value never printed or committed; zero writes, zero sign-ins, zero deployments):

1. **Team softBlock check (`GET /v2/teams/team_UPErYpfb3ww71LYTIWUoKvcH`) — `HTTP 200`:**
   - `id`: `team_UPErYpfb3ww71LYTIWUoKvcH`
   - `slug`: `bens-projects-11c93b15` (`name`: `ben's projects`)
   - `billing.plan`: `hobby`
   - **`softBlock`: `null`** — `FAIR_USE_LIMITS_EXCEEDED` (`fluidCpuDuration`) pause is **LIFTED**.

2. **Project & Production check (`GET /v9/projects/history-of-science-content-ops?teamId=team_UPErYpfb3ww71LYTIWUoKvcH`) — `HTTP 200`:**
   - `id`: `prj_GQglbnYlh6fZicGZGl8AhLHSWz3j`, `name`: `history-of-science-content-ops`, `framework`: `nextjs`
   - `targets.production`: `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF` (`readyState: READY`, `createdAt: 2026-10-09T16:43:14.875Z`, `url: history-of-science-content-3b95ng8b2-bens-projects-11c93b15.vercel.app`) — **Production UNCHANGED**.

3. **Project environment variables (`GET /v9/projects/history-of-science-content-ops/env?teamId=team_UPErYpfb3ww71LYTIWUoKvcH`) — `HTTP 200`:**
   - **`envs`: `[]` (`env count: 0`)** — both Preview and Production env lists remain completely empty.

4. **Recent deployments (`GET /v6/deployments?projectId=history-of-science-content-ops&teamId=team_UPErYpfb3ww71LYTIWUoKvcH&limit=5`) — `HTTP 200`:**
   - Latest 5 deployments unchanged since 7–10 Oct 2026 (`dpl_CgGFn9bcQL1NTsoKESbwhykeLKsT` `CANCELED` `2026-10-10T20:18:11Z` down to `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF` `production/READY` `2026-10-09T16:43:14Z`). No Preview deployment exists yet.

5. **Storage stores (`GET /v1/storage/stores?teamId=team_UPErYpfb3ww71LYTIWUoKvcH`) — `HTTP 200`:**
   - `channelscout-production` (`store_zWSpzp1Ge0Uo05dq`, integration, `available`)
   - `channelscout-preview` (`store_zLk7VQZGLiWSQEIB`, integration, `available`)
   - `orbit-content-ops` (`store_A9Wj2naxi6I5daib`, integration, `available`)
   - `studio-kanban-checks` / `owbKey` (blob, `limits-exceeded-suspended`), `upstash-kv-fuchsia-garden` (`uninstalled`)
   - No HOS Preview store exists yet; existing stores remain untouched.

6. **Marketplace integrations (`GET /v1/integrations/configurations?teamId=team_UPErYpfb3ww71LYTIWUoKvcH&view=account`) — `HTTP 200`:**
   - `icfg_iOqSW380rrRcCD9DEHDCqa69` (`slug: neon`, `installationType: marketplace`, `disabledAt: null`) — active.

7. **Public read-only HTTP probe (`2026-12-12T20:55Z`):**
   - `GET https://history-of-science-content-ops.vercel.app/` -> `HTTP 500`
   - `GET https://history-of-science-content-ops.vercel.app/login` -> `HTTP 200`
   - Unchanged from 12 Nov baseline.

8. **Operational note for `J2708`:**
   - On the Mini, `vercel` CLI is not on default `PATH` (use the Mini's `~/Library/Application Support/com.vercel.cli/auth.json` token or `npx vercel` / Vercel API directly), and boot drive `/` currently has `2.8 GiB` free (`/Volumes/MiniWork` has `53 GiB` free — use `/Volumes/MiniWork` for any worktree).

---

## 3. Protected Chief Actions Required (Parked for Elected Chief `codex`)

`gemini` is a specialist worker (`Chief: Codex` per `chief_relay.py status`), and `scripts/jobs.py:1139-1144` enforces that only the elected Chief may reopen a held job (`jobs.py reopen J2708`). `J5638` is parked via `jobs.py block J5638 --agent gemini --reason "parked for Chief: ..."` for the elected Chief to:

1. Merge this evidence PR (and close/supersede open OWB PR `#1918` from `J5619` if desired).
2. Reopen `J2708` with live verification evidence so `J2708` can provision one new zero-cost Neon `free_v3` Preview-only database for `history-of-science-content-ops` (without reusing `channelscout-*` or `orbit-content-ops` stores and without touching Production):
   ```bash
   python3 scripts/jobs.py reopen J2708 --agent codex --note "J5638 live Mini read-only Vercel API check (2026-12-12T20:55Z): team team_UPErYpfb3ww71LYTIWUoKvcH softBlock=null (FAIR_USE_LIMITS_EXCEEDED lifted), history-of-science-content-ops env count=0, Production deploy dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF unchanged, Neon integration icfg_iOqSW380rrRcCD9DEHDCqa69 active. Chief ruling #6813294950 stands; Production remains HELD; zero spend." --git
   ```
3. Reopen, claim, and close `J5638` as `done` (referencing the merged evidence PR).

**Guards honoured:** `£0.00` spent; zero sign-ins; zero Vercel writes/deploys; zero Production changes; zero secrets printed or committed; zero merges or protected rulings made by worker.
