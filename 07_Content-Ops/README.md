# Orbit Content Ops (local CLIs)

Command-line tools for **Orbit With Ben**. There is no web app and no database: the hosted ops app (Vercel project `orbit-content-ops`, Neon Postgres) was retired on 27 Sep 2026 and lives in `_archive/07_Content-Ops/`.

## Vercel / `/go` door: offline, retired (29 Nov 2026)

**The door is offline.** Vercel blocked Ben's team ("exceeded our fair use limits"), and nothing has deployed there since 12 Nov 2026. `https://orbit-content-ops.vercel.app/go` and every `/go/{slug}` answer **402**. No live Orbit long's description carries a `/go/` link: all 19 were checked on 29 Nov 2026. Affiliate links stay paused (`00_Brand/Channel-Setup/STUDIO_PLAYBOOK.md` §11). When Ben wants them back, use direct Amazon Associates links in the description. Don't rebuild the redirect. The Chief's recommendation, which Ben OK'd on 29 Nov 2026: move to Cloudflare only what is still used. The board and oppti.dev are already there.

The text below is history. Don't redeploy this project or ask Ben to unblock Vercel for it.

The door was **https://orbit-content-ops.vercel.app/go** (Vercel project `orbit-content-ops`, root `07_Content-Ops`, Amazon tag `orbitgo-21` in Vercel env only). Git must **not** create deployments for this project: every push used to open a CANCELED Ignored Build Step deploy, and those **count** toward the Hobby `api-deployments-free-per-day` (100/day) quota.

- Project: Git Hub `createDeployments` is **disabled**, and `vercel.json` has `"git": { "deploymentEnabled": false }`.
- `ignoreCommand` / `scripts/vercel-ignore-build.sh` stays as a backstop if git deploys are ever re-enabled.
- Studio/jobs/board pushes to `main` must not touch this project's deploy quota.

### Ship a real `/go` change (Chief OK only)

1. Get **Chief OK** (Ben via Chief of Staff).
2. From a machine signed into Vercel team **ben's projects**, with the CLI linked to `orbit-content-ops`:
   ```bash
   cd 07_Content-Ops
   vercel --prod
   ```
3. Confirm `https://orbit-content-ops.vercel.app/go` returns **200** and a known slug (e.g. `/go/jwst-book`) still redirects with `tag=orbitgo-21`.
4. Do **not** reconnect git auto-deploy, pause, delete the project, or change env vars unless Ben asked.

Note: today's `07_Content-Ops` tree is local CLIs (no Next.js). The door is the last READY Next deploy from before the 27 Sep ops-app retire. If you need to change `/go` code, restore the Next app into this root (or point the project Root Directory at the restored app) **before** `vercel --prod`, or you will overwrite the live door with a non-app build. Money King owns the door; ask Chief before either restore or prod CLI deploy.

## Setup (once)

```bash
cd 07_Content-Ops
cp .env.example .env      # fill in locally; never commit or print values
npm install
npm run youtube:auth      # sign in as Orbit With Ben; saves YOUTUBE_REFRESH_TOKEN into .env
```

## Commands

| Command | Purpose |
|---------|---------|
| `npm run review:script -- --file <script.md>` | Script reviewer (long scripts need 90+) |
| `npm run gate:episode -- --project <…>` | Episode gate (blocks VO/picture until PASS) |
| `npm run youtube:package -- --package <…/11_Upload-Package> --video <mp4> [--dry-run]` | Upload to YouTube, then mirror to Buffer (`--no-buffer` to skip) |
| `npx tsx --env-file=.env scripts/retitle-videos.ts --file <fixes.json> --dry-run` | Title-only changes |
| `npx tsx --env-file=.env scripts/update-pinned-comment.ts --dry-run` | Weekly pinned-comment refresh |
| `npm run buffer:mirror -- --video <id> --long <longId> --media <mp4>` | Mirror an upload made another way to Buffer |
| `npm run buffer:check` | Keep Buffer in step with Studio, and mirror scheduled uploads not in Buffer yet (the Mac runs it daily: `launchd/dev.orbit.buffer-check.plist`) |
| `npx tsx scripts/buffer-mirror.ts register --video <id> --media <mp4> --long <longId>` | Tell the daily check which file a hand-made upload came from |
| `npx tsx --env-file=.env scripts/buffer-mirror.ts link --channel ww2` | Field Order History: read its Buffer org and channel ids into `social/ww2/BUFFER_CHANNELS.json` (once `BUFFER_WW2_API_KEY` is in `.env`) |
| `npx tsx --env-file=.env scripts/buffer-mirror.ts post --channel ww2 --media <mp4> --long <longId> --caption-file <txt> --disclosure-file <json> --at <iso> [--dry-run]` | Field Order History: schedule a clip on Instagram, and on Facebook as a Reel with Meta's AI label once its Meta token is set (held until then) |
| `npx tsx --env-file=.env scripts/buffer-mirror.ts meta-check [--channel owb\|hos\|ww2]` | Read-only: whose Facebook Page each Meta token is, its permissions and expiry |
| `npx tsx --env-file=.env scripts/buffer-mirror.ts link-post --channel ww2 --long <longId> --caption-file <txt> --at <iso> [--dry-run]` | Field Order History: schedule a long's launch-day Facebook link post (thumbnail card) |
| `npm run diagnose:youtube -- --file <metrics.json>` / `npm run brief:next` | Growth diagnostics and next-episode brief |
| `npm test` / `npm run typecheck` / `npm run lint` | Checks |

Rules for all of it: `AGENTS.md` and `00_Brand/Channel-Setup/STUDIO_PLAYBOOK.md` (§9 upload, §12 Buffer).

### Mini writer lock

YouTube uploads, listing/comment/disclosure writers and every Buffer CLI command
acquire the shared `youtube-buffer` lock, including direct `npx tsx` calls and the
daily shell wrapper. The atomic mkdir lock lives at
`~/_desk/locks/youtube-buffer.lock/`; `DESK_LOCK_ROOT` overrides the root for tests.
It covers the entire command, including an upload's Buffer mirror and local
records. Dry runs also take the lock.

A held lock stops with exit **75**. Wait for the owner to finish; inspect with
`bash scripts/desk-lock.sh held-by youtube-buffer`. Acquisition reclaims a lock
only when the owner pid is dead **and** `owner.txt` is older than 5 minutes
(SIGKILL leftovers). Missing or fresh owner metadata stays held, since another
process may still be writing it. Force-clear with
`DESK_LOCK_FORCE=1 bash scripts/desk-lock.sh release youtube-buffer` only when
ops has verified it is safe.

`launchd/buffer-check.sh` stays quiet on a single exit 75 (temporary contention).
A second consecutive 75 posts a macOS notification so a stuck lock cannot stall
the daily mirror silently.

`youtube-package-upload.ts` refuses a second live upload of the same package +
file sha256 unless `--force-new`. Buffer mirror already skips channels that have
a post id, and `executeActions` re-checks the ledger under the lock before each
create.

The Studio board lives at https://studio-kanban.pages.dev. Workers use `BOARD_SITE_URL` or the default in `studio/board_site.json`; page deployments use Cloudflare Pages on the free plan (see `05_Analytics/kanban/README.md`).

**Facebook Reels with Meta's AI info label (J4564).** When a channel's `META_PAGE_TOKEN_<OWB|HOS|WW2>` and `META_PAGE_ID_<OWB|HOS|WW2>` are both in `.env` (the Mini only; never committed), its Facebook video posts (Shorts, long trailers, FOH clips) go through Meta's Reels Publishing API with `is_ai_generated: true`. Buffer keeps Instagram, Threads, TikTok and Facebook link posts. With neither set, nothing changes; with only one, the run stops. The token must be the Page's own (id and exact name are checked before any post) with `pages_show_list`, `pages_read_engagement` and `pages_manage_posts`. Records are the same `BUFFER_POSTS.json` rows, with `meta:<Reel id>` as the post id. Posts already in Buffer stay there. A moved time takes the Reel down and sends it again (`remake` in the record until that is done). If Meta's answer to the last call is lost, the Reel is recorded and the run fails, so a person looks and nothing is sent twice. To switch on: set both values, run `meta-check`, send one live test and look for the label on the Page.

FOH clip posts require a currently public parent owned by FOH and a disclosure JSON for the exact clip: `{"isAiGenerated": true, "decision": "review reference for this cut"}` (`false` is refused: every clip is narrated with an AI version of Ben's voice). The decision is stored with the clip in `BUFFER_POSTS.json`; it never borrows the parent film's flag. The line "Narrated with an AI version of my voice." is added to the caption if it is missing. Buffer can set Meta's AI label on Instagram only (its Facebook input has no such field), so Facebook clips never go through Buffer: without FOH's Meta token they are held with an explicit capability reason. Caption disclosure alone does not meet the label requirement. The CLI reports the held destination and exits nonzero on a real posting run, including partial Instagram delivery. Reruns retain Instagram idempotence. Instagram clips can proceed with the label; Facebook link posts (no clip media) remain supported. The daily check fetches each clip's parent long and cancels pending posts if that parent is missing, private, unlisted or delayed. It does not register clips as YouTube uploads. The separate key, strict Buffer account linking and first-clip watch gate still apply.

FOH captions follow the WW2 repo's `00_Brand/Channel-Setup/social/SOCIAL_PLAYBOOK.md`:

- One plain-text caption serves both networks, or a JSON file `{"facebook": "…", "instagram": "…"}` gives each its own.
- Facebook keeps the clickable YouTube link. On Instagram the link's line becomes "Full N-minute film: link in bio (Field Order History on YouTube).", with the film's real length. A link in the middle of a sentence is refused on Instagram, and so is a wrong "Full N-minute film".
- Hashtags in the caption are kept as written. With none, `#WW2` and the long's YouTube tags are added (Instagram 3-5, Facebook 1-3). Invalid hashtag counts, not starting with `#WW2`, or missing both `#WorldWar2` and `#MilitaryHistory` are refused without rewriting supplied hashtags. Generated defaults include `#WW2 #WorldWar2`. No question is a warning.
- `link-post` puts the link in the text and as Buffer's link attachment, one per long. It has the clip gates (long public, owned by FOH, `firstClipWatch`), and the daily check cancels it if the long stops being public.
