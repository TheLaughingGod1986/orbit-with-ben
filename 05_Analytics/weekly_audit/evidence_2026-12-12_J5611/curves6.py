import json,datetime
from ya import q
IDS=["71tXqugE-AI","5qw8oW5Pwpc","BTuL_QBbEgY","fpc_Z3RkN_U","lsOCcIYCud0","8A81QH9kNAA"]
out={"requested_at":datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),"ids":IDS,"curves":{},"basic":{},"params":{}}
for v in IDS:
    p=dict(startDate="2026-10-01",endDate="2026-12-11",metrics="audienceWatchRatio,relativeRetentionPerformance",dimensions="elapsedVideoTimeRatio",filters=f"video=={v}",sort="elapsedVideoTimeRatio")
    out["params"][v]=p
    r=q(**p); out["curves"][v]=r
    b=q(startDate="2026-10-01",endDate="2026-12-11",metrics="views,averageViewDuration,averageViewPercentage,subscribersGained",filters=f"video=={v}")
    out["basic"][v]=b
    print(v,'rows',len(r.get('rows') or []),'err',r.get('error'),'basic',b.get('rows'))
json.dump(out,open('curves6_2026-12-12.json','w'),indent=1)
