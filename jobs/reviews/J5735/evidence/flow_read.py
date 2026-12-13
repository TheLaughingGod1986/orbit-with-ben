"""J5735 read-only (copied from J5719) Flow read under the shared writer lock: Ultra, balance, pending, liability,
all active reservations, displayed Veo 3.1 - Lite price at x1 / 8s / 720p / 16:9 Frames mode.
No Create click, no reservation, no generation. Adapted from ~/_desk/J5706/flow_read.py."""
import importlib.util, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
HOS = Path.home()/"YouTube/History Of Science"
P1 = HOS/"02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
sys.path.insert(0, str(HOS/"04_Audio/tools")); sys.path.insert(0, str(P1.parent))
spec = importlib.util.spec_from_file_location("p1", P1); p1 = importlib.util.module_from_spec(spec); sys.modules["p1"] = p1; spec.loader.exec_module(p1)
import orbit_flow_veo_ui as flow
from playwright.sync_api import sync_playwright
now = lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
out = {"job": "J5735", "read_at_start": now(), "create_clicks": 0, "reservations_written": 0, "spend_credits": 0,
       "lock": "SharedFlowAccounting() writer lock held for the whole read"}
RES_JS = r"""() => { const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
 const t=e=>(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ');
 const sel=[...document.querySelectorAll('[aria-selected="true"],[aria-checked="true"],[aria-pressed="true"]')].filter(vis).map(t);
 const b=document.body.innerText;
 return {selected:[...new Set(sel)].filter(s=>s.length<60), res_tokens:[...new Set(b.match(/\b(360p|480p|720p|1080p|4K)\b/g)||[])],
  pill:[...new Set(b.match(/Video[^\n]{0,40}(720p|1080p)[^\n]{0,20}/g)||[])],
  price:[...new Set(b.match(/Generating will use [\d,]+ credits?/g)||[])]}; }"""
with p1.SharedFlowAccounting() as acc:
    s = acc.snapshot()
    out["shared_ledger_under_lock"] = {"pending": s["pending"], "liability": s["liability"], "spent": s.get("spent"),
        "active_reservations": {k: v for k, v in s["reservations"].items() if v.get("active")},
        "inactive_reservation_count": sum(1 for v in s["reservations"].values() if not v.get("active"))}
    with sync_playwright() as pw:
        br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
        page = p1.open_flow_page(br, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until="domcontentloaded", timeout=120_000))
        raw = page.evaluate(p1.BALANCE_EVIDENCE_JS, None)
        out["host"] = raw.get("host"); out["balances_dom"] = raw.get("balances"); out["account_count"] = len(raw.get("accounts") or [])
        ent = p1._read_still_entitlement(page)
        out["entitlement"] = {k: v for k, v in ent.items() if "account" not in k and k != "monotonic"}
        p1._close_flow_overlays(page)
        if "/project/" not in (page.url or ""): flow.ensure_project(page)
        m = flow.MODEL_VEO_LITE
        flow.configure_veo_settings(page, model=m, frames_mode=True, ingredients_mode=False, allow_omni=False)
        page.wait_for_timeout(800)
        opened = p1._open_settings_trigger_if_needed(page); page.wait_for_timeout(800)
        ev = page.evaluate(p1.CREATE_EVIDENCE_JS, None); ev.pop("accounts", None)
        ev["settings_opened"] = opened; ev["resolution_read"] = page.evaluate(RES_JS)
        out["veo_lite"] = ev
        p1._close_flow_overlays(page)
        out["balance_end"] = p1.read_live_balance(page)
    s2 = acc.snapshot()
    out["shared_ledger_end_unchanged"] = (s2["pending"], s2["liability"], s2["reservations"]) == (s["pending"], s["liability"], s["reservations"])
out["read_at_end"] = now()
js = json.dumps(out, indent=1, default=str)
assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", js), "account address leaked"
print(js)
