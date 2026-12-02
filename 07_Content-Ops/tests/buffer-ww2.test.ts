import { REPO_ROOT as REPO, postingHold } from "../src/lib/publishing/buffer-deps";
import { describe, expect, it, vi } from "vitest";
import fs from "fs";
import os from "os";
import path from "path";
import { fetchBufferChannels, type BufferClient } from "../src/lib/publishing/buffer-api";
import { createFileBufferStore } from "../src/lib/publishing/buffer-store";
import { postClip, runBufferCheck, type MirrorDeps } from "../src/lib/publishing/buffer-runner";
import { toYouTubeVideo } from "../src/lib/youtube/data-api";
import { clipId, clipText, planClipPost, type YouTubeVideo } from "../src/lib/publishing/buffer-mirror";
import {
  PROFILES,
  checkChannelsFile,
  linkChannels,
  ownedByOtherProfile,
  profileFiles,
  refuseChannel,
  videoIdFromMediaPath,
  withLinkedChannels,
} from "../src/lib/publishing/buffer-profile";

const NOW = new Date("2026-12-03T07:05:00Z");
const AT = "2026-12-05T18:00:00+00:00";
const DUE = "2026-12-05T18:00:00.000Z";
const SHA = "0123456789abcdef".repeat(4);
const ID = clipId(SHA);
const { ww2: WW2, owb: OWB, hos: HOS } = PROFILES;
const CFG = {
  organizationId: "org-foh",
  channels: { instagram: { id: "ig-foh", name: "fieldorderhistory" }, facebook: { id: "fb-foh", name: "Field Order History" } },
};
const LINKED = withLinkedChannels(WW2, CFG);
const DISCLOSURE = { isAiGenerated: true, decision: "Exact clip review reference" };
const LONG: YouTubeVideo = {
  channelId: WW2.youtubeChannelId,
  id: "LongFOH0001",
  title: "The Harbour That Floated",
  description: "",
  tags: [],
  durationSeconds: 600,
  privacyStatus: "public",
  publishAt: null,
  publishedAt: "2026-11-20T18:00:00Z",
  containsSyntheticMedia: true,
};
const CAPTION = "They towed a harbour across the Channel.\n\nWould you have believed it? #WW2";

function setup(over: Partial<MirrorDeps> = {}) {
  let n = 0;
  const client = {
    createPost: vi.fn(async (input: Record<string, unknown>) => ({ id: `post${++n}`, dueAt: input.dueAt as string, status: "scheduled" })),
    editPost: vi.fn(async () => ({ id: "x", dueAt: null, status: "scheduled" })),
    deletePost: vi.fn(async () => undefined),
    getPostStatus: vi.fn(async () => "scheduled"),
  } satisfies BufferClient;
  const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "foh-buffer-")), "BUFFER_POSTS.json");
  const fetchVideos = vi.fn(async (_t: string, ids: string[]) => new Map(ids.filter((i) => i === LONG.id).map((i) => [i, LONG])));
  const deps: MirrorDeps = {
    youtubeChannelId: WW2.youtubeChannelId,
    youtubeToken: async () => "token",
    fetchVideos,
    listScheduled: async () => [],
    client,
    store: createFileBufferStore(file, () => NOW),
    host: vi.fn(async (_p: string, p: string) => `https://pub.r2.dev/${p.replace(".mp4", "-ab12.mp4")}`),
    deleteMedia: vi.fn(async () => undefined),
    checkUrl: vi.fn(async () => null),
    channelIds: LINKED.channelIds,
    now: () => NOW,
    networks: LINKED.networks,
    shortsOnly: true,
    mediaPrefix: LINKED.mediaPrefix,
    foreignMedia: (p) => ownedByOtherProfile(p, LINKED),
    refuseChannel: (id) => refuseChannel(LINKED, id),
    ...over,
  };
  const ledger = () => JSON.parse(fs.readFileSync(file, "utf8")).videos;
  return { deps, client, ledger, file, fetchVideos };
}
const REQ = { disclosure: DISCLOSURE, mediaPath: "/uat/foh_clip.mp4", sha256: SHA, longId: LONG.id, caption: CAPTION, at: AT };
const plan = (over: Record<string, unknown> = {}) =>
  planClipPost({ disclosure: DISCLOSURE, expectedChannelId: WW2.youtubeChannelId!, id: ID, mediaUrl: "https://pub.r2.dev/a.mp4", caption: CAPTION, at: AT, long: LONG, channelIds: LINKED.channelIds, channels: WW2.networks, ledger: { version: 1, videos: {} }, now: NOW, ...over });

describe("Field Order History profile (J4416)", () => {
  it("posts to Instagram and Facebook only, with its own key, login and register", () => {
    expect(WW2.networks).toEqual(["instagram", "facebook"]);
    expect(WW2.keyEnv).toBe("BUFFER_WW2_API_KEY");
    expect(profileFiles(WW2, "/r").ledger).toBe("/r/00_Brand/Channel-Setup/social/ww2/BUFFER_POSTS.json");
    const keys = Object.values(PROFILES).flatMap((p) => [p.keyEnv, p.youtubeTokenEnv, p.mediaPrefix]);
    expect(new Set(keys).size).toBe(keys.length);
  });

  it("the repo's registers parse, and the gate in the file governs posting", () => {
    const f = profileFiles(WW2, REPO);
    const cfg = JSON.parse(fs.readFileSync(f.channels, "utf8"));
    const linked = withLinkedChannels(WW2, cfg);
    expect(checkChannelsFile(linked, cfg)).toEqual(linked.channelIds);
    for (const x of [f.ledger, f.uploads]) expect(JSON.parse(fs.readFileSync(x, "utf8"))).toMatchObject({ version: 1 });
  });

  it("holds plainly: no key, then not linked, then Ben's watch of the first clip", () => {
    const env = { BUFFER_WW2_API_KEY: "k" } as unknown as NodeJS.ProcessEnv;
    expect(postingHold(WW2, CFG, {} as NodeJS.ProcessEnv)).toMatch(/BUFFER_WW2_API_KEY not set/);
    expect(postingHold(WW2, {}, env)).toMatch(/not linked to Buffer yet/);
    expect(postingHold(WW2, { ...CFG, firstClipWatch: " " }, env)).toMatch(/Ben's watch/);
    expect(postingHold(WW2, { ...CFG, firstClipWatch: "#2222" }, env)).toBeNull();
    // Orbit and History of Science have no such hold.
    for (const p of [OWB, HOS]) expect(postingHold(p, {}, { [p.keyEnv]: "k" } as unknown as NodeJS.ProcessEnv)).toBeNull();
  });

  it("links only to the one org with both of its channels, and keeps the first-clip gate", () => {
    const own = { id: "org-foh", channels: [{ id: "ig-foh", service: "instagram", name: "fieldorderhistory" }, { id: "fb-foh", service: "facebook", name: "Field Order History" }, { id: "t", service: "threads", name: "fieldorderhistory" }] };
    expect(linkChannels(WW2, [{ id: "other", channels: [] }, own], { firstClipWatch: null })).toEqual({ ...CFG, firstClipWatch: null });
    expect(() => linkChannels(WW2, [{ id: "o", channels: own.channels.slice(0, 1) }])).toThrow(/found 0/);
    expect(() => linkChannels(WW2, [{ ...own, id: HOS.organizationId }])).toThrow(/History of Science's Buffer org/);
    expect(() => linkChannels(HOS, [own])).toThrow(/nothing to link/);
  });

  it("refuses crossed wires in either direction", () => {
    expect(refuseChannel(LINKED, HOS.channelIds.instagram)).toMatch(/History of Science's/);
    expect(refuseChannel(OWB, "ig-foh")).toMatch(/Refusing/);
    expect(refuseChannel(WW2, "ig-foh")).toMatch(/Refusing/);
    expect(refuseChannel(LINKED, "ig-foh")).toBeNull();
    expect(() => withLinkedChannels(WW2, { ...CFG, organizationId: OWB.organizationId })).toThrow(/Orbit With Ben's Buffer org/);
    expect(() => withLinkedChannels(WW2, { organizationId: "o", channels: { facebook: { id: HOS.channelIds.facebook, name: "Field Order History" } } })).toThrow(/History of Science's Buffer channel/);
    expect(() => withLinkedChannels(WW2, { organizationId: "o", channels: { facebook: { id: "z", name: "Someone" } } })).toThrow(/named Someone/);
  });

  it("reads channels from Buffer with two read-only queries", async () => {
    const bodies: string[] = [];
    const f = vi.fn(async (_u: unknown, init?: RequestInit) => {
      bodies.push(String(init?.body));
      const data = bodies.length === 1 ? { account: { organizations: [{ id: "o" }] } } : { channels: [{ id: "c", name: "n", service: "facebook" }] };
      return new Response(JSON.stringify({ data }));
    });
    expect(await fetchBufferChannels("k", f as unknown as typeof fetch)).toEqual([{ id: "o", channels: [{ id: "c", name: "n", service: "facebook" }] }]);
    expect(bodies.join()).not.toMatch(/mutation/);
  });
});

describe("post: a clip that is not on YouTube", () => {
  it("preserves the API parent owner and fails closed when absent", () => {
    expect(toYouTubeVideo({ id: LONG.id, snippet: { channelId: WW2.youtubeChannelId! } }).channelId).toBe(WW2.youtubeChannelId);
    expect(toYouTubeVideo({ id: LONG.id }).channelId).toBeNull();
  });

  it("gives every file one 11-character id the media sweep can read back", () => {
    expect(ID).toHaveLength(11);
    expect(videoIdFromMediaPath(`social/ww2/${ID}-ab12.mp4`, WW2.mediaPrefix)).toBe(ID);
  });

  it("adds the long's link once", () => {
    expect(clipText(CAPTION, LONG.id)).toBe(`${CAPTION}\n\nFull film on YouTube: https://youtu.be/${LONG.id}`);
    const has = `x https://youtu.be/${LONG.id}`;
    expect(clipText(has, LONG.id)).toBe(has);
  });

  it("schedules both networks with the caption and link, and records the clip and its media", async () => {
    const { deps, client, ledger } = setup();
    const out = await postClip(REQ, deps);
    expect(out.results.map((r) => [r.channel, r.ok])).toEqual([["instagram", true], ["facebook", true]]);
    for (const [i] of client.createPost.mock.calls) {
      expect(i).toMatchObject({ mode: "customScheduled", dueAt: DUE, assets: [{ video: { url: `https://pub.r2.dev/social/ww2/${ID}-ab12.mp4` } }] });
      expect(i.text).toContain(CAPTION);
      expect(i.text).toContain(`https://youtu.be/${LONG.id}`);
    }
    expect(client.createPost.mock.calls[0][0].metadata).toMatchObject({ instagram: { type: "reel", isAiGenerated: true } });
    expect(ledger()[ID]).toMatchObject({ kind: "short", dueAt: DUE, clip: { long: LONG.id }, media: `https://pub.r2.dev/social/ww2/${ID}-ab12.mp4`, channels: { instagram: { postId: "post1" }, facebook: { postId: "post2" } } });
  });

  it("uploads and posts nothing on a dry run or while held", async () => {
    for (const [req, over] of [[{ ...REQ, dryRun: true }, {}], [REQ, { client: null }]] as const) {
      const { deps, client, file } = setup(over);
      const out = await postClip(req, deps);
      expect(out.plan.actions).toHaveLength(2);
      expect(out.sent).toBe(false);
      expect(deps.host).not.toHaveBeenCalled();
      expect(client.createPost).not.toHaveBeenCalled();
      expect(fs.existsSync(file)).toBe(false);
    }
  });

  it("never posts the same file twice, and refuses to move it to another time", async () => {
    const { deps, client } = setup();
    await postClip(REQ, deps);
    const again = await postClip(REQ, deps);
    expect(again.plan.actions.every((a) => a.action === "skip")).toBe(true);
    expect((await postClip({ ...REQ, at: "2026-12-06T18:00:00Z" }, deps)).plan.errors.join()).toMatch(/already in Buffer/);
    expect(client.createPost).toHaveBeenCalledTimes(2);
    expect(deps.host).toHaveBeenCalledTimes(1);
  });

  it("a rerun after one network failed adds only that network", async () => {
    const { deps, client, ledger } = setup();
    client.createPost.mockImplementationOnce(async () => { throw new Error("LimitReachedError"); });
    expect((await postClip(REQ, deps)).results.map((r) => r.ok)).toEqual([false, true]);
    expect((await postClip(REQ, deps)).results.map((r) => r.action)).toEqual(["create_post", "skip"]);
    expect(Object.keys(ledger()[ID].channels).sort()).toEqual(["facebook", "instagram"]);
    expect(client.createPost).toHaveBeenCalledTimes(3);
  });

  it("deletes the hosted copy when its URL fails, and posts nothing", async () => {
    const { deps, client } = setup({ checkUrl: async () => "404" });
    expect((await postClip(REQ, deps)).plan.errors).toEqual(["404"]);
    expect(deps.deleteMedia).toHaveBeenCalledTimes(1);
    expect(client.createPost).not.toHaveBeenCalled();
  });

  it.each([
    ["no timezone", { at: "2026-12-05T18:00:00" }, /timezone/],
    ["past", { at: "2026-12-01T18:00:00Z" }, /10 minutes/],
    ["empty caption", { caption: " \n" }, /empty/],
    ["placeholder", { caption: "REPLACE me" }, /placeholder/],
    ["over-long caption", { caption: "a".repeat(2200) }, /instagram takes 2200/],
    ["six hashtags", { caption: "x #a #b #c #d #e #f" }, /6 hashtags/],
    ["another film's link", { caption: "https://youtu.be/OtherFilm01" }, /not --long/],
    ["a Short as the long", { long: { ...LONG, durationSeconds: 30 } }, /not a long film/],
    ["private long", { long: { ...LONG, privacyStatus: "private" } }, /must be public/],
    ["before its long", { long: { ...LONG, privacyStatus: "private", publishAt: "2026-12-06T18:00:00Z" } }, /must be public/],
    ["not linked", { channelIds: {} }, /No Buffer channel id for instagram/],
  ])("refuses: %s", (_n, over, want) => {
    const p = plan(over);
    expect(p.errors.join("; ")).toMatch(want);
    expect(p.actions).toEqual([]);
  });


  it.each([
    ["private scheduled parent", { ...LONG, privacyStatus: "private", publishAt: "2026-12-04T18:00:00Z" }],
    ["OWB parent", { ...LONG, channelId: OWB.youtubeChannelId }],
    ["HOS parent", { ...LONG, channelId: HOS.youtubeChannelId }],
    ["missing owner", { ...LONG, channelId: null }],
  ])("refuses hosting and posting for %s", async (_name, parent) => {
    const { deps, client } = setup({ fetchVideos: async () => new Map([[LONG.id, parent]]) });
    const out = await postClip(REQ, deps);
    expect(out.plan.errors.length).toBeGreaterThan(0);
    expect(out.sent).toBe(false);
    expect(deps.host).not.toHaveBeenCalled();
    expect(client.createPost).not.toHaveBeenCalled();
  });

  it.each([true, false])("uses the clip disclosure %s independently of the opposite parent flag", async (flag) => {
    const { deps, client, ledger } = setup({ fetchVideos: async () => new Map([[LONG.id, { ...LONG, containsSyntheticMedia: !flag }]]) });
    const disclosure = { isAiGenerated: flag, decision: "Reviewed this exact cut" };
    await postClip({ ...REQ, disclosure }, deps);
    expect(client.createPost.mock.calls[0][0].metadata).toMatchObject({ instagram: { isAiGenerated: flag } });
    expect(ledger()[ID].clip.disclosure).toEqual(disclosure);
  });

  it.each([undefined, { isAiGenerated: true }, { isAiGenerated: "false", decision: "review" }, { isAiGenerated: false, decision: " " }])("requires a recorded clip decision: %j", async (disclosure) => {
    const { deps, client } = setup();
    // Exercise malformed JSON at the runtime boundary, not just TypeScript's type.
    const out = await postClip({ ...REQ, disclosure: disclosure as typeof DISCLOSURE }, deps);
    expect(out.plan.errors.join()).toMatch(/recorded clip disclosure/);
    expect(deps.host).not.toHaveBeenCalled();
    expect(client.createPost).not.toHaveBeenCalled();
  });

  it.each([
    ["delayed", { ...LONG, privacyStatus: "private", publishAt: "2026-12-06T18:00:00Z" }],
    ["withdrawn", { ...LONG, privacyStatus: "private", publishAt: null }],
    ["unlisted", { ...LONG, privacyStatus: "unlisted" }],
    ["missing", null],
  ])("cancels pending clip posts when the parent is %s", async (_name, parent) => {
    const { deps, client, ledger, fetchVideos } = setup();
    await postClip(REQ, deps);
    fetchVideos.mockClear();
    const read = vi.fn(async () => parent ? new Map([[LONG.id, parent]]) : new Map<string, YouTubeVideo>());
    const dry = await runBufferCheck({ ...deps, fetchVideos: read }, { dryRun: true });
    expect(dry.changes[0].actions.map(a => a.action)).toEqual(["delete_post", "delete_post"]);
    expect(client.deletePost).not.toHaveBeenCalled();
    const out = await runBufferCheck({ ...deps, fetchVideos: read });
    expect(read).toHaveBeenCalledWith("token", [LONG.id]);
    expect(out.changes[0].results.every(r => r.ok)).toBe(true);
    expect(client.deletePost).toHaveBeenCalledTimes(2);
    expect(client.editPost).not.toHaveBeenCalled();
    expect(ledger()[ID]).toBeUndefined();
  });

  it("leaves already-due clip posts under the existing cancellation policy", async () => {
    const { deps, client } = setup();
    await postClip(REQ, deps);
    const out = await runBufferCheck({ ...deps, now: () => new Date(DUE), fetchVideos: async () => new Map() });
    expect(out.changes).toEqual([]);
    expect(client.deletePost).not.toHaveBeenCalled();
  });
  it("the daily check asks only about the parent, preserving clips for a still-public long", async () => {
    const { deps, client, fetchVideos, ledger } = setup({ checkUrl: async () => null });
    await postClip(REQ, deps);
    fetchVideos.mockClear();
    const out = await runBufferCheck(deps);
    expect(out).toMatchObject({ checked: 1, changes: [], rehosted: [], unmirrored: [] });
    expect(fetchVideos).toHaveBeenCalledWith("token", [LONG.id]);
    // Broken media is reported, but the posts stay: nothing here could re-make them.
    const broken = await runBufferCheck({ ...deps, checkUrl: async () => "403", findMedia: () => ({ videoId: ID, mediaPath: "/a.mp4", thumbPath: null, longId: LONG.id, standalone: false, source: "x" }) });
    expect(broken.rehosted[0]).toMatchObject({ videoId: ID, removed: false, error: expect.stringMatching(/not on YouTube/) });
    expect(client.deletePost).not.toHaveBeenCalled();
    expect(ledger()[ID].clip).toEqual({ long: LONG.id, disclosure: DISCLOSURE });
  });
});
