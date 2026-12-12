import json,subprocess,hashlib
C=json.load(open('curves6_2026-12-12.json'))
S=json.load(open('/Users/benjaminoats/YouTube/orbit-with-ben/05_Analytics/owb/studio_ctr.json'))
SV=S['videos']
cuts={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('cuts.tsv')}
def g(x,p,w): return 'PASS' if x>=p else ('WATCH' if x>=w else 'MISS')
def gv(x): return 'LOOP' if x>=100 else ('PASS' if x>=70 else ('WATCH' if x>=50 else 'MISS'))
out=[]
for v in C['ids']:
    _,f,sha,pk=cuts[v]
    h=hashlib.sha256(open(f,'rb').read()).hexdigest()
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    rows=C['curves'][v].get('rows') or []
    drops=sorted([(rows[i][0],round(rows[i-1][1]-rows[i][1],4)) for i in range(2,len(rows))],key=lambda x:-x[1])[:3]
    mx=drops[0][1] if drops else None
    ties=[(r,d) for r,d in drops if mx is not None and d==mx]
    s=SV[v]
    out.append(dict(id=v,file=f,sha_match=(h==sha),sha=h,exact_duration_s=round(dur,3),studio=s,studio_readAt=S['readAt'],
      stayed_grade=('too few' if s['views']<100 else g(s['stayedToWatch'],60,45)),viewed_grade=gv(s['avgViewPct']),
      api_basic=C['basic'][v]['rows'][0],steepest3=[dict(ratio=r,drop_pp=round(d*100,2),at_s=round(r*dur,2),from_s=round((r-0.01)*dur,2)) for r,d in drops],
      exact_ties=len(ties),curve_points=len(rows),first=rows[0] if rows else None,last=rows[-1] if rows else None))
    print(v,out[-1]['sha_match'],round(dur,2),s['stayedToWatch'],out[-1]['stayed_grade'],s['avgViewPct'],out[-1]['viewed_grade'],[(x['from_s'],x['at_s'],x['drop_pp']) for x in out[-1]['steepest3']])
json.dump(out,open('lab_rows.json','w'),indent=1)
