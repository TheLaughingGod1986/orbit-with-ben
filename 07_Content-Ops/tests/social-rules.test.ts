import fs from "fs";
import os from "os";
import path from "path";
import { describe, expect, it, vi } from "vitest";
import { planBufferMirror, type Ledger, type YouTubeVideo } from "../src/lib/publishing/buffer-mirror";
import { getProfile } from "../src/lib/publishing/buffer-profile";
import { runBufferCheck, type MirrorDeps } from "../src/lib/publishing/buffer-runner";
import { createFileBufferStore } from "../src/lib/publishing/buffer-store";
import { CAPTION_MAX, captionRuleProblems, repeatProblems, rulesCaption } from "../src/lib/publishing/social-rules";

const NOW = new Date("2026-12-28T18:00:00Z");
const AT = "2026-12-30T11:30:00.000Z";
const LONG = "long0000001";
const short = (over: Partial<YouTubeVideo> = {}): YouTubeVideo => ({
  id: "short000001", title: "Why Does Mars Kill Robots Slowly?", description: "A long opening paragraph. ".repeat(40), tags: ["mars", "rover", "nasa", "space", "robots", "red planet"],
  durationSeconds: 27, privacyStatus: "private", publishAt: AT, publishedAt: null, containsSyntheticMedia: true, ...over,
});
const post = (id: string, at: string, title: string, channels = ["instagram", "facebook", "threads"]) => ({
  [id]: { kind: "short" as const, title, dueAt: at, mode: "customScheduled" as const, channels: Object.fromEntries(channels.map((c) => [c, { postId: `${id}-${c}`, recordedAt: at }])) },
});
const films: Record<string, string> = { other000001: LONG, other000002: "long0000002" };
const plan = (videos: Ledger["videos"] = {}, over: Partial<Parameters<typeof planBufferMirror>[0]> = {}) =>
  planBufferMirror({
    video: short(), channelIds: { instagram: "ig", facebook: "fb", threads: "th" }, ledger: { version: 1, videos }, now: NOW,
    mediaUrl: "https://pub-test.r2.dev/social/x.mp4", parentLong: { id: LONG, goesPublicAt: "2026-11-08T18:00:00Z" },
    social: { hook: "Mars doesn't kill robots quickly, and that's what gets me.", question: "What would you protect first?" },
    rules: (id) => ({ film: films[id] }), ...over,
  });
const texts = (p: ReturnType<typeof plan>) => p.actions.flatMap((a) => (a.action === "create_post" ? [a.input as { text: string; dueAt: string; channelId: string }] : []));

describe("social rules", () => {
  it("writes short captions with no link, and gives the link as the first comment", () => {
    const p = plan();
    expect(p.errors).toEqual([]);
    expect(texts(p)).toHaveLength(3);
    for (const t of texts(p)) {
      expect(captionRuleProblems(t.text)).toEqual([]);
      expect(t.text.startsWith("Mars doesn't kill robots quickly")).toBe(true);
      expect(t.text).not.toMatch(/link in bio|opening paragraph/i);
    }
    expect(texts(p).find((t) => t.channelId === "fb")!.text).toContain("Narrated with an AI version of my voice.");
    expect(p.firstComment).toBe(`Full film: https://youtu.be/${LONG}`);
  });

  it("sends Facebook two hours after Instagram and Threads", () => {
    expect(texts(plan()).map((t) => [t.channelId, t.dueAt])).toEqual([["ig", AT], ["fb", "2026-12-30T13:30:00.000Z"], ["th", AT]]);
  });

  it("holds the same film for 14 days either side", () => {
    expect(plan(post("other000001", "2026-12-17T11:30:00Z", "Another cut")).errors.join()).toMatch(/held by the social rules: the same film/);
    expect(plan(post("other000001", "2027-01-05T11:30:00Z", "Another cut")).errors.join()).toMatch(/same film/);
    expect(plan(post("other000001", "2026-12-15T11:30:00Z", "Another cut")).errors).toEqual([]);
  });

  it("holds the same topic from another film, and a second post that day", () => {
    expect(plan(post("other000002", "2026-12-20T11:30:00Z", "Why Did Mars Freeze?")).errors.join()).toMatch(/mars was in other000002/);
    expect(plan(post("other000002", "2026-12-30T18:00:00Z", "Pluto")).errors.join()).toMatch(/already posts on 2026-12-30/);
  });

  it("judges each account by its own posts", () => {
    const tiktok = post("other000001", "2026-12-20T11:30:00Z", "Another cut", ["tiktok"]);
    expect(plan(tiktok).errors).toEqual([]);
  });

  it("refuses a post with no written hook, and one whose opening was used before", () => {
    expect(plan({}, { social: undefined }).errors.join()).toMatch(/no social hook/);
    const s = { film: "a", title: "x", hook: "Same line!" };
    expect(repeatProblems(s, NOW.getTime(), [{ videoId: "o", at: "2026-01-01T00:00:00Z", film: "b", title: "y", hook: "same line" }]).join()).toMatch(/same caption opening/);
  });

  it("drops the question before it goes over the limit, and never cuts the hook", () => {
    const hook = "h".repeat(390);
    expect(rulesCaption({ hook, question: "A question?", tags: ["#A"] })).toBe(`${hook}\n\n#A`);
    expect(captionRuleProblems("x".repeat(CAPTION_MAX))).toEqual([]);
    expect(captionRuleProblems("x".repeat(CAPTION_MAX + 1))).toHaveLength(1);
  });

  it("covers Orbit and History of Science, not Field Order History", () => {
    expect([getProfile("owb").socialRules, getProfile("hos").socialRules, getProfile("ww2").socialRules]).toEqual([true, true, undefined]);
  });
});

describe("the daily check under the rules", () => {
  const setup = (videos: Ledger["videos"]) => {
    const ledger = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "social-rules-")), "BUFFER_POSTS.json");
    fs.writeFileSync(ledger, JSON.stringify({ version: 1, videos }));
    const client = { createPost: vi.fn(async () => ({ id: "new" })), editPost: vi.fn(), deletePost: vi.fn(async () => ({})), getPostStatus: vi.fn(async () => "scheduled") };
    const all = new Map([["short000001", short()], [LONG, short({ id: LONG, title: "Robots", durationSeconds: 600, privacyStatus: "public", publishAt: null, publishedAt: "2026-11-08T18:00:00Z" })],
      ["other000001", short({ id: "other000001", privacyStatus: "public", publishAt: null })]]);
    const deps = {
      youtubeToken: async () => "t", fetchVideos: async () => all, client, store: createFileBufferStore(ledger, () => NOW), listScheduled: async () => [short()],
      host: async () => "https://pub-test.r2.dev/social/x.mp4", checkUrl: async () => null, channelIds: { instagram: "ig", facebook: "fb", threads: "th" }, now: () => NOW,
      findMedia: () => ({ mediaPath: "/x.mp4", longId: LONG, source: "registry", registered: true, social: { hook: "A written hook about robots." } }), rules: (id: string) => ({ film: films[id] }),
    } as unknown as MirrorDeps;
    return { deps, client };
  };

  it("lists a repeat as held, sends nothing, and does not call it a fault", async () => {
    const { deps, client } = setup(post("other000001", "2026-12-20T11:30:00Z", "Another cut"));
    const out = await runBufferCheck(deps);
    expect(out.held.map((h) => h.videoId)).toEqual(["short000001"]);
    expect(out.unmirrored).toEqual([]);
    expect(client.createPost).not.toHaveBeenCalled();
  });

  it("makes a waiting post again when its captions predate the rules, once", async () => {
    const old = post("short000001", AT, "Why Does Mars Kill Robots Slowly?");
    old.short000001 = { ...old.short000001, media: "https://pub-test.r2.dev/social/old.mp4" } as never;
    const { deps, client } = setup(old);
    await runBufferCheck(deps);
    expect(client.deletePost).toHaveBeenCalledTimes(3);
    expect(client.createPost).toHaveBeenCalledTimes(3);
    await runBufferCheck(deps);
    expect(client.deletePost).toHaveBeenCalledTimes(3);
  });
});
