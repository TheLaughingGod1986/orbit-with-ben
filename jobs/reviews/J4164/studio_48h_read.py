"""Read-only Studio yta_web/join: impressions, CTR and views for each published long's first two Pacific dates."""
import sys, json, time, datetime as dt, urllib.request, zoneinfo
sys.path.insert(0, "scripts")
import studio_reach as sr
import websocket

ch, out = sys.argv[1], sys.argv[2]; only = set(sys.argv[3:])
info = sr.reach_channels()[ch]; port = info["port"]; uc = info["channel_id"]
tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
tab = next(t for t in tabs if t["type"] == "page" and "studio.youtube.com" in t["url"])
urllib.request.urlopen(f"http://127.0.0.1:{port}/json/activate/{tab['id']}").read()
ws = websocket.create_connection(tab["webSocketDebuggerUrl"], suppress_origin=True, timeout=60)
nid = [100]
def call(method, params=None, timeout=60):
    nid[0] += 1; i = nid[0]
    ws.send(json.dumps({"id": i, "method": method, "params": params or {}}))
    end = time.time() + timeout
    while time.time() < end:
        m = json.loads(ws.recv())
        if m.get("id") == i:
            if "error" in m: raise RuntimeError(m["error"])
            return m.get("result", {})
    raise TimeoutError(method)
def ev(expr):
    return call("Runtime.evaluate", {"expression": expr, "awaitPromise": True, "returnByValue": True}).get("result", {}).get("value")

d = json.load(open("05_Analytics/dashboard/data.json"))
videos = [v for c in d["channels"] if c["channel"] == ch for v in c["videos"] if v["format"] == "long"]
if only: videos = [v for v in videos if v["id"] in only]
EXPLORE = ("https://studio.youtube.com/video/{vid}/analytics/tab-reach_viewers/period-default/explore?entity_type=VIDEO&entity_id={vid}"
           "&time_period=4_weeks&explore_type=TABLE_AND_CHART&metric=VIDEO_THUMBNAIL_IMPRESSIONS&granularity=DAY"
           "&t_metrics=VIDEO_THUMBNAIL_IMPRESSIONS&t_metrics=VIDEO_THUMBNAIL_IMPRESSIONS_VTR&t_metrics=EXTERNAL_VIEWS"
           "&dimension=VIDEO&o_column=VIDEO_THUMBNAIL_IMPRESSIONS&o_direction=ANALYTICS_ORDER_DIRECTION_DESC")
call("Network.enable"); call("Page.enable")
ws.send(json.dumps({"id": 1, "method": "Page.navigate", "params": {"url": EXPLORE.format(vid=videos[0]['id'])}}))
tpl = None; end = time.time() + 30
while time.time() < end and not tpl:
    m = json.loads(ws.recv())
    if m.get("method") == "Network.requestWillBeSent":
        r = m["params"]["request"]
        if "yta_web/join" in r["url"] and "0__TOTALS_SUMS_QUERY_KEY" in (r.get("postData") or ""):
            h = {k.lower(): v for k, v in r["headers"].items()}
            tpl = {"url": r["url"], "auth": h.get("authorization", ""), "client": h.get("x-youtube-client-version", ""), "body": json.loads(r["postData"])}
call("Network.disable")
if not tpl: sys.exit("no yta_web/join template captured")
time.sleep(3)
seen = ev("(window.ytcfg && ytcfg.get('CHANNEL_ID')) || ''")
if seen != uc: sys.exit(f"wrong channel {seen}")
print("template ok; channel", seen, flush=True)
METRICS = ["VIDEO_THUMBNAIL_IMPRESSIONS", "VIDEO_THUMBNAIL_IMPRESSIONS_VTR", "EXTERNAL_VIEWS"]
pac = zoneinfo.ZoneInfo("America/Los_Angeles")
res = {}
for v in videos:
    pub = dt.datetime.fromisoformat(v["publishedAt"].replace("Z", "+00:00")).astimezone(pac).date()
    s, e = sr.window_ids(pub, pub + dt.timedelta(days=1))
    body = json.loads(json.dumps(tpl["body"]))
    node = next(n for n in body["nodes"] if n["key"] == "0__TOTALS_SUMS_QUERY_KEY")
    q = node["value"]["query"]
    assert [m["type"] for m in q["metrics"]] == METRICS, q["metrics"]
    q["restricts"] = [{"dimension": {"type": "VIDEO"}, "inValues": [v["id"]]}]
    q["timeRange"] = {"dateIdRange": {"inclusiveStart": s, "exclusiveEnd": e}}
    body["nodes"] = [node]
    js = "(async()=>{const r=await fetch(%s,{method:'POST',credentials:'include',headers:{'content-type':'application/json','authorization':%s,'x-youtube-client-version':%s},body:%s});return JSON.stringify({status:r.status,text:await r.text()});})()" % (
        json.dumps(tpl["url"]), json.dumps(tpl["auth"]), json.dumps(tpl["client"]), json.dumps(json.dumps(body)))
    w = json.loads(ev(js))
    open(f"/tmp/j4164/{ch}_{v['id']}.json", "w").write(w["text"])
    res[v["id"]] = {"status": w["status"], "start": pub.isoformat(), "s": s, "e": e}
    print(v["id"], pub, w["status"], w["text"][:600].replace("\n", " "), flush=True)
    time.sleep(0.3)
json.dump({"readAt": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "channel": ch, "videos": res, "templateKeys": list(tpl["body"].keys())}, open(out, "w"), indent=1)
