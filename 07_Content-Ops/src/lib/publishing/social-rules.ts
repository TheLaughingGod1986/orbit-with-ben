/**
 * Distribution rules for Orbit and History of Science social posts (Ben, 28 Dec 2026). Facebook views fell 78% and 94%
 * in 28 days: the same films came round every few days, under templated captions that carried links.
 *
 * - One post a day on each account (London days), and never the same film or topic within 14 days.
 * - Captions under 400 characters with fewer than 6 hashtags, opening on a written hook. The film's link never goes in
 *   the caption: it is the first comment (`Plan.firstComment`).
 * - Instagram and Threads go first. Facebook, the test surface, follows two hours later.
 *
 * Field Order History keeps its own playbook and does not use this file.
 */
export const REPEAT_DAYS = 14;
export const CAPTION_MAX = 399;
export const HASHTAG_MAX = 5;
export const FACEBOOK_DELAY_MS = 2 * 60 * 60 * 1000;
/** Marks a refusal that is a rule working, not a fault: the daily check lists it as held and does not fail. */
export const HELD = "held by the social rules: ";

const DAY_MS = 24 * 60 * 60 * 1000;

/** Subjects that count as the same topic whichever film they come from. */
const TOPICS: Record<string, RegExp> = {
  mercury: /\bmercury\b/i, venus: /\bvenus\b/i, mars: /\b(mars|ingenuity|perseverance|curiosity rover)\b/i, jupiter: /\bjupiter\b/i,
  saturn: /\bsaturn'?s? (rings?|loses?)\b/i, titan: /\btitan\b/i, europa: /\beuropa\b/i, uranus: /\b(uranus|miranda)\b/i, neptune: /\bneptune\b/i,
  pluto: /\bpluto\b/i, moon: /\bthe moon\b/i, apophis: /\bapophis\b/i, betelgeuse: /\bbetelgeuse\b/i, gliese710: /\bgliese 710\b/i,
  geminids: /\bgeminids?\b/i, quadrantids: /\bquadrantids?\b/i, magneticfield: /\bmagnetic (field|flip|pole)/i,
  earthspin: /\bearth('s)? (stopped|slowing|spin)/i, blackhole: /\bblack holes?\b/i, andromeda: /\bandromeda\b/i,
  newton: /\bnewton\b/i, halley: /\bhalley\b/i, franklin: /\b(franklin|leyden jar|lightning rod)\b/i, smallpox: /\b(smallpox|variolation)\b/i,
};

export const topicsOf = (text: string): string[] => Object.keys(TOPICS).filter((t) => TOPICS[t].test(text));

/** What is known about a video already posted or about to be. `film` is its long's id (its own id for a long). */
export type SocialSubject = { film: string; title: string; hook?: string };

export type RecentPost = SocialSubject & { videoId: string; at: string };

const londonDay = (ms: number) => new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/London" }).format(ms);
const plain = (text: string | undefined) => (text ?? "").toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();

/** Why this post would break the daily limit or repeat something, judged against one account's other posts. */
export function repeatProblems(subject: SocialSubject, at: number, others: RecentPost[]): string[] {
  const out: string[] = [];
  const topics = topicsOf(subject.title);
  for (const o of others) {
    const when = Date.parse(o.at);
    if (Number.isNaN(when)) continue;
    const day = londonDay(when);
    if (plain(subject.hook) && plain(subject.hook) === plain(o.hook)) out.push(`the same caption opening as ${o.videoId} (${day})`);
    if (day === londonDay(at)) out.push(`${o.videoId} already posts on ${day}`);
    if (Math.abs(at - when) > REPEAT_DAYS * DAY_MS) continue;
    const shared = topics.filter((t) => topicsOf(o.title).includes(t));
    if (o.film === subject.film) out.push(`the same film as ${o.videoId} (${day}), within ${REPEAT_DAYS} days`);
    else if (shared.length) out.push(`${shared.join(" and ")} was in ${o.videoId} (${day}), within ${REPEAT_DAYS} days`);
  }
  return [...new Set(out)];
}

/** The caption: hook, question, the voice disclosure and hashtags. The question, then hashtags, give way to the limit. */
export function rulesCaption(o: { hook: string; question?: string; disclosure?: string; tags: string[] }): string {
  const tags = o.tags.slice(0, HASHTAG_MAX);
  const join = (question: string | undefined, t: string[]) => [o.hook.trim(), question?.trim(), o.disclosure, t.join(" ")].filter(Boolean).join("\n\n");
  const full = join(o.question, tags);
  if (full.length <= CAPTION_MAX) return full;
  while (tags.length > 1 && join(undefined, tags).length > CAPTION_MAX) tags.pop();
  return join(undefined, tags);
}

/** What is wrong with a finished caption. */
export function captionRuleProblems(text: string): string[] {
  const out: string[] = [];
  if (text.length > CAPTION_MAX) out.push(`the caption is ${text.length} characters; it must be under ${CAPTION_MAX + 1}`);
  const tags = text.match(/#[\p{L}\p{N}_]+/gu)?.length ?? 0;
  if (tags > HASHTAG_MAX) out.push(`the caption has ${tags} hashtags; it must have fewer than ${HASHTAG_MAX + 1}`);
  if (/https?:\/\/|youtu\.be|youtube\.com/i.test(text)) out.push("the caption has a link; the film's link goes in the first comment");
  return out;
}
