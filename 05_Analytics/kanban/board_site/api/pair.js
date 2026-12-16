// One-time "link this phone" for Ben's board buttons (see ../benauth.js). GET shows a tiny page whose script POSTs the
// same query back, so a chat app's link preview (which doesn't run script) can't use the link up. POST checks the
// signature and expiry, records the nonce in the #219 store so the link works once, sets the studio_ben cookie and
// answers {ok}. Nothing is approved here; it only lets this phone's Approve / Request changes buttons post.
// J5551 (11 Dec 2026): opening the link also shows a one-time code (../benauth.js issueCode). The board's "Link this
// phone" box POSTs {code} here (no query), which sets the cookie in whichever browser or Home Screen app sent it.
import { benAuth, pairOk, makeSession, cookieHeader, renewCookie, issueCode, redeemCode, showCode, CODE_TTL_S } from "../benauth.js";
import { loadStore, saveStore, claimOnce } from "./checks.js";

const page = (title, body, script = "") => `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>${title}</title><style>body{font:17px -apple-system,system-ui,sans-serif;background:#0f1218;color:#e8e8ea;
margin:0;display:grid;place-items:center;min-height:100vh;text-align:center;padding:24px}a{color:#7cc4ff}</style></head>
<body><div><h2 id="h">${title}</h2><p id="p">${body}</p></div>${script}</body></html>`;

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("Referrer-Policy", "no-referrer");
  const q = req.query || {};
  try {
    if (req.method === "GET") {
      res.setHeader("Content-Type", "text/html; charset=utf-8");
      // J6139 (16 Dec 2026): Ben's Safari sat on "One moment." for good, so the POST now gives up after 15 s with a
      // Try again button (same POST, same link), and retries once by itself if the page comes back into view while
      // still waiting (iOS can freeze a background tab mid-request). Answers from an abandoned try are ignored.
      const script = `<script>
(function () {
  var url = location.pathname + location.search, H = document.getElementById("h"), P = document.getElementById("p");
  var tryNo = 0, ctl = null, timer = null, waiting = false, finished = false, autoRetried = false;
  function giveUp(msg) {
    waiting = false; tryNo++; if (ctl) { try { ctl.abort(); } catch (e) {} } ctl = null; clearTimeout(timer);
    H.textContent = "Linking this phone…"; P.textContent = msg;
    var b = document.createElement("button"); b.id = "again"; b.type = "button"; b.textContent = "Try again";
    b.style.cssText = "display:block;margin:18px auto 0;font:600 17px -apple-system,system-ui,sans-serif;padding:12px 28px;border:0;border-radius:10px;background:#7cc4ff;color:#0f1218";
    b.onclick = send; P.appendChild(b);
  }
  function send() {
    if (waiting || finished) return;
    waiting = true; var me = ++tryNo;
    H.textContent = "Linking this phone…"; P.textContent = "One moment.";
    ctl = typeof AbortController === "function" ? new AbortController() : null;
    timer = setTimeout(function () { if (me === tryNo) giveUp("The board didn't answer. Tap Try again."); }, 15000);
    var opts = { method: "POST", credentials: "same-origin" }; if (ctl) opts.signal = ctl.signal;
    fetch(url, opts)
      .then(r => r.json().then(j => ({ r, j })))
      .then(({ r, j }) => {
        if (me !== tryNo) return;
        clearTimeout(timer); waiting = false; finished = true; ctl = null;
        if (r.ok && j.ok && j.code) { history.replaceState(null, "", "/api/pair");
          H.textContent = "This browser is linked";
          P.innerHTML = "If you use the board from the Home Screen app, open it now and type this code in its <b>Link this phone</b> box (works once, for 10 minutes):<br><br><span style=\\"font:600 34px ui-monospace,Menlo,monospace;letter-spacing:4px\\">" + j.code + "</span><br><br><a href=\\"/\\">Open the board here instead</a>"; }
        else if (r.ok && j.ok) { H.textContent = "This phone is linked";
          P.textContent = "Approve and Request changes now work with one tap. Opening the board…";
          history.replaceState(null, "", "/api/pair"); setTimeout(() => location.replace("/"), 1200); }
        else { H.textContent = "Link not used";
          P.textContent = (j && j.error) || "Something went wrong."; }
      }).catch(() => { if (me === tryNo) giveUp("No connection. Tap Try again."); });
  }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState !== "visible" || !waiting || autoRetried) return;
    autoRetried = true; waiting = false; tryNo++; if (ctl) { try { ctl.abort(); } catch (e) {} } ctl = null; clearTimeout(timer);
    send();
  });
  send();
})();
</script>`;
      return res.status(200).send(page("Linking this phone…", "One moment.", script));
    }
    if (req.method !== "POST") return res.status(405).json({ error: "GET or POST" });
    if (!process.env.BOARD_KEY || !process.env.WATCH_LINK_SECRET) return res.status(500).json({ error: "board isn't set up for linking" });
    const now = Math.floor(Date.now() / 1000);
    const n = String(q.n || ""), e = String(q.e || "");
    // A typed code from the board's "Link this phone" box: POST {code}, no link in the query.
    if (!n && !e) {
      let b = {};
      try { b = typeof req.body === "string" ? JSON.parse(req.body || "{}") : (req.body || {}); } catch (err) { b = {}; }
      if (!b.code) return res.status(400).json({ error: "Type the code shown by your link." });
      const how0 = benAuth(req);
      if (how0) { renewCookie(res, req, how0); return res.status(200).json({ ok: true, already: true }); }
      const got = await redeemCode(b.code, process.env.BOARD_KEY, claimOnce, now);
      if (got === "limited") return res.status(429).json({ error: "Too many wrong codes. Wait 10 minutes, then open the link file again for a new code." });
      if (got !== "ok") return res.status(401).json({ error: "That code isn't right or has expired (codes last 10 minutes and work once). Open the link file again for a new one." });
      res.setHeader("Set-Cookie", cookieHeader(makeSession(process.env.BOARD_KEY)));
      console.log("pair: linked a browser with a code");
      return res.status(200).json({ ok: true });
    }
    // Already linked (e.g. tapped twice): nothing to use up, but still hand out a code for the Home Screen app.
    const how = benAuth(req);
    if (how) {
      renewCookie(res, req, how);
      if (!pairOk(n, e, q.s, process.env.WATCH_LINK_SECRET)) return res.status(200).json({ ok: true, already: true });
      const code = issueCode(process.env.BOARD_KEY, now);
      return res.status(200).json({ ok: true, already: true, code: showCode(code), codeTtl: CODE_TTL_S });
    }
    if (!pairOk(n, e, q.s, process.env.WATCH_LINK_SECRET))
      return res.status(401).json({ error: "This link has expired or isn't valid. Ask the Chief for a new one." });
    const { state } = await loadStore();
    state.pairs = (state.pairs || []).filter(p => p && Number(p.e) > now);
    if (state.pairs.some(p => p.n === n)) return res.status(401).json({ error: "This link was already used. Ask the Chief for a new one." });
    state.pairs.push({ n, e: Number(e), at: new Date().toISOString() });
    await saveStore(state);
    const code = issueCode(process.env.BOARD_KEY, now);
    res.setHeader("Set-Cookie", cookieHeader(makeSession(process.env.BOARD_KEY)));
    console.log("pair: linked a phone");
    return res.status(200).json({ ok: true, code: showCode(code), codeTtl: CODE_TTL_S });
  } catch (err) {
    return res.status(500).json({ error: String(err && err.message || err).slice(0, 200) });
  }
}
