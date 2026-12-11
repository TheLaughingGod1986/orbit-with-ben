#!/usr/bin/env python3
"""J5486 Mini writer inventory: every HOS git dir on the Mini; which refs contain e6eb2811. Paths+counts only."""
import json, os, subprocess, sys, glob
E='e6eb281188315056d2652a3024e61239afb50233'
roots=[os.path.expanduser('~/_desk'),'/Volumes/MiniWork/scratch','/Volumes/MiniWork/desk','/private/tmp',os.path.expanduser('~/YouTube')]
cands=set()
for r in roots:
    for dp,dn,fn in os.walk(r):
        depth=dp[len(r):].count('/')
        if '.git' in dn or ('HEAD' in fn and 'objects' in dn and 'refs' in dn):
            cands.add(dp)
        dn[:]=[d for d in dn if d not in('.git','node_modules','objects') and not d.startswith('.')] if depth<4 else []
def g(d,*a):
    r=subprocess.run(['git','-C',d,*a],capture_output=True,text=True); return r.returncode,r.stdout.strip()
out=[]
for d in sorted(cands):
    rc,url=g(d,'config','--get','remote.origin.url')
    if 'history-of-science' not in url: continue
    has=g(d,'cat-file','-e',E+'^{commit}')[0]==0
    rc,refs=g(d,'for-each-ref','--contains',E,'--format=%(refname)') if has else (0,'')
    refs=refs.split() if refs else []
    local=[x for x in refs if not x.startswith('refs/remotes/')]
    rc,head=g(d,'rev-parse','HEAD')
    out.append(dict(path=d,has_object=has,local_refs_containing=local,remote_refs_containing=len(refs)-len(local),head=head[:8]))
json.dump(out,sys.stdout,indent=1)
