import json,sys,pathlib,re,copy
sys.path.insert(0,'scripts'); import topic_wave as tw
d=json.load(open('05_Analytics/scorecard/scores.json'))
row=next(r for r in d['items'] if r['id']=='WW2:026')
cfg=tw.validate_config(row['topicResearch']); tw.check_reviewed(row['topicResearch'],row)
print('validate_config + check_reviewed: OK', cfg['phrases'], cfg['gapPhrase'])
for ph in cfg['phrases']: print(' pattern matches',repr(ph),bool(re.search(cfg['pattern'],ph,re.I)))

base='./jobs/reviews/J6749/'
for f in ['api_runs/WW2-026.json','api_runs_2026-12-23/WW2-026.json','api_runs_2026-12-23/WW2-026-pages2.json']:
    p=pathlib.Path(base+f); ev=json.loads(p.read_text())
    sp=ev.get('searchPages') or []
    print('\n',f,'phrases',ev.get('phrases'),'gapPhrase',ev.get('gapPhrase'),'complete',ev.get('complete'),'coverageComplete',ev.get('coverageComplete'),'readAt',ev.get('readAt'))
    for s in sp: print('   searched',repr(s['phrase']),s['order'],s['duration'],'pages',len(s['pages']),'hasMore(last)',s['pages'][-1]['hasMore'])
    try: tw.bind_evidence(copy.deepcopy(ev),'WW2:026',cfg); print('   bind_evidence: ACCEPTED (bad)')
    except ValueError as e: print('   bind_evidence REFUSED:',e)
    try: tw.migrate_evidence(copy.deepcopy(ev),p,'WW2:026',cfg,'J7302 demo'); print('   migrate_evidence: ACCEPTED (bad)')
    except Exception as e: print('   migrate_evidence REFUSED:',type(e).__name__,e)
    # tampered: claim new phrase without a search -> still must not be coverage
    fake=copy.deepcopy(ev); fake['gapPhrase']='akutan zero'
    try: tw.bind_evidence(fake,'WW2:026',cfg); print('   gap-relabel only: ACCEPTED (bad)')
    except ValueError as e: print('   gap-relabel only REFUSED:',e)
