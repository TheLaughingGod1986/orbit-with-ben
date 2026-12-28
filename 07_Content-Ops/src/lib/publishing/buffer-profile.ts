/**
 * The three YouTube channels the Buffer mirror serves (J0817, Ben 21 Oct 2026: "can we look at why buffer for hos and
 * owb is not working"). Each profile has its own Buffer organisation, key, networks, YouTube login and records, so
 * an Orbit post can never reach History of Science or the reverse.
 *
 * - owb: Orbit With Ben. Instagram, Facebook, Threads; Shorts and longs. Records in social/.
 * - hos: History of Science (HOS AGENTS.md "Social posting", 5 Oct 2026). Shorts only; Instagram, Facebook and
 *   TikTok (no Threads); its own Buffer org and BUFFER_HOS_API_KEY; the read-only HOS YouTube login the channel
 *   tracker already uses. Records in social/hos/, media under social/hos/ on R2.
 * - ww2: Field Order History (J4416, 2 Dec 2026). Facebook and Instagram only; its own Buffer account and
 *   BUFFER_WW2_API_KEY. Its org and channel ids come from social/ww2/BUFFER_CHANNELS.json, which
 *   `buffer-mirror.ts link --channel ww2` writes from Buffer. `post` sends clips that are not on YouTube and
 *   `link-post` a long's Facebook link post (J4455). Until that
 *   file's firstClipWatch names Ben's pass of the first clip, it plans only.
 *
 * Ids are not secret. Keys stay in 07_Content-Ops/.env.
 */
import path from "path";
import { META_PREFIX, isMetaId, type BufferChannel } from "@/lib/publishing/buffer-mirror";

export type ProfileId = "owb" | "hos" | "ww2";

export type BufferProfile = {
  id: ProfileId;
  name: string;
  /** The Buffer organisation every channel must belong to ("" for a `linked` profile until its file is read). */
  organizationId: string;
  /** The Buffer channel ids this profile may post to, by network. The guard refuses any other id. */
  channelIds: Partial<Record<BufferChannel, string>>;
  networks: readonly BufferChannel[];
  shortsOnly: boolean;
  /** .env name of the Buffer key. */
  keyEnv: string;
  /** .env names of the Facebook Page's token and id for Meta Reels (J4564), and the Page's exact name. */
  meta: { tokenEnv: string; pageIdEnv: string; pageName: string };
  /** `meta:<Page id>` once both are set (withMetaPage): Facebook video posts go there instead of Buffer. */
  facebookReels?: string;
  /** .env name of the YouTube refresh token, and the channel it must belong to (null: not checked). */
  youtubeTokenEnv: string;
  youtubeChannelId: string | null;
  /** Repo-relative folder holding BUFFER_CHANNELS.json, BUFFER_POSTS.json, UPLOADS.json and buffer-plans/. */
  socialDir: string;
  /** Hosted media path prefix. Each profile only lists, adopts and sweeps its own. */
  mediaPrefix: string;
  /** Org and channel ids are read from BUFFER_CHANNELS.json (written by `link`), which must use these names. */
  linked?: { names: Partial<Record<BufferChannel, string>> };
  /** May post clips that are not on YouTube (`post`). */
  clips?: boolean;
  /** Plan only until BUFFER_CHANNELS.json firstClipWatch records Ben's pass of the first clip. */
  firstClipGate?: boolean;
  /** Under Ben's distribution rules of 28 Dec 2026 (social-rules.ts). */
  socialRules?: boolean;
  /** Look for uploads in 02_Video-Projects records too (Orbit's own films only). */
  scanProjects: boolean;
};

const SOCIAL = "00_Brand/Channel-Setup/social";

export const PROFILES: Record<ProfileId, BufferProfile> = {
  owb: {
    id: "owb",
    name: "Orbit With Ben",
    organizationId: "6ab9206ad1f589b389040174",
    channelIds: { instagram: "6ab920b2ea19ca0bde03abff", facebook: "6ab92149ea19ca0bde03af77", threads: "6ab92127ea19ca0bde03aead" },
    networks: ["instagram", "facebook", "threads"],
    shortsOnly: false,
    keyEnv: "BUFFER_API_KEY",
    meta: { tokenEnv: "META_PAGE_TOKEN_OWB", pageIdEnv: "META_PAGE_ID_OWB", pageName: "Orbit with Ben" },
    youtubeTokenEnv: "YOUTUBE_REFRESH_TOKEN",
    youtubeChannelId: null,
    socialDir: SOCIAL,
    mediaPrefix: "social/",
    socialRules: true,
    scanProjects: true,
  },
  hos: {
    id: "hos",
    name: "History of Science",
    organizationId: "6431f03385378b838b780157",
    channelIds: { instagram: "6ac36d3c6a5c39ccb61d3b5f", facebook: "6ac369f16a5c39ccb61d223b", tiktok: "6ac381bc6a5c39ccb61dd8aa" },
    networks: ["instagram", "facebook", "tiktok"],
    shortsOnly: true,
    keyEnv: "BUFFER_HOS_API_KEY",
    meta: { tokenEnv: "META_PAGE_TOKEN_HOS", pageIdEnv: "META_PAGE_ID_HOS", pageName: "History of Science" },
    youtubeTokenEnv: "YT_ANALYTICS_REFRESH_TOKEN_HOS",
    youtubeChannelId: "UCXp7HkBIl1LgaznXuZHJyRg",
    socialDir: `${SOCIAL}/hos`,
    mediaPrefix: "social/hos/",
    socialRules: true,
    scanProjects: false,
  },
  ww2: {
    id: "ww2",
    name: "Field Order History",
    organizationId: "",
    channelIds: {},
    networks: ["instagram", "facebook"],
    shortsOnly: true,
    keyEnv: "BUFFER_WW2_API_KEY",
    meta: { tokenEnv: "META_PAGE_TOKEN_WW2", pageIdEnv: "META_PAGE_ID_WW2", pageName: "Field Order History" },
    youtubeTokenEnv: "YT_ANALYTICS_REFRESH_TOKEN_WW2",
    youtubeChannelId: "UCu94mInMFosxu3W0H6jlI6Q",
    socialDir: `${SOCIAL}/ww2`,
    mediaPrefix: "social/ww2/",
    linked: { names: { instagram: "fieldorderhistory", facebook: "Field Order History" } },
    clips: true,
    firstClipGate: true,
    scanProjects: false,
  },
};

export function getProfile(id: string | undefined): BufferProfile {
  const key = (id ?? "owb").toLowerCase();
  if (!(key in PROFILES)) throw new Error(`unknown channel ${id}: use owb, hos or ww2`);
  return PROFILES[key as ProfileId];
}

export function profileFiles(profile: BufferProfile, repoRoot: string) {
  const dir = path.join(repoRoot, profile.socialDir);
  return {
    dir,
    channels: path.join(dir, "BUFFER_CHANNELS.json"),
    ledger: path.join(dir, "BUFFER_POSTS.json"),
    uploads: path.join(dir, "UPLOADS.json"),
    plans: path.join(dir, "buffer-plans"),
    socialOnly: path.join(dir, "SOCIAL_ONLY.json"),
  };
}

/**
 * Why a post to this Buffer channel id is refused, or null when it is one of the profile's own.
 * An id that belongs to another profile is named, so a crossed wire is obvious in the log.
 */
export function refuseChannel(profile: BufferProfile, channelId: unknown): string | null {
  const id = typeof channelId === "string" ? channelId : "";
  if (isMetaId(id)) return id === profile.facebookReels ? null : `Refusing a ${profile.name} Reel to ${id}: not its own Facebook Page`;
  if (Object.values(profile.channelIds).includes(id)) return null;
  const other = Object.values(PROFILES).find((p) => p.id !== profile.id && Object.values(p.channelIds).includes(id));
  return other
    ? `Refusing a ${profile.name} post to ${other.name}'s Buffer channel ${id}`
    : `Refusing a post to Buffer channel ${id || "(none)"}: not one of ${profile.name}'s channels in org ${profile.organizationId}`;
}

/** The profile with its Meta Page from .env. Neither value set: unchanged (Buffer). Only one, or another profile's Page: throws. */
export function withMetaPage(profile: BufferProfile, env: NodeJS.ProcessEnv = process.env): BufferProfile {
  const { tokenEnv, pageIdEnv } = profile.meta;
  const [token, pageId] = [env[tokenEnv]?.trim(), env[pageIdEnv]?.trim()];
  if (!token && !pageId) return profile;
  if (!token || !pageId) throw new Error(`${profile.name}: set both ${tokenEnv} and ${pageIdEnv}, or neither`);
  if (!/^\d+$/.test(pageId)) throw new Error(`${pageIdEnv} must be the Page's number`);
  for (const p of Object.values(PROFILES)) {
    if (p.id !== profile.id && (env[p.meta.tokenEnv]?.trim() === token || env[p.meta.pageIdEnv]?.trim() === pageId)) {
      throw new Error(`${profile.name} and ${p.name} have the same Meta Page or token in .env`);
    }
  }
  return { ...profile, facebookReels: `${META_PREFIX}${pageId}` };
}

export type ChannelsFile = {
  organizationId?: string | null;
  channels?: Record<string, { id?: string; name?: string }>;
  firstClipWatch?: string | null;
};

/**
 * A `linked` profile with the org and channel ids from its BUFFER_CHANNELS.json. Throws if the org or an id belongs
 * to another profile, or a network's name isn't the profile's own. Other profiles are returned unchanged.
 */
export function withLinkedChannels(profile: BufferProfile, cfg: ChannelsFile): BufferProfile {
  if (!profile.linked) return profile;
  const where = `${profile.socialDir}/BUFFER_CHANNELS.json`;
  const others = Object.values(PROFILES).filter((p) => p.id !== profile.id);
  const organizationId = cfg.organizationId ?? "";
  const owner = others.find((p) => organizationId && p.organizationId === organizationId);
  if (owner) throw new Error(`${where} names ${owner.name}'s Buffer org ${organizationId}`);
  const channelIds: Partial<Record<BufferChannel, string>> = {};
  for (const c of profile.networks) {
    const row = cfg.channels?.[c];
    if (!row?.id) continue;
    const crossed = others.find((p) => Object.values(p.channelIds).includes(row.id!));
    if (crossed) throw new Error(`${where} ${c}: ${row.id} is ${crossed.name}'s Buffer channel`);
    if (!organizationId) throw new Error(`${where} has channel ids but no organizationId`);
    if (row.name !== profile.linked.names[c]) throw new Error(`${where} ${c}: named ${row.name ?? "(none)"}, not ${profile.linked.names[c]}`);
    channelIds[c] = row.id;
  }
  return { ...profile, organizationId, channelIds };
}

/** Why this profile may plan but not post yet (Ben hasn't passed its first clip), or null. */
export function firstClipHold(profile: BufferProfile, cfg: ChannelsFile): string | null {
  if (!profile.firstClipGate || cfg.firstClipWatch?.trim()) return null;
  return `${profile.name}: nothing is posted until the first clip has passed Ben's watch (firstClipWatch in ${profile.socialDir}/BUFFER_CHANNELS.json); planning only`;
}

/** BUFFER_CHANNELS.json from what Buffer returned: the one organisation holding every network under the profile's names. */
export function linkChannels(
  profile: BufferProfile,
  orgs: { id: string; channels: { id: string; service: string; name: string }[] }[],
  previous: ChannelsFile = {},
): ChannelsFile {
  if (!profile.linked) throw new Error(`${profile.name}'s Buffer ids are fixed in buffer-profile.ts; nothing to link`);
  const found = orgs
    .map((o) => ({
      id: o.id,
      channels: Object.fromEntries(
        profile.networks.flatMap((n) => {
          const hits = o.channels.filter((c) => c.service === n && c.name === profile.linked!.names[n]);
          if (hits.length > 1) throw new Error(`Buffer org ${o.id} has ${hits.length} ${n} channels named ${profile.linked!.names[n]}`);
          return hits.map((c) => [n, { id: c.id, name: c.name }]);
        }),
      ) as Record<string, { id: string; name: string }>,
    }))
    .filter((o) => profile.networks.every((n) => o.channels[n]));
  if (found.length !== 1) {
    const seen = orgs.flatMap((o) => o.channels.map((c) => `${c.service} ${c.name}`)).join(", ") || "none";
    throw new Error(
      `expected one Buffer org with ${profile.networks.map((n) => `${n} "${profile.linked!.names[n]}"`).join(" and ")}; found ${found.length} (channels seen: ${seen})`,
    );
  }
  const cfg: ChannelsFile = { ...previous, organizationId: found[0].id, channels: found[0].channels };
  withLinkedChannels(profile, cfg);
  return cfg;
}

/** The channel ids from a profile's BUFFER_CHANNELS.json, checked against the profile: wrong org or id throws. */
export function checkChannelsFile(
  profile: BufferProfile,
  cfg: { organizationId?: string; channels?: Record<string, { id?: string }> },
): Partial<Record<BufferChannel, string>> {
  if (cfg.organizationId && cfg.organizationId !== profile.organizationId) {
    throw new Error(`${profile.socialDir}/BUFFER_CHANNELS.json names org ${cfg.organizationId}, not ${profile.name}'s ${profile.organizationId}`);
  }
  const ids: Partial<Record<BufferChannel, string>> = {};
  for (const c of profile.networks) {
    const id = cfg.channels?.[c]?.id;
    if (!id) continue;
    const refused = refuseChannel(profile, id);
    if (refused) throw new Error(`${profile.socialDir}/BUFFER_CHANNELS.json ${c}: ${refused}`);
    ids[c] = id;
  }
  return ids;
}

/** Hosted path to the YouTube id it was uploaded for: <prefix><11-character id><suffix>. Null outside the prefix. */
export function videoIdFromMediaPath(pathname: string, prefix: string): string | null {
  if (!pathname.startsWith(prefix)) return null;
  const m = /^([\w-]{11})/.exec(pathname.slice(prefix.length));
  return m ? m[1] : null;
}

/** A hosted file another profile owns (its prefix is nested inside this one's), which this profile must leave alone. */
export function ownedByOtherProfile(pathname: string, profile: BufferProfile): boolean {
  return Object.values(PROFILES).some(
    (p) => p.id !== profile.id && p.mediaPrefix.length > profile.mediaPrefix.length && pathname.startsWith(p.mediaPrefix),
  );
}
