import fs from "fs";
import os from "os";
import path from "path";
import { afterEach, describe, expect, it, vi } from "vitest";
import * as channel from "../scripts/channel-youtube";

const auth = vi.hoisted(() => ({ orbit: vi.fn(), ww2: vi.fn() }));
vi.mock("../src/lib/youtube/data-api", () => ({
  getYouTubeAccessToken: auth.orbit,
  getChannelAccessToken: auth.ww2,
}));
vi.mock("../src/lib/env", () => ({ isDryRun: () => false }));
const roots: string[] = [];
function fixture(slug: string, id = "UCu94mInMFosxu3W0H6jlI6Q") {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "adapter-contract-"));
  roots.push(root);
  fs.mkdirSync(path.join(root, "studio"));
  fs.writeFileSync(path.join(root, "studio/channel.json"), JSON.stringify({ slug, youtube: { id } }));
  const pkg = path.join(root, "02_Video-Projects/001_Test/11_Upload-Package");
  fs.mkdirSync(pkg, { recursive: true });
  return pkg;
}
afterEach(() => { roots.splice(0).forEach(root => fs.rmSync(root, { recursive: true, force: true })); vi.clearAllMocks(); });
describe("Orbit upload adapter", () => {
  it("keeps Orbit defaults and its own token", async () => {
    const pkg = fixture("owb");
    auth.orbit.mockResolvedValue("mock-orbit");
    expect(channel.uploadFor(pkg)).toEqual({ categoryId: "28" });
    expect(await channel.youtubeAccessToken(pkg)).toBe("mock-orbit");
    expect(auth.ww2).not.toHaveBeenCalled();
  });
  it("routes Field Order packages to their own verified token and defaults", async () => {
    const pkg = fixture("ww2");
    auth.ww2.mockResolvedValue("mock-ww2");
    expect(channel.uploadFor(pkg)).toEqual({ categoryId: "27", defaultLanguage: "en-GB" });
    expect(await channel.youtubeAccessToken(pkg)).toBe("mock-ww2");
    expect(auth.ww2).toHaveBeenCalledWith("YOUTUBE_REFRESH_TOKEN_WW2", "UCu94mInMFosxu3W0H6jlI6Q");
    expect(auth.orbit).not.toHaveBeenCalled();
  });
  it("preserves the Field Order approval hold before any live upload", async () => {
    const pkg = fixture("ww2");
    fs.writeFileSync(path.join(pkg, "metadata_v1.json"), JSON.stringify({ upload_authorized: false, hold_reason: "Awaiting finished-cut approval" }));
    const input = { resolved: { packageDir: pkg }, flag: () => false, repoRoot: "/mock" } as unknown as Parameters<typeof channel.beforeUpload>[0];
    await expect(channel.beforeUpload(input)).rejects.toThrow("Awaiting finished-cut approval");
    expect(auth.ww2).not.toHaveBeenCalled();
    await expect(channel.beforeUpload({ ...input, flag: name => name === "dry-run" })).resolves.toEqual({ channel: "ww2", channelId: "UCu94mInMFosxu3W0H6jlI6Q" });
  });
  it("rejects a mismatching Field Order identity before authentication", async () => {
    await expect(channel.youtubeAccessToken(fixture("ww2", "wrong"))).rejects.toThrow("Refusing a Field Order History upload");
    expect(auth.orbit).not.toHaveBeenCalled();
    expect(auth.ww2).not.toHaveBeenCalled();
  });
});
