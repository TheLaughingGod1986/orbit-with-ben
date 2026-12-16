"""Ben's one-tap board buttons (25 Oct 2026): no code prompt, cookie session, one-time pairing link (benauth.js)."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "05_Analytics/kanban/board_site"
sys.path.insert(0, str(HERE))
import board_pair_link as bpl  # noqa: E402


class PageNeverAsksForACode(unittest.TestCase):
    def test_no_prompt_anywhere(self):
        for f in ("studio_app.js",):
            js = (SITE / f).read_text()
            self.assertNotIn("prompt(", js, f)
            self.assertIn('credentials: "same-origin"', js, f)

    def test_checks_api_uses_benauth_and_has_dry_run(self):
        js = (SITE / "api/checks.js").read_text()
        self.assertIn("const how = tapAuth(req);", js)
        self.assertIn("if (!how) {", js)
        self.assertLess(js.index("if (!how) {"), js.index("return res.status(401)"))
        self.assertLess(js.index("return res.status(401)"), js.index("if (b.dryRun) {"))
        self.assertIn("b.dryRun", js)
        self.assertLess(js.index("if (b.dryRun) {"), js.rindex("await save(state)"))   # a tick is never saved before a dry run returns

    def test_no_dialogs_on_the_buttons(self):
        # Ben, 25 Oct 13:34: Approve / Request changes / comment / Send to the Chief just go, with a toast, never a dialog
        for f in ("studio_app.js",):
            js = (SITE / f).read_text()
            for bad in ("alert(", "confirm(", "isn't linked", "NOT_LINKED"):
                self.assertNotIn(bad, js, f"{f}: {bad}")
            self.assertIn("sent ✓", js.lower(), f)
        for p in ("studio_app.html",):
            page = (SITE.parent / p).read_text()
            self.assertNotIn("alert(", page)
            self.assertNotIn("confirm(", page)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class OpenTapsNode(unittest.TestCase):
    """Open taps are off by default (9 Nov 2026): a browser without the cookie is refused. With BOARD_OPEN_TAPS=1 it is
    accepted and audited, but never given the cookie."""
    OPEN = 'process.env.BOARD_OPEN_TAPS = "1";'

    HANDLER = """import handler from "./api/checks.js";
const posted = [], patched = [];
let body = "x\\n\\n```json\\n" + JSON.stringify({ checks: {}, history: [], pairs: [], audit: __AUDIT__ }) + "\\n```\\n";
globalThis.fetch = async (url, init = {}) => {
  if (/comments$/.test(url)) { posted.push(JSON.parse(init.body).body); return { ok: true, json: async () => ({}) }; }
  if (init.method === "PATCH") { body = JSON.parse(init.body).body; patched.push(body); return { ok: true, json: async () => ({ updated_at: "t2" }) }; }
  return { ok: true, json: async () => ({ updated_at: "t1", body }) };
};
process.env.BOARD_KEY = "k1"; process.env.BOARD_GH_TOKEN = "t";
__ENV__
const headers = Object.assign({ host: "board.example", origin: "https://board.example",
  "user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148",
  "x-forwarded-for": "203.0.113.7" }, __HDR__);
const out = { headers: {} };
const res = { setHeader(k, v) { out.headers[k.toLowerCase()] = v; }, status(c) { out.status = c; return this; }, json(j) { out.json = j; return this; } };
await handler({ method: "POST", headers, query: {}, body: __BODY__ }, res);
console.log(JSON.stringify({ status: out.status, json: out.json, cookie: out.headers["set-cookie"] || "", posted, patched }));"""

    def run_handler(self, body, hdr=None, env="", audit="[]"):
        code = (self.HANDLER.replace("__BODY__", json.dumps(body)).replace("__HDR__", json.dumps(hdr or {}))
                .replace("__ENV__", env).replace("__AUDIT__", audit))
        out = subprocess.run(["node", "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, check=True)
        return json.loads(out.stdout.strip().splitlines()[-1])   # the handler's own log lines come first

    doc = {"film": "OWB:S3", "version": "v04", "verdict": "ok", "fixes": [], "note": "", "at": "2026-10-25T13:40:00Z"}

    def test_an_unlinked_browser_is_refused_by_default_and_gets_no_cookie(self):
        for body in ({"id": "OWB-S3", "dryRun": True, "doc": self.doc}, {"id": "OWB-S3", "doc": self.doc}, {"id": "!"}):
            r = self.run_handler(body)
            self.assertEqual(r["status"], 401, body); self.assertEqual(r["cookie"], "")
            self.assertEqual(r["posted"], [])
            self.assertFalse(r["json"]["linked"])
            self.assertEqual(r["patched"], [])   # J5551: a refused tap never rewrites the store (it goes to the log)

    def test_refused_tap_says_which_jar(self):
        r = self.run_handler({"id": "OWB-S3", "doc": self.doc, "app": "webapp"})
        self.assertEqual(r["status"], 401)
        self.assertIn("Home Screen app", r["json"]["error"]); self.assertIn("type the code", r["json"]["error"])
        self.assertEqual(r["json"]["device"], "iPhone Home Screen app"); self.assertEqual(r["patched"], [])
        safari = {"user-agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"}
        r = self.run_handler({"id": "OWB-S3", "doc": self.doc, "app": "browser"}, safari)
        self.assertIn("iPhone Safari", r["json"]["error"])

    def test_dry_run_from_uncookied_phone_succeeds_when_open_taps_are_on(self):
        r = self.run_handler({"id": "OWB-S3", "dryRun": True, "doc": self.doc}, env=self.OPEN)
        self.assertEqual(r["status"], 200)
        self.assertTrue(r["json"]["ok"]); self.assertEqual(r["json"]["auth"], "open")
        self.assertTrue(r["json"]["wouldPost"].startswith("[Ben] OK S3 v04"))
        self.assertIn("new device: iPhone web app / in-app browser, ip#", r["json"]["wouldPost"])
        self.assertNotIn("203.0.113.7", json.dumps(r))
        self.assertEqual(r["cookie"], "")   # an open tap proved nothing, so it never becomes a session
        self.assertEqual(r["posted"], []); self.assertEqual(r["patched"], [])

    def test_real_tap_posts_ben_ok_and_audits(self):
        r = self.run_handler({"id": "OWB-S3", "doc": self.doc}, env=self.OPEN)
        self.assertEqual(r["cookie"], "")
        self.assertEqual(r["status"], 200)
        self.assertEqual(len(r["posted"]), 1)
        self.assertTrue(r["posted"][0].startswith("[Ben] OK S3 v04"))
        self.assertIn("new device", r["posted"][0])
        self.assertIn('"audit":[{', r["patched"][0]); self.assertIn('"device":"iPhone', r["patched"][0])
        self.assertNotIn("203.0.113.7", r["patched"][0] + r["posted"][0])

    def test_cookied_tap_is_not_marked_new(self):
        r0 = self.node_session()
        r = self.run_handler({"id": "OWB-S3", "doc": self.doc}, {"cookie": "studio_ben=" + r0})
        self.assertTrue(r["posted"][0].startswith("[Ben] OK S3 v04"))
        self.assertNotIn("new device", r["posted"][0])
        self.assertNotIn('"device"', r["patched"][0])

    def node_session(self):
        out = subprocess.run(["node", "--input-type=module", "-e", 'import { makeSession } from "./benauth.js"; console.log(makeSession("k1"));'],
                             cwd=SITE, capture_output=True, text=True, check=True)
        return out.stdout.strip()

    def test_kill_switch_locks_again(self):
        r = self.run_handler({"id": "OWB-S3", "dryRun": True, "doc": self.doc}, env='process.env.BOARD_OPEN_TAPS = "0";')
        self.assertEqual(r["status"], 401); self.assertEqual(r["cookie"], "")

    def test_cross_site_post_refused(self):
        r = self.run_handler({"id": "OWB-S3", "dryRun": True, "doc": self.doc}, {"origin": "https://evil.example"}, env=self.OPEN)
        self.assertEqual(r["status"], 401)

    def test_rate_limit(self):
        import datetime
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        audit = json.dumps([{"at": now, "id": "OWB-001", "op": "ok"}] * 20)
        r = self.run_handler({"id": "OWB-S3", "doc": self.doc}, audit=audit, env=self.OPEN)
        self.assertEqual(r["status"], 429); self.assertEqual(r["posted"], [])


@unittest.skipUnless(shutil.which("node"), "node not installed")
class LinkCode(unittest.TestCase):
    """J5551: the pair link shows a one-time code; typing it in the Home Screen app links that app's own cookie jar.
    Single use and the attempt cap rest on GitHub's create-label 201/422, mocked here with a Set and forced overlaps."""
    RUN = """import pair from "./api/pair.js";
import { makeSession, signPair, issueCode, codeForSlot, CODE_SLOT_S } from "./benauth.js";
let body = "x\\n\\n```json\\n" + JSON.stringify({ checks: {}, history: [], pairs: [], audit: [] }) + "\\n```\\n";
const patched = [], labels = new Set(), tick = () => new Promise(r => setTimeout(r, 1));
globalThis.fetch = async (url, init = {}) => {
  await tick();                                   // every GitHub call yields, so overlapping requests interleave
  if (/\\/labels$/.test(url)) { const n = JSON.parse(init.body).name; await tick();
    if (labels.has(n)) return { ok: false, status: 422, json: async () => ({}) }; labels.add(n); return { ok: true, status: 201, json: async () => ({}) }; }
  if (init.method === "PATCH") { body = JSON.parse(init.body).body; patched.push(body); return { ok: true, status: 200, json: async () => ({ updated_at: "t2" }) }; }
  return { ok: true, status: 200, json: async () => ({ updated_at: "t1", body }) };
};
process.env.BOARD_KEY = "k1"; process.env.BOARD_GH_TOKEN = "t"; process.env.WATCH_LINK_SECRET = "w1";
// Keep overlapping requests in one rate-limit window, even at a wall-clock boundary.
const fixedNow = Date.now(); Date.now = () => fixedNow;
const now = Math.floor(fixedNow / 1000);
async function call(query, reqBody, cookie = "") {
  const out = { headers: {} };
  const res = { setHeader(k, v) { out.headers[k.toLowerCase()] = v; }, status(c) { out.status = c; return this; },
    json(j) { out.json = j; return this; }, send(b) { out.body = b; return this; } };
  await pair({ method: "POST", headers: { host: "board.example", cookie }, query, body: reqBody === undefined ? undefined : JSON.stringify(reqBody) }, res);
  return { status: out.status, json: out.json, cookie: out.headers["set-cookie"] || "" };
}
const link = { n: "abcdefghijklmnopqrstuv", e: String(now + 3600) }; link.s = signPair("w1", link.n, link.e);
const out = [];
__STEPS__
console.log(JSON.stringify({ out, patched, labels: [...labels] }));"""

    def run_steps(self, steps):
        code = self.RUN.replace("__STEPS__", steps)
        r = subprocess.run(["node", "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout.strip().splitlines()[-1])

    def test_link_shows_code_and_code_links_another_jar_once(self):
        r = self.run_steps("""const a = await call(link); out.push(a);
out.push(await call({}, { code: a.json.code.toLowerCase() }));
out.push(await call({}, { code: a.json.code }));""")
        a, b, c = r["out"]
        self.assertEqual(a["status"], 200); self.assertRegex(a["json"]["code"], r"^[A-HJKMNP-Z2-9]{4}-[A-HJKMNP-Z2-9]{4}$")
        self.assertTrue(a["cookie"].startswith("studio_ben=v1."))
        self.assertEqual(b["status"], 200); self.assertTrue(b["json"]["ok"])
        self.assertTrue(b["cookie"].startswith("studio_ben=v1.")); self.assertIn("HttpOnly", b["cookie"])
        self.assertEqual(c["status"], 401); self.assertEqual(c["cookie"], "")              # single use
        code = a["json"]["code"].replace("-", "")
        for x in r["patched"] + r["labels"]: self.assertNotIn(code, x)                    # the code is never stored

    def test_overlapping_redeems_of_one_code_link_exactly_once(self):
        r = self.run_steps("""const code = issueCode("k1", now);
const rs = await Promise.all([1, 2, 3, 4].map(() => call({}, { code })));
out.push(...rs.map(x => [x.status, !!x.cookie]));""")
        self.assertEqual(sorted(map(tuple, r["out"])), [(200, True), (401, False), (401, False), (401, False)])

    def test_overlapping_wrong_guesses_are_capped(self):
        r = self.run_steps("""const rs = await Promise.all(Array.from({ length: 8 }, () => call({}, { code: "ZZZZZZZZ" })));
out.push(...rs.map(x => x.status));
out.push((await call({}, { code: issueCode("k1", now) })).status);""")
        self.assertEqual(sorted(r["out"][:8]), [401] * 5 + [429] * 3)
        self.assertEqual(r["out"][8], 429)                                                  # cap holds even for a right code

    def test_expired_code_refused(self):
        r = self.run_steps("""out.push((await call({}, { code: codeForSlot("k1", Math.floor((now - 700) / CODE_SLOT_S)) })).status);
out.push((await call({}, { code: codeForSlot("k1", Math.floor((now - 500) / CODE_SLOT_S)).toLowerCase() })).status);""")
        self.assertEqual(r["out"], [401, 200])

    def test_code_redeem_never_rewrites_the_store(self):
        r = self.run_steps("""out.push((await call({}, { code: issueCode("k1", now) })).status);""")
        self.assertEqual(r["out"], [200]); self.assertEqual(r["patched"], [])           # approvals can't be overwritten

    def test_used_link_gives_no_code_and_linked_browser_gets_one(self):
        r = self.run_steps("""const a = await call(link); out.push(a); out.push(await call(link));
out.push(await call(link, undefined, "studio_ben=" + makeSession("k1")));""")
        self.assertEqual(r["out"][1]["status"], 401); self.assertNotIn("code", r["out"][1]["json"])
        self.assertEqual(r["out"][2]["status"], 200); self.assertIn("code", r["out"][2]["json"])


@unittest.skipUnless(shutil.which("node"), "node not installed")
class PairPageScript(unittest.TestCase):
    """J6139 (16 Dec 2026): Ben's pair link sat on "One moment." forever. The J5551 page script had \\" inside the
    template literal, which served bare quotes: a syntax error, so the script never ran. These tests run the served
    script itself in a fake page with fake timers: it must parse, give up after 15 s with Try again (same POST),
    retry once on coming back into view, and ignore answers from an abandoned try."""
    RUN = r"""import vm from "node:vm";
import pair from "./api/pair.js";
const out0 = {}; const res = { setHeader() {}, status(c) { out0.status = c; return this; }, send(b) { out0.body = b; return this; } };
await pair({ method: "GET", headers: {}, query: { n: "N", e: "1", s: "S" } }, res);
const js = out0.body.match(/<script>([\s\S]*)<\/script>/)[1];
let clock = 0; const timers = []; const posts = []; const log = []; let replaced = null, path = "/api/pair?n=N&e=1&s=S";
const el = id => ({ id, textContent: "", innerHTML: "", kids: [], appendChild(k) { this.kids.push(k); } });
const H = el("h"), P = el("p"); const listeners = {};
const doc = { visibilityState: "visible", getElementById: id => (id === "h" ? H : P),
  createElement: () => ({ style: {}, onclick: null }), addEventListener: (t, f) => { listeners[t] = f; } };
class AC { constructor() { this.signal = { aborted: false }; } abort() { this.signal.aborted = true; } }
const ctx = { document: doc, AbortController: AC, location: { pathname: "/api/pair", search: "?n=N&e=1&s=S", replace: u => { replaced = u; } },
  history: { replaceState: (a, b, u) => { path = u; } }, clearTimeout: t => { if (t) t.dead = true; },
  setTimeout: (f, ms) => { const t = { at: clock + ms, f, dead: false }; timers.push(t); return t; },
  fetch: (url, opts) => new Promise((ok, no) => { posts.push({ url, opts, ok, no }); }) };
vm.createContext(ctx); vm.runInContext(js, ctx);
const flush = () => new Promise(r => setImmediate(r));
const advance = async ms => { clock += ms; for (const t of timers) if (!t.dead && t.at <= clock) { t.dead = true; t.f(); } await flush(); };
const answer = async (i, status, j) => { posts[i].ok({ ok: status < 400, status, json: async () => j }); await flush(); await flush(); };
const snap = what => log.push({ what, h: H.textContent, p: P.textContent, html: P.innerHTML, button: P.kids.length ? P.kids[P.kids.length - 1].textContent : null,
  posts: posts.length, aborted: posts.map(x => !!(x.opts.signal && x.opts.signal.aborted)), path, replaced });
__STEPS__
console.log(JSON.stringify({ status: out0.status, log, urls: posts.map(x => x.url), methods: posts.map(x => x.opts.method) }));"""

    def run_steps(self, steps):
        r = subprocess.run(["node", "--input-type=module", "-e", self.RUN.replace("__STEPS__", steps)], cwd=SITE,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout.strip().splitlines()[-1])

    def test_served_script_parses(self):
        r = self.run_steps('snap("start");')
        self.assertEqual(r["status"], 200)
        self.assertEqual(r["log"][0]["p"], "One moment."); self.assertEqual(r["log"][0]["posts"], 1)
        self.assertEqual(r["urls"], ["/api/pair?n=N&e=1&s=S"]); self.assertEqual(r["methods"], ["POST"])

    def test_timeout_shows_try_again_which_resends_the_same_post(self):
        r = self.run_steps("""await advance(14999); snap("14.9s"); await advance(1); snap("15s");
P.kids[0].onclick(); snap("tapped"); await answer(1, 200, { ok: true, code: "ABCD-EFGH" }); snap("answered");
await answer(0, 401, { error: "late answer from the abandoned try" }); snap("late");""")
        a, b, c, d, e = r["log"]
        self.assertEqual(a["p"], "One moment."); self.assertIsNone(a["button"])
        self.assertEqual(b["p"], "The board didn't answer. Tap Try again."); self.assertEqual(b["button"], "Try again")
        self.assertEqual(b["aborted"], [True])
        self.assertEqual(c["posts"], 2); self.assertEqual(c["p"], "One moment.")
        self.assertEqual(r["urls"], ["/api/pair?n=N&e=1&s=S"] * 2); self.assertEqual(r["methods"], ["POST"] * 2)
        self.assertEqual(d["h"], "This browser is linked"); self.assertIn("ABCD-EFGH", d["html"]); self.assertEqual(d["path"], "/api/pair")
        self.assertEqual(e["h"], "This browser is linked")                                   # the late 401 is ignored

    def test_coming_back_into_view_retries_once_while_waiting(self):
        r = self.run_steps("""await advance(5000); listeners.visibilitychange(); snap("visible1");
listeners.visibilitychange(); snap("visible2"); await answer(1, 200, { ok: true, already: true }); snap("ok");
await advance(1200); snap("later"); listeners.visibilitychange(); snap("visible3");""")
        a, b, c, d, e = r["log"]
        self.assertEqual(a["posts"], 2); self.assertEqual(a["aborted"], [True, False])
        self.assertEqual(b["posts"], 2)                                                      # only once
        self.assertEqual(c["h"], "This phone is linked"); self.assertEqual(d["replaced"], "/")
        self.assertEqual(e["posts"], 2)

    def test_no_retry_on_view_when_not_waiting_and_refusals_have_no_button(self):
        r = self.run_steps("""await answer(0, 401, { error: "This link was already used. Ask the Chief for a new one." }); snap("used");
listeners.visibilitychange(); await advance(20000); snap("after");""")
        a, b = r["log"]
        self.assertEqual(a["h"], "Link not used"); self.assertIn("already used", a["p"]); self.assertIsNone(a["button"])
        self.assertEqual(b["posts"], 1); self.assertEqual(b["h"], "Link not used")           # the stale 15 s timer is cleared

    def test_network_error_offers_try_again(self):
        r = self.run_steps("""posts[0].no(new TypeError("Load failed")); await flush(); await flush(); snap("err");""")
        self.assertEqual(r["log"][0]["p"], "No connection. Tap Try again."); self.assertEqual(r["log"][0]["button"], "Try again")


@unittest.skipUnless(shutil.which("node"), "node not installed")
class BenAuthNode(unittest.TestCase):
    def node(self, code):
        out = subprocess.run(["node", "--input-type=module", "-e", code], cwd=SITE, capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    def test_python_link_matches_server_check(self):
        link, e = bpl.pair_link("test-secret", 7, nonce="abcdefghijklmnopqrstuv")
        q = dict(p.split("=", 1) for p in link.split("?", 1)[1].split("&"))
        r = self.node(f"""import {{ pairOk }} from "./benauth.js";
const q = {json.dumps(q)};
console.log(JSON.stringify({{ good: pairOk(q.n, q.e, q.s, "test-secret"), wrongSecret: pairOk(q.n, q.e, q.s, "x"),
  tampered: pairOk(q.n + "x", q.e, q.s, "test-secret"), expired: pairOk(q.n, q.e, q.s, "test-secret", Number(q.e) + 1),
  tooFar: pairOk(q.n, String(Number(q.e) + 86400 * 8), q.s, "test-secret") }}));""")
        self.assertEqual(r, {"good": True, "wrongSecret": False, "tampered": False, "expired": False, "tooFar": False})

    def test_session_cookie(self):
        r = self.node("""import { makeSession, sessionValid, benAuth, cookieHeader } from "./benauth.js";
const s = makeSession("k1");
const env = { BOARD_KEY: "k1" };
console.log(JSON.stringify({ ok: sessionValid(s, "k1"), rotated: sessionValid(s, "k2"), forged: sessionValid("v1.1761390000.AAAAAAAAAAAAAAAAAAAAAAAA", "k1"),
  cookie: benAuth({ headers: { cookie: "a=b; studio_ben=" + s } }, env), key: benAuth({ headers: { "x-board-key": "k1" } }, env),
  anon: benAuth({ headers: {} }, env), wrongKey: benAuth({ headers: { "x-board-key": "nope" } }, env),
  hdr: cookieHeader("v").includes("HttpOnly; Secure; SameSite=Lax") }));""")
        self.assertEqual(r, {"ok": True, "rotated": False, "forged": False, "cookie": "cookie", "key": "key",
                             "anon": "", "wrongKey": "", "hdr": True})

    def test_store_keeps_used_pair_nonces_until_expiry(self):
        r = self.node("""import { parseStore, renderStore } from "./api/checks.js";
const now = Date.now();
const body = renderStore({ checks: {}, history: [], pairs: [{ n: "old", e: Math.floor(now / 1000) - 10 }, { n: "live", e: Math.floor(now / 1000) + 99 }] }, now);
console.log(JSON.stringify(parseStore(body).pairs.map(p => p.n)));""")
        self.assertEqual(r, ["live"])


if __name__ == "__main__":
    unittest.main()
