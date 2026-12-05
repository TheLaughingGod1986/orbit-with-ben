# Dependency: `ya` is the local read-only YouTube Analytics helper at ~/_desk/J4857/ya.py on the Mini
# (not committed). It exchanges GOOGLE_CLIENT_ID / GOOGLE_CLIENT_SECRET / YT_ANALYTICS_REFRESH_TOKEN_OWB
# from 07_Content-Ops/.env for an access token and GETs youtubeanalytics.googleapis.com/v2/reports with
# ids=channel==MINE, returning the JSON body or {"error": code, "body": text}. To rerun, run this script
# from a directory holding ya.py. The committed curves8_2026-12-05.json is the raw response of the
# 2026-12-05T14:40:14Z run; J4857 rev3 did not repeat the API read.
import json,datetime
from ya import q
IDS=["2YiV_zDgLJg","Dm4xsF1Ateg","_dVWVUnbDzA","GbELka8Yu9U","aAUgIGEuPwQ","MScK2CK2ZFg","xvarZP2aYyE","BLCuJ4EKic4"]
out={"requested_at":datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),"ids":IDS,"curves":{},"basic":{},"params":{}}
for v in IDS:
    p=dict(startDate="2026-10-01",endDate="2026-12-04",metrics="audienceWatchRatio,relativeRetentionPerformance",dimensions="elapsedVideoTimeRatio",filters=f"video=={v}",sort="elapsedVideoTimeRatio")
    out["params"][v]=p
    r=q(**p); out["curves"][v]=r
    b=q(startDate="2026-10-01",endDate="2026-12-04",metrics="views,averageViewDuration,averageViewPercentage,subscribersGained",filters=f"video=={v}")
    out["basic"][v]=b
    print(v,'rows',len(r.get('rows') or []),'err',r.get('error'),'basic',b.get('rows'))
json.dump(out,open('curves8_2026-12-05.json','w'),indent=1)
