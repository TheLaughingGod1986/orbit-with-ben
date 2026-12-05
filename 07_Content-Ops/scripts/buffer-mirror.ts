#!/usr/bin/env tsx
/**
 * Mirror a YouTube upload to Instagram, Facebook and Threads through Buffer
 * (STUDIO_PLAYBOOK.md §12). `npm run youtube:package` already does this after every
 * live upload; use this for anything uploaded another way, or to re-run one.
 *
 *   # Short: hosts the mp4 on the public R2 bucket, then schedules all three posts
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts mirror --video <shortId> --long <longId> --media <short.mp4>
 *   # Long: the thumbnail on Instagram and Threads, the YouTube link card on Facebook.
 *   # With --trailer (vertical, 30–60 s), Instagram and Facebook get it as a Reel instead.
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts mirror --video <longId> --thumb <thumb.jpg> [--trailer <trailer.mp4>]
 *   # See what it would do, without hosting or posting (also saves the plan for the MCP route)
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts plan --video <id> …
 *   # Keep Buffer in step with Studio, and mirror scheduled uploads made outside youtube:package
 *   # (daily on the Mac via launchd; run it after any Studio change). Only uploads going public within 7 days are
 *   # scheduled (Buffer holds 10 per channel); waiting posts whose media no longer loads are re-made on R2.
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts check [--dry-run]
 *   # Tell the daily check which file an upload came from, when it was uploaded by hand
 *   npx tsx scripts/buffer-mirror.ts register --video <shortId> --media <short.mp4> --long <longId>
 *   npx tsx scripts/buffer-mirror.ts register --video <longId> --thumb <thumb.jpg> [--trailer <trailer.mp4>]
 *   # Social copy for a video (before it goes out; posts already in Buffer keep their text)
 *   npx tsx scripts/buffer-mirror.ts register --video <id> --hook "…" --question "…" [--alt "…"] [--cover-ms 1500]
 *   # Only when a plan was sent by hand through the Buffer MCP
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts record --video <id> --network instagram --post-id <bufferPostId>
 *
 * History of Science (J0817): add --channel hos to any command. It mirrors HOS Shorts only, to HOS's Instagram,
 * Facebook and TikTok in the HOS Buffer org (BUFFER_HOS_API_KEY), reads YouTube with YT_ANALYTICS_REFRESH_TOKEN_HOS
 * (checked to be the HOS channel), and keeps its record in social/hos/. Any create to a channel outside the
 * profile's org is refused. Without --channel it is Orbit With Ben, as before.
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts check --channel hos [--dry-run]
 *   npx tsx scripts/buffer-mirror.ts register --channel hos --video <shortId> --media <short.mp4> --long <longId>
 *
 * Field Order History (J4416): --channel ww2. Instagram and Facebook only, in FOH's own Buffer account
 * (BUFFER_WW2_API_KEY), with its record in social/ww2/. Plans only until it is linked and Ben has passed the first
 * clip (firstClipWatch in social/ww2/BUFFER_CHANNELS.json).
 *   # Once the key is in .env: read the org and channel ids from Buffer into social/ww2/BUFFER_CHANNELS.json
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts link --channel ww2
 *   # Schedule a clip that is NOT on YouTube to both networks (ww2 00_Brand/Channel-Setup/social/SOCIAL_PLAYBOOK.md).
 *   # Facebook gets the clickable link; Instagram says "Full N-minute film: link in bio …" with the film's real length.
 *   # The caption file is one text for both, or JSON {"facebook": "…", "instagram": "…"}. Its hashtags are kept; with
 *   # none, #WW2 and the long's own tags are added (Instagram 3-5, Facebook 1-3). The AI-voice line is added if missing,
 *   # and the disclosure JSON must say isAiGenerated true (Buffer sets Meta's AI label on Instagram only; Facebook needs the Meta token below).
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts post --channel ww2 --media <mp4> --long <longId> --caption-file <txt> --disclosure-file <json> --at <iso> [--dry-run]
 *   # Launch day, about 1 hour after the long goes public: a Facebook link post with the film's thumbnail card.
 *   # Same gates as a clip (long public and FOH's own, firstClipWatch); one per long.
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts link-post --channel ww2 --long <longId> --caption-file <txt> --at <iso> [--dry-run]
 *
 * Facebook Reels with Meta's AI info label (J4564): once META_PAGE_TOKEN_<OWB|HOS|WW2> and META_PAGE_ID_<OWB|HOS|WW2>
 * are both in .env, that channel's Facebook VIDEO posts go through Meta's own API; Buffer keeps everything else.
 *   # Read-only: whose Page each token is, its permissions and its expiry. Posts nothing.
 *   npx tsx --env-file=.env scripts/buffer-mirror.ts meta-check [--channel owb|hos|ww2]
 *
 * Needs .env: GOOGLE_CLIENT_ID/SECRET, YOUTUBE_REFRESH_TOKEN (scripts/youtube-auth.ts),
 * BUFFER_API_KEY, R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_PUBLIC_URL. Without the Buffer key it
 * plans only; without the R2 keys it stops with an error (no Vercel Blob fallback since 29 Oct 2026).
 * What was posted is kept in 00_Brand/Channel-Setup/social/BUFFER_POSTS.json: commit it.
 * Flags: --standalone (a Short with no long), --allow-late (back catalogue, Ben's OK),
 * --media-url / --thumb-url / --trailer-url (already public files), --kind short|long,
 * --hook / --question / --alt / --cover-ms (social copy; mirror uses UPLOADS.json's when not given).
 */
import { ensureDeskLock } from "./with-desk-lock";
import { createHash } from "node:crypto";
import fs from "fs";
import { execFileSync } from "node:child_process";
import path from "path";
import { ALL_BUFFER_CHANNELS, parseClipCaption, type BufferChannel, type Plan } from "../src/lib/publishing/buffer-mirror";
import { ENGINE_ROOT, REPO_ROOT, createMirrorDeps, metaClient, postingHold, readChannelsFile } from "../src/lib/publishing/buffer-deps";
import { fetchBufferChannels } from "../src/lib/publishing/buffer-api";
import { PROFILES, getProfile, linkChannels, profileFiles } from "../src/lib/publishing/buffer-profile";
import { loadRegistry, registerUpload } from "../src/lib/publishing/media-finder";
import type { SocialCopy } from "../src/lib/publishing/buffer-mirror";
import { mirrorVideo, postClip, postLink, runBufferCheck } from "../src/lib/publishing/buffer-runner";

function arg(name: string): string | undefined {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1) return undefined;
  return process.argv[idx + 1];
}
const flag = (name: string) => process.argv.includes(`--${name}`);

// --channel owb|hos|ww2 picks the YouTube channel. `record` used to take the network as --channel; that still works.
const channelArg = arg("channel");
const PROFILE = getProfile(channelArg && channelArg in PROFILES ? channelArg : "owb");
const FILES = profileFiles(PROFILE, REPO_ROOT);
const PLANS_DIR = FILES.plans;
const UPLOADS_FILE = FILES.uploads;

const hold = () => postingHold(PROFILE, readChannelsFile(FILES.channels));

function localFile(p: string | undefined): string | null {
  if (!p) return null;
  const abs = path.resolve(p);
  if (!fs.existsSync(abs)) throw new Error(`File not found: ${p}`);
  return abs;
}

/** --hook, --question, --alt, --cover-ms, or undefined when none is given. */
function socialArgs(): SocialCopy | undefined {
  const cover = arg("cover-ms");
  if (cover !== undefined && !/^\d+$/.test(cover)) throw new Error("--cover-ms takes whole milliseconds, e.g. 1500");
  const social: SocialCopy = {
    ...(arg("hook") ? { hook: arg("hook") } : {}),
    ...(arg("question") ? { question: arg("question") } : {}),
    ...(arg("alt") ? { alt: arg("alt") } : {}),
    ...(cover !== undefined ? { coverMs: Number(cover) } : {}),
  };
  return Object.keys(social).length ? social : undefined;
}

function savePlan(plan: Plan) {
  fs.mkdirSync(PLANS_DIR, { recursive: true });
  const out = path.join(PLANS_DIR, `${plan.videoId}.json`);
  fs.writeFileSync(out, JSON.stringify({ plannedAt: new Date().toISOString(), ...plan }, null, 2) + "\n");
  return path.relative(process.cwd(), out);
}

async function mirror(dryRun: boolean) {
  const videoId = arg("video");
  if (!videoId) throw new Error("needs --video <youtube id>");
  const deps = createMirrorDeps({ profile: PROFILE });
  const held = hold();
  if (held && (!dryRun || PROFILE.linked)) console.error(held);
  const registered = loadRegistry(UPLOADS_FILE).videos[videoId];
  const given = socialArgs();
  const social = given || registered?.social ? { ...registered?.social, ...given } : undefined;
  const outcome = await mirrorVideo(
    {
      videoId,
      kind: arg("kind") as "short" | "long" | undefined,
      longId: arg("long") ?? null,
      standalone: flag("standalone"),
      mediaPath: localFile(arg("media")),
      mediaUrl: arg("media-url"),
      thumbPath: localFile(arg("thumb")),
      thumbUrl: arg("thumb-url"),
      trailerPath: localFile(arg("trailer")),
      trailerUrl: arg("trailer-url"),
      social,
      allowLate: flag("allow-late"),
      dryRun,
    },
    deps,
  );
  const saved = savePlan(outcome.plan);
  console.log(JSON.stringify({ ...outcome, savedPlan: saved }, null, 2));
  const failed = outcome.plan.errors.length > 0 || outcome.results.some((r) => !r.ok);
  if (failed) process.exit(1);
}

/** Read the org and channel ids from Buffer into BUFFER_CHANNELS.json. Read-only in Buffer. */
async function link() {
  const key = process.env[PROFILE.keyEnv];
  if (!key) throw new Error(`${PROFILE.keyEnv} not set: nothing to link yet`);
  const cfg = linkChannels(PROFILE, await fetchBufferChannels(key), readChannelsFile(FILES.channels));
  fs.mkdirSync(FILES.dir, { recursive: true });
  fs.writeFileSync(FILES.channels, JSON.stringify(cfg, null, 2) + "\n");
  console.log(JSON.stringify({ linked: PROFILE.id, organizationId: cfg.organizationId, channels: cfg.channels }, null, 2));
}

/** A clip that is not on YouTube. */
async function post() {
  if (!PROFILE.clips) throw new Error("post is for a channel with off-YouTube clips: add --channel ww2");
  const media = localFile(arg("media"));
  const captionFile = localFile(arg("caption-file"));
  const longId = arg("long");
  const disclosureFile = localFile(arg("disclosure-file"));
  const at = arg("at");
  if (!media || !captionFile || !disclosureFile || !longId || !at) throw new Error("post needs --media <mp4> --long <longId> --caption-file <txt> --disclosure-file <json> --at <iso>");
  const dryRun = flag("dry-run");
  const held = hold();
  if (held) console.error(held);
  const outcome = await postClip(
    {
      disclosure: JSON.parse(fs.readFileSync(disclosureFile, "utf8")),
      mediaPath: media,
      sha256: createHash("sha256").update(fs.readFileSync(media)).digest("hex"),
      longId,
      caption: parseClipCaption(fs.readFileSync(captionFile, "utf8")),
      at,
      dryRun,
    },
    createMirrorDeps({ profile: PROFILE }),
  );
  const savedPlan = savePlan(outcome.plan);
  const capabilityHold = outcome.plan.actions.find((a) => a.action === "skip" && a.reason.startsWith("Capability hold:"));
  const clipHold = held ?? (capabilityHold?.action === "skip" ? capabilityHold.reason : null);
  console.log(JSON.stringify({ ...outcome, held: clipHold, savedPlan }, null, 2));
  // A partial delivery with a held destination must not look like complete success.
  if (outcome.plan.errors.length || outcome.results.some((r) => !r.ok) || (clipHold && !dryRun)) process.exit(1);
}

/** A long's Facebook link post for launch day. */
async function linkPost() {
  if (!PROFILE.clips) throw new Error("link-post is for a channel with off-YouTube posts: add --channel ww2");
  const captionFile = localFile(arg("caption-file"));
  const longId = arg("long");
  const at = arg("at");
  if (!captionFile || !longId || !at) throw new Error("link-post needs --long <longId> --caption-file <txt> --at <iso>");
  const caption = parseClipCaption(fs.readFileSync(captionFile, "utf8"));
  if (typeof caption !== "string") throw new Error("link-post goes to Facebook only: its caption file is plain text");
  const dryRun = flag("dry-run");
  const held = hold();
  if (held) console.error(held);
  const outcome = await postLink({ longId, caption, at, dryRun }, createMirrorDeps({ profile: PROFILE }));
  const savedPlan = savePlan(outcome.plan);
  console.log(JSON.stringify({ ...outcome, held, savedPlan }, null, 2));
  if (outcome.plan.errors.length || outcome.results.some((r) => !r.ok) || (held && !dryRun)) process.exit(1);
}

/** Read-only check of each channel's Meta Page token. */
async function metaCheck() {
  if (channelArg && !(channelArg in PROFILES)) throw new Error(`unknown channel ${channelArg}: use owb, hos or ww2`);
  const profiles = channelArg ? [PROFILE] : Object.values(PROFILES);
  let failed = false;
  for (const p of profiles) {
    let row: Record<string, unknown>;
    try {
      const client = metaClient(p);
      row = client ? { ...(await client.check()) } : { skipped: `${p.meta.tokenEnv} and ${p.meta.pageIdEnv} not set: Facebook video posts stay as they are` };
    } catch (e) {
      row = { ok: false, problems: [(e as Error).message] };
    }
    if (row.ok === false) failed = true;
    console.log(JSON.stringify({ channel: p.id, ...row }, null, 2));
  }
  if (failed) process.exitCode = 1;
}

async function check() {
  if (PROFILE.linked && !process.env[PROFILE.keyEnv]) {
    // Not set up yet: nothing can be in Buffer, so there is nothing to check and the daily run is not failed.
    console.log(JSON.stringify({ channel: PROFILE.id, skipped: hold(), sent: false }));
    return;
  }
  const held = PROFILE.linked ? hold() : null;
  if (held) console.error(held);
  const deps = createMirrorDeps({ profile: PROFILE });
  const outcome = await runBufferCheck(deps, { dryRun: flag("dry-run") });
  for (const c of outcome.changes) {
    savePlan({
      videoId: c.videoId,
      kind: c.kind,
      title: c.title,
      youtubeUrl: "",
      timing: c.timing,
      actions: c.actions,
      errors: [],
      warnings: [],
    });
  }
  console.log(JSON.stringify(outcome, null, 2));
  const failed =
    outcome.changes.some((c) => c.results.some((r) => !r.ok)) ||
    outcome.autoMirrored.some((m) => m.results.some((r) => !r.ok)) ||
    outcome.mediaCleaned.some((m) => m.error) ||
    outcome.rehosted.some((r) => r.error);
  // Unmirrored uploads need a person (register the file), so they fail the run too: the log shows why.
  if (failed || outcome.unmirrored.length) process.exit(1);
}

function register() {
  const videoId = arg("video");
  const media = localFile(arg("media"));
  const thumb = localFile(arg("thumb"));
  const trailer = localFile(arg("trailer"));
  const long = arg("long");
  const standalone = flag("standalone");
  const social = socialArgs();
  const known = videoId ? loadRegistry(UPLOADS_FILE).videos[videoId] : undefined;
  if (!videoId || (!media && !thumb && !trailer && !(known && social))) {
    throw new Error(
      "register needs --video <id> and --media <mp4> (Short) or --thumb <jpg> / --trailer <mp4> (long); social copy alone only for a registered video",
    );
  }
  if (media && !long && !standalone) throw new Error("a Short needs --long <longId> (or --standalone)");
  if (media && trailer) throw new Error("--trailer is for a long; a Short's --media is already the Reel");
  const reg = registerUpload(UPLOADS_FILE, REPO_ROOT, videoId, {
    ...(media ? { kind: "short" as const } : thumb || trailer ? { kind: "long" as const } : {}),
    file: media ?? undefined,
    thumb: thumb ?? undefined,
    trailer: trailer ?? undefined,
    long: long ?? undefined,
    standalone: standalone || undefined,
    social,
  });
  console.log(JSON.stringify({ registered: videoId, entry: reg.videos[videoId] }, null, 2));
}

async function record() {
  const videoId = arg("video");
  const network = arg("network") ?? (channelArg && !(channelArg in PROFILES) ? channelArg : undefined);
  const channel = network as BufferChannel | undefined;
  const postId = arg("post-id");
  const deleted = flag("deleted");
  if (!videoId || !channel || !ALL_BUFFER_CHANNELS.includes(channel) || !PROFILE.networks.includes(channel) || (!postId && !deleted)) {
    throw new Error(`record needs --video <id> --network ${PROFILE.networks.join("|")} and --post-id <id> or --deleted`);
  }
  const planFile = path.join(PLANS_DIR, `${videoId}.json`);
  if (!fs.existsSync(planFile)) throw new Error(`No saved plan for ${videoId}; run plan first`);
  const plan = JSON.parse(fs.readFileSync(planFile, "utf8")) as Plan;
  await createMirrorDeps({ profile: PROFILE }).store.record(plan, channel, deleted ? null : postId!);
  console.log(JSON.stringify({ recorded: videoId, channel, postId: deleted ? null : postId }));
}

async function main() {
  const cmd = process.argv[2];
  if (cmd === "record-root") { console.log(REPO_ROOT); return; }
  if (cmd === "mirror") await mirror(flag("dry-run"));
  else if (cmd === "plan") await mirror(true);
  else if (cmd === "check") await check();
  else if (cmd === "link") await link();
  else if (cmd === "meta-check") await metaCheck();
  else if (cmd === "post") await post();
  else if (cmd === "link-post") await linkPost();
  else if (cmd === "record") await record();
  else if (cmd === "register") register();
  else {
    console.error("Usage: buffer-mirror.ts mirror|plan|check|register|record|link|meta-check|post|link-post  (see the header of this file)");
    process.exit(1);
  }
}

// Direct Node invocations must obey the same retirement marker as timer wrappers.
// Never trust STUDIO_REPO to identify the code actually being executed.
try {
  execFileSync("python3", [path.join(ENGINE_ROOT, "scripts/engine_guard.py")], { stdio: ["ignore", "ignore", "pipe"] });
} catch {
  console.error("Buffer refused: engine identity guard failed");
  process.exit(1);
}
// A local path probe has no API, ledger or lock side effects.
if (process.argv[2] !== "record-root") ensureDeskLock();

main().catch((e) => {
  console.error(e instanceof Error ? e.message : e);
  process.exitCode = 1;
});
