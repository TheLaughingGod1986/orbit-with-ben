/**
 * Buffer mirror (STUDIO_PLAYBOOK.md §12, added 27 Sep 2026).
 *
 * Every YouTube upload is mirrored to Instagram, Facebook and Threads through Buffer,
 * at exactly the time the video goes public on YouTube. Each post opens with the video's
 * social hook (or its title), then the description's opening paragraph, a question to
 * start the comments, and the tags as hashtags. Orbit and History of Science instead follow social-rules.ts: short
 * captions, the film's link as the first comment, and no repeats within 14 days. Shorts and long trailers go out as Reels;
 * a long with no trailer is its thumbnail on Instagram and Threads and a link card on
 * Facebook. This module turns the live YouTube record into Buffer `create_post` inputs. It makes no network calls: the CLI
 * (`scripts/buffer-mirror.ts`) fetches YouTube and an agent sends the plan through the
 * Buffer MCP (`https://mcp.buffer.com/mcp`).
 *
 * Nothing else posts to social. The app's own Meta/Threads/TikTok/X adapters are
 * blocked in the publishing worker (`isBufferOnlyPlatform`).
 */

/** Every network the mirror knows. Which ones a channel posts to is its profile's list (buffer-profile.ts). */
export const ALL_BUFFER_CHANNELS = ["instagram", "facebook", "threads", "tiktok"] as const;
export type BufferChannel = (typeof ALL_BUFFER_CHANNELS)[number];
/** Orbit With Ben's networks. TikTok stays paused for Orbit. */
export const BUFFER_CHANNELS: readonly BufferChannel[] = ["instagram", "facebook", "threads"];

/** App platforms that no longer publish directly. Social goes through Buffer. */
const BUFFER_ONLY_PLATFORMS = new Set([
  "meta",
  "instagram_reels",
  "instagram_feed",
  "facebook_reels",
  "facebook_page",
  "threads",
  "tiktok",
  "x",
]);

export function isBufferOnlyPlatform(platform: string): boolean {
  return BUFFER_ONLY_PLATFORMS.has(platform);
}

/** Hashtags per post. Instagram caps at 5; Threads takes one topic tag. */
export const HASHTAG_LIMIT: Record<BufferChannel, number> = { instagram: 5, facebook: 3, threads: 1, tiktok: 5 };
/** TikTok allows 2,200 with a video attached (Buffer's character-limits guide). */
export const TEXT_LIMIT: Record<BufferChannel, number> = { instagram: 2200, facebook: 5000, threads: 500, tiktok: 2200 };

/** A Short is anything this short; the channel's Shorts are under 40 s. */
export const SHORT_MAX_SECONDS = 60;
/** Buffer needs a future time. Closer than this, wait until the video is public and mirror it then. */
export const MIN_LEAD_MS = 10 * 60 * 1000;
/** A video public for longer than this is back catalogue, not a new upload. */
export const LATE_WINDOW_MS = 24 * 60 * 60 * 1000;

export type YouTubeVideo = {
  id: string;
  /** Owner from snippet.channelId; missing ownership must never authorize a clip. */
  channelId?: string | null;
  title: string;
  description: string;
  tags: string[];
  durationSeconds: number;
  privacyStatus: "public" | "private" | "unlisted" | string;
  /** Scheduled go-public time (private videos only). */
  publishAt: string | null;
  /** When YouTube published it (public videos). */
  publishedAt: string | null;
  containsSyntheticMedia: boolean;
};

/**
 * Per-video copy for social, set in the package manifest (`social`) or with
 * `buffer-mirror.ts register`. Every field is optional.
 */
import type { SocialCopy } from "@/lib/publishing/youtube-package";
import { FACEBOOK_DELAY_MS, HELD, captionRuleProblems, repeatProblems, rulesCaption, type SocialSubject } from "@/lib/publishing/social-rules";
export type { SocialCopy };

/** Asked at the end of every post that has no question of its own. */
export const DEFAULT_QUESTION = "What would you want to know next? Tell me below.";
/** Frame 0 is often a fade from black, so the Reel cover comes from a moment in. */
export const DEFAULT_COVER_MS = 1000;
/** Said on every Field Order History clip (SOCIAL_PLAYBOOK.md) and every Orbit / HOS Facebook video post. */
export const CLIP_DISCLOSURE_LINE = "Narrated with an AI version of my voice.";
const DISCLOSURE_PHRASE = "narrated\\s+with\\s+an\\s+ai\\s+version\\s+of\\s+my\\s+voice";
const DISCLOSURE_RE = new RegExp(`\\b${DISCLOSURE_PHRASE}\\b`, "i");
const DISCLOSURE_WRAPPED_RE = new RegExp(
  `[ \\t]*(?:\\(\\s*${DISCLOSURE_PHRASE}\\b[.!]*\\s*\\)|\\[\\s*${DISCLOSURE_PHRASE}\\b[.!]*\\s*\\])`,
  "gi",
);
const DISCLOSURE_SEP_BEFORE_RE = new RegExp(
  `(?:[ \\t]*[—–|][ \\t]*|[ \\t]+-[ \\t]+)\\b${DISCLOSURE_PHRASE}\\b(?:[.!]+)?(?=[ \\t]*(?:\\n|$|[—–|]|-[ \\t]+))`,
  "gi",
);
const DISCLOSURE_SEP_AFTER_RE = new RegExp(
  `\\b${DISCLOSURE_PHRASE}\\b(?:[.!]+)?(?:[ \\t]*[—–|][ \\t]*|[ \\t]+-[ \\t]+)`,
  "gi",
);
const DISCLOSURE_INLINE_RE = new RegExp(`\\b${DISCLOSURE_PHRASE}\\b(?:[.!]+)?`, "gi");

/** Post and channel ids Meta holds itself (Facebook Reels, J4564); every other id is Buffer's. */
export const META_PREFIX = "meta:";
export const isMetaId = (id: unknown): id is string => typeof id === "string" && id.startsWith(META_PREFIX);

export type LedgerEntry = {
  kind: "short" | "long";
  title: string;
  dueAt: string | null;
  mode: "customScheduled" | "shareNow";
  channels: Partial<Record<BufferChannel, { postId: string; recordedAt: string; dueAt?: string }>>;
  /** Networks whose post was taken down only because its time moved: the next check sends them again. */
  remake?: BufferChannel[];
  /**
   * Public Blob copies the posts use (the Short, or a long's thumbnail and trailer). Older
   * entries hold one URL as a string. Deleted once Buffer has sent every post.
   */
  media?: string | string[];
  /** A social clip or link post kept separate from uploads; reconcile only its parent long. */
  clip?: { long: string; disclosure?: ClipDisclosure };
  /** Its captions follow the social rules. A waiting post without this is made again by the daily check. */
  rules?: true;
};

export type Ledger = { version: 1; videos: Record<string, LedgerEntry> };

export type ChannelIds = Partial<Record<BufferChannel, string>>;

export type PlanAction =
  | { action: "create_post"; channel: BufferChannel; input: Record<string, unknown> }
  | { action: "edit_post"; channel: BufferChannel; input: { postId: string; mode: "customScheduled"; dueAt: string } }
  | { action: "delete_post"; channel: BufferChannel; input: { postId: string }; remake?: true }
  | { action: "skip"; channel: BufferChannel; reason: string };

export type Plan = {
  videoId: string;
  kind: "short" | "long";
  title: string;
  youtubeUrl: string;
  timing: { mode: "customScheduled"; dueAt: string } | { mode: "shareNow"; dueAt: null } | { mode: "none"; reason: string };
  actions: PlanAction[];
  errors: string[];
  warnings: string[];
  /** Set for a clip that is not on YouTube, or a link post: the long it belongs to. */
  clip?: { long: string; disclosure?: ClipDisclosure };
  /** The comment to add under each post once it is out: the film's link, which the social rules keep out of the caption. */
  firstComment?: string;
  /** Planned under the social rules (social-rules.ts). */
  rules?: true;
};

/** What a ledger video is about, for the 14-day rule (social-rules.ts). */
export type SubjectOf = (videoId: string) => { film?: string | null; hook?: string };

export type PlanOptions = {
  video: YouTubeVideo;
  channelIds: ChannelIds;
  ledger: Ledger;
  now: Date;
  kind?: "short" | "long";
  /** Public URL of the Short's mp4 (required for Shorts). */
  mediaUrl?: string;
  /** Public URL of the long's thumbnail (the image post on Instagram and Threads). */
  thumbUrl?: string;
  /** Public URL of a long's vertical trailer: posted as a Reel on Instagram and Facebook. */
  trailerUrl?: string;
  /** The video's social hook, question, alt text and cover frame. */
  social?: SocialCopy;
  /** The long this Short belongs to. A Short never goes out before its long is public. */
  parentLong?: { id: string; goesPublicAt: string | null } | null;
  /** The Short has no long (e.g. a Wednesday test Short). */
  standalone?: boolean;
  /** Mirror a video that has been public for more than a day. */
  allowLate?: boolean;
  /** `meta:<Page id>`: Facebook video posts go to Meta, with its AI label. Absent: Buffer, as before. */
  facebookReels?: string;
  /** The networks to post to (the profile's). Default: Orbit's BUFFER_CHANNELS. */
  channels?: readonly BufferChannel[];
  /** Refuse longs (History of Science mirrors Shorts only). */
  shortsOnly?: boolean;
  /** Set for a channel under the social rules (social-rules.ts): Orbit and History of Science. */
  rules?: SubjectOf;
};

export function isShort(video: YouTubeVideo, kind?: "short" | "long"): boolean {
  if (kind) return kind === "short";
  return video.durationSeconds > 0 && video.durationSeconds <= SHORT_MAX_SECONDS;
}

/** ISO 8601 duration (PT1M5S) to seconds. */
export function parseIsoDuration(value: string | undefined | null): number {
  const m = /^P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?$/.exec(value || "");
  if (!m) return 0;
  const [, d, h, min, s] = m;
  return Number(d || 0) * 86400 + Number(h || 0) * 3600 + Number(min || 0) * 60 + Number(s || 0);
}

const URL_RE = /https?:\/\/\S+/gi;
const YOUTUBE_LINK = /https?:\/\/(?:www\.)?(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|shorts\/))([\w-]{11})/g;

/** The description's opening paragraph, without links, chapters or source lists. */
export function openingParagraph(description: string): string {
  const paragraphs = description
    .split(/\n\s*\n/)
    .map((p) => p.replace(URL_RE, "").replace(/\s+/g, " ").trim())
    .filter(Boolean);
  const first = paragraphs.find(
    (p) => !/^(\d{1,2}:)?\d{1,2}:\d{2}\b/.test(p) && !/^(sources?|references?|chapters?|music|credits?)\b/i.test(p) && !p.startsWith("#"),
  );
  return first ?? "";
}

export function toHashtag(tag: string): string | null {
  const words = tag
    .normalize("NFKD")
    .replace(/[^\p{L}\p{N}\s]/gu, " ")
    .split(/\s+/)
    .filter(Boolean);
  if (!words.length) return null;
  const body = words.map((w) => w.charAt(0).toUpperCase() + w.slice(1)).join("");
  if (body.length > 30 || /^\d+$/.test(body)) return null;
  return `#${body}`;
}

const STOP = new Set(["the", "and", "with", "into", "from", "that", "this", "what", "when", "why", "how", "you", "your", "for", "our"]);
const words = (text: string) =>
  text
    .toLowerCase()
    .normalize("NFKD")
    .replace(/[^\p{L}\p{N}\s]/gu, " ")
    .split(/\s+/)
    .filter((w) => w.length > 2 && !STOP.has(w))
    .map((w) => w.replace(/s$/, ""));

/** How closely a tag names what the post is about: 2 = every word in it, 1 = some, 0 = none. */
function relevance(tag: string, context: Set<string>): number {
  const ws = words(tag);
  const hits = ws.filter((w) => context.has(w)).length;
  return ws.length && hits === ws.length ? 2 : hits ? 1 : 0;
}

/**
 * Tags as hashtags, up to the limit. With `context` (the post's own words), tags that name
 * the subject go first, so a neutron-star post leads with #NeutronStar, not a general tag.
 */
export function hashtags(tags: string[], limit: number, context = ""): string[] {
  const out: string[] = [];
  const seen = new Set<string>();
  const ctx = new Set(words(context));
  const ordered = context ? tags.map((t, i) => ({ t, i, r: relevance(t, ctx) })).sort((a, b) => b.r - a.r || a.i - b.i).map((x) => x.t) : tags;
  for (const tag of ordered) {
    const h = toHashtag(tag);
    if (!h || seen.has(h.toLowerCase())) continue;
    seen.add(h.toLowerCase());
    out.push(h);
    if (out.length >= limit) break;
  }
  return out;
}

function fit(parts: { title: string; body: string; tail: string[] }, limit: number): string {
  // Only the body is shortened: the hook, the question, the link and the hashtags always fit.
  const tail = parts.tail.filter(Boolean);
  const join = (body: string) => [parts.title, body, ...tail].filter(Boolean).join("\n\n");
  let text = join(parts.body);
  if (text.length <= limit) return text;
  const room = limit - join("").length - 2;
  const body = room > 20 ? parts.body.slice(0, room - 1).replace(/\s+\S*$/, "") + "…" : "";
  text = join(body);
  return text.length <= limit ? text : text.slice(0, limit);
}

export type TextOptions = {
  social?: SocialCopy;
  /** A long's post that carries its trailer (Instagram and Facebook Reels). */
  trailer?: boolean;
  /** Threads posts a long as its thumbnail, with the link written into the text. */
  youtubeUrl?: string;
  /** A Short's full film on YouTube: every Short post points to it. */
  filmUrl?: string;
  /** Under the social rules: a short caption with no link. */
  rules?: boolean;
};

/**
 * Where a post sends people. Instagram has no caption links, so it says "Link in bio".
 * Facebook and Threads get the link in the text (Buffer's free plan has no first comments);
 * a Facebook link card needs none.
 */
function longLead(channel: BufferChannel, opts: TextOptions): string {
  // Instagram and TikTok captions have no clickable links.
  if (channel === "instagram" || channel === "tiktok") return `${opts.trailer ? "Full film on YouTube." : "New film on YouTube."} Link in bio.`;
  return opts.youtubeUrl ? `${opts.trailer ? "Full film" : "Watch the film"}: ${opts.youtubeUrl}` : "";
}

const same = (a: string, b: string) => words(a).join(" ") === words(b).join(" ");

function stripDisclosures(text: string): string {
  return text
    .split(/\n\s*\n/)
    .map((paragraph) => {
      let cleaned = paragraph;
      while (DISCLOSURE_RE.test(cleaned)) {
        const next = cleaned
          .replace(DISCLOSURE_WRAPPED_RE, "")
          .replace(DISCLOSURE_SEP_BEFORE_RE, "")
          .replace(DISCLOSURE_SEP_AFTER_RE, "")
          .replace(DISCLOSURE_INLINE_RE, "");
        if (next === cleaned) break;
        cleaned = next;
      }
      return cleaned
        .split("\n")
        .map((line) => line.replace(/[ \t]{2,}/g, " ").trim())
        .filter(Boolean)
        .join("\n");
    })
    .filter(Boolean)
    .join("\n\n");
}

export function buildText(video: YouTubeVideo, channel: BufferChannel, kind: "short" | "long", opts: TextOptions = {}): string {
  const facebookVideo = channel === "facebook" && (kind === "short" || Boolean(opts.trailer));
  const rawHook = opts.social?.hook?.trim() ?? "";
  const rawTitle = video.title.trim();
  const rawQuestion = opts.social?.question?.trim() ?? "";
  const hook = facebookVideo ? stripDisclosures(rawHook) : rawHook;
  const title = facebookVideo ? stripDisclosures(rawTitle) : rawTitle;
  const cleanedBody = facebookVideo
    ? stripDisclosures(openingParagraph(stripDisclosures(video.description)))
    : openingParagraph(video.description);
  const cleanedQuestion = facebookVideo ? stripDisclosures(rawQuestion) : rawQuestion;
  if (opts.rules) {
    return rulesCaption({
      hook: hook || title,
      question: facebookVideo ? stripDisclosures(rawQuestion) : rawQuestion,
      disclosure: facebookVideo ? CLIP_DISCLOSURE_LINE : undefined,
      tags: hashtags(video.tags, HASHTAG_LIMIT[channel], [title, hook].join(" ")),
    });
  }
  const first = hook || title;
  const question = cleanedQuestion || DEFAULT_QUESTION;
  let body = cleanedBody;
  // A Short's description often opens with its title: never print the same line twice.
  if (same(body, first) || same(body, question) || (!hook && same(body, title))) body = "";
  const tags = hashtags(video.tags, HASHTAG_LIMIT[channel], [title, hook, cleanedBody].join(" ")).join(" ");
  const lead =
    kind === "long" ? longLead(channel, opts) : opts.filmUrl ? longLead(channel, { trailer: true, youtubeUrl: opts.filmUrl }) : "";
  if (!facebookVideo) {
    return fit({ title: first, body, tail: [question, lead, tags] }, TEXT_LIMIT[channel]);
  }
  // Facebook video posts always emit one canonical AI-voice line after the link (or after
  // the question for standalone Shorts) and before trailing hashtags.
  // Never cut: planBufferMirror refuses any Facebook video caption past TEXT_LIMIT.facebook.
  return [first, body, question, lead, CLIP_DISCLOSURE_LINE, tags].filter(Boolean).join("\n\n");
}

/** Alt text for a long's thumbnail. */
export function thumbAlt(video: YouTubeVideo, social?: SocialCopy): string {
  return social?.alt?.trim() || `Thumbnail for the Orbit With Ben film "${video.title.trim()}"`;
}

/** Every Blob copy an entry holds (older entries hold one URL as a string). */
export function entryMedia(entry: Pick<LedgerEntry, "media"> | undefined): string[] {
  if (!entry?.media) return [];
  return Array.isArray(entry.media) ? entry.media : [entry.media];
}

export function checkPublicUrl(url: string | undefined, what: string): string | null {
  if (!url) return `${what}: no URL given`;
  let parsed: URL;
  try {
    parsed = new URL(url);
  } catch {
    return `${what}: not a URL`;
  }
  if (parsed.protocol !== "https:") return `${what}: must be https`;
  if (/(^|\.)(drive\.google\.com|docs\.google\.com|dropbox\.com|icloud\.com|youtube\.com|youtu\.be)$/i.test(parsed.hostname)) {
    return `${what}: ${parsed.hostname} is a share page, not a direct file. Host it on Vercel Blob (public) or Cloudinary.`;
  }
  if (/[?&](X-Amz-Signature|Signature|Expires|se|sig)=/i.test(parsed.search)) {
    return `${what}: signed URLs expire before the post goes out. Use a permanent public URL.`;
  }
  return null;
}

/** When the video goes public on YouTube, or why it can't be mirrored. */
export function resolveTiming(
  video: YouTubeVideo,
  now: Date,
  allowLate = false,
): Plan["timing"] {
  if (video.privacyStatus === "public") {
    const since = video.publishedAt ? now.getTime() - Date.parse(video.publishedAt) : Infinity;
    if (since > LATE_WINDOW_MS && !allowLate) {
      return { mode: "none", reason: "public for more than a day; this is back catalogue (pass --allow-late after Ben's OK)" };
    }
    return { mode: "shareNow", dueAt: null };
  }
  if (video.privacyStatus === "private" && video.publishAt) {
    const lead = Date.parse(video.publishAt) - now.getTime();
    if (lead < MIN_LEAD_MS) {
      return { mode: "none", reason: "goes public in under 10 minutes; rerun once it is public" };
    }
    return { mode: "customScheduled", dueAt: new Date(video.publishAt).toISOString() };
  }
  return { mode: "none", reason: `YouTube status is ${video.privacyStatus} with no scheduled publish time; nothing to mirror` };
}

/** When one network's post goes out: under the social rules, Facebook follows Instagram and Threads. */
function channelDueAt(dueAt: string, channel: BufferChannel, rules?: boolean): string {
  return rules && channel === "facebook" ? new Date(Date.parse(dueAt) + FACEBOOK_DELAY_MS).toISOString() : dueAt;
}

function createInput(opts: {
  video: YouTubeVideo;
  channel: BufferChannel;
  channelId: string;
  kind: "short" | "long";
  timing: Extract<Plan["timing"], { mode: "customScheduled" | "shareNow" }>;
  mediaUrl?: string;
  thumbUrl?: string;
  trailerUrl?: string;
  social?: SocialCopy;
  youtubeUrl: string;
  /** The long a Short promotes. */
  filmUrl?: string;
  rules?: boolean;
}): Record<string, unknown> {
  const { video, channel, kind, social } = opts;
  // A long's trailer goes out as a Reel on Instagram and Facebook; Threads gets the thumbnail.
  const reel = kind === "short" ? opts.mediaUrl : channel !== "threads" ? opts.trailerUrl : undefined;
  const threadsImage = kind === "long" && channel === "threads" && Boolean(opts.thumbUrl);
  const input: Record<string, unknown> = {
    channelId: opts.channelId,
    schedulingType: "automatic",
    mode: opts.timing.mode,
    text: buildText(video, channel, kind, {
      social,
      trailer: Boolean(reel) && kind === "long",
      youtubeUrl: threadsImage || (kind === "long" && channel === "facebook" && reel) ? opts.youtubeUrl : undefined,
      filmUrl: kind === "short" ? opts.filmUrl : undefined,
      rules: opts.rules,
    }),
  };
  if (opts.timing.mode === "customScheduled") input.dueAt = channelDueAt(opts.timing.dueAt, channel, opts.rules);

  if (reel) {
    const coverMs = social?.coverMs ?? DEFAULT_COVER_MS;
    const cover = channel === "instagram" || channel === "tiktok";
    const reelTitle = video.title.trim() || social?.hook?.trim();
    const videoMeta = cover
      ? { thumbnailOffset: coverMs }
      : channel === "facebook" && reelTitle
        ? { title: reelTitle }
        : undefined;
    input.assets = [{ video: { url: reel, ...(videoMeta ? { metadata: videoMeta } : {}) } }];
    if (channel === "instagram") {
      input.metadata = { instagram: { type: "reel", shouldShareToFeed: true, isAiGenerated: video.containsSyntheticMedia } };
    } else if (channel === "tiktok") {
      input.metadata = { tiktok: { isAiGenerated: video.containsSyntheticMedia } };
    } else if (channel === "facebook") {
      // No first comment: Buffer's free plan rejects it. The film link is in the text.
      // FacebookPostMetadataInput has no title field; the Reel title goes on assets[0].video.metadata.title.
      input.metadata = { facebook: { type: "reel", ...(isMetaId(opts.channelId) ? { isAiGenerated: true } : {}) } };
    }
    return input;
  }

  // A long with no trailer: the thumbnail on Instagram and Threads, a link card on Facebook.
  const image = () => [{ image: { url: opts.thumbUrl, metadata: { altText: thumbAlt(video, social) } } }];
  if (channel === "instagram") {
    input.assets = image();
    input.metadata = { instagram: { type: "post", shouldShareToFeed: true, isAiGenerated: video.containsSyntheticMedia } };
  } else if (channel === "facebook") {
    input.assets = [];
    input.metadata = { facebook: { type: "post", linkAttachment: { url: opts.youtubeUrl } } };
  } else if (threadsImage) {
    input.assets = image();
  } else {
    input.assets = [];
    input.metadata = { threads: { linkAttachment: { url: opts.youtubeUrl } } };
  }
  return input;
}

export function planBufferMirror(opts: PlanOptions): Plan {
  const { video, ledger, channelIds, now } = opts;
  const kind = isShort(video, opts.kind) ? "short" : "long";
  const youtubeUrl = kind === "short" ? `https://youtube.com/shorts/${video.id}` : `https://youtu.be/${video.id}`;
  const timing = resolveTiming(video, now, opts.allowLate);
  const errors: string[] = [];
  const warnings: string[] = [];
  const actions: PlanAction[] = [];
  const entry = ledger.videos[video.id];
  const channels = opts.channels ?? BUFFER_CHANNELS;

  if (opts.shortsOnly && kind === "long") {
    errors.push("this channel mirrors Shorts only; long films are never cross-posted");
    return { videoId: video.id, kind, title: video.title, youtubeUrl, timing, actions, errors, warnings };
  }

  if (timing.mode === "none") {
    // Already mirrored: only keep Buffer in step (moved time, or no longer going public).
    if (entry) {
      actions.push(...reconcileEntry(video.id, entry, video, now, Boolean(opts.rules)));
      warnings.push(timing.reason);
    } else {
      errors.push(timing.reason);
    }
    return { videoId: video.id, kind, title: video.title, youtubeUrl, timing, actions, errors, warnings };
  }

  // Media and the long-first rule only matter when something new is being posted.
  // A Reel Meta holds can't be moved in place: a new time takes it down and sends it again.
  const moves = (c: BufferChannel) =>
    isMetaId(entry?.channels[c]?.postId) && timing.mode === "customScheduled" && entry?.dueAt !== timing.dueAt;
  const needsCreate = channels.some((c) => !entry?.channels[c] || moves(c));
  // The manifest template's placeholders must never reach a post.
  for (const [field, value] of Object.entries(opts.social ?? {})) {
    if (needsCreate && typeof value === "string" && /\bREPLACE\b/.test(value)) errors.push(`social.${field} is still the template placeholder`);
  }
  if (needsCreate) {
    if (!hashtags(video.tags, 1).length) errors.push("No usable video tags: restore the package tags before creating Buffer posts");
    if (!opts.social?.hook?.trim()) warnings.push("no social hook: the posts open with the YouTube title (set social.hook)");
    if (opts.rules) {
      if (!opts.social?.hook?.trim()) errors.push("no social hook: the first line must be a written hook, not the title (set social.hook)");
      const film = kind === "long" ? video.id : opts.parentLong?.id ?? video.id;
      const at = timing.mode === "customScheduled" ? Date.parse(timing.dueAt) : now.getTime();
      const subject: SocialSubject = { film, title: video.title, hook: opts.social?.hook };
      const creating = channels.filter((c) => !entry?.channels[c]);
      const others = Object.entries(ledger.videos)
        .filter(([id, e]) => id !== video.id && creating.some((c) => e.channels[c]))
        .map(([id, e]) => {
          const known = opts.rules!(id);
          const posted = Object.values(e.channels).map((c) => c!.recordedAt).sort().at(-1) ?? "";
          return { videoId: id, at: e.dueAt ?? posted, film: e.clip?.long ?? known.film ?? id, title: e.title, hook: known.hook };
        });
      errors.push(...repeatProblems(subject, at, others).map((p) => HELD + p));
    }
    if (!opts.social?.question?.trim()) warnings.push(`no social question: ${opts.rules ? "the caption has none" : "the posts use the default question"} (set social.question)`);
    if (kind === "long" && !opts.trailerUrl) warnings.push("no trailer: Instagram and Facebook get the thumbnail and link card, not a Reel (add Trailer/*.mp4)");
  }
  if (kind === "short" && needsCreate) {
    const mediaErr = checkPublicUrl(opts.mediaUrl, "--media-url");
    if (mediaErr) errors.push(mediaErr);
    if (!opts.standalone) {
      if (!opts.parentLong) {
        errors.push("A Short needs --long <youtube id> (or --standalone for a Short with no long)");
      } else {
        const longAt = opts.parentLong.goesPublicAt ? Date.parse(opts.parentLong.goesPublicAt) : NaN;
        const shortAt = timing.mode === "customScheduled" ? Date.parse(timing.dueAt) : now.getTime();
        if (Number.isNaN(longAt)) {
          errors.push(`Long ${opts.parentLong.id} is not public or scheduled; a Short never goes out before its long`);
        } else if (shortAt < longAt) {
          errors.push(`Short goes public before its long ${opts.parentLong.id}; move the Short on YouTube first`);
        }
      }
    }
  } else if (kind === "long" && needsCreate) {
    if (opts.trailerUrl) {
      const trailerErr = checkPublicUrl(opts.trailerUrl, "--trailer-url");
      if (trailerErr) errors.push(trailerErr);
    }
    const thumbErr = checkPublicUrl(opts.thumbUrl, "--thumb-url");
    if (thumbErr) {
      if (!opts.trailerUrl && !entry?.channels.instagram) warnings.push(`${thumbErr}; Instagram is skipped for this long`);
      if (!entry?.channels.threads) warnings.push(`${thumbErr}; Threads gets a link card instead of the thumbnail`);
    }
  }

  for (const channel of channels) {
    const rec = entry?.channels[channel];
    if (rec && !moves(channel)) {
      if (timing.mode === "customScheduled" && entry?.dueAt !== timing.dueAt) {
        actions.push({ action: "edit_post", channel, input: { postId: rec.postId, mode: "customScheduled", dueAt: channelDueAt(timing.dueAt, channel, Boolean(opts.rules)) } });
      } else {
        actions.push({ action: "skip", channel, reason: "already in Buffer for this video" });
      }
      continue;
    }
    const reel = channel === "facebook" && (kind === "short" || Boolean(opts.trailerUrl));
    const channelId = (reel ? opts.facebookReels : undefined) ?? channelIds[channel];
    if (!channelId) {
      errors.push(`No Buffer channel id for ${channel} in social/BUFFER_CHANNELS.json`);
      continue;
    }
    const thumbUrl = checkPublicUrl(opts.thumbUrl, "--thumb-url") ? undefined : opts.thumbUrl;
    if (kind === "long" && channel === "tiktok") {
      actions.push({ action: "skip", channel, reason: "TikTok takes Shorts only" });
      continue;
    }
    if (kind === "long" && channel === "instagram" && !opts.trailerUrl && !thumbUrl) {
      actions.push({ action: "skip", channel, reason: "no public thumbnail or trailer URL" });
      continue;
    }
    const input = createInput({
      video,
      channel,
      channelId,
      kind,
      timing,
      mediaUrl: opts.mediaUrl,
      thumbUrl,
      trailerUrl: kind === "long" ? opts.trailerUrl : undefined,
      social: opts.social,
      youtubeUrl,
      filmUrl: kind === "short" && opts.parentLong && !opts.standalone ? `https://youtu.be/${opts.parentLong.id}` : undefined,
      rules: Boolean(opts.rules),
    });
    const text = typeof input.text === "string" ? input.text : "";
    if (opts.rules) errors.push(...captionRuleProblems(text).map((p) => `${channel}: ${p}`));
    if (channel === "facebook" && (kind === "short" || Boolean(opts.trailerUrl)) && text.length > TEXT_LIMIT.facebook) {
      errors.push(`facebook: the caption is ${text.length} characters; facebook takes ${TEXT_LIMIT.facebook}`);
      continue;
    }
    if (rec) actions.push({ action: "delete_post", channel, input: { postId: rec.postId }, remake: true });
    actions.push({
      action: "create_post",
      channel,
      input,
    });
  }

  if (errors.length) {
    // Never hand over a half-valid plan.
    return { videoId: video.id, kind, title: video.title, youtubeUrl, timing, actions: [], errors, warnings };
  }
  const film = kind === "long" ? video.id : opts.standalone ? null : opts.parentLong?.id;
  const firstComment = opts.rules && film && actions.some((a) => a.action === "create_post") ? { firstComment: `Full film: https://youtu.be/${film}` } : {};
  return { videoId: video.id, kind, title: video.title, youtubeUrl, timing, actions: takeDownsFirst(actions), errors, warnings, ...firstComment, ...(opts.rules ? { rules: true as const } : {}) };
}

export type ClipDisclosure = { isAiGenerated: boolean; decision: string };

export type ClipOptions = {
  /** Explicit decision about this exact clip, independent of its parent. */
  disclosure: ClipDisclosure;
  expectedChannelId: string;
  /** clipId() of the mp4. */
  id: string;
  mediaUrl?: string;
  caption: ClipCaption;
  /** The --at value: ISO with a timezone. */
  at: string;
  long: YouTubeVideo;
  channelIds: ChannelIds;
  channels: readonly BufferChannel[];
  /** `meta:<Page id>`: Facebook clips go to Meta, with its AI label. Absent: they are held. */
  facebookReels?: string;
  ledger: Ledger;
  now: Date;
};

/** A clip's record id: the same file always gets the same one, so it is never posted twice. 11 characters, like a YouTube id. */
export function clipId(sha256: string): string {
  return `c${sha256.slice(0, 10)}`;
}

/** One caption for every network, or approved wording for each. */
export type ClipCaption = string | { facebook: string; instagram: string };

/** A --caption-file's contents: plain text, or JSON holding exactly `facebook` and `instagram`. */
export function parseClipCaption(raw: string): ClipCaption {
  if (!raw.trim().startsWith("{")) return raw;
  let data: unknown;
  try {
    data = JSON.parse(raw);
  } catch {
    throw new Error("the caption file starts like JSON but doesn't parse");
  }
  const fields = Object.entries(data as Record<string, unknown>);
  const ok = fields.length === 2 && fields.every(([k, v]) => (k === "facebook" || k === "instagram") && typeof v === "string" && v.trim());
  if (!ok) throw new Error('a caption JSON needs exactly two texts: {"facebook": "…", "instagram": "…"}');
  return data as ClipCaption;
}

/** Fewest and most hashtags on a Field Order History post. */
export const CLIP_HASHTAGS = { instagram: [3, 5], facebook: [1, 3] } as const;
export type ClipChannel = keyof typeof CLIP_HASHTAGS;

const captionFor = (caption: ClipCaption, channel: ClipChannel) => (typeof caption === "string" ? caption : caption[channel]).trim();
/** Hashtags in a text. "#1" is a number, and a URL's fragment is not a hashtag. */
const tagsIn = (text: string): string[] => text.replace(URL_RE, "").match(/#[\p{N}_]*\p{L}[\p{L}\p{N}_]*/gu) ?? [];
/** Other spellings of #WW2 and #WorldWar2: never worth one of five places. */
const SAME_WAR = new Set(["#ww2", "#wwii", "#worldwar2", "#worldwarii", "#worldwartwo", "#secondworldwar"]);

/** Defaults always include #WW2 and #WorldWar2, then film tags; Instagram gets a third tag even without film tags. */
export function clipHashtags(long: YouTubeVideo, channel: ClipChannel, context = ""): string[] {
  const film = hashtags(long.tags, 50, [long.title, context].join(" ")).filter((h) => !SAME_WAR.has(h.toLowerCase()) && h.toLowerCase() !== "#militaryhistory");
  const all = ["#WW2", "#WorldWar2", ...film, ...(channel === "instagram" ? ["#MilitaryHistory"] : [])];
  return all.slice(0, CLIP_HASHTAGS[channel][1]);
}

/** A line whose only job is the link: the URL alone, or a short lead ending in a colon before it. */
const LINK_LINE = /^(?:[^:\n]{1,80}:\s*)?https?:\/\/\S+$/i;

/**
 * The post's text on one network. Wording is kept as written. Added only when missing: the way to the film (Facebook
 * the clickable link; Instagram, where caption links don't click, the link in bio, in place of any link line), the
 * AI-voice line on a clip, and hashtags. Trailing hashtags stay last.
 */
export function clipText(caption: ClipCaption, channel: ClipChannel, long: YouTubeVideo, opts: { disclosure?: boolean } = {}): string {
  const link = `https://youtu.be/${long.id}`;
  const minutes = Math.round(long.durationSeconds / 60);
  let text = captionFor(caption, channel);
  const given = tagsIn(text);
  let pointed: boolean;
  let lead: string;
  if (channel === "instagram") {
    lead = `Full ${minutes}-minute film: link in bio (Field Order History on YouTube).`;
    text = text.split("\n").map((l) => (LINK_LINE.test(l.trim()) && l.includes(long.id) ? lead : l)).join("\n");
    pointed = /link in bio/i.test(text);
  } else {
    lead = `Full ${minutes}-minute film on YouTube: ${link}`;
    pointed = [...text.matchAll(YOUTUBE_LINK)].some((m) => m[1] === long.id);
  }
  const body = text.split(/\n\s*\n/).filter((p) => p.trim());
  const tail: string[] = [];
  const onlyTags = (p: string) => /^#\S+(\s+#\S+)*$/.test(p.trim());
  while (body.length && onlyTags(body[body.length - 1])) tail.unshift(body.pop()!.trim());
  // Keep the disclosure after the link, as the playbook's example has it.
  const ownLine = body.length && /^narrated with an ai version of my voice\.?$/i.test(body[body.length - 1].trim()) ? body.pop()!.trim() : "";
  if (!pointed) body.push(lead);
  if (ownLine) body.push(ownLine);
  else if (opts.disclosure !== false && !/narrated with an ai version of my voice/i.test(body.join("\n"))) body.push(CLIP_DISCLOSURE_LINE);
  if (!given.length) tail.push(clipHashtags(long, channel, body.join(" ")).join(" "));
  return [...body, ...tail].join("\n\n");
}

/** What is wrong with one network's caption and final text, and what is only worth a warning. */
function captionProblems(caption: ClipCaption, channel: ClipChannel, text: string, long: YouTubeVideo): { errors: string[]; warnings: string[] } {
  const errors: string[] = [];
  const warnings: string[] = [];
  const raw = captionFor(caption, channel);
  if (!raw) errors.push("the caption file is empty");
  if (/\bREPLACE\b/.test(raw)) errors.push("the caption still holds the template placeholder");
  if ([...raw.matchAll(YOUTUBE_LINK)].some((m) => m[1] !== long.id)) errors.push(`the caption links to a video that is not --long ${long.id}`);
  const minutes = Math.round(long.durationSeconds / 60);
  for (const m of text.matchAll(/\bfull (\d+)[- ]minute film/gi)) {
    if (Number(m[1]) !== minutes) errors.push(`the caption says ${m[1]} minutes; the film is ${minutes}`);
  }
  if (channel === "instagram" && /https?:\/\/|youtu\.be\/|youtube\.com\//i.test(text)) {
    errors.push("instagram links don't click: put the link on its own line, or use a caption JSON with an instagram text");
  }
  if (channel === "facebook" && /link in bio/i.test(text)) errors.push("facebook has the clickable link, not a link in bio: use a caption JSON");
  // The caption is approved wording: refuse one that doesn't fit, never cut it.
  if (text.length > TEXT_LIMIT[channel]) errors.push(`the caption is ${text.length} characters; ${channel} takes ${TEXT_LIMIT[channel]}`);
  const [least, most] = CLIP_HASHTAGS[channel];
  const tags = tagsIn(text);
  if (tags.length > most) errors.push(`the caption has ${tags.length} hashtags; ${channel} takes ${most} (a caption JSON can give each network its own)`);
  if (tags.length < least) errors.push(`${channel}: ${tags.length} hashtags, the playbook requires ${least}-${most}`);
  if (tags.length && tags[0].toLowerCase() !== "#ww2") errors.push(`${channel}: the hashtags must start with #WW2`);
  if (!tags.some((t) => ["#worldwar2", "#militaryhistory"].includes(t.toLowerCase()))) errors.push(`${channel}: include #WorldWar2 or #MilitaryHistory alongside #WW2`);
  if (!text.replace(URL_RE, "").includes("?")) warnings.push(`${channel}: no question to start comments`);
  return { errors, warnings };
}

/** The gates every post about a long shares: the --at time, who owns the long, and that it is public. */
function longGates(o: { at: string; now: Date; long: YouTubeVideo; expectedChannelId: string; what: string }): { errors: string[]; dueAt: string } {
  const { long, what } = o;
  const errors: string[] = [];
  if (!o.expectedChannelId || !long.channelId || long.channelId !== o.expectedChannelId) {
    errors.push(`Long ${long.id} has foreign or missing channel ownership`);
  }
  const at = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})$/.test(o.at) ? Date.parse(o.at) : NaN;
  if (Number.isNaN(at)) errors.push("--at must be an ISO time with a timezone, e.g. 2026-12-05T18:00:00Z");
  else if (at - o.now.getTime() < MIN_LEAD_MS) errors.push("--at must be at least 10 minutes away");
  if (isShort(long)) errors.push(`${long.id} is not a long film`);
  if (long.privacyStatus !== "public") errors.push(`Long ${long.id} must be public before scheduling a ${what}`);
  if (long.publishedAt && at < Date.parse(long.publishedAt)) errors.push(`the ${what} would go out before its long ${long.id} is public`);
  return { errors, dueAt: Number.isNaN(at) ? "" : new Date(at).toISOString() };
}

function entryDisclosureChanged(previous: ClipDisclosure | undefined, next: ClipDisclosure | undefined): boolean {
  return Boolean(previous && previous.isAiGenerated !== next?.isAiGenerated);
}

/** Plan a social clip that is not on YouTube (J4416). Scheduled only, and never before its long is public. */
export function planClipPost(opts: ClipOptions): Plan {
  const { id, long, ledger, now } = opts;
  const errors: string[] = [];
  const actions: PlanAction[] = [];
  const clip = { long: long.id, disclosure: opts.disclosure };
  if (typeof opts.disclosure?.isAiGenerated !== "boolean" || typeof opts.disclosure?.decision !== "string" || !opts.disclosure.decision.trim()) {
    errors.push("a recorded clip disclosure decision with isAiGenerated true/false and a decision reference is required");
  }
  // Every Field Order History clip has the cloned voice, so every one carries the AI label (SOCIAL_PLAYBOOK.md).
  if (opts.disclosure?.isAiGenerated === false) errors.push("isAiGenerated must be true: every clip is narrated with an AI version of Ben's voice");
  const gates = longGates({ at: opts.at, now, long, expectedChannelId: opts.expectedChannelId, what: "clip" });
  errors.push(...gates.errors);
  const { dueAt } = gates;
  if (entryDisclosureChanged(ledger.videos[id]?.clip?.disclosure, opts.disclosure)) {
    errors.push("this clip already has a different disclosure decision in Buffer");
  }
  const entry = ledger.videos[id];
  const texts = new Map<BufferChannel, string>();
  const warnings: string[] = [];
  for (const c of opts.channels) {
    if (c !== "instagram" && c !== "facebook") {
      errors.push(`clips go to Instagram and Facebook only, not ${c}`);
      continue;
    }
    const text = clipText(opts.caption, c, long);
    const problems = captionProblems(opts.caption, c, text, long);
    texts.set(c, text);
    errors.push(...problems.errors.filter((e) => !errors.includes(e)));
    warnings.push(...problems.warnings);
  }
  const title = captionFor(opts.caption, "facebook").split("\n")[0].slice(0, 100);

  const mediaErr = checkPublicUrl(opts.mediaUrl, "--media");
  if (mediaErr) errors.push(mediaErr);
  if (entry && !entry.clip) errors.push(`${id} is already recorded as a YouTube upload`);
  if (entry && entry.clip?.long !== long.id && entry.clip) errors.push(`this clip is already recorded for long ${entry.clip.long}`);
  // Once its first posts are out, a clip's missing network (a Facebook Reel that had been held) may have its own time.
  const firstOut = Boolean(entry?.dueAt && Date.parse(entry.dueAt) <= now.getTime());
  if (entry && entry.dueAt !== dueAt && !firstOut && opts.channels.some((c) => entry.channels[c])) {
    errors.push(`this clip is already in Buffer for ${entry.dueAt}; use that --at to add a missing network, or move the posts first`);
  }

  for (const channel of opts.channels) {
    if (channel === "facebook" && !opts.facebookReels) {
      actions.push({ action: "skip", channel, reason: "Capability hold: Buffer Facebook cannot set the required Meta AI info label; caption disclosure alone is insufficient" });
      continue;
    }
    if (entry?.channels[channel]) {
      actions.push({ action: "skip", channel, reason: "already in Buffer for this clip" });
      continue;
    }
    const channelId = channel === "facebook" ? opts.facebookReels : opts.channelIds[channel];
    if (!channelId) {
      errors.push(`No Buffer channel id for ${channel} in BUFFER_CHANNELS.json`);
      continue;
    }
    const video: Record<string, unknown> = { url: opts.mediaUrl };
    if (channel === "instagram") video.metadata = { thumbnailOffset: DEFAULT_COVER_MS };
    actions.push({
      action: "create_post",
      channel,
      input: {
        channelId,
        schedulingType: "automatic",
        mode: "customScheduled",
        dueAt,
        text: texts.get(channel),
        assets: [{ video }],
        metadata:
          channel === "facebook"
            ? { facebook: { type: "reel", isAiGenerated: true } }
            : { instagram: { type: "reel", shouldShareToFeed: true, isAiGenerated: opts.disclosure?.isAiGenerated } },
      },
    });
  }
  const timing: Plan["timing"] = dueAt ? { mode: "customScheduled", dueAt } : { mode: "none", reason: "no valid --at" };
  return { videoId: id, kind: "short", title, youtubeUrl: "", timing, actions: errors.length ? [] : actions, errors, warnings, clip };
}

export type LinkPostOptions = Omit<ClipOptions, "disclosure" | "id" | "mediaUrl" | "caption" | "channels" | "facebookReels"> & { caption: string };

/** A link post's record id: one per long, and longer than any YouTube or clip id, so it can't meet one. */
export function linkPostId(longId: string): string {
  return `link-${longId}`;
}

/** Plan a long's Facebook link post for launch day (J4455): Facebook shows the film's thumbnail card. Same gates as a clip. */
export function planLinkPost(opts: LinkPostOptions): Plan {
  const { long, ledger, now } = opts;
  const id = linkPostId(long.id);
  const youtubeUrl = `https://youtu.be/${long.id}`;
  const gates = longGates({ at: opts.at, now, long, expectedChannelId: opts.expectedChannelId, what: "link post" });
  const { errors, dueAt } = gates;
  const text = clipText(opts.caption, "facebook", long, { disclosure: false });
  const { errors: bad, warnings } = captionProblems(opts.caption, "facebook", text, long);
  errors.push(...bad);
  if (dueAt && long.publishedAt && Date.parse(dueAt) - Date.parse(long.publishedAt) > LATE_WINDOW_MS) {
    warnings.push("a link post is for launch day, about 1 hour after the long goes public; this is more than a day later");
  }
  const actions: PlanAction[] = [];
  const entry = ledger.videos[id];
  const channelId = opts.channelIds.facebook;
  if (entry?.channels.facebook) {
    if (entry.dueAt !== dueAt) errors.push(`this long's link post is already in Buffer for ${entry.dueAt}`);
    actions.push({ action: "skip", channel: "facebook", reason: "this long's link post is already in Buffer" });
  } else if (!channelId) {
    errors.push("No Buffer channel id for facebook in BUFFER_CHANNELS.json");
  } else {
    actions.push({
      action: "create_post",
      channel: "facebook",
      input: {
        channelId,
        schedulingType: "automatic",
        mode: "customScheduled",
        dueAt,
        text,
        assets: [],
        metadata: { facebook: { type: "post", linkAttachment: { url: youtubeUrl } } },
      },
    });
  }
  const timing: Plan["timing"] = dueAt ? { mode: "customScheduled", dueAt } : { mode: "none", reason: "no valid --at" };
  // `clip` ties it to its long, so the daily check takes it down if the long stops being public.
  return { videoId: id, kind: "long", title: opts.caption.trim().split("\n")[0].slice(0, 100), youtubeUrl, timing, actions: errors.length ? [] : actions, errors, warnings, clip: { long: long.id } };
}

/** Record what Buffer returned, so the same video is never posted twice. */
export function recordPost(
  ledger: Ledger,
  plan: Pick<Plan, "videoId" | "kind" | "title" | "timing" | "clip" | "rules">,
  channel: BufferChannel,
  postId: string | null,
  now: Date,
  remake = false,
): Ledger {
  const prev = ledger.videos[plan.videoId];
  // A Reel taken down to be sent again keeps the old time here until another post has really moved.
  // A clip's later network keeps its own time, so the posts already out keep theirs.
  const own = Boolean(prev?.clip && plan.clip && prev.dueAt && plan.timing.mode === "customScheduled" && prev.dueAt !== plan.timing.dueAt && Date.parse(prev.dueAt) <= now.getTime());
  const dueAt = plan.timing.mode === "customScheduled" && !own && !(remake && !postId) ? plan.timing.dueAt : prev?.dueAt ?? null;
  const channels = { ...(prev?.channels ?? {}) };
  if (postId) channels[channel] = { postId, recordedAt: now.toISOString(), ...(own && plan.timing.mode === "customScheduled" ? { dueAt: plan.timing.dueAt } : {}) };
  else delete channels[channel];
  const waiting = [...new Set([...(prev?.remake ?? []).filter((c) => c !== channel), ...(!postId && remake ? [channel] : [])])];
  const videos = { ...ledger.videos };
  if (Object.keys(channels).length === 0) {
    delete videos[plan.videoId];
  } else {
    videos[plan.videoId] = {
      kind: plan.kind,
      title: plan.title,
      dueAt,
      mode: plan.timing.mode === "shareNow" ? "shareNow" : prev?.mode ?? "customScheduled",
      channels,
      ...(waiting.length ? { remake: waiting } : {}),
      ...(plan.rules || prev?.rules ? { rules: true as const } : {}),
      ...(prev?.media ? { media: prev.media } : {}),
      ...(plan.clip ?? prev?.clip ? { clip: plan.clip ?? prev?.clip } : {}),
    };
  }
  return { ...ledger, videos };
}

/** Remember the Blob copies behind a mirrored video (an empty list forgets them). One stays a string. */
export function setEntryMedia(ledger: Ledger, videoId: string, urls: string[]): Ledger {
  const prev = ledger.videos[videoId];
  if (!prev) return ledger;
  const next: LedgerEntry = { ...prev };
  const unique = [...new Set(urls)];
  if (unique.length === 1) next.media = unique[0];
  else if (unique.length) next.media = unique;
  else delete next.media;
  return { ...ledger, videos: { ...ledger.videos, [videoId]: next } };
}

/** Keep a Blob copy while any post may still need it; 14 days after go-public it goes regardless. */
export const MEDIA_MAX_AGE_MS = 14 * 24 * 60 * 60 * 1000;

/** A moved Reel comes down before anything else, so a failed take-down stops the plan with the old time still recorded. */
function takeDownsFirst(actions: PlanAction[]): PlanAction[] {
  const isTakeDown = (a: PlanAction) => a.action === "delete_post" && Boolean(a.remake);
  return [...actions.filter(isTakeDown), ...actions.filter((a) => !isTakeDown(a))];
}

/**
 * Keep Buffer in step with YouTube after the fact: a moved publish time moves the
 * Buffer posts, and a video that no longer goes public takes them down.
 */
export function reconcileEntry(videoId: string, entry: LedgerEntry, video: YouTubeVideo | null, now: Date, rules = false): PlanAction[] {
  const isOut = (dueAt: string | null) => entry.mode === "shareNow" || (dueAt !== null && Date.parse(dueAt) <= now.getTime());
  const recorded = ALL_BUFFER_CHANNELS.filter((c) => entry.channels[c] && !isOut(entry.channels[c]!.dueAt ?? entry.dueAt));
  if (!recorded.length) return [];
  if (entry.clip) {
    if (video && video.id !== entry.clip.long) throw new Error(`reconcile: ${video.id} is not parent ${entry.clip.long}`);
    // Withdraw pending clips if their parent ceases to be public, even if it has a new schedule.
    if (video?.privacyStatus === "public") return [];
    return recorded.map((channel) => ({ action: "delete_post", channel, input: { postId: entry.channels[channel]!.postId } }));
  }
  if (video && video.id !== videoId) throw new Error(`reconcile: ${video.id} is not ${videoId}`);
  if (video?.privacyStatus === "public") return [];
  if (video?.privacyStatus === "private" && video.publishAt) {
    const dueAt = new Date(video.publishAt).toISOString();
    if (dueAt === entry.dueAt || Date.parse(dueAt) <= now.getTime()) return [];
    const actions = recorded.map((channel): PlanAction => {
      const { postId } = entry.channels[channel]!;
      return isMetaId(postId)
        ? { action: "delete_post", channel, input: { postId }, remake: true }
        : { action: "edit_post", channel, input: { postId, mode: "customScheduled", dueAt: channelDueAt(dueAt, channel, rules) } };
    });
    return takeDownsFirst(actions);
  }
  // Gone, or no longer scheduled to go public: take the Buffer posts down.
  return recorded.map((channel) => ({ action: "delete_post", channel, input: { postId: entry.channels[channel]!.postId } }));
}
