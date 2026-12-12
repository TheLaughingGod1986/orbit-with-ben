import json
from ya import q
W={'w7':('2026-12-03','2026-12-09'),'w7_prev':('2026-11-26','2026-12-02'),'w28':('2026-11-12','2026-12-09')}
out={}
for k,(s,e) in W.items():
    out[k]={
     'traffic':q(startDate=s,endDate=e,metrics='views,estimatedMinutesWatched',dimensions='insightTrafficSourceType',sort='-views'),
     'creator':q(startDate=s,endDate=e,metrics='views,estimatedMinutesWatched,subscribersGained',dimensions='creatorContentType',sort='-views'),
    }
out['search_w28']=q(startDate='2026-11-12',endDate='2026-12-09',metrics='views',dimensions='insightTrafficSourceDetail',filters='insightTrafficSourceType==YT_SEARCH',sort='-views',maxResults=15)
out['search_w7']=q(startDate='2026-12-03',endDate='2026-12-09',metrics='views',dimensions='insightTrafficSourceDetail',filters='insightTrafficSourceType==YT_SEARCH',sort='-views',maxResults=15)
out['videos_w7']=q(startDate='2026-12-03',endDate='2026-12-09',metrics='views,estimatedMinutesWatched,averageViewPercentage,averageViewDuration,subscribersGained',dimensions='video',sort='-views',maxResults=40)
out['videos_w28']=q(startDate='2026-11-12',endDate='2026-12-09',metrics='views,estimatedMinutesWatched,averageViewPercentage,averageViewDuration,subscribersGained',dimensions='video',sort='-views',maxResults=50)
json.dump(out,open('traffic_2026-12-12.json','w'),indent=1)
for k in ('w7','w7_prev','w28'):
    print(k,'traffic',out[k]['traffic'].get('rows') or out[k]['traffic'])
    print(k,'creator',out[k]['creator'].get('rows') or out[k]['creator'])
print('search28',out['search_w28'].get('rows') or out['search_w28'])
print('search7',out['search_w7'].get('rows') or out['search_w7'])
