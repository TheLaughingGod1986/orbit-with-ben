import sys,json
sys.path.insert(0,''+__import__('os').path.expanduser('~/_desk/J4857')+''); import ya
out={'requested':'2026-12-12','params':{'startDate':'2026-11-12','endDate':'2026-12-09','dimensions':'insightTrafficSourceType','metrics':'views'},'videos':{}}
for v in sys.argv[1].split(','):
    r=ya.q(startDate='2026-11-12',endDate='2026-12-09',dimensions='insightTrafficSourceType',metrics='views',filters='video=='+v)
    out['videos'][v]=r.get('rows',r)
print(json.dumps(out,indent=1))
