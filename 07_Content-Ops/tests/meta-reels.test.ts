import { describe, expect, it, vi } from "vitest";
import fs from "fs";
import os from "os";
import path from "path";
import type { BufferClient } from "../src/lib/publishing/buffer-api";
import { PostMayBeSentError, createMetaReelsClient, routeFacebookReels } from "../src/lib/publishing/meta-api";
import { metaClient, postingHold } from "../src/lib/publishing/buffer-deps";
import { PROFILES, refuseChannel, withMetaPage } from "../src/lib/publishing/buffer-profile";
import { createFileBufferStore } from "../src/lib/publishing/buffer-store";
import { mirrorVideo, postClip, runBufferCheck, type MirrorDeps } from "../src/lib/publishing/buffer-runner";
import { CLIP_DISCLOSURE_LINE, type Ledger, type YouTubeVideo } from "../src/lib/publishing/buffer-mirror";

const NOW = new Date("2026-12-03T07:00:00Z");
const DUE = "2026-12-05T18:00:00.000Z";
const TOKEN = "SECRET-page-token";
const PAGE = "1234567890";
const FB = `meta:${PAGE}`;
const CFG = { token: TOKEN, pageId: PAGE, pageName: "Field Order History" };
type Call = { method: string; url: string; headers: Record<string, string>; body: Record<string, unknown> | null };
type Reply = { status?: number; json?: unknown; throws?: string };

/** A mocked Graph API: no test reaches the network. */
function graph(over: (c: Call) => Reply | undefined = () => undefined) {
  const calls: Call[] = [];
  const fetchImpl = vi.fn(async (input: unknown, init: RequestInit = {}) => {
    const url = String(input);
    const c: Call = { method: init.method ?? "GET", url, headers: init.headers as Record<string, string>, body: init.body ? JSON.parse(String(init.body)) : null };
    calls.push(c);
    const base = (): Reply => {
      if (url.includes("/me?")) return { json: { id: PAGE, name: "Field Order History" } };
      if (url.includes("/debug_token")) return { json: { data: { is_valid: true, type: "PAGE", expires_at: 0, scopes: ["pages_show_list", "pages_read_engagement", "pages_manage_posts"] } } };
      if (url.includes("rupload")) return { json: { success: true } };
      if (c.body?.upload_phase === "start") return { json: { video_id: "77", upload_url: "https://rupload.facebook.com/video-upload/v27.0/77" } };
      if (c.body?.upload_phase === "finish" || c.method === "DELETE") return { json: { success: true } };
      return { json: { status: { video_status: "ready", publishing_phase: { status: "complete", publish_status: "published" } } } };
    };
    const r = over(c) ?? base();
    if (r.throws) throw new Error(r.throws);
    return new Response(JSON.stringify(r.json ?? {}), { status: r.status ?? 200 });
  });
  const client = createMetaReelsClient(CFG, { fetchImpl: fetchImpl as unknown as typeof fetch, now: () => NOW, sleep: async () => undefined });
  return { client, calls, finishes: () => calls.filter((c) => c.body?.upload_phase === "finish") };
}
const INPUT = {
  channelId: FB,
  mode: "customScheduled",
  dueAt: DUE,
  text: "Caption\n\nhttps://youtu.be/x",
  assets: [{ video: { url: "https://pub.r2.dev/a.mp4", metadata: { title: "T" } } }],
  metadata: { facebook: { type: "reel" } },
};
const GONE: Reply = { status: 400, json: { error: { message: "Object does not exist or missing permissions", code: 100, error_subcode: 33 } } };

describe("Meta Reels client (J4564)", () => {
  it("starts, uploads from the public URL and finishes a scheduled Reel with the AI label", async () => {
    const g = graph();
    expect(await g.client.createPost(INPUT)).toEqual({ id: "meta:77", dueAt: DUE, status: "scheduled" });
    const up = g.calls.find((c) => c.url.includes("rupload"))!;
    expect(up.headers).toMatchObject({ file_url: "https://pub.r2.dev/a.mp4", Authorization: `OAuth ${TOKEN}` });
    expect(g.finishes()[0]).toMatchObject({ url: `https://graph.facebook.com/v27.0/${PAGE}/video_reels` });
    expect(g.finishes()[0].body).toEqual({ upload_phase: "finish", video_id: "77", video_state: "SCHEDULED", scheduled_publish_time: Date.parse(DUE) / 1000, description: INPUT.text, title: "T", is_ai_generated: true });
    expect(g.calls.some((c) => c.url.includes(TOKEN))).toBe(false);
  });

  it("publishes now with the label, even if the plan's flag says false", async () => {
    const g = graph();
    await g.client.createPost({ ...INPUT, mode: "shareNow", dueAt: undefined, metadata: { facebook: { type: "reel", isAiGenerated: false } } });
    expect(g.finishes()[0].body).toMatchObject({ video_state: "PUBLISHED", is_ai_generated: true });
    expect(g.finishes()[0].body).not.toHaveProperty("scheduled_publish_time");
  });

  it.each([
    ["another Page", { channelId: "meta:999" }, /this token's Page/],
    ["a link post", { metadata: { facebook: { type: "post" } } }, /Reels only/],
    ["a caption that is too long (never trimmed)", { text: "x".repeat(5001) }, /5001 characters/],
    ["an empty caption", { text: " " }, /no caption/],
    ["under 10 minutes", { dueAt: "2026-12-03T07:05:00Z" }, /10 minutes/],
    ["a bad time", { dueAt: "soon" }, /10 minutes/],
    ["over 29 days", { dueAt: "2027-01-20T07:00:00Z" }, /29 days/],
    ["media that isn't https", { assets: [{ video: { url: "http://x/a.mp4" } }] }, /https/],
  ])("refuses %s before any call", async (_n, over, msg) => {
    const g = graph();
    await expect(g.client.createPost({ ...INPUT, ...over })).rejects.toThrow(msg);
    expect(g.calls).toEqual([]);
  });

  it("posts nothing with a token for another Page or name, or to a strange upload host", async () => {
    for (const me of [{ id: "9", name: "Field Order History" }, { id: PAGE, name: "History of Science" }]) {
      const g = graph((c) => (c.url.includes("/me?") ? { json: me } : undefined));
      await expect(g.client.createPost(INPUT)).rejects.toThrow(/Refusing to use this Meta token/);
      await expect(g.client.deletePost("meta:77")).rejects.toThrow(/Refusing/);
      expect(g.calls.every((c) => c.method === "GET")).toBe(true);
    }
    const g = graph((c) => (c.body?.upload_phase === "start" ? { json: { video_id: "77", upload_url: "https://evil.example/77" } } : undefined));
    await expect(g.client.createPost(INPUT)).rejects.toThrow(/upload host/);
    expect(g.calls.some((c) => c.url.includes("evil"))).toBe(false);
  });

  it("a refused upload or finish publishes nothing and never shows the token", async () => {
    const up = graph((c) => (c.url.includes("rupload") ? { json: { success: false } } : undefined));
    await expect(up.client.createPost(INPUT)).rejects.toThrow(/did not accept/);
    expect(up.finishes()).toEqual([]);
    const no = graph((c) => (c.body?.upload_phase === "finish" ? { status: 400, json: { error: { message: `bad ${TOKEN}`, code: 100 } } } : undefined));
    const e = await no.client.createPost(INPUT).catch((x) => x);
    expect(e).not.toBeInstanceOf(PostMayBeSentError);
    expect(e.message).toBe("Meta API 400: bad [token]");
  });

  it("a lost finish answer: looks first, else says it may be up, and never finishes twice", async () => {
    const found = graph((c) => (c.body?.upload_phase === "finish" ? { throws: "socket" } : c.url.includes("fields=status") ? { json: { status: { publishing_phase: { status: "not_started", publish_status: "scheduled" } } } } : undefined));
    expect(await found.client.createPost(INPUT)).toMatchObject({ id: "meta:77", status: "scheduled" });
    const lost = graph((c) => (c.body?.upload_phase === "finish" || c.url.includes("fields=status") ? { status: 500, json: {} } : undefined));
    const e = await lost.client.createPost(INPUT).catch((x) => x);
    expect(e).toBeInstanceOf(PostMayBeSentError);
    expect(e.postId).toBe("meta:77");
    expect(lost.finishes()).toHaveLength(1);
  });

  it("believes 'does not exist' only from a token that checks out", async () => {
    const gone = graph((c) => (/\/77(\?|$)/.test(c.url) && !c.url.includes("rupload") ? GONE : undefined));
    await expect(gone.client.deletePost("meta:77")).rejects.toThrow(/not found/);
    expect(await gone.client.getPostStatus("meta:77")).toBeNull();
    const lost = graph((c) => (/\/77(\?|$)/.test(c.url) ? GONE : c.url.includes("debug_token") ? { json: { data: { is_valid: true, type: "PAGE", scopes: [] } } } : undefined));
    await expect(lost.client.deletePost("meta:77")).rejects.toThrow(/missing permissions/);
    await expect(lost.client.getPostStatus("meta:77")).rejects.toThrow();
    await expect(gone.client.deletePost("abc")).rejects.toThrow(/not a Meta Reel/);
  });

  it.each([
    [{ video_status: "error" }, "error"],
    [{ video_status: "ready", processing_phase: { status: "error" } }, "error"],
    [{ video_status: "ready", publishing_phase: { status: "not_started", publish_status: "scheduled" } }, "scheduled"],
    [{ video_status: "ready", publishing_phase: { status: "complete", publish_status: "published" } }, "sent"],
    [{ video_status: "processing" }, "unfinished"],
  ])("reads status %j as %s", async (status, want) => {
    expect(await graph((c) => (c.url.includes("fields=status") ? { json: { status } } : undefined)).client.getPostStatus("meta:77")).toBe(want);
  });

  it("meta-check is read-only and names every problem", async () => {
    const ok = graph();
    expect(await ok.client.check()).toMatchObject({ ok: true, page: { id: PAGE }, missingScopes: [], problems: [] });
    expect(ok.calls.every((c) => c.method === "GET")).toBe(true);
    const bad = graph((c) =>
      c.url.includes("/me?") ? { json: { id: "9", name: "X" } } : c.url.includes("debug_token") ? { json: { data: { is_valid: true, type: "USER", scopes: ["pages_show_list"], granular_scopes: [{ scope: "pages_show_list", target_ids: ["9"] }] } } } : undefined,
    );
    const r = await bad.client.check();
    expect(r.ok).toBe(false);
    expect(r.missingScopes).toHaveLength(3);
    expect(r.problems.join(" ")).toMatch(/not 1234567890.*named "X".*USER token.*missing permissions/);
    expect(JSON.stringify(await graph(() => ({ throws: `boom ${TOKEN}` })).client.check())).not.toContain(TOKEN);
  });
});

describe("profiles and routing", () => {
  const env = (o: Record<string, string>) => o as unknown as NodeJS.ProcessEnv;
  it("needs both values, and never another channel's Page", () => {
    for (const p of Object.values(PROFILES)) expect(withMetaPage(p, env({}))).toBe(p);
    expect(metaClient(PROFILES.ww2, env({}))).toBeNull();
    const ww2 = withMetaPage(PROFILES.ww2, env({ META_PAGE_TOKEN_WW2: TOKEN, META_PAGE_ID_WW2: PAGE }));
    expect(ww2.facebookReels).toBe(FB);
    expect(refuseChannel(ww2, FB)).toBeNull();
    expect(refuseChannel(ww2, "meta:9")).toMatch(/not its own/);
    expect(refuseChannel(PROFILES.owb, FB)).toMatch(/not its own/);
    expect(() => withMetaPage(PROFILES.ww2, env({ META_PAGE_TOKEN_WW2: TOKEN }))).toThrow(/set both/);
    expect(() => withMetaPage(PROFILES.ww2, env({ META_PAGE_TOKEN_WW2: TOKEN, META_PAGE_ID_WW2: "x" }))).toThrow(/number/);
    expect(() => withMetaPage(PROFILES.ww2, env({ META_PAGE_TOKEN_WW2: TOKEN, META_PAGE_ID_WW2: PAGE, META_PAGE_TOKEN_HOS: "h", META_PAGE_ID_HOS: PAGE }))).toThrow(/same Meta Page/);
  });
  it("the first-clip gate still holds with a Meta token", () => {
    const channels = { instagram: { id: "i", name: "fieldorderhistory" }, facebook: { id: "f", name: "Field Order History" } };
    expect(postingHold(PROFILES.ww2, { organizationId: "o", channels, firstClipWatch: null }, env({ BUFFER_WW2_API_KEY: "k", META_PAGE_TOKEN_WW2: TOKEN, META_PAGE_ID_WW2: PAGE }))).toMatch(/Ben's watch/);
  });
  it("without a token a Reel Meta holds is an error, never a Buffer call", async () => {
    const buffer = { createPost: vi.fn(), editPost: vi.fn(), deletePost: vi.fn(), getPostStatus: vi.fn() };
    const c = routeFacebookReels(buffer as unknown as BufferClient, null);
    await expect(c.deletePost("meta:77")).rejects.toThrow(/token is not set/);
    await c.deletePost("buf1");
    expect(buffer.deletePost.mock.calls).toEqual([["buf1"]]);
  });
});

const LONG: YouTubeVideo = { channelId: PROFILES.ww2.youtubeChannelId, id: "LongFOH0001", title: "Harbour", description: "", tags: ["history"], durationSeconds: 600, privacyStatus: "public", publishAt: null, publishedAt: "2026-11-20T18:00:00Z", containsSyntheticMedia: true };
const SHORT: YouTubeVideo = { ...LONG, id: "ShortVid001", title: "Why?", durationSeconds: 27, privacyStatus: "private", publishAt: DUE, publishedAt: null };

function setup(over: Partial<MirrorDeps> = {}) {
  let n = 0;
  const fake = (name: string) =>
    ({
      createPost: vi.fn(async (i: Record<string, unknown>) => ({ id: `${name}${++n}`, dueAt: (i.dueAt as string) ?? null, status: "scheduled" })),
      editPost: vi.fn(async () => ({ id: "x", dueAt: null, status: "scheduled" })),
      deletePost: vi.fn(async () => undefined),
      getPostStatus: vi.fn(async () => "scheduled"),
    }) satisfies BufferClient;
  const buffer = fake("buf");
  const meta = fake("meta:");
  const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "meta-reels-")), "BUFFER_POSTS.json");
  const videos = new Map([LONG, SHORT].map((v) => [v.id, v]));
  const deps: MirrorDeps = {
    youtubeChannelId: LONG.channelId,
    youtubeToken: async () => "t",
    fetchVideos: async (_t, ids) => new Map(ids.filter((i) => videos.has(i)).map((i) => [i, videos.get(i)!])),
    listScheduled: async () => [...videos.values()].filter((v) => v.privacyStatus === "private" && v.publishAt),
    client: routeFacebookReels(buffer, meta),
    store: createFileBufferStore(file, () => NOW),
    host: async (_p, p) => `https://pub.r2.dev/${p}`,
    deleteMedia: vi.fn(async () => undefined),
    checkUrl: async () => null,
    channelIds: { instagram: "ig", facebook: "fb" },
    facebookReels: FB,
    now: () => NOW,
    networks: ["instagram", "facebook"],
    findMedia: () => ({ mediaPath: "/a.mp4", longId: LONG.id, standalone: false, source: "test", registered: true }) as never,
    ...over,
  };
  return { deps, buffer, meta, videos, entries: (): Ledger["videos"] => JSON.parse(fs.readFileSync(file, "utf8")).videos };
}
const CLIP = { disclosure: { isAiGenerated: true, decision: "ref" }, mediaPath: "/c.mp4", sha256: "ab".repeat(32), longId: LONG.id, caption: "A harbour. Would you? #WW2 #WorldWar2 #DDay", at: DUE };

describe("the mirror with Meta Reels", () => {
  it("a Short: Facebook by Meta with the same caption, Instagram by Buffer; one record each; a rerun posts nothing", async () => {
    const s = setup();
    const req = { videoId: SHORT.id, longId: LONG.id, mediaPath: "/a.mp4" };
    const before = await mirrorVideo({ ...req, dryRun: true }, { ...s.deps, facebookReels: undefined });
    await mirrorVideo(req, s.deps);
    const sent = s.meta.createPost.mock.calls[0][0];
    const planned = before.plan.actions.find((a) => a.channel === "facebook") as { input: Record<string, unknown> };
    expect(sent.text).toBe(planned.input.text);
    expect(sent.text).toContain(CLIP_DISCLOSURE_LINE);
    expect(sent).toMatchObject({ channelId: FB, metadata: { facebook: { type: "reel", isAiGenerated: true } } });
    expect(planned.input.channelId).toBe("fb");
    expect(s.buffer.createPost).toHaveBeenCalledTimes(1);
    expect(s.entries()[SHORT.id].channels).toMatchObject({ instagram: { postId: "buf1" }, facebook: { postId: "meta:2" } });
    await mirrorVideo(req, s.deps);
    expect(s.meta.createPost).toHaveBeenCalledTimes(1);
  });

  it("a dry run sends nothing", async () => {
    const s = setup();
    const out = await postClip({ ...CLIP, dryRun: true }, s.deps);
    expect(out.plan.actions.map((a) => a.action)).toEqual(["create_post", "create_post"]);
    expect(s.meta.createPost).not.toHaveBeenCalled();
  });

  it("a FOH clip goes to both; without Meta, Facebook stays held; a withdrawn long takes the Reel down", async () => {
    const held = setup({ facebookReels: undefined });
    await postClip(CLIP, held.deps);
    expect(held.meta.createPost).not.toHaveBeenCalled();
    const s = setup({ listScheduled: async () => [] });
    expect((await postClip(CLIP, s.deps)).results.map((r) => r.ok)).toEqual([true, true]);
    expect(Object.values(s.entries())[0].channels.facebook!.postId).toBe("meta:2");
    s.videos.set(LONG.id, { ...LONG, privacyStatus: "private" });
    await runBufferCheck(s.deps);
    expect(s.meta.deletePost).toHaveBeenCalledWith("meta:2");
    expect(s.entries()).toEqual({});
  });

  it("a clip whose Instagram is out can get its Facebook Reel later, at its own time, and only that is withdrawn", async () => {
    let now = NOW;
    const s = setup({ now: () => now, networks: ["instagram"], listScheduled: async () => [] });
    s.deps.store = createFileBufferStore(path.join(fs.mkdtempSync(path.join(os.tmpdir(), "late-")), "B.json"), () => now);
    await postClip(CLIP, s.deps);
    s.deps.networks = ["instagram", "facebook"];
    const at = "2026-12-07T18:00:00.000Z";
    expect((await postClip({ ...CLIP, at }, s.deps)).plan.errors.join()).toMatch(/already in Buffer for/);
    now = new Date("2026-12-06T07:00:00Z");
    expect((await postClip({ ...CLIP, at }, s.deps)).results.map((r) => r.ok)).toEqual([true, true]);
    const entry = Object.values((await s.deps.store.load()).videos)[0];
    expect(entry).toMatchObject({ dueAt: DUE, channels: { facebook: { dueAt: at } } });
    await postClip({ ...CLIP, at: "2026-12-08T18:00:00.000Z" }, s.deps);
    expect(s.meta.createPost).toHaveBeenCalledTimes(1);
    s.videos.set(LONG.id, { ...LONG, privacyStatus: "unlisted" });
    await runBufferCheck(s.deps);
    expect(s.meta.deletePost).toHaveBeenCalledTimes(1);
    expect(s.buffer.deletePost).not.toHaveBeenCalled();
    expect(Object.values((await s.deps.store.load()).videos)[0].channels.instagram).toBeDefined();
  });

  it("a moved Short: the check deletes the Reel and sends it again at the new time", async () => {
    const s = setup();
    await runBufferCheck(s.deps);
    const moved = "2026-12-06T18:00:00.000Z";
    s.videos.set(SHORT.id, { ...SHORT, publishAt: moved });
    await runBufferCheck(s.deps);
    expect(s.meta.editPost).not.toHaveBeenCalled();
    expect(s.meta.deletePost).toHaveBeenCalledTimes(1);
    expect(s.meta.createPost.mock.calls.map((c) => c[0].dueAt)).toEqual([DUE, moved]);
    expect(s.buffer.createPost).toHaveBeenCalledTimes(1);
    expect(s.entries()[SHORT.id]).toMatchObject({ dueAt: moved });
    expect(s.entries()[SHORT.id].remake).toBeUndefined();
  });

  it("moved past the window: remembered, and sent once it comes near", async () => {
    let now = NOW;
    const s = setup({ now: () => now });
    await runBufferCheck(s.deps);
    s.videos.set(SHORT.id, { ...SHORT, publishAt: "2026-12-20T18:00:00Z" });
    await runBufferCheck(s.deps);
    expect(s.entries()[SHORT.id].remake).toEqual(["facebook"]);
    now = new Date("2026-12-15T07:00:00Z");
    await runBufferCheck(s.deps);
    expect(s.meta.createPost).toHaveBeenCalledTimes(2);
    expect(s.entries()[SHORT.id].remake).toBeUndefined();
  });

  it("a move done by hand deletes then sends; a failed delete never leaves two", async () => {
    const s = setup();
    const req = { videoId: SHORT.id, longId: LONG.id, mediaPath: "/a.mp4" };
    await mirrorVideo(req, s.deps);
    s.videos.set(SHORT.id, { ...SHORT, publishAt: "2026-12-06T18:00:00Z" });
    s.meta.deletePost.mockRejectedValueOnce(new Error("Meta API 500"));
    const out = await mirrorVideo(req, s.deps);
    expect(out.results.filter((r) => !r.ok).map((r) => r.action)).toEqual(["delete_post"]);
    expect(s.buffer.editPost).not.toHaveBeenCalled();
    expect(s.entries()[SHORT.id].dueAt).toBe(DUE);
    expect(s.meta.createPost).toHaveBeenCalledTimes(1);
    await runBufferCheck(s.deps);
    expect(s.meta.createPost.mock.calls.map((c) => c[0].dueAt)).toEqual([DUE, "2026-12-06T18:00:00.000Z"]);
    expect(s.buffer.editPost).toHaveBeenCalledTimes(1);
  });

  it("a Reel that may be up is recorded, reported as a failure, and never sent again", async () => {
    const s = setup();
    s.meta.createPost.mockRejectedValueOnce(new PostMayBeSentError("may be up", "meta:88"));
    const out = await postClip(CLIP, s.deps);
    expect(out.results.find((r) => r.channel === "facebook")).toMatchObject({ ok: false, postId: "meta:88" });
    expect(Object.values(s.entries())[0].channels.facebook!.postId).toBe("meta:88");
    await postClip(CLIP, s.deps);
    expect(s.meta.createPost).toHaveBeenCalledTimes(1);
  });
});
