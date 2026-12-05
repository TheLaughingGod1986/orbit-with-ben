import json,subprocess
C=json.load(open('curves8_2026-12-05.json'))
L={r['id']:r for r in json.load(open('lab_rows.json'))}
cuts={l.split('\t')[0]:l.rstrip('\n').split('\t')[1] for l in open('cuts.tsv')}
def g(x,p,w): return 'PASS' if x>=p else ('WATCH' if x>=w else 'MISS')
out=[]
for v in C['ids']:
    rows=C['curves'][v]['rows']; f=cuts[v]
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    drops=sorted([(rows[i][0],round(rows[i-1][1]-rows[i][1],4)) for i in range(2,len(rows))],key=lambda x:-x[1])[:3]
    b=C['basic'][v]['rows'][0]; s=L[v]['studio']
    out.append(dict(id=v,title=L[v]['title'],published=L[v]['published'],exact_duration_s=round(dur,3),api_length_s_raw=L[v]['length_s'],
      api_basic_raw=dict(zip(['views','averageViewDuration','averageViewPercentage','subscribersGained'],b)),
      studio_0707Z=s,stayed_grade=g(s['stayedToWatch'],60,45),viewed_grade=g(s['avgViewPct'],70,60),
      steepest3=[dict(ratio=r,drop=d,at_s=round(r*dur,2)) for r,d in drops],
      first_point=rows[0],last_point=rows[-1],sample_note='too few (<100 views)' if s['views']<100 else ''))
    print(v,round(dur,2),s['stayedToWatch'],out[-1]['stayed_grade'],s['avgViewPct'],out[-1]['viewed_grade'],[(r,d,round(r*dur,1)) for r,d in drops])
json.dump(out,open('lab_rows_v2.json','w'),indent=1)
