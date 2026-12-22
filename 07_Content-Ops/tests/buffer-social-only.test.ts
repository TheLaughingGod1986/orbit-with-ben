import fs from "fs";
import os from "os";
import path from "path";
import { describe, expect, it, vi } from "vitest";
import { scheduledWithRegistry } from "../src/lib/publishing/buffer-deps";
import { mirrorVideo, runBufferCheck, type MirrorDeps } from "../src/lib/publishing/buffer-runner";
import { createFileBufferStore } from "../src/lib/publishing/buffer-store";
import type { YouTubeVideo } from "../src/lib/publishing/buffer-mirror";
import { loadSocialOnly, withSocialTime } from "../src/lib/publishing/social-only";

const NOW = new Date("2026-12-22T18:00:00Z");
const AT = "2026-12-23T11:30:00Z";
const LIST = { short000001: { at: AT } };
const video = (over: Partial<YouTubeVideo> = {}): YouTubeVideo => ({
  id: "short000001", title: "Why Did Astronomers Reclassify Pluto?", description: "Pluto lost its place.", tags: ["pluto"],
  durationSeconds: 27, privacyStatus: "private", publishAt: null, publishedAt: null, containsSyntheticMedia: true, ...over,
});
const LONG = video({ id: "long0000001", title: "Pluto", durationSeconds: 600, privacyStatus: "public", publishedAt: "2026-12-06T18:00:00Z" });

function setup(short: YouTubeVideo, posts: object = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "social-only-"));
  const ledger = path.join(dir, "BUFFER_POSTS.json");
  fs.writeFileSync(ledger, JSON.stringify({ version: 1, videos: posts }));
  const client = {
    createPost: vi.fn(async () => ({ id: `p${client.createPost.mock.calls.length}` })), editPost: vi.fn(async () => ({})),
    deletePost: vi.fn(async () => ({})), getPostStatus: vi.fn(async () => "scheduled"),
  };
  const all = new Map([[short.id, short], [LONG.id, LONG]]);
  const deps = {
    youtubeToken: async () => "t", fetchVideos: async () => all, client, store: createFileBufferStore(ledger, () => NOW),
    listScheduled: async () => (short.publishAt ? [short] : []), host: async () => "https://pub-test.r2.dev/social/x.mp4",
    checkUrl: async () => null, channelIds: { instagram: "ig1", facebook: "fb1", threads: "th1" }, now: () => NOW,
    findMedia: () => ({ mediaPath: "/x.mp4", longId: LONG.id, source: "registry", registered: true }),
  } as unknown as MirrorDeps;
  return { deps, client, ledger };
}
const inBuffer = { short000001: { kind: "short", title: "Pluto", dueAt: "2026-12-23T11:30:00.000Z", mode: "customScheduled",
  channels: { instagram: { postId: "a", recordedAt: NOW.toISOString() }, facebook: { postId: "b", recordedAt: NOW.toISOString() } } } };

describe("Shorts that go to social only", () => {
  it("keeps the social posts of a Short taken off YouTube's schedule", async () => {
    const { deps, client } = setup(withSocialTime(video(), LIST), inBuffer);
    const out = await runBufferCheck(deps);
    expect(out.changes).toEqual([]);
    expect(client.deletePost).not.toHaveBeenCalled();
  });

  it("still takes the posts down when the Short is not on the list", async () => {
    const { deps, client } = setup(withSocialTime(video(), {}), inBuffer);
    await runBufferCheck(deps);
    expect(client.deletePost).toHaveBeenCalledTimes(2);
  });

  it("posts a listed Short at its social time, with the full film's link", async () => {
    const { deps, client } = setup(withSocialTime(video(), LIST));
    const out = await runBufferCheck(deps);
    expect(out.unmirrored).toEqual([]);
    const sent = client.createPost.mock.calls.map((c) => (c as unknown[])[0] as { text: string; dueAt: string; channelId: string });
    expect(sent.map((s) => s.dueAt)).toEqual(Array(3).fill("2026-12-23T11:30:00.000Z"));
    for (const s of sent.filter((x) => x.channelId !== "ig1")) expect(s.text).toContain(`https://youtu.be/${LONG.id}`);
    expect(sent.find((x) => x.channelId === "ig1")!.text).toContain("Full film on YouTube. Link in bio.");
    expect(sent.every((s) => !s.text.includes("youtube.com/shorts"))).toBe(true);
  });

  it("holds a listed Short whose long is not out yet", async () => {
    const { deps, client } = setup(withSocialTime(video(), LIST));
    const all = new Map([["short000001", withSocialTime(video(), LIST)], [LONG.id, { ...LONG, privacyStatus: "private", publishedAt: null, publishAt: "2026-12-30T18:00:00Z" }]]);
    const out = await mirrorVideo({ videoId: "short000001", longId: LONG.id, mediaPath: "/x.mp4" }, { ...deps, fetchVideos: async () => all });
    expect(out.plan.errors.join()).toMatch(/before its long/);
    expect(client.createPost).not.toHaveBeenCalled();
  });

  it("lets a time set on YouTube win, and never touches a public video", () => {
    expect(withSocialTime(video({ publishAt: "2027-01-05T11:30:00Z" }), LIST).publishAt).toBe("2027-01-05T11:30:00Z");
    expect(withSocialTime(video({ privacyStatus: "public" }), LIST).publishAt).toBeNull();
  });

  it("lists a listed Short among the scheduled ones, though YouTube has no time for it", async () => {
    const byId = async () => new Map([["short000001", withSocialTime(video(), LIST)]]);
    expect((await scheduledWithRegistry("t", NOW, ["short000001"], async () => [], byId)).map((v) => v.id)).toEqual(["short000001"]);
  });

  it("refuses a bad id or a time without its zone", () => {
    const f = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "so-")), "SOCIAL_ONLY.json");
    expect(loadSocialOnly(f)).toEqual({});
    fs.writeFileSync(f, JSON.stringify({ videos: { short000001: { at: "2026-12-23T11:30:00" } } }));
    expect(() => loadSocialOnly(f)).toThrow(/zone/);
    fs.writeFileSync(f, JSON.stringify({ videos: { nope: { at: AT } } }));
    expect(() => loadSocialOnly(f)).toThrow(/YouTube id/);
  });
});
