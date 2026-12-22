/**
 * Shorts that go to social and not to YouTube (Ben, 22 Dec 2026: "let's just post the shorts to social media channels
 * and link the full film on YouTube").
 *
 * The Short stays on YouTube as a Private upload with no go-public time: the mirror still reads its title, tags and
 * AI flag from there. `SOCIAL_ONLY.json`, beside the profile's BUFFER_POSTS.json, holds when it goes to social:
 *   { "version": 1, "videos": { "<youtube id>": { "at": "2026-12-23T11:30:00Z" } } }
 * The mirror then treats `at` as if it were the Short's go-public time, so captions, the full-film link, the
 * long-first rule, one post per network and the 7-day window all work as before. Without the record, taking a Short
 * off YouTube's schedule deletes its social posts at the next daily check. That is still right for a pulled Short.
 *
 * A time set on YouTube always wins: a Short put back on YouTube's schedule goes to social with it, as normal.
 */
import fs from "fs";
import type { YouTubeVideo } from "@/lib/publishing/buffer-mirror";

export type SocialOnly = Record<string, { at: string }>;

export function loadSocialOnly(file: string): SocialOnly {
  if (!fs.existsSync(file)) return {};
  const videos = (JSON.parse(fs.readFileSync(file, "utf8")) as { videos?: SocialOnly }).videos ?? {};
  for (const [id, v] of Object.entries(videos)) {
    if (!/^[\w-]{11}$/.test(id)) throw new Error(`${file}: ${id} is not a YouTube id`);
    if (!v?.at || !/(Z|[+-]\d\d:\d\d)$/.test(v.at) || Number.isNaN(Date.parse(v.at))) throw new Error(`${file}: ${id} needs "at" as a time with its zone`);
  }
  return videos;
}

/** The video as the mirror should see it: a Private, unscheduled Short on the list goes out at its social time. */
export function withSocialTime(video: YouTubeVideo, list: SocialOnly): YouTubeVideo {
  const at = list[video.id]?.at;
  if (!at || video.privacyStatus !== "private" || video.publishAt) return video;
  return { ...video, publishAt: new Date(at).toISOString() };
}
