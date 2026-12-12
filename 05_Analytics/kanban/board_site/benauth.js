// Ben's buttons with no code to type (Ben, 25 Oct 2026: "Just need to approve no need for code").
//
// Before: Approve / Request changes sent the board code (env BOARD_KEY) from the phone's localStorage, saved from a
// #k= link. Safari wipes script-written storage (ITP, 7 days without a visit) and a Home Screen copy has its own, so
// the code went missing and the page asked Ben to paste it.
//
// Now: the phone holds a long-lived, HttpOnly session cookie ("studio_ben", 400 days, renewed on every board load) that
// script can't read and ITP doesn't cap. It's set once by either
//   - a one-time "link this phone" link, /api/pair?n=<nonce>&e=<unix expiry>&s=<sig>, minted on the Mac mini by
//     scripts/board_pair_link.py: sig = base64url(HMAC-SHA256(HMAC-SHA256(WATCH_LINK_SECRET, "studio-pair-v1"),
//     "<n>.<e>")). Each nonce works once (recorded in the #219 store) and the link expires within 7 days; or
//   - any request that still carries the old board code (x-board-key), so a phone that has it upgrades silently.
// The cookie is "v1.<issued unix>.<HMAC-SHA256(HMAC-SHA256(BOARD_KEY, "studio-session-v1"), "v1.<issued>")>":
// nothing secret in it, and rotating BOARD_KEY in Cloudflare Pages logs every phone out. An anonymous visitor to the public board
// has neither, and their taps are refused (401) unless BOARD_OPEN_TAPS=1 (see the end of this file; off since 9 Nov 2026).
import { createHmac, randomBytes, timingSafeEqual } from "node:crypto";

export const COOKIE = "studio_ben";
export const COOKIE_MAX_AGE_S = 400 * 86400;     // the longest any browser keeps a cookie; renewed on each load
export const PAIR_MAX_AHEAD_S = 7 * 86400;

const b64 = (key, msg) => createHmac("sha256", key).update(msg).digest("base64url");
const same = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && timingSafeEqual(x, y); };

export function keyOk(given, ...keys) {
  return !!given && keys.some(k => !!k && same(given, k));
}

// ---- one-time pairing links
export function pairKey(watchSecret) { return createHmac("sha256", watchSecret).update("studio-pair-v1").digest(); }
export function signPair(watchSecret, n, e) { return b64(pairKey(watchSecret), `${n}.${e}`); }
export function pairOk(n, e, s, watchSecret, nowS = Math.floor(Date.now() / 1000)) {
  if (!watchSecret || !/^[A-Za-z0-9_-]{16,64}$/.test(String(n || "")) || !/^\d{9,11}$/.test(String(e || ""))
      || !/^[A-Za-z0-9_-]{20,64}$/.test(String(s || ""))) return false;
  const exp = Number(e);
  if (exp <= nowS || exp > nowS + PAIR_MAX_AHEAD_S) return false;
  return same(signPair(watchSecret, n, exp), s);
}

// ---- session cookie
function sessionKey(boardKey) { return createHmac("sha256", boardKey).update("studio-session-v1").digest(); }
export function makeSession(boardKey, nowS = Math.floor(Date.now() / 1000)) {
  const body = `v1.${nowS}`;
  return `${body}.${b64(sessionKey(boardKey), body)}`;
}
export function sessionValid(value, boardKey) {
  const m = /^v1\.(\d{9,11})\.([A-Za-z0-9_-]{20,64})$/.exec(String(value || ""));
  return !!(boardKey && m && same(b64(sessionKey(boardKey), `v1.${m[1]}`), m[2]));
}
export function readCookie(req, name = COOKIE) {
  const raw = String((req.headers && req.headers.cookie) || "");
  for (const part of raw.split(/;\s*/)) {
    const i = part.indexOf("=");
    if (i > 0 && part.slice(0, i) === name) return decodeURIComponent(part.slice(i + 1));
  }
  return "";
}
export function cookieHeader(value, maxAge = COOKIE_MAX_AGE_S) {
  return `${COOKIE}=${value}; Path=/; Max-Age=${maxAge}; HttpOnly; Secure; SameSite=Lax`;
}

// Is this request Ben's? Cookie first, then the old board code header. Returns "cookie", "key" or "".
export function benAuth(req, env = process.env) {
  if (sessionValid(readCookie(req), env.BOARD_KEY)) return "cookie";
  if (keyOk(req.headers && req.headers["x-board-key"], env.BOARD_KEY)) return "key";
  return "";
}

// Renew (or first set) the cookie on any request that proved it's Ben. Keeps the original issue time.
export function renewCookie(res, req, how, env = process.env) {
  if (!how || !env.BOARD_KEY) return;
  const cur = readCookie(req);
  res.setHeader("Set-Cookie", cookieHeader(how === "cookie" && sessionValid(cur, env.BOARD_KEY) ? cur : makeSession(env.BOARD_KEY)));
}

// ---- open taps: OFF unless BOARD_OPEN_TAPS=1 (security pass, 9 Nov 2026).
// History: Ben, 25 Oct 2026 13:34 ("I should just be able to click add comment, sent to agent or approve without this
// confirmation"): a tap from a browser with no studio_ben cookie was accepted and that browser was given the 400-day
// cookie. Both repos and this board's address are public, and the only guard was the Origin header, which any
// script can set. So anyone could record "[Ben] OK" on a film and be handed Ben's cookie, which also plays every
// private cut (api/watch.js). Now: an unlinked browser gets 401 and links once (a pair link from the Mac mini,
// scripts/board_pair_link.py, or the saved board link). A phone that already holds the cookie notices no change.
// If open taps are ever turned back on (BOARD_OPEN_TAPS=1 in Cloudflare Pages), an open tap still never gets the cookie.
export const OPEN_TAPS_PER_HOUR = 20;
export function openTaps(env = process.env) { return String(env.BOARD_OPEN_TAPS ?? "0").trim() === "1"; }

export function sameOrigin(req) {
  const h = req.headers || {}, host = String(h["x-forwarded-host"] || h.host || "").toLowerCase();
  const src = String(h.origin || h.referer || "");
  if (!host || !src) return false;
  try { return new URL(src).host.toLowerCase() === host; } catch (e) { return false; }
}

// Short, readable device name from the user agent ("iPhone Safari", "iPhone Gmail app", "Mac Chrome", …).
export function deviceName(ua) {
  const u = String(ua || "");
  const os = /iPhone/.test(u) ? "iPhone" : /iPad/.test(u) ? "iPad" : /Android/.test(u) ? "Android"
    : /Macintosh|Mac OS X/.test(u) ? "Mac" : /Windows/.test(u) ? "Windows" : /Linux/.test(u) ? "Linux" : "unknown device";
  const app = /GSA\//.test(u) ? "Google app" : /Gmail|GoogleMail/i.test(u) ? "Gmail app" : /CriOS|Chrome\//.test(u) ? "Chrome"
    : /FxiOS|Firefox\//.test(u) ? "Firefox" : /EdgiOS|Edg\//.test(u) ? "Edge"
    : /Version\/[\d.]+.*Safari\//.test(u) ? "Safari" : /AppleWebKit/.test(u) && /Mobile\//.test(u) ? "web app / in-app browser" : "browser";
  return `${os} ${app}`;
}

// The repo is public, so the IP is never written in clear: first 10 chars of HMAC(BOARD_KEY, ip).
export function clientIp(req) {
  const h = req.headers || {};
  return String(h["x-real-ip"] || String(h["x-forwarded-for"] || "").split(",")[0] || "").trim();
}
export function ipTag(ip, boardKey) {
  return ip ? "ip#" + createHmac("sha256", String(boardKey || "studio")).update("ip-v1:" + ip).digest("hex").slice(0, 10) : "ip#unknown";
}

// Ben's request? Like benAuth, but when open taps are on, a same-origin request without the cookie counts as "open".
export function tapAuth(req, env = process.env) {
  const how = benAuth(req, env);
  if (how) return how;
  return openTaps(env) && sameOrigin(req) ? "open" : "";
}

// Renew the cookie for a request that proved it's Ben (cookie or key). An "open" tap never gets one: it proved nothing.
export function setBenCookie(res, req, how, env = process.env) {
  if (!how || how === "open" || !env.BOARD_KEY) return;
  return renewCookie(res, req, how, env);
}

// ---- one-time link codes (J5551, 11-12 Dec 2026). On iOS the Home Screen web app keeps its own cookies, apart from
// Safari, and board.oppti.dev and studio-kanban.pages.dev are separate sites too. So a pair link opened in one jar
// links that jar only. Opening the pair link also shows a short code (8 characters, 10 minutes, works once); typing it
// into the board's "Link this phone" box sets the same studio_ben cookie in whichever browser or app sends it.
// The code is not stored anywhere: it is HMAC(BOARD_KEY, time slot), so the verifier recomputes the last 10 minutes of
// slots. "Works once" and the wrong-code cap are NOT read-modify-write on the #219 issue body (two requests could both
// read the same state, Chief review 11 Dec): each is an atomic create-if-absent of a GitHub label (api/checks.js
// claimOnce, 201 created / 422 already exists), so exactly one request wins a code and at most CODE_TRIES_PER_WINDOW
// guesses are checked per window, however many arrive at once and on however many Cloudflare instances.
export const CODE_TTL_S = 600;
export const CODE_SLOT_S = 2;
export const CODE_TRIES_PER_WINDOW = 5;
export const CODE_TRY_WINDOW_S = 600;
const CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";   // no 0/O, 1/I/L: easy to read off one screen, type on another
export function codeForSlot(boardKey, slot) {
  const d = createHmac("sha256", String(boardKey || "")).update("link-code-v2:" + slot).digest();
  return Array.from(d.subarray(0, 8), b => CODE_ALPHABET[b % CODE_ALPHABET.length]).join("");
}
export function normCode(s) { return String(s || "").toUpperCase().replace(/[^A-Z0-9]/g, ""); }
export function showCode(code) { return `${code.slice(0, 4)}-${code.slice(4)}`; }
// The code to show now (never stored or logged).
export function issueCode(boardKey, nowS = Math.floor(Date.now() / 1000)) { return codeForSlot(boardKey, Math.floor(nowS / CODE_SLOT_S)); }
// The slot a typed code belongs to if it is a code from the last CODE_TTL_S, else -1. Checks every slot (no early exit).
export function codeSlot(typed, boardKey, nowS = Math.floor(Date.now() / 1000)) {
  const code = normCode(typed);
  if (code.length !== 8 || !boardKey) return -1;
  const top = Math.floor(nowS / CODE_SLOT_S);
  let hit = -1;
  for (let s = top - Math.ceil(CODE_TTL_S / CODE_SLOT_S); s <= top; s++) if (same(codeForSlot(boardKey, s), code)) hit = s;
  return hit;
}
// Label names for the atomic claims: one per used code slot, and CODE_TRIES_PER_WINDOW per window for attempts.
export function codeUsedLabel(slot) { return `board-link-used-${slot}`; }
export function codeTryLabels(nowS = Math.floor(Date.now() / 1000)) {
  const w = Math.floor(nowS / CODE_TRY_WINDOW_S);
  return Array.from({ length: CODE_TRIES_PER_WINDOW }, (_, k) => `board-link-try-${w}-${k + 1}`);
}
// Redeem a typed code with claimOnce(name) -> true (created now) / false (already there). Takes an attempt slot first, so
// a guess is only checked if it got one. Returns "ok", "limited" or "bad".
export async function redeemCode(typed, boardKey, claimOnce, nowS = Math.floor(Date.now() / 1000)) {
  let tried = false;
  for (const name of codeTryLabels(nowS)) if (await claimOnce(name)) { tried = true; break; }
  if (!tried) return "limited";
  const slot = codeSlot(typed, boardKey, nowS);
  if (slot < 0) return "bad";
  return (await claimOnce(codeUsedLabel(slot))) ? "ok" : "bad";
}

// "web app" when the page told us it runs as the Home Screen app, "Safari"/other browser from the user agent.
export function deviceKind(req, app) {
  const name = deviceName(req.headers && req.headers["user-agent"]);
  return app === "webapp" ? name.replace(/ (Safari|web app \/ in-app browser)$/, "") + " Home Screen app"
    : app === "browser" ? name.replace(/ web app \/ in-app browser$/, " browser") : name;
}
