/**
 * Facebook Reels through Meta's Reels Publishing API (J4564, Ben 3 Dec 2026). Buffer has no field for Meta's AI info
 * label on Facebook; Meta's own API does (`is_ai_generated`), and every Reel sent from here sets it to true.
 *
 * createMetaReelsClient speaks the mirror's BufferClient interface and takes the same create_post input Buffer would,
 * so plans, the ledger and the daily check are shared. Its post ids are `meta:<Reel id>` and its channel ids
 * `meta:<Page id>`, so a record always says who holds the post; routeFacebookReels() sends each call to its owner.
 *
 * The token travels in the Authorization header, is never put in an error, and is proved to be the profile's own
 * Page (id and name) before anything is created.
 */
import type { BufferClient, BufferPostResult, BufferPostStatus } from "@/lib/publishing/buffer-api";
import { META_PREFIX, TEXT_LIMIT, isMetaId } from "@/lib/publishing/buffer-mirror";

export const GRAPH_VERSION = "v27.0";
const GRAPH = `https://graph.facebook.com/${GRAPH_VERSION}`;
const UPLOAD_HOST = "rupload.facebook.com";
export const META_SCOPES = ["pages_show_list", "pages_read_engagement", "pages_manage_posts"] as const;
/** Meta schedules Reels 10 minutes to about a month ahead. */
export const META_MIN_LEAD_MS = 10 * 60 * 1000;
export const META_MAX_LEAD_MS = 29 * 24 * 60 * 60 * 1000;

export type MetaConfig = { token: string; pageId: string; pageName: string };
export type MetaCheck = {
  ok: boolean;
  pageId: string;
  page: { id: string; name: string } | null;
  scopes: string[] | null;
  missingScopes: string[];
  expiresAt: string | null;
  problems: string[];
};

/** The finish call's answer was lost, so the Reel may be up. The caller must record the id, so it is never sent again. */
export class PostMayBeSentError extends Error {
  constructor(message: string, readonly postId: string) {
    super(message);
  }
}

class GraphError extends Error {
  constructor(message: string, readonly status: number, readonly code?: number, readonly subcode?: number) {
    super(message);
  }
}

type Json = Record<string, unknown>;

export interface MetaReelsClient extends BufferClient {
  /** Read-only: whose Page the token is, and what it may do. */
  check(): Promise<MetaCheck>;
}

export function createMetaReelsClient(
  cfg: MetaConfig,
  opts: { fetchImpl?: typeof fetch; now?: () => Date; sleep?: (ms: number) => Promise<void> } = {},
): MetaReelsClient {
  const f = opts.fetchImpl ?? fetch;
  const now = opts.now ?? (() => new Date());
  const sleep = opts.sleep ?? ((ms) => new Promise<void>((r) => setTimeout(r, ms)));
  const { token, pageId, pageName } = cfg;
  if (!token) throw new Error("Meta Page token is not set");
  if (!/^\d+$/.test(pageId)) throw new Error("Meta Page id must be digits");
  const scrub = (s: string) => s.split(token).join("[token]").split(encodeURIComponent(token)).join("[token]");

  async function ask(url: string, init: RequestInit, scheme = "Bearer"): Promise<Json> {
    let res: Response;
    let text: string;
    try {
      // Refuse redirects: the token is only ever for the host we named.
      res = await f(url, { ...init, redirect: "error", signal: AbortSignal.timeout(120_000), headers: { ...(init.headers as Record<string, string>), Authorization: `${scheme} ${token}` } });
      text = await res.text();
    } catch (e) {
      throw new GraphError(scrub(`Meta API: ${(e as Error).message}`), 0);
    }
    let body: Json;
    try {
      body = JSON.parse(text) as Json;
    } catch {
      throw new GraphError(scrub(`Meta API ${res.status}: ${text.slice(0, 200)}`), res.ok ? 0 : res.status);
    }
    const err = body?.error as { message?: string; code?: number; error_subcode?: number } | undefined;
    if (!res.ok || err) throw new GraphError(scrub(`Meta API ${res.status}: ${err?.message ?? text.slice(0, 200)}`), res.status, err?.code, err?.error_subcode);
    return body;
  }
  const get = (p: string) => ask(`${GRAPH}/${p}`, { method: "GET" });
  const post = (p: string, body: Json) => ask(`${GRAPH}/${p}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });

  async function identity(): Promise<{ id: string; name: string }> {
    const me = await get("me?fields=id,name");
    return { id: String(me.id ?? ""), name: String(me.name ?? "") };
  }
  const identityProblems = (me: { id: string; name: string }) => [
    ...(me.id === pageId ? [] : [`the token is for Page ${me.id || "(none)"}, not ${pageId}`]),
    ...(me.name === pageName ? [] : [`the token's Page is named "${me.name}", not "${pageName}"`]),
  ];
  let proved = false;
  async function provePage() {
    if (proved) return;
    const problems = identityProblems(await identity());
    if (problems.length) throw new Error(`Refusing to use this Meta token: ${problems.join("; ")}`);
    proved = true;
  }

  async function check(): Promise<MetaCheck> {
    const out: MetaCheck = { ok: false, pageId, page: null, scopes: null, missingScopes: [], expiresAt: null, problems: [] };
    try {
      out.page = await identity();
      out.problems.push(...identityProblems(out.page));
    } catch (e) {
      out.problems.push((e as Error).message);
    }
    try {
      const data = (await get(`debug_token?input_token=${encodeURIComponent(token)}`)).data as
        | { is_valid?: boolean; type?: string; scopes?: string[]; granular_scopes?: { scope: string; target_ids?: string[] }[]; expires_at?: number; data_access_expires_at?: number }
        | undefined;
      if (!data?.is_valid) out.problems.push("Meta says the token is not valid");
      if (data?.type !== "PAGE") out.problems.push(`the token is a ${data?.type ?? "(unknown)"} token, not a PAGE token`);
      const scopes = data?.scopes ?? [];
      out.scopes = scopes;
      out.missingScopes = META_SCOPES.filter((s) => {
        const targets = data?.granular_scopes?.find((g) => g.scope === s)?.target_ids;
        return !scopes.includes(s) || (targets?.length && !targets.includes(pageId));
      });
      if (out.missingScopes.length) out.problems.push(`missing permissions: ${out.missingScopes.join(", ")}`);
      if (data?.expires_at) out.expiresAt = new Date(data.expires_at * 1000).toISOString();
    } catch (e) {
      out.problems.push(`permissions could not be read: ${(e as Error).message}`);
    }
    out.ok = !out.problems.length;
    return out;
  }

  /** Graph answers "does not exist" for a lost permission too, so only believe it from a token that checks out. */
  async function isGone(e: unknown): Promise<boolean> {
    return e instanceof GraphError && e.code === 100 && e.subcode === 33 && (await check()).ok;
  }

  async function reelStatus(id: string): Promise<BufferPostStatus> {
    const s = ((await get(`${id}?fields=status`)).status ?? {}) as {
      video_status?: string;
      uploading_phase?: { status?: string };
      processing_phase?: { status?: string };
      publishing_phase?: { status?: string; publish_status?: string };
    };
    const phases = [s.uploading_phase, s.processing_phase, s.publishing_phase];
    if (/error|failed|expired/i.test(s.video_status ?? "") || phases.some((p) => p?.status === "error")) return "error";
    const pub = s.publishing_phase;
    if (pub?.publish_status === "scheduled") return "scheduled";
    if (pub?.publish_status === "published" || (pub?.status === "complete" && !pub.publish_status)) return "sent";
    if (pub?.publish_status === "draft") return "draft";
    if (pub?.status === "in_progress") return "sending";
    return "unfinished";
  }

  const bare = (postId: string) => {
    const id = isMetaId(postId) ? postId.slice(META_PREFIX.length) : "";
    if (!/^\d+$/.test(id)) throw new Error(`${postId} is not a Meta Reel id`);
    return id;
  };

  return {
    check,
    async createPost(input): Promise<BufferPostResult> {
      if (input.channelId !== `${META_PREFIX}${pageId}`) throw new Error(`Refusing a Reel for ${String(input.channelId)}: this token's Page is ${pageId}`);
      const facebook = (input.metadata as { facebook?: { type?: string; isAiGenerated?: boolean } } | undefined)?.facebook;
      const video = (input.assets as { video?: { url?: string; metadata?: { title?: string } } }[] | undefined)?.[0]?.video;
      if (facebook?.type !== "reel" || !video?.url) throw new Error("Meta takes Facebook Reels only; link posts go through Buffer");
      if (!/^https:\/\//.test(video.url)) throw new Error("the Reel's media must be a public https URL");
      const description = typeof input.text === "string" ? input.text : "";
      if (!description.trim()) throw new Error("the Reel has no caption");
      if (description.length > TEXT_LIMIT.facebook) throw new Error(`the caption is ${description.length} characters; facebook takes ${TEXT_LIMIT.facebook}`);
      const scheduled = input.mode === "customScheduled";
      if (!scheduled && input.mode !== "shareNow") throw new Error(`unknown post mode ${String(input.mode)}`);
      const due = scheduled ? Date.parse(String(input.dueAt)) : NaN;
      const tooSoon = () => scheduled && !(due - now().getTime() >= META_MIN_LEAD_MS);
      if (tooSoon()) throw new Error("Meta schedules a Reel at least 10 minutes ahead");
      if (scheduled && due - now().getTime() > META_MAX_LEAD_MS) throw new Error("Meta schedules a Reel at most 29 days ahead; send it nearer the time");
      await provePage();

      const start = await post(`${pageId}/video_reels`, { upload_phase: "start" });
      const id = String(start.video_id ?? "");
      if (!/^\d+$/.test(id)) throw new Error("Meta API: no Reel id returned");
      const uploadUrl = new URL(String(start.upload_url ?? `https://${UPLOAD_HOST}/video-upload/${GRAPH_VERSION}/${id}`));
      if (uploadUrl.protocol !== "https:" || uploadUrl.hostname !== UPLOAD_HOST) throw new Error(`Refusing Meta upload host ${uploadUrl.hostname}`);
      const up = await ask(uploadUrl.href, { method: "POST", headers: { file_url: video.url } }, "OAuth");
      if (up.success !== true) throw new Error(`Meta did not accept the upload of Reel ${id}`);
      if (tooSoon()) throw new Error(`the upload left under 10 minutes before ${String(input.dueAt)}; nothing was published`);

      const result: BufferPostResult = { id: `${META_PREFIX}${id}`, dueAt: scheduled ? new Date(due).toISOString() : null, status: scheduled ? "scheduled" : "sending" };
      const finish = {
        upload_phase: "finish",
        video_id: id,
        video_state: scheduled ? "SCHEDULED" : "PUBLISHED",
        ...(scheduled ? { scheduled_publish_time: Math.floor(due / 1000) } : {}),
        description,
        ...(video.metadata?.title ? { title: video.metadata.title } : {}),
        is_ai_generated: true,
      };
      try {
        const done = await post(`${pageId}/video_reels`, finish);
        if (done.success !== true) throw new GraphError("Meta did not confirm the Reel", 0);
        return result;
      } catch (e) {
        // A 4xx is a clear no. Anything else may have gone through: look, and never send it a second time.
        if (e instanceof GraphError && e.status >= 400 && e.status < 500) throw e;
        for (let i = 0; i < 3; i++) {
          await sleep(5000);
          const st = await reelStatus(id).catch(() => null);
          if (st === "scheduled" || st === "sent" || st === "sending") return { ...result, status: st };
        }
        throw new PostMayBeSentError(`${(e as Error).message}. Reel ${id} may be up: it is recorded so it is never sent twice; look at the Page`, result.id);
      }
    },
    async editPost() {
      throw new Error("a scheduled Reel is moved by deleting it and sending it again, never edited");
    },
    async deletePost(postId) {
      const id = bare(postId);
      await provePage();
      try {
        const res = await ask(`${GRAPH}/${id}`, { method: "DELETE" });
        if (res.success !== true) throw new Error(`Meta did not confirm deleting Reel ${id}`);
      } catch (e) {
        if (await isGone(e)) throw new Error(`Reel ${id} not found`);
        throw e;
      }
    },
    async getPostStatus(postId) {
      const id = bare(postId);
      try {
        return await reelStatus(id);
      } catch (e) {
        if (await isGone(e)) return null;
        throw e;
      }
    },
  };
}

/** Each call to whoever holds the post. Without a token, a Reel Meta holds is an error, never sent to Buffer. */
export function routeFacebookReels(buffer: BufferClient, meta: BufferClient | null): BufferClient {
  const owner = (id: unknown): BufferClient => {
    if (!isMetaId(id)) return buffer;
    if (!meta) throw new Error(`${String(id)} belongs to Meta, and this channel's Meta token is not set`);
    return meta;
  };
  return {
    createPost: async (input) => owner(input.channelId).createPost(input),
    editPost: async (input) => owner(input.postId).editPost(input),
    deletePost: async (postId) => owner(postId).deletePost(postId),
    getPostStatus: async (postId) => owner(postId).getPostStatus(postId),
  };
}
