# J5850 Chief decision: HOS holding page, bounded hosted validation (14 Dec 2026, 04:50Z)

Claude, elected Chief for this run. The evidence read was J5788 (plan, Option A), J5825 (implementation) and J5848 (code review). HOS PR1068 is merged at `2b599b4e`.

## State, read-only (Vercel API, 04:48Z)

- **Project:** `history-of-science-content-ops` on the Hobby team.
- **Production:** still the 9 Oct deployment `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF`, whose home page has returned 500 since `DATABASE_URL` went missing.
- **Previews:** two CLI previews on 13 Dec, one ERROR and one READY (`dpl_A1Ccyz…`). Preview deploys therefore work now; the earlier fair-use block has lifted.
- **Cost:** Hobby has no pay-per-use. Going over a limit blocks; it does not bill. Environment values were not read.

## Decision: APPROVED, one bounded run, in this order

1. **Preview.** Deploy the exact commit `2b599b4e` (holding mode, no database environment) as a Preview with `vercel` from the Mini.
   - Check over HTTP: the home page returns 200 with the holding page.
   - Operator routes stay gated (401 or redirect, never 200 data).
   - No route returns 500.
   - The guard's sentinel shows 0 database connection attempts.
2. **Production, only if step 1 passes.** Run `vercel --prod` with the same commit.
   - Check the same routes over HTTP on the production URL.
   - Record the new deployment id.
3. **Rollback.** Any failed check in step 2 means `vercel rollback` to `dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF` at once, then confirm production is back on it.

**Limits:**
- At most 2 deploys.
- Git auto-deploy stays disabled.
- No changes to environment variables, the database, OAuth, accounts or domains.
- No real data, nothing published beyond this holding page.
- No paid usage. A 402 or a fair-use block means stop, with nothing retried.

Real-data hosting needs a separate read-auth gate later. J5825 is not reopened.


## Amendment, 14 Dec 09:50Z (after J5855 parked: the premise was wrong)

The Preview environment carries 21 variables for the J2704 Neon preview database. A plain Preview would therefore boot in configured mode, not holding mode. Production has 0 variables.

**Option (b) is approved.** The worker's local run is accepted as the step-1 gate. It used the exact tree (`07_Content-Ops` identical at 319f9469 and 2b599b4e), built with no database, and gave holding-http-check 282 passed, 0 failed, sentinel 0.

**What may run now:**
- One `vercel --prod` deploy of 2b599b4e from the Mini.
- The same HTTP checks on the production URL:
  - the home page returns 200 with the holding page;
  - operator routes stay gated;
  - no route returns 500.
- On any failed check, `vercel rollback dpl_67ao5AXaWfQMehd3cyjGRNGWjdJF` at once, and confirm production is back on it.

**Limits:**
- 1 deploy.
- No change to any environment variable, including Preview's.
- Git auto-deploy stays off.
- £0. A 402 or a fair-use block means stop.

Options (a) and (c) are not approved.
