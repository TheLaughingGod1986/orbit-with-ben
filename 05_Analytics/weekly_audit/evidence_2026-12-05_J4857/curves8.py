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
