// Ben's ticks on the Studio Kanban's "Ready for you to check" card (OK / needs a change), replacing the claude.ai
// artifact's checks/* store. GET returns them all; POST {id, doc} or {id, delete:true} with header x-board-key
// (env BOARD_KEY; Ben's board link carries it as #k=...) writes one. The Mac mini's scripts/board_publish.py copies
// them into board.json, so the Chief sees them on the board-data branch too.
//
// Storage (15 Oct 2026): the body of one GitHub issue, orbit-with-ben #219, written with env BOARD_GH_TOKEN (the same
// token that posts Ben's taps to the Chief's thread). The Vercel Blob store used before was suspended on the Hobby plan
// (limits exceeded), so every tap failed with "blob read 403". The issue body holds one fenced JSON block,
// {checks, history}: a read is one GitHub call, a write one PATCH. Free, no new account, nothing to suspend.
//
// The change stamp: the issue's updated_at is the version. GET ?stamp=1 answers {version} only, and GET returns
// stampUrl pointing there, so the Mini's every-minute check stays one small read (scripts/board_publish.py).

import { tapAuth, setBenCookie, deviceName, deviceKind, clientIp, ipTag, OPEN_TAPS_PER_HOUR } from "../benauth.js";

const STORE = ["TheLaughingGod1986/orbit-with-ben", 219];
const HISTORY_KEEP = 150;
const AUDIT_KEEP = 100;
const BODY_MAX = 60000;          // GitHub caps an issue body at 65,536 characters
const HANDLED_KEEP_DAYS = 30;    // handled ticks older than this are pruned
// Ben's buttons go straight to the Chief (Ben, 10 Oct): every Approve / Request changes / Undo is also posted on the
// Chief's thread, OWB on the month's studio thread on orbit-with-ben (#1775 since 6 Dec 2026) and HOS on
// history-of-science #694 (since 20 Nov 2026; #180 full at 2,500 comments), with env BOARD_GH_TOKEN (a fine-grained GitHub token that can comment on those two repos;
// never in the page or the repo). Prefix: "[Ben] " then OK / changes / undo, so the Chief's thread watch takes it as
// Ben's word. The OWB number must equal scripts/thread.json's and HOS must equal channels/hos/channel.json's desk.number:
// test_board_publish.py fails when either thread rolls over and this line is not changed with it.
// WW2 posts to the Orbit studio thread until the channel has its own, so BOARD_GH_TOKEN needs no access to ww2-channel.
const THREADS = { OWB: ["TheLaughingGod1986/orbit-with-ben", 1775], HOS: ["TheLaughingGod1986/history-of-science", 694], WW2: ["TheLaughingGod1986/orbit-with-ben", 1775] };

function londonTime(iso) {
  try { return new Date(iso).toLocaleString("en-GB", { timeZone: "Europe/London", weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }); }
  catch (e) { return iso; }
}

export function benLine(id, doc, prev, via = "") {
  const [ch, film] = String(id).split("-");
  // S1..S8 = the standalone Shorts (Ben, 15 Oct); J0940 / J0937.2 = a job waiting on Ben (awaits_ben, 25 Oct 2026)
  if (!THREADS[ch] || !/^(\d{3}|S\d{1,2}|J\d{3,5}(\.\d{1,2})?)$/.test(film || "")) return null;
  const d0 = doc || prev || {};
  const about = d0.what ? ` (${String(d0.what).slice(0, 200)})` : "";
  const what = `${ch === "WW2" ? "WW2 " : ""}${film}${d0.version ? " " + d0.version : ""}${about}`;
  const tail = `\n\n(Studio Kanban button, ${londonTime((doc && doc.at) || new Date().toISOString())} London${via ? "; " + via : ""})`;
  if (!doc) return prev && !prev.handled ? `[Ben] undo ${what}: ignore my ${prev.verdict === "ok" ? "OK" : "change request"} from the board.${tail}` : null;
  if (doc.handled) return null;
  const job = /^J/.test(film) ? `\n\nRelease held job ${String(d0.job || film.split(".")[0]).slice(0, 12)}.` : "";
  if (doc.verdict === "ok") return `[Ben] OK ${what}: watched it, looks good.${job}${tail}`;
  const fx = Array.isArray(doc.fixes) ? doc.fixes : [];
  const list = fx.map((f, i) => `${i + 1}. ${f.t ? f.t + " " : ""}${String(f.text || "").slice(0, 1000)}`).join("\n") || String(doc.note || "").slice(0, 4000);
  return `[Ben] changes ${what}:\n${list}${tail}`;
}

function gh(path, init = {}) {
  const token = process.env.BOARD_GH_TOKEN;
  if (!token) throw new Error("BOARD_GH_TOKEN isn't set");
  return fetch(`https://api.github.com/${path}`, { ...init, headers: { authorization: `Bearer ${token}`,
    accept: "application/vnd.github+json", "user-agent": "studio-kanban", "content-type": "application/json" } });
}

async function postToChief(id, body) {
  const [repo, n] = THREADS[String(id).split("-")[0]];
  const r = await gh(`repos/${repo}/issues/${n}/comments`, { method: "POST", body: JSON.stringify({ body }) });
  if (r.ok) return `posted on ${repo.split("/")[1]} #${n}`;
  const why = await r.text().catch(() => "");
  return `not posted: GitHub ${r.status} ${why.slice(0, 160)}`;
}

async function checkThreads() {
  const out = {};
  for (const [ch, [repo, n]] of Object.entries(THREADS)) {
    const rRead = await gh(`repos/${repo}/issues/${n}`);
    // An empty JSON object {} has no `body` field, so GitHub validates repo access + `issues=write` permission first
    // (returning 403/404 if missing) and then stops at 422 Validation Failed without ever creating a comment.
    const rWrite = await gh(`repos/${repo}/issues/${n}/comments`, { method: "POST", body: "{}" });
    const rContents = await gh(`repos/${repo}/git/ref/heads/main`);
    const hdr = r => (r && r.headers && typeof r.headers.get === "function" ? r.headers.get("x-accepted-github-permissions") || "" : "");
    const readText = rRead.ok ? "" : (await rRead.text().catch(() => "")).slice(0, 160);
    const writeText = rWrite.status === 422 ? "" : (await rWrite.text().catch(() => "")).slice(0, 160);
    out[ch] = {
      repo, issue: n,
      readStatus: rRead.status,
      writeProbeStatus: rWrite.status,
      canPostComment: rWrite.status === 422,
      contentsReadStatus: rContents.status,
      acceptedPermissions: hdr(rWrite) || hdr(rRead),
      readError: readText,
      writeError: writeText,
    };
  }
  return out;
}

const ID = /^[A-Za-z0-9_.-]{1,48}$/;

// The store issue's body: a note, then one ```json fenced block.
export function parseStore(body) {
  const m = String(body || "").match(/```json\s*([\s\S]*?)```/);
  const j = m ? JSON.parse(m[1]) : {};
  return { checks: j.checks && typeof j.checks === "object" ? j.checks : {}, history: Array.isArray(j.history) ? j.history : [],
    pairs: Array.isArray(j.pairs) ? j.pairs : [], audit: Array.isArray(j.audit) ? j.audit : [],
    codes: Array.isArray(j.codes) ? j.codes : [], codeFails: Array.isArray(j.codeFails) ? j.codeFails : [] };
}

// Keeps the body under GitHub's cap: drop handled ticks older than HANDLED_KEEP_DAYS, then trim history, then fail loudly.
export function pruneState(state, now = Date.now()) {
  const checks = {};
  for (const [id, d] of Object.entries(state.checks)) {
    const old = d && d.handled && now - new Date(d.at || 0).getTime() > HANDLED_KEEP_DAYS * 86400000;
    if (!old) checks[id] = d;
  }
  // pairs: used one-time "link this phone" nonces (api/pair.js), kept until their link would have expired anyway
  const pairs = (state.pairs || []).filter(p => p && Number(p.e) * 1000 > now).slice(-50);
  // audit: taps from browsers without the studio_ben cookie ("open" taps, ../benauth.js): when, card, device, hashed IP
  const audit = (state.audit || []).slice(-AUDIT_KEEP);
  // codes: hashes of unexpired one-time link codes (api/pair.js, J5551); codeFails: times of wrong codes, last hour
  const codes = (state.codes || []).filter(c => c && Number(c.e) * 1000 > now).slice(-10);
  const codeFails = (state.codeFails || []).filter(t => Number(t) * 1000 > now - 3600000).slice(-50);
  return { checks, history: state.history.slice(-HISTORY_KEEP), pairs, audit, codes, codeFails };
}

export function renderStore(state, now = Date.now()) {
  let st = pruneState(state, now);
  // Backticks are written as \u0060 so a note can never close the ```json fence (JSON.parse reads them back).
  const json = s => JSON.stringify(s).replace(/`/g, "\\u0060");
  while (json(st).length > BODY_MAX && st.history.length) st = { ...st, history: st.history.slice(Math.ceil(st.history.length / 2)) };
  if (json(st).length > BODY_MAX) throw new Error("store full: too many open ticks for one issue body");
  return "Studio Kanban stores Ben's OK / Request changes buttons in this issue's body (15 Oct 2026: replaces the " +
    "suspended Vercel Blob store). Only the board's `/api/checks` writes it. Don't edit by hand.\n\n```json\n" +
    json(st) + "\n```\n";
}

export async function loadStore() { return load(); }
export async function saveStore(state) { return save(state); }

async function load() {
  const r = await gh(`repos/${STORE[0]}/issues/${STORE[1]}`);
  if (!r.ok) throw new Error(`store read ${r.status}`);
  const issue = await r.json();
  return { version: issue.updated_at || "", state: parseStore(issue.body) };
}

async function save(state) {
  const r = await gh(`repos/${STORE[0]}/issues/${STORE[1]}`, { method: "PATCH", body: JSON.stringify({ body: renderStore(state) }) });
  if (!r.ok) throw new Error(`store write ${r.status} ${(await r.text().catch(() => "")).slice(0, 120)}`);
  return (await r.json()).updated_at || "";
}

async function readBody(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") return JSON.parse(req.body || "{}");
  const chunks = [];
  for await (const c of req) chunks.push(c);
  return JSON.parse(Buffer.concat(chunks).toString() || "{}");
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("Access-Control-Allow-Origin", "*");
  try {
    // Ben is the phone with the studio_ben cookie (or the old board code); see ../benauth.js. Renewed on every load.
    // Open taps are off unless BOARD_OPEN_TAPS=1 (9 Nov 2026): a browser without the cookie gets 401 and links once.
    // Even when they are on, an open tap is recorded as "new device" and never receives the cookie.
    const how = tapAuth(req);
    setBenCookie(res, req, how);
    const via = how === "open" ? `new device: ${deviceName(req.headers["user-agent"])}, ${ipTag(clientIp(req), process.env.BOARD_KEY)}` : "";
    if (req.method === "GET") {
      const { version, state } = await load();
      if (req.query && req.query.stamp) return res.status(200).json({ version });
      const stampUrl = `https://${req.headers.host}/api/checks?stamp=1`;
      return res.status(200).json({ checks: state.checks, at: new Date().toISOString(), version, stampUrl, ben: !!how });
    }
    if (req.method !== "POST") return res.status(405).json({ error: "GET or POST" });
    const b = await readBody(req).catch(() => ({}));
    if (!how) {
      // J5551: say which jar refused (Home Screen app or a browser) and log a real refused tap in the audit, with the
      // device kind and a hashed IP only. Dry runs and anything over the hourly cap are not written.
      const app = b && b.app === "webapp" ? "webapp" : b && b.app === "browser" ? "browser" : "";
      const device = deviceKind(req, app);
      if (!b.dryRun && ID.test(String(b.id || ""))) {
        try {
          const { state } = await load();
          const hourAgo = Date.now() - 3600000;
          if ((state.audit || []).filter(a => Date.parse(a.at) > hourAgo).length < OPEN_TAPS_PER_HOUR) {
            state.audit = [...(state.audit || []), { at: new Date().toISOString(), id: b.id, op: "refused", device,
              host: String(req.headers.host || "").slice(0, 40), ip: ipTag(clientIp(req), process.env.BOARD_KEY) }];
            await save(state);
          }
        } catch (e) { console.log(`checks: refused tap not audited: ${String(e && e.message || e).slice(0, 120)}`); }
      }
      console.log(`checks ${String(b.id || "").slice(0, 48)} refused: not linked (${device})`);
      const where = app === "webapp" ? "the Home Screen app" : `this browser (${device})`;
      return res.status(401).json({ linked: false, device, app,
        error: `Not linked in ${where} yet. Open the link file, then type the code it shows in the Link this phone box.` });
    }
    if (!ID.test(String(b.id || ""))) return res.status(400).json({ error: "bad id" });
    // dryRun: proves this phone can post (auth + id + the line it would post) without saving or posting anything.
    if (b.dryRun) {
      const doc = b.doc && typeof b.doc === "object" ? b.doc : null;
      const out = { ok: true, dryRun: true, auth: how, wouldPost: doc ? benLine(b.id, doc, null, via) : null };
      if (b.checkThreads) out.threads = await checkThreads();
      return res.status(200).json(out);
    }
    const { state } = await load();
    const prev = state.checks[b.id] || null;
    if (how === "open") {
      const hourAgo = Date.now() - 3600000;
      if ((state.audit || []).filter(a => Date.parse(a.at) > hourAgo).length >= OPEN_TAPS_PER_HOUR)
        return res.status(429).json({ error: "Too many taps from new devices this hour. Try again later." });
    }
    if (b.delete) {
      delete state.checks[b.id];
    } else {
      const doc = b.doc && typeof b.doc === "object" ? b.doc : null;
      if (!doc || JSON.stringify(doc).length > 16000) return res.status(400).json({ error: "bad doc" });
      state.checks[b.id] = doc;
    }
    const at = new Date().toISOString();
    state.history = [...state.history, { id: b.id, op: b.delete ? "delete" : "set", at, verdict: b.doc?.verdict || "" }];
    if (how === "open") state.audit = [...(state.audit || []), { at, id: b.id, op: b.delete ? "delete" : (b.doc?.verdict || "set"),
      device: deviceName(req.headers["user-agent"]), ip: ipTag(clientIp(req), process.env.BOARD_KEY) }];
    // A failed save never loses Ben's word: the tap still goes to the Chief's thread, and the reply says it wasn't stored.
    let saved = "";
    await save(state).catch(e => { saved = String(e && e.message || e).slice(0, 160); });
    // Post once per real change (a re-save of the same tick has the same `at`).
    const doc = b.delete ? null : state.checks[b.id];
    const line = doc && prev && prev.at === doc.at && prev.verdict === doc.verdict ? null : benLine(b.id, doc, prev, via);
    let chief = "";
    if (line) chief = await postToChief(b.id, saved ? `${line}\n\n(Not saved on the board: ${saved}. Act on this post.)` : line)
      .catch(e => `not posted: ${String(e && e.message || e).slice(0, 100)}`);
    if (saved) { console.log(`checks ${b.id} not stored: ${saved}; chief: ${chief}`); return res.status(200).json({ ok: true, stored: false, error: saved, checks: state.checks, chief }); }
    if (line) console.log(`checks ${b.id} ${b.delete ? "delete" : (doc || {}).verdict} (${how}${via ? ", " + via : ""}): ${chief}`);   // shows in worker logs
    return res.status(200).json({ ok: true, checks: state.checks, chief });
  } catch (e) {
    return res.status(500).json({ error: String(e && e.message || e).slice(0, 300) });
  }
}
