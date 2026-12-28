/**
 * Runs the Buffer mirror end to end (STUDIO_PLAYBOOK.md §12):
 * - mirrorVideo: after an upload, host the media, plan from the live YouTube record,
 *   create the Buffer posts and record them. Called by the package upload and the CLI.
 * - runBufferCheck: keep Buffer in step with YouTube (moved times, pulled videos), and mirror
 *   scheduled uploads that never went through youtube:package, using media-finder to find their
 *   local file. Called daily by the Mac LaunchAgent dev.orbit.buffer-check.
 * Everything external is injected, so the flow is testable without YouTube or Buffer.
 */
import path from "path";
import type { BufferClient } from "@/lib/publishing/buffer-api";
import { PostMayBeSentError } from "@/lib/publishing/meta-api";
import type { BufferStore } from "@/lib/publishing/buffer-store";
import { isOwnMediaUrl, type HostFile, type StoredMedia } from "@/lib/publishing/media-host";
import type { MediaHint } from "@/lib/publishing/media-finder";
import { HELD } from "@/lib/publishing/social-rules";
import { videoIdFromMediaPath } from "@/lib/publishing/buffer-profile";
import {
  type Ledger,
  type ClipCaption,
  type ClipDisclosure,
  type BufferChannel,
  type ChannelIds,
  type Plan,
  type PlanAction,
  type SocialCopy,
  type SubjectOf,
  type YouTubeVideo,
  clipId,
  MEDIA_MAX_AGE_MS,
  entryMedia,
  isShort,
  planBufferMirror,
  planClipPost,
  planLinkPost,
  reconcileEntry,
} from "@/lib/publishing/buffer-mirror";

export type MirrorDeps = {
  youtubeChannelId?: string | null;
  youtubeToken: () => Promise<string>;
  fetchVideos: (token: string, ids: string[]) => Promise<Map<string, YouTubeVideo>>;
  listScheduled: (token: string, now: Date) => Promise<YouTubeVideo[]>;
  /** Uploads that went public in the last 24 h (published straight away, or after the last check). */
  listRecentlyPublic?: (token: string, now: Date) => Promise<YouTubeVideo[]>;
  /** null plans only (no API key). */
  client: BufferClient | null;
  store: BufferStore;
  /** null without the R2_* keys: a local file can't be hosted. */
  host: HostFile | null;
  checkUrl: (url: string, want: "video" | "image") => Promise<string | null>;
  validateSource?: (videoId: string, mediaPath: string | null, kind: "short" | "long") => string | null;
  channelIds: ChannelIds;
  now: () => Date;
  /** Local file for an upload made outside youtube:package (media-finder). Absent: report only. */
  findMedia?: (videoId: string) => MediaHint | null;
  /** Deletes a Blob copy. Absent: Blob copies are kept. */
  deleteMedia?: (url: string) => Promise<void>;
  /** Lists the mirror's Blob files, to adopt untracked ones and sweep orphans. */
  listMedia?: () => Promise<StoredMedia[]>;
  /** The profile's networks (buffer-profile.ts). Default: Orbit's. */
  networks?: readonly BufferChannel[];
  /** History of Science mirrors Shorts only: longs are never planned or reported. */
  shortsOnly?: boolean;
  /** Where this profile's hosted files live ("social/" for Orbit, "social/hos/" for HOS). */
  mediaPrefix?: string;
  /** A hosted file that belongs to another profile: never adopted or swept here. */
  foreignMedia?: (pathname: string) => boolean;
  /** `meta:<Page id>` when Facebook video posts go through Meta (its AI label) instead of Buffer. */
  facebookReels?: string;
  /** Set for a channel under the social rules (social-rules.ts): what each ledger video is about. */
  rules?: SubjectOf;
  /** Why a create to this Buffer channel id is refused (not the profile's org), or null. */
  refuseChannel?: (channelId: unknown) => string | null;
};

/** A file older than this that no Buffer post links to is an orphan. */
const ORPHAN_AGE_MS = 2 * 24 * 60 * 60 * 1000;

/**
 * Buffer's plan holds 10 scheduled posts per channel (Ben's account, 21 Oct 2026: "LimitReachedError ... 10 out of
 * 10"). Scheduling every upload weeks ahead filled the queue with November posts while the 26-29 Oct Shorts were
 * refused. Only uploads going public within this window are scheduled; the daily check adds the rest as they come in.
 */
export const BUFFER_WINDOW_MS = 7 * 24 * 60 * 60 * 1000;

/** social/<11-character YouTube id><random suffix>.<ext> → the YouTube id. */
export function videoIdFromBlobPath(pathname: string, prefix = "social/"): string | null {
  return videoIdFromMediaPath(pathname, prefix);
}

export type MirrorRequest = {
  videoId: string;
  kind?: "short" | "long";
  longId?: string | null;
  standalone?: boolean;
  mediaPath?: string | null;
  mediaUrl?: string;
  thumbPath?: string | null;
  thumbUrl?: string;
  /** A long's vertical trailer: a Reel on Instagram and Facebook. */
  trailerPath?: string | null;
  trailerUrl?: string;
  /** Hook, question, alt text and cover frame (UPLOADS.json `social`). */
  social?: SocialCopy;
  allowLate?: boolean;
  dryRun?: boolean;
};

export type ActionResult = {
  channel: BufferChannel;
  action: PlanAction["action"];
  ok: boolean;
  postId?: string | null;
  error?: string;
  reason?: string;
};

/** Blob copies this run uploaded. `deferred`: goes public beyond BUFFER_WINDOW_MS, so nothing was done yet. */
export type MirrorOutcome = { plan: Plan; results: ActionResult[]; sent: boolean; hosted: string[]; deferred?: string };

const DRY_HOST = "https://dry-run.invalid/social";

export async function executeActions(
  plan: Pick<Plan, "videoId" | "kind" | "title" | "timing" | "actions" | "clip" | "rules">,
  client: BufferClient,
  store: BufferStore,
  refuseChannel?: MirrorDeps["refuseChannel"],
): Promise<ActionResult[]> {
  const results: ActionResult[] = [];
  for (const a of plan.actions) {
    try {
      if (a.action === "skip") {
        results.push({ channel: a.channel, action: a.action, ok: true, reason: a.reason });
      } else if (a.action === "create_post") {
        // Re-read immediately before each create, under the CLI's desk lock.
        const current = await store.load();
        const existing = current.videos[plan.videoId]?.channels[a.channel]?.postId;
        if (existing) throw new Error(`Refusing duplicate Buffer post for ${plan.videoId}/${a.channel}: ${existing}`);
        // The last check before Buffer: a channel outside the profile's org is never posted to.
        const refused = refuseChannel?.(a.input.channelId);
        if (refused) throw new Error(refused);
        const post = await client.createPost(a.input);
        await store.record(plan, a.channel, post.id);
        results.push({ channel: a.channel, action: a.action, ok: true, postId: post.id });
      } else if (a.action === "edit_post") {
        await client.editPost(a.input);
        await store.record(plan, a.channel, a.input.postId);
        results.push({ channel: a.channel, action: a.action, ok: true, postId: a.input.postId });
      } else {
        try {
          await client.deletePost(a.input.postId);
        } catch (e) {
          // Already gone in Buffer: forget it here too. Buffer says "VoidMutationError: Document not found"
          // (with spaces), so match "not found" loosely; the old /NotFound/ missed it and failed every 07:05 run.
          if (!/not ?found/i.test((e as Error).message)) throw e;
        }
        await store.record(plan, a.channel, null, { remake: a.remake });
        results.push({ channel: a.channel, action: a.action, ok: true, postId: null });
      }
    } catch (e) {
      if (e instanceof PostMayBeSentError) {
        // Recorded, so no rerun can send it twice; still a failure, so a person looks.
        await store.record(plan, a.channel, e.postId);
        results.push({ channel: a.channel, action: a.action, ok: false, postId: e.postId, error: e.message });
        continue;
      }
      results.push({ channel: a.channel, action: a.action, ok: false, error: (e as Error).message });
      // A moved Reel that won't come down: change nothing else, so the next check sees the old time and tries it all again.
      if (a.action === "delete_post" && a.remake) break;
    }
  }
  return results;
}

type MediaRole = "media" | "thumb" | "trailer";

export async function mirrorVideo(req: MirrorRequest, deps: MirrorDeps): Promise<MirrorOutcome> {
  const token = await deps.youtubeToken();
  const ids = req.longId ? [req.videoId, req.longId] : [req.videoId];
  const videos = await deps.fetchVideos(token, ids);
  const video = videos.get(req.videoId);
  if (!video) throw new Error(`${req.videoId} not found on the channel`);
  const long = req.longId ? videos.get(req.longId) : undefined;
  if (req.longId && !long) throw new Error(`long ${req.longId} not found on the channel`);

  const ledger = await deps.store.load();
  const now = deps.now();
  const short = isShort(video, req.kind);
  const kind = short ? "short" : "long";

  // The files this video can use: a Short's mp4, or a long's thumbnail and trailer.
  const files: { role: MediaRole; localPath: string | null; url: string | undefined; want: "video" | "image" }[] = short
    ? [{ role: "media", localPath: req.mediaPath ?? null, url: req.mediaUrl, want: "video" }]
    : [
        { role: "thumb", localPath: req.thumbPath ?? null, url: req.thumbUrl, want: "image" },
        { role: "trailer", localPath: req.trailerPath ?? null, url: req.trailerUrl, want: "video" },
      ];
  const urls = new Map<MediaRole, string | undefined>();
  const planWith = () =>
    planBufferMirror({
      video,
      channelIds: deps.channelIds,
      ledger,
      now,
      kind,
      mediaUrl: urls.get("media"),
      thumbUrl: urls.get("thumb"),
      trailerUrl: urls.get("trailer"),
      social: req.social,
      parentLong: long ? { id: long.id, goesPublicAt: long.privacyStatus === "public" ? long.publishedAt : long.publishAt } : null,
      standalone: req.standalone,
      allowLate: req.allowLate,
      channels: deps.networks,
      facebookReels: deps.facebookReels,
      shortsOnly: deps.shortsOnly,
      rules: deps.rules,
    });

  // Plan once with stand-in URLs, so a refused video never gets its files uploaded.
  const standIn = (f: (typeof files)[number]) => `${DRY_HOST}/${video.id}-${f.role}${path.extname(f.localPath ?? "").toLowerCase()}`;
  for (const f of files) urls.set(f.role, f.url ?? (f.localPath ? standIn(f) : undefined));
  let plan = planWith();
  const sourceError = plan.actions.some(a=>a.action === "create_post") ? deps.validateSource?.(video.id,req.mediaPath ?? null,kind) : null;
  if (sourceError) plan = {...plan,errors:[...plan.errors,sourceError],actions:[]};
  const hosted: string[] = [];
  if (plan.timing.mode === "customScheduled" && Date.parse(plan.timing.dueAt) - now.getTime() > BUFFER_WINDOW_MS && !plan.errors.length) {
    const deferred = `goes public ${plan.timing.dueAt}, beyond Buffer's 7-day window: the daily check schedules it nearer the time`;
    return { plan: { ...plan, actions: [] }, results: [], sent: false, hosted, deferred };
  }
  // Dry, or no Buffer key: plan only, and upload nothing.
  if (plan.errors.length || req.dryRun || !deps.client) {
    return { plan, results: [], sent: false, hosted };
  }

  // Upload only the files a new post will actually use.
  const creates = JSON.stringify(plan.actions.filter((a) => a.action === "create_post"));
  const used = files.filter((f) => urls.get(f.role) && creates.includes(urls.get(f.role)!));
  const toHost = used.filter((f) => !f.url && f.localPath);
  if (toHost.length && !deps.host) {
    plan.errors.push("No R2 media host (set R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY and R2_PUBLIC_URL), so the media can't be hosted");
    plan.actions = [];
    return { plan, results: [], sent: false, hosted };
  }
  // A file we uploaded but no post will use is deleted again straight away.
  const dropHosted = async () => {
    if (deps.deleteMedia) for (const u of hosted) await deps.deleteMedia(u).catch(() => undefined);
  };
  try {
    for (const f of toHost) {
      const suffix = f.role === "media" ? "" : `-${f.role}`;
      const prefix = deps.mediaPrefix ?? "social/";
      const url = await deps.host!(f.localPath!, `${prefix}${video.id}${suffix}${path.extname(f.localPath!).toLowerCase()}`);
      hosted.push(url);
      urls.set(f.role, url);
    }
  } catch (e) {
    await dropHosted();
    throw e;
  }
  if (toHost.length) plan = planWith();
  for (const f of used) {
    const problem = await deps.checkUrl(urls.get(f.role)!, f.want);
    if (problem) plan.errors.push(problem);
  }
  if (plan.errors.length) {
    plan.actions = [];
    await dropHosted();
    return { plan, results: [], sent: false, hosted };
  }
  const results = await executeActions(plan, deps.client, deps.store, deps.refuseChannel);
  if (hosted.length) {
    if (results.some((r) => (r.ok || r.postId) && r.action === "create_post")) {
      const current = await deps.store.load();
      await deps.store.setMedia(video.id, [...entryMedia(current.videos[video.id]), ...hosted]);
    } else await dropHosted();
  }
  return { plan, results, sent: true, hosted };
}

export type ClipRequest = { disclosure: ClipDisclosure; mediaPath: string; sha256: string; longId: string; caption: ClipCaption; at: string; dryRun?: boolean };

/** Schedule a social clip that is not on YouTube to the profile's networks (`post`, J4416). */
export async function postClip(req: ClipRequest, deps: MirrorDeps): Promise<MirrorOutcome> {
  const ext = path.extname(req.mediaPath).toLowerCase();
  if (ext !== ".mp4") throw new Error("--media must be an mp4");
  const token = await deps.youtubeToken();
  const long = (await deps.fetchVideos(token, [req.longId])).get(req.longId);
  if (!long) throw new Error(`long ${req.longId} not found on the channel`);
  const id = clipId(req.sha256);
  const ledger = await deps.store.load();
  const planWith = (mediaUrl: string) =>
    planClipPost({ id, disclosure: req.disclosure, expectedChannelId: deps.youtubeChannelId ?? "", mediaUrl, caption: req.caption, at: req.at, long, channelIds: deps.channelIds, channels: deps.networks ?? [], facebookReels: deps.facebookReels, ledger, now: deps.now() });
  let plan = planWith(`${DRY_HOST}/${id}${ext}`);
  const creates = plan.actions.some((a) => a.action === "create_post");
  if (plan.errors.length || req.dryRun || !deps.client || !creates) return { plan, results: [], sent: false, hosted: [] };
  if (!deps.host) {
    plan = { ...plan, actions: [], errors: ["No R2 media host (set R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY and R2_PUBLIC_URL), so the media can't be hosted"] };
    return { plan, results: [], sent: false, hosted: [] };
  }
  const url = await deps.host(req.mediaPath, `${deps.mediaPrefix ?? "social/"}${id}${ext}`);
  const drop = async () => void (await deps.deleteMedia?.(url).catch(() => undefined));
  plan = planWith(url);
  const problem = await deps.checkUrl(url, "video");
  if (problem) plan = { ...plan, actions: [], errors: [...plan.errors, problem] };
  if (plan.errors.length) {
    await drop();
    return { plan, results: [], sent: false, hosted: [] };
  }
  const results = await executeActions(plan, deps.client, deps.store, deps.refuseChannel);
  if (results.some((r) => (r.ok || r.postId) && r.action === "create_post")) {
    const current = await deps.store.load();
    await deps.store.setMedia(id, [...entryMedia(current.videos[id]), url]);
  } else await drop();
  return { plan, results, sent: true, hosted: [url] };
}

export type LinkPostRequest = { longId: string; caption: string; at: string; dryRun?: boolean };

/** Schedule a long's Facebook link post (`link-post`, J4455). It has no media of its own. */
export async function postLink(req: LinkPostRequest, deps: MirrorDeps): Promise<MirrorOutcome> {
  if (!(deps.networks ?? []).includes("facebook")) throw new Error("link-post needs a channel that posts to Facebook");
  const token = await deps.youtubeToken();
  const long = (await deps.fetchVideos(token, [req.longId])).get(req.longId);
  if (!long) throw new Error(`long ${req.longId} not found on the channel`);
  const plan = planLinkPost({ expectedChannelId: deps.youtubeChannelId ?? "", caption: req.caption, at: req.at, long, channelIds: deps.channelIds, ledger: await deps.store.load(), now: deps.now() });
  const creates = plan.actions.some((a) => a.action === "create_post");
  if (plan.errors.length || req.dryRun || !deps.client || !creates) return { plan, results: [], sent: false, hosted: [] };
  return { plan, results: await executeActions(plan, deps.client, deps.store, deps.refuseChannel), sent: true, hosted: [] };
}

export type CheckOutcome = {
  checked: number;
  changes: { videoId: string; kind: "short" | "long"; title: string; timing: Plan["timing"]; actions: PlanAction[]; results: ActionResult[] }[];
  /** Scheduled uploads that weren't in Buffer and were mirrored (or, dry, would be) by this run. */
  autoMirrored: { videoId: string; title: string; source: string; sent: boolean; results: ActionResult[]; warnings: string[]; firstComment?: string }[];
  /** Not sent because a social rule held it (a repeat, or a second post that day). Not a fault: move its time. */
  held: { videoId: string; title: string; publishAt: string | null; reason: string }[];
  /** Scheduled uploads beyond the 7-day window: left for a later daily check (not a fault). */
  deferred: { videoId: string; title: string; publishAt: string | null }[];
  /** Waiting posts whose media no longer loads, taken down to be re-created on the current media host. */
  rehosted: { videoId: string; title: string; url: string; problem: string; removed: boolean; error?: string }[];
  /** Scheduled uploads still not in Buffer, and why. */
  unmirrored: { videoId: string; title: string; publishAt: string | null; reason: string }[];
  /** Blob copies removed (or, dry, that would be) because Buffer no longer needs them. */
  mediaCleaned: { videoId: string; url: string; reason: string; deleted: boolean; error?: string }[];
  sent: boolean;
};

/**
 * Delete the Blob copies Buffer no longer needs: every post for the video has been sent
 * (or is gone), the video's posts were all removed, or it went public more than 14 days ago.
 * A post that errored keeps its copy (so it can be retried) until the 14 days are up.
 */
async function cleanMedia(
  before: Ledger,
  deps: MirrorDeps,
  now: Date,
  send: boolean,
  skip: Set<string> = new Set(),
): Promise<CheckOutcome["mediaCleaned"]> {
  const out: CheckOutcome["mediaCleaned"] = [];
  const after = await deps.store.load();
  const candidates: { videoId: string; url: string; reason: string }[] = [];
  const media = (id: string) => entryMedia(after.videos[id]);
  // Files the record doesn't know about: link them to their video, or sweep them once old.
  if (deps.listMedia) {
    const known = new Set(Object.keys(after.videos).flatMap(media));
    const prefix = deps.mediaPrefix ?? "social/";
    for (const blob of await deps.listMedia()) {
      if (known.has(blob.url) || !blob.pathname.startsWith(prefix) || deps.foreignMedia?.(blob.pathname)) continue;
      const id = videoIdFromBlobPath(blob.pathname, prefix);
      const entry = id ? after.videos[id] : undefined;
      if (id && entry) {
        // A copy uploaded for a video that is in Buffer: keep it with that video's posts.
        const next = [...media(id), blob.url];
        entry.media = next.length === 1 ? next[0] : next;
        known.add(blob.url);
        if (send) await deps.store.setMedia(id, next);
      } else if (now.getTime() - blob.uploadedAt.getTime() > ORPHAN_AGE_MS) {
        candidates.push({ videoId: id ?? "?", url: blob.url, reason: "orphaned: no Buffer post uses it" });
      }
    }
  }
  for (const [id, entry] of Object.entries(before.videos)) {
    if (!after.videos[id]) for (const url of entryMedia(entry)) candidates.push({ videoId: id, url, reason: "its Buffer posts were removed" });
  }
  for (const [id, entry] of Object.entries(after.videos)) {
    const urls = media(id);
    if (!urls.length) continue;
    const recorded = Object.values(entry.channels).map((c) => c!.recordedAt);
    const since = entry.dueAt ?? recorded.sort().at(-1) ?? null;
    if (since && now.getTime() - Date.parse(since) > MEDIA_MAX_AGE_MS) {
      for (const url of urls) candidates.push({ videoId: id, url, reason: "went public more than 14 days ago" });
      continue;
    }
    if (!deps.client) continue;
    // Nothing can have been sent before it's due: don't spend Buffer's request limit asking.
    const due = entry.mode === "shareNow" || (entry.dueAt !== null && Date.parse(entry.dueAt) <= now.getTime());
    if (!due) continue;
    const statuses = await Promise.all(
      Object.values(entry.channels).map((c) => deps.client!.getPostStatus(c!.postId).catch(() => "unknown")),
    );
    if (statuses.length && statuses.every((st) => st === "sent" || st === null)) {
      for (const url of urls) candidates.push({ videoId: id, url, reason: "every Buffer post has been sent" });
    }
  }
  for (const c of candidates) {
    if (!isOwnMediaUrl(c.url) || skip.has(c.url)) continue;
    if (!send || !deps.deleteMedia) {
      out.push({ ...c, deleted: false });
      continue;
    }
    try {
      await deps.deleteMedia(c.url);
      if (after.videos[c.videoId]) {
        const rest = media(c.videoId).filter((u) => u !== c.url);
        const e = after.videos[c.videoId];
        if (rest.length) e.media = rest.length === 1 ? rest[0] : rest;
        else delete e.media;
        await deps.store.setMedia(c.videoId, rest);
      }
      out.push({ ...c, deleted: true });
    } catch (e) {
      out.push({ ...c, deleted: false, error: (e as Error).message });
    }
  }
  return out;
}

/**
 * A post still waiting in Buffer whose captions predate the social rules, or whose media no longer loads (the Vercel Blob store was suspended on 15 Oct and now
 * answers 403) would fail when Buffer fetches it. Take its posts down, so the scheduled-upload pass below creates them
 * again on the current host. Only when the local file is known, so a post is never removed that can't be re-made.
 */
async function takeDownBrokenMedia(deps: MirrorDeps, now: Date, send: boolean): Promise<CheckOutcome["rehosted"]> {
  const out: CheckOutcome["rehosted"] = [];
  const ledger = await deps.store.load();
  for (const [id, entry] of Object.entries(ledger.videos)) {
    if (entry.mode !== "customScheduled" || !entry.dueAt || Date.parse(entry.dueAt) <= now.getTime()) continue;
    for (const url of entryMedia(entry)) {
      const stale = deps.rules && !entry.rules && !entry.clip ? "its captions are from before the social rules" : null;
      const problem = stale ?? (await deps.checkUrl(url, /\.(mp4|mov)$/i.test(new URL(url).pathname) ? "video" : "image"));
      if (!problem) continue;
      const row = { videoId: id, title: entry.title, url, problem };
      // A clip is never re-made by this check, so its posts are never taken down here: a person re-posts it.
      const hint = entry.clip ? null : deps.findMedia?.(id);
      if (!hint || hint.sourceError) {
        out.push({ ...row, removed: false, error: hint?.sourceError || (entry.clip ? "a clip that is not on YouTube; its posts are left in place, so re-host it before it is due" : "no local file recorded, so its posts are left in place") });
      } else if (!send) {
        out.push({ ...row, removed: false });
      } else {
        const actions = Object.entries(entry.channels).map(([channel, c]) => ({
          action: "delete_post" as const,
          channel: channel as BufferChannel,
          input: { postId: c!.postId },
        }));
        const timing: Plan["timing"] = { mode: "customScheduled", dueAt: entry.dueAt };
        const results = await executeActions({ videoId: id, kind: entry.kind, title: entry.title, timing, actions }, deps.client!, deps.store, deps.refuseChannel);
        const failed = results.filter((r) => !r.ok);
        out.push({ ...row, removed: !failed.length, ...(failed.length ? { error: failed.map((f) => `${f.channel}: ${f.error}`).join("; ") } : {}) });
      }
      break;
    }
  }
  return out;
}

export async function runBufferCheck(deps: MirrorDeps, opts: { dryRun?: boolean } = {}): Promise<CheckOutcome> {
  const token = await deps.youtubeToken();
  const ledger = await deps.store.load();
  const now = deps.now();
  // Clip ids are local record keys, never YouTube ids. Fetch their real parent instead.
  const ids = Object.keys(ledger.videos);
  const youtubeIds = [...new Set(ids.map((id) => ledger.videos[id].clip?.long ?? id))];
  const videos = youtubeIds.length ? await deps.fetchVideos(token, youtubeIds) : new Map<string, YouTubeVideo>();
  const send = !opts.dryRun && Boolean(deps.client);
  const changes: CheckOutcome["changes"] = [];

  for (const id of ids) {
    const entry = ledger.videos[id];
    const video = videos.get(entry.clip?.long ?? id) ?? null;
    const actions = reconcileEntry(id, entry, video, now, Boolean(deps.rules));
    if (!actions.length) continue;
    const timing: Plan["timing"] =
      !entry.clip && video?.privacyStatus === "private" && video.publishAt
        ? { mode: "customScheduled", dueAt: new Date(video.publishAt).toISOString() }
        : { mode: "none", reason: "no longer going public" };
    const plan = { videoId: id, kind: entry.kind, title: entry.title, timing, actions };
    const results = send ? await executeActions(plan, deps.client!, deps.store, deps.refuseChannel) : [];
    changes.push({ videoId: id, kind: entry.kind, title: entry.title, timing, actions, results });
  }

  const rehosted = await takeDownBrokenMedia(deps, now, send);

  // Uploads made outside youtube:package: find the local file and mirror them too.
  const autoMirrored: CheckOutcome["autoMirrored"] = [];
  const unmirrored: CheckOutcome["unmirrored"] = [];
  const deferred: CheckOutcome["deferred"] = [];
  const held: CheckOutcome["held"] = [];
  const mirrorFound = async (v: YouTubeVideo, needsRegistry: boolean) => {
    const miss = (reason: string) => unmirrored.push({ videoId: v.id, title: v.title, publishAt: v.publishAt, reason });
    if (v.privacyStatus === "private" && v.publishAt && Date.parse(v.publishAt)-now.getTime() > BUFFER_WINDOW_MS) {
      deferred.push({videoId:v.id,title:v.title,publishAt:v.publishAt});
      return;
    }
    const hint = deps.findMedia?.(v.id) ?? null;
    if (!hint || (needsRegistry && !hint.registered)) {
      miss(
        needsRegistry
          ? `went public without a schedule and isn't in social/UPLOADS.json: if it should go to social, run buffer-mirror.ts mirror --video ${v.id} … within 24 h of going public`
          : `no local file recorded: run buffer-mirror.ts register --video ${v.id} --media <mp4> --long <longId> (or --thumb <jpg> for a long)`,
      );
      return;
    }
    if (hint.sourceError) { miss(hint.sourceError); return; }
    try {
      const outcome = await mirrorVideo(
        {
          videoId: v.id,
          longId: hint.longId,
          standalone: hint.standalone,
          mediaPath: hint.mediaPath,
          thumbPath: hint.thumbPath,
          trailerPath: hint.trailerPath,
          social: hint.social,
          dryRun: !send,
        },
        deps,
      );
      if (outcome.deferred) {
        deferred.push({ videoId: v.id, title: v.title, publishAt: v.publishAt });
        return;
      }
      if (outcome.plan.errors.length && outcome.plan.errors.every((e) => e.startsWith(HELD))) {
        held.push({ videoId: v.id, title: v.title, publishAt: v.publishAt, reason: outcome.plan.errors.join("; ") });
        return;
      }
      if (outcome.plan.errors.length) {
        miss(`${outcome.plan.errors.join("; ")} (from ${hint.source})`);
        return;
      }
      autoMirrored.push({ videoId: v.id, title: v.title, source: hint.source, sent: outcome.sent, results: outcome.results, warnings: outcome.plan.warnings, ...(outcome.plan.firstComment ? { firstComment: outcome.plan.firstComment } : {}) });
    } catch (e) {
      miss((e as Error).message);
    }
  };
  // A Shorts-only channel's longs are not the mirror's business: never mirrored, never reported.
  const wanted = (v: YouTubeVideo) => !deps.shortsOnly || isShort(v);
  const scheduled = (await deps.listScheduled(token, now)).filter(wanted);
  // Earliest first, so the nearest posts take Buffer's queue slots. Taken-down posts are mirrored again here.
  const inBuffer = send ? (await deps.store.load()).videos : ledger.videos;
  const removed = new Set(rehosted.filter((r) => !send || r.removed).map((r) => r.videoId));
  const due = (v: YouTubeVideo) => (v.publishAt ? Date.parse(v.publishAt) : Infinity);
  for (const v of scheduled.filter((x) => !inBuffer[x.id] || inBuffer[x.id].remake?.length || removed.has(x.id)).sort((a, b) => due(a) - due(b))) await mirrorFound(v, false);
  // Went public without a schedule, or after yesterday's check: shared now, but only for an
  // upload this pipeline knows (UPLOADS.json), so an old video made public again never reaches social.
  if (deps.listRecentlyPublic) {
    const seen = new Set(scheduled.map((v) => v.id));
    for (const v of (await deps.listRecentlyPublic(token, now)).filter(wanted)) {
      if ((!ledger.videos[v.id] || inBuffer[v.id]?.remake?.length) && !seen.has(v.id)) await mirrorFound(v, true);
    }
  }

  // A copy that no longer loads can't be deleted through its old host either: just forget it.
  const mediaCleaned = await cleanMedia(ledger, deps, now, send, new Set(rehosted.map((r) => r.url)));

  return { checked: ids.length, changes, autoMirrored, held, deferred, rehosted, unmirrored, mediaCleaned, sent: send };
}
