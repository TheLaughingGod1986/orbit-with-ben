import json, urllib.parse, urllib.request, re, math
base='https://ssd.jpl.nasa.gov/api/horizons.api'
pts={'aphelion_2026':"'2026-07-06 17:30'",'solstice_2026':"'2026-12-21 20:50'",'perihelion_2027':"'2027-01-03 02:33'"}
out={}
for k,t in pts.items():
    q={'format':'json','COMMAND':"'399'",'CENTER':"'500@10'",'EPHEM_TYPE':"'VECTORS'",'TLIST':t,'TLIST_TYPE':"'CAL'",'TIME_TYPE':"'UT'",'VEC_TABLE':"'3'",'OUT_UNITS':"'KM-S'",'REF_PLANE':"'ECLIPTIC'",'CSV_FORMAT':"'NO'"}
    url=base+'?'+urllib.parse.urlencode(q)
    r=json.load(urllib.request.urlopen(url,timeout=60))['result']
    blk=r.split('$$SOE')[1].split('$$EOE')[0]
    rg=float(re.search(r'RG=\s*([0-9.E+-]+)',blk).group(1))
    out[k]=(rg,url,blk.strip().splitlines()[0])
    print(k, f'{rg:,.0f} km', blk.strip().splitlines()[0]); print('  ',url)
a=out['aphelion_2026'][0]; s=out['solstice_2026'][0]; p=out['perihelion_2027'][0]
print(f'diff {a-s:,.0f} km; pct of July {100*(a-s)/a:.3f}%; solstice-perihelion {s-p:,.0f} km; 1 m scale {100*(a-s)/a:.2f} cm')
json.dump({k:{'rg_km':v[0],'url':v[1],'epoch':v[2]} for k,v in out.items()},open('horizons.json','w'),indent=1)
