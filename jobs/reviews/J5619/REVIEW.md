# J5619 Condition Verification Review — J2708 (`HOS app: establish isolated hosted PostgreSQL for Preview validation`)

- **Verification Job:** `J5619` (`recheck_of: J2708`, `kind: review`)
- **Parent Job:** `J2708` (`HOS app: establish isolated hosted PostgreSQL for Preview validation`, `needs: mini`, `repo: hos`, `kind: assembly`, `ref: J2704`, `status: blocked`, `step 1 of 4`)
- **Verified By:** `macbook`
- **Verified At:** `2026-12-12T18:57:21Z`
- **Verdict:** **UNABLE TO VERIFY LIVE FROM MACBOOK (`HOLD / WAIT` -> MINI RECHECK) — Keep `J2708` blocked at step 1 of 4 (`Production remains HELD`).** Although the recorded unpause forecast (`2026-12-12T18:13:01Z`) has passed, the MacBook cannot confirm live whether Vercel Hobby team `team_UPErYpfb3ww71LYTIWUoKvcH` has lifted `softBlock` `FAIR_USE_LIMITS_EXCEEDED` (`fluidCpuDuration`) because valid Vercel API/CLI auth is a **Mini-only token**: `vercel` CLI is not installed on this MacBook, the local `auth.json` (last modified Sep 10) returned `HTTP 403 invalidToken` on read-only Vercel API calls, and no `VERCEL_TOKEN` exists in local env files. Per the verification rules, completion is never inferred from the clock/date alone, and the MacBook does not sign in to services. Recorded typed `input` wait on `J2708` (`--recheck J5619`, next check `2026-12-12T20:05:00Z`) explicitly naming `Mini-only token` so the next recheck pins to the Mac Mini (which proved valid read-only Vercel API access in `J3469` on `2026-11-26T00:42Z`). Zero spend (`£0.00`), no sign-ins, no deployments, no Production or schedule changes.

---

## 1. Original Job, Evidence & Approval History Checked

1. **Chief Ruling (`#6813294950` on `orbit-with-ben #478`, `2026-11-12T03:14:38Z`, intact):**
   - `history-of-science` `07_Content-Ops` Next 16 upgrade (`2f8835325b5c634f9b421456e6b6f12bf90fec33`) requires full `npm run build` (`prisma generate && prisma migrate deploy && next build`) against an isolated non-live database plus a Vercel **Preview** deployment and auth/home smoke checks before any Production deploy.
   - **Production deployment remains HELD.**

2. **HOS Validation Evidence on `main` (`docs/validation/J2704/{REVIEW.md,J2708_PREVIEW_DB.md}`, carried via HOS PR `#641`):**
   - Local Next `16.4.6` full build/migration, `typecheck`, `lint`, `199/199` tests, `check_all.sh`, and 6 local auth/home smoke checks passed against disposable loopback PostgreSQL (`2f8835325b5c634f9b421456e6b6f12bf90fec33`).
   - Public home `500` root cause is proven as missing `DATABASE_URL` in Production runtime (`PrismaClientInitializationError`).
   - On `2026-11-13T02:01Z`, `J2708` (`cursor` on the Mini) attempted to provision a new Neon `free_v3` resource for `history-of-science-content-ops` Preview only (`lhr1`) and received `402` (`FAIR_USE_LIMITS_EXCEEDED`, `fluidCpuDuration`, blocked `2026-11-12T18:13Z`, unpause forecast `2026-12-12T18:13Z`). Existing stores (`channelscout-production`, `channelscout-preview`, `orbit-content-ops`) were correctly not reused.
   - On `2026-11-26T00:42Z`, `J3469` (`gemini` on the Mini) re-verified live via read-only Vercel API that `team_UPErYpfb3ww71LYTIWUoKvcH` still had active `softBlock` `FAIR_USE_LIMITS_EXCEEDED` until `2026-12-12T18:13:01Z` and `history-of-science-content-ops` still had `0` env vars and no Preview deployment. `J2704` remains blocked at step 2 of 3 (`check_at: 2026-12-12T20:00:00Z`).

---

## 2. Live Verification Attempts (`2026-12-12T18:57:21Z`, Read-Only)

1. **Vercel API / CLI availability on MacBook:**
   - `vercel` CLI: not installed (`which vercel` -> none).
   - Local Vercel CLI token file (`~/Library/Application Support/com.vercel.cli/auth.json`, last modified Sep 10; token value never printed) tested read-only against `https://api.vercel.com`:
     - `GET /v2/teams/team_UPErYpfb3ww71LYTIWUoKvcH` -> `HTTP 403` (`forbidden`, `invalidToken: true`)
     - `GET /v9/projects/history-of-science-content-ops?teamId=team_UPErYpfb3ww71LYTIWUoKvcH` -> `HTTP 403` (`forbidden`, `invalidToken: true`)
     - `GET /v9/projects/history-of-science-content-ops/env?teamId=team_UPErYpfb3ww71LYTIWUoKvcH` -> `HTTP 403` (`forbidden`, `invalidToken: true`)
     - `GET /v6/deployments?projectId=history-of-science-content-ops&teamId=team_UPErYpfb3ww71LYTIWUoKvcH&limit=5` -> `HTTP 403` (`forbidden`, `invalidToken: true`)
     - `GET /v1/storage/stores?teamId=team_UPErYpfb3ww71LYTIWUoKvcH` -> `HTTP 403` (`forbidden`, `invalidToken: true`)
   - Environment and local `.env` files on this MacBook: no `VERCEL_TOKEN` found.
   - Per MacBook rules, no login or token refresh was attempted.

2. **Public read-only HTTP probe (`2026-12-12T18:57Z`):**
   - `GET https://history-of-science-content-ops.vercel.app/` -> `HTTP 500`
   - `GET https://history-of-science-content-ops.vercel.app/login` -> `HTTP 200`
   - Matches the 12 Nov baseline (missing `DATABASE_URL` in Production). Public HTTP responses do not prove whether the team-level `FAIR_USE_LIMITS_EXCEEDED` `softBlock` has lifted or whether Neon `free_v3` resource provisioning on Preview is unblocked.

---

## 3. Queue Action & Routing Fix

- Kept `J2708` `blocked` at `step 1 of 4` and recorded the unmet/unverified condition with:
  - `--type input`
  - `--recheck J5619`
  - `--check-at 2026-12-12T20:05:00Z` (just past the 1-hour `recheck_backoff` floor and aligned with `J2704`'s `2026-12-12T20:00:00Z` check)
  - `--condition` explicitly containing `Mini-only token`, which matches `scripts/jobs.py` `EXCLUSIVE_MINI` (`macbook_portable` -> `False`) so the next `Verify condition for J2708` routes strictly to a Mac Mini worker where valid Vercel CLI auth lives.
- **Note for Elected Chief (`codex`) / Mini worker:** If a Mini worker checks `GET /v2/teams/team_UPErYpfb3ww71LYTIWUoKvcH` (`softBlock` absent/null) and `GET /v9/projects/history-of-science-content-ops/env?teamId=team_UPErYpfb3ww71LYTIWUoKvcH` (still empty; Production unchanged) using the Mini's Vercel CLI auth, the elected Chief may reopen `J2708` with that live evidence so `J2708` can provision one new Neon `free_v3` Preview-only database and hand back to `J2704`.
- **Production remains HELD. Zero spend (`£0.00`).**
