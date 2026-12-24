import { describe, expect, it } from "vitest";
import crypto from "crypto";
import fs from "fs";
import os from "os";
import path from "path";
import {
  buildStudioFinishChecklist,
  loadYouTubePackage,
  mergeDescriptionWithChapters,
  parseTagsFile,
  parseTitleAbcSheet,
} from "../src/lib/publishing/youtube-package";

describe("youtube package parsers", () => {
  it("parses title ABC sheet with recommended A", () => {
    const text = `A — RECOMMENDED
JWST Found Galaxies That Shouldn't Exist Yet | Orbit's Cosmic Journey

B — ALT
The Early Universe Was Busier Than It Should Have Been | Orbit's Cosmic Journey

C — FALLBACK
Why Did the Early Universe Look Too Busy for JWST? | Orbit's Cosmic Journey
`;
    const parsed = parseTitleAbcSheet(text);
    expect(parsed.titles).toHaveLength(3);
    expect(parsed.recommended).toContain("Shouldn't Exist");
  });

  it("parses comma tags and merges chapters when missing", () => {
    expect(parseTagsFile("jwst, early universe, orbit")).toEqual([
      "jwst",
      "early universe",
      "orbit",
    ]);
    const merged = mergeDescriptionWithChapters("Hook line", "0:00 — Open\n1:00 — Dawn");
    expect(merged).toContain("Chapters");
    expect(merged).toContain("0:00 — Open");
    const already = mergeDescriptionWithChapters("Chapters\n0:00 — X", "1:00 — Y");
    expect(already).not.toContain("1:00 — Y");
  });
});

describe("studio finish checklist", () => {
  it("marks API steps done and Studio pin/ABC/related pending", () => {
    const checklist = buildStudioFinishChecklist({
      videoId: "abc123",
      format: "longform",
      titleAbc: ["T1", "T2", "T3"],
      thumbnailAbc: ["/a.png", "/b.png"],
      pinnedComment: "Pin me",
      relatedVideoId: null,
      firstCommentPosted: true,
      thumbnailSet: true,
      playlistAdded: false,
      playlistId: "PLtest",
    });
    expect(checklist.studioEditUrl).toContain("abc123");
    expect(checklist.items.find((i) => i.id === "api_metadata")?.status).toBe("api_done");
    expect(checklist.items.find((i) => i.id === "title_thumb_abc")?.status).toBe(
      "pending_studio",
    );
    expect(checklist.items.find((i) => i.id === "pin_comment")?.status).toBe("pending_studio");
    expect(checklist.items.find((i) => i.id === "related_watch_next")?.status).toBe("n/a");
    expect(checklist.summary).toMatch(/Studio finish/);
  });

  it("requires Related for Shorts", () => {
    const checklist = buildStudioFinishChecklist({
      videoId: "short1",
      format: "shorts",
      titleAbc: [],
      thumbnailAbc: [],
      pinnedComment: null,
      relatedVideoId: "long1",
      firstCommentPosted: false,
      thumbnailSet: false,
      playlistAdded: false,
      playlistId: null,
    });
    expect(checklist.items.find((i) => i.id === "related_watch_next")?.required).toBe(true);
    expect(checklist.items.find((i) => i.id === "title_thumb_abc")?.status).toBe("n/a");
  });
});

describe("loadYouTubePackage", () => {
  it("loads package dirs with Titles/Descriptions/Tags", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-pkg-"));
    const video = path.join(root, "video.mp4");
    fs.writeFileSync(video, "fake");
    fs.mkdirSync(path.join(root, "Titles"));
    fs.mkdirSync(path.join(root, "Descriptions"));
    fs.mkdirSync(path.join(root, "Tags"));
    fs.mkdirSync(path.join(root, "Pinned-Comments"));
    fs.writeFileSync(
      path.join(root, "Titles", "title_abc_v01.txt"),
      "A — RECOMMENDED\nHello Space | Orbit's Cosmic Journey\n\nB — ALT\nAlt Title | Orbit's Cosmic Journey\n",
    );
    fs.writeFileSync(path.join(root, "Descriptions", "long_description_v01.txt"), "Desc body");
    fs.writeFileSync(path.join(root, "Tags", "tags_v01.txt"), "space,orbit,jwst");
    fs.writeFileSync(path.join(root, "Pinned-Comments", "pin_v01.txt"), "Please pin");

    const pkg = loadYouTubePackage({
      packageDir: root,
      videoPath: video,
      overrides: { format: "longform", schedule: "2026-08-20T18:00:00.000Z" },
    });
    expect(pkg.title).toContain("Hello Space");
    expect(pkg.tags).toContain("jwst");
    expect(pkg.pinnedComment).toBe("Please pin");
    expect(pkg.scheduledAt?.toISOString()).toBe("2026-08-20T18:00:00.000Z");
  });
  it("keeps manifest values when CLI flags are unset (undefined)", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-pkg-"));
    const video = path.join(root, "short.mp4");
    fs.writeFileSync(video, "fake");
    fs.writeFileSync(
      path.join(root, "PACKAGE_MANIFEST.json"),
      JSON.stringify({
        format: "shorts",
        title: "Could a Robot Survive Touching the Sun?",
        description: "Is the Sun Getting Brighter?",
        tags: ["sun"],
        schedule: "2026-10-21T10:30:00.000Z",
      }),
    );
    const pkg = loadYouTubePackage({
      packageDir: root,
      videoPath: video,
      overrides: { title: undefined, format: undefined, schedule: undefined },
    });
    expect(pkg.title).toBe("Could a Robot Survive Touching the Sun?");
    expect(pkg.format).toBe("shorts");
    expect(pkg.scheduledAt?.toISOString()).toBe("2026-10-21T10:30:00.000Z");
  });
});


describe("shared metadata fallback compatibility", () => {
  it("loads numbered metadata, object thumbnail and array chapters without replacing manifest priority", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-fallback-"));
    try {
      const video = path.join(root, "video.mp4");
      fs.writeFileSync(video, "offline fixture");
      fs.writeFileSync(path.join(root, "thumb.jpg"), "offline fixture");
      const data = { title: "Fixture title", description: "Fixture description", tags: ["history"], format: "longform", thumbnail: { file: "thumb.jpg" }, chapters: [{ time: "0:00", title: "Open" }] };
      fs.writeFileSync(path.join(root, "metadata_v2.json"), JSON.stringify({ ...data, title: "Old title" }));
      fs.writeFileSync(path.join(root, "metadata_v10.json"), JSON.stringify(data));
      const pkg = loadYouTubePackage({ packageDir: root, videoPath: video });
      expect(pkg.title).toBe("Fixture title");
      expect(pkg.thumbnailPath).toBe(path.join(root, "thumb.jpg"));
      expect(pkg.description).toContain("0:00 Open");
      expect(pkg.privacy).toBe("private");
      expect(pkg.madeForKids).toBe(false);
      fs.writeFileSync(path.join(root, "PACKAGE_MANIFEST.json"), JSON.stringify({ ...data, title: "Manifest title", thumbnail: "thumb.jpg", chapters: "0:00 Open" }));
      expect(loadYouTubePackage({ packageDir: root, videoPath: video }).title).toBe("Manifest title");
    } finally { fs.rmSync(root, { recursive: true, force: true }); }
  });

  it("preserves the new-shape long description with Watch next, Chapters, question and multi-line Sources without duplicating Chapters", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-new-desc-"));
    try {
      const video = path.join(root, "video.mp4");
      fs.writeFileSync(video, "offline fixture");
      fs.mkdirSync(path.join(root, "Descriptions"));
      fs.mkdirSync(path.join(root, "Chapters"));
      const desc = [
        "Every big moon orbits the way its planet spins — except Triton. Neptune's largest moon orbits backwards.",
        "Watch next:\n- Why Does Pluto Have a Heart? → https://youtu.be/jaAIgi5WuSM",
        "Chapters\n0:00 A Moon Going the Wrong Way\n1:45 Captured From the Kuiper Belt\n4:10 Frozen Geysers",
        "Would you send the next outer-planet orbiter to Neptune and Triton or to Uranus?",
        "Sources:\nNASA Science (2024), Triton Facts — retrograde orbit and radius\nAgnor & Hamilton (2006), Nature 441 — binary capture model",
        "Image credits: NASA/JPL-Caltech (Voyager 2).",
        "Pictures: AI-generated scenes alongside NASA/ESA imagery. Facts: every number is checked against the sources listed above.",
        "#Triton #Neptune #Space",
      ].join("\n\n");
      fs.writeFileSync(path.join(root, "Descriptions", "triton_long_description_v01.txt"), desc);
      fs.writeFileSync(path.join(root, "Chapters", "triton_chapters_v01.txt"), "0:00 A Moon Going the Wrong Way\n1:45 Captured From the Kuiper Belt\n4:10 Frozen Geysers");
      fs.writeFileSync(path.join(root, "PACKAGE_MANIFEST.json"), JSON.stringify({
        format: "longform",
        title: "Why Neptune's Largest Moon Orbits Backwards",
        tags: ["triton", "neptune"],
      }));
      const pkg = loadYouTubePackage({ packageDir: root, videoPath: video });
      expect(pkg.description).toBe(desc);
      expect(pkg.description.match(/\bChapters\b/g)).toHaveLength(1);
      expect(pkg.description).toContain("Watch next:");
      expect(pkg.description).toContain("Sources:\nNASA Science (2024)");
    } finally { fs.rmSync(root, { recursive: true, force: true }); }
  });

  it("refuses a mismatched video when manifest declares masterSha256 and accepts the matching file", () => {
    const root = fs.mkdtempSync(path.join(os.tmpdir(), "yt-sha-"));
    try {
      const oldVideo = path.join(root, "v01d.mp4");
      const newVideo = path.join(root, "v02b.mp4");
      fs.writeFileSync(oldVideo, "v01d-bytes");
      fs.writeFileSync(newVideo, "v02b-bytes");
      const oldSha = crypto.createHash("sha256").update("v01d-bytes").digest("hex");
      const newSha = crypto.createHash("sha256").update("v02b-bytes").digest("hex");

      fs.writeFileSync(
        path.join(root, "PACKAGE_MANIFEST.json"),
        JSON.stringify({
          format: "longform",
          title: "Old v01d title",
          description: "Old v01d description",
          video: oldVideo,
          masterSha256: oldSha,
        }),
      );
      const v02bManifest = path.join(root, "PACKAGE_MANIFEST_v02b.json");
      fs.writeFileSync(
        v02bManifest,
        JSON.stringify({
          format: "longform",
          title: "New v02b title",
          description: "New v02b description",
          video: newVideo,
          masterSha256: newSha,
        }),
      );

      // Default manifest (v01d) must refuse v02b video
      expect(() =>
        loadYouTubePackage({ packageDir: root, videoPath: newVideo }),
      ).toThrow(/Refusing upload: video SHA-256 .* does not match manifest masterSha256/);

      // Matching --manifest (v02b) accepts v02b video and records verified sha256
      const pkg = loadYouTubePackage({
        packageDir: root,
        manifestPath: v02bManifest,
        videoPath: newVideo,
      });
      expect(pkg.title).toBe("New v02b title");
      expect(pkg.masterSha256).toBe(newSha);
      expect(pkg.sources.videoSha256).toBe(newSha);

      // Malformed masterSha256 is refused
      const badManifest = path.join(root, "PACKAGE_MANIFEST_bad.json");
      fs.writeFileSync(
        badManifest,
        JSON.stringify({
          format: "longform",
          title: "Bad hash",
          description: "Bad hash desc",
          video: newVideo,
          masterSha256: "not-a-sha",
        }),
      );
      expect(() =>
        loadYouTubePackage({ packageDir: root, manifestPath: badManifest, videoPath: newVideo }),
      ).toThrow(/Invalid manifest masterSha256/);
    } finally {
      fs.rmSync(root, { recursive: true, force: true });
    }
  });
});
