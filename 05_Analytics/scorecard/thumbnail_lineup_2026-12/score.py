import json,re,sys
key={p['pairId']:p for p in json.load(open('pairs_key.json'))['pairs']}
def load(f):
    t=open(f).read()
    t='\n'.join(l for l in t.splitlines() if not re.match(r'^[EIW]\d{4} \d\d:\d\d:\d\d',l))
    i=re.search(r'\[\s*\{',t).start(); j=max(m.end() for m in re.finditer(r'\}\s*\]',t))
    arr=json.loads(t[i:j])
    return {a['pair']:a for a in arr}
R={}
for w in ('gemini','codex'):
    for v in ('thumb','titled'):
        try: R[(w,v)]=load(f'out/{w}_{v}.raw')
        except Exception as e: print('PARSE FAIL',w,v,e); R[(w,v)]={}
def right(m,p): return m.get(p,{}).get('pick','').strip().upper()[:1]==('A' if key[p]['answer']=='L' else 'B')
rows=[]
for v in ('thumb','titled'):
    for w in ('gemini','codex'):
        m=R[(w,v)]; n=len(m)
        tot=sum(right(m,p) for p in key); ho=[p for p in key if key[p]['split']=='holdout']
        hor=sum(right(m,p) for p in ho)
        print(f'{v:7} {w:7} answered {n}/70 right {tot}/70  holdout {hor}/{len(ho)}')
    g,c=R[('gemini',v)],R[('codex',v)]
    agree=[p for p in key if g.get(p,{}).get('pick','x')[:1].upper()==c.get(p,{}).get('pick','y')[:1].upper()]
    ar=sum(right(g,p) for p in agree)
    print(f'{v:7} agree on {len(agree)}/70, right when agree {ar}/{len(agree)}')
    for ch in sorted({k['channel'] for k in key.values()}):
        ps=[p for p in key if key[p]['channel']==ch]
        print('   ',ch,key[ps[0]]['split'],'gemini',sum(right(g,p) for p in ps),'codex',sum(right(c,p) for p in ps),'/',len(ps))
json.dump({f'{w}_{v}':{p:dict(R[(w,v)].get(p,{}),right=right(R[(w,v)],p)) for p in key} for (w,v) in R},open('marks_scored.json','w'),indent=1)
