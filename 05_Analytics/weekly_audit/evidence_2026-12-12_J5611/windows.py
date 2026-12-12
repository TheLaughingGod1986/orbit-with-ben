import json,datetime as D
from ya import q
M="views,estimatedMinutesWatched,subscribersGained,subscribersLost"
r=q(startDate="2026-09-01",endDate="2026-12-11",metrics=M,dimensions="day",sort="day")
json.dump(r,open('daily_0901_1211.json','w'))
rows={x[0]:x[1:] for x in r['rows']}
last=max(rows); print('last settled day returned:',last,'rows',len(rows))
def win(end,n):
    e=D.date.fromisoformat(end); days=[(e-D.timedelta(i)).isoformat() for i in range(n)]
    miss=[d for d in days if d not in rows]
    s=[sum(rows[d][i] for d in days if d in rows) for i in range(4)]
    return dict(start=days[-1],end=end,n_rows=n-len(miss),missing=miss,views=s[0],minutes=s[1],net_subs=s[2]-s[3])
L=D.date.fromisoformat(last)
out={'queried_at':D.datetime.utcnow().isoformat()+'Z','request':'2026-09-01..2026-12-11 day','last_row':last,
 'w7':win(last,7),'w7_prev':win((L-D.timedelta(7)).isoformat(),7),
 'w28':win(last,28),'w28_prev':win((L-D.timedelta(28)).isoformat(),28)}
# whole-window aggregate (no day dim) as cross-check
for k in ('w7','w28'):
    a=q(startDate=out[k]['start'],endDate=out[k]['end'],metrics=M)
    out[k]['aggregate_check']=a.get('rows')
json.dump(out,open('windows.json','w'),indent=1); print(json.dumps(out,indent=1))
