import json,random,sys
SEED=20261228
src=sys.argv[1]
d=json.load(open(src))
rng=random.Random(SEED)
pairs=[]
for h,c in d['channels'].items():
    if h.startswith('own:'): continue
    vs=sorted([v for v in d['videos'] if v['channelHandle']==h and v.get('views')],key=lambda v:-v['views'])
    n=len(vs); t=n//3
    top=vs[:t]; bot=vs[n-t:]
    cand=[(a,b) for a in top for b in bot if a['views']>=4*b['views']]
    near=[p for p in cand if p[0]['ageDays'] is not None and p[1]['ageDays'] is not None and abs(p[0]['ageDays']-p[1]['ageDays'])<=60]
    pool=near if len(near)>=5 else cand
    for attempt in range(2000):
        rng.shuffle(pool)
        used=set(); got=[]
        for a,b in pool:
            if a['videoId'] in used or b['videoId'] in used: continue
            used|={a['videoId'],b['videoId']}; got.append((a,b))
            if len(got)==5: break
        if len(got)==5: break
    for a,b in got:
        left_is_top=rng.random()<0.5
        L,R=(a,b) if left_is_top else (b,a)
        pairs.append(dict(channel=h,split=c['split'],niche=c['niche'],left=L['videoId'],right=R['videoId'],
            leftTitle=L['title'],rightTitle=R['title'],leftViews=L['views'],rightViews=R['views'],
            answer='L' if left_is_top else 'R',ratio=round(a['views']/b['views'],1),
            ageGap=None if a['ageDays'] is None or b['ageDays'] is None else abs(a['ageDays']-b['ageDays']),
            within60=bool(near) and len(near)>=5))
    print(h,len(got),'near' if pool is near else 'ANY',len(near),len(cand),file=sys.stderr)
order=list(range(len(pairs))); rng.shuffle(order)
pairs=[dict(pairs[i],pairId='P%02d'%(k+1)) for k,i in enumerate(order)]
json.dump(dict(seed=SEED,method='random.Random(20261228); own channels excluded; greedy draw retried until 5 disjoint pairs; top third / bottom third by views per channel; ratio>=4; |ageDays gap|<=60 when >=5 such pairs; no video reused; L/R by rng; pair order shuffled',pairs=pairs),open(sys.argv[2],'w'),indent=1)
