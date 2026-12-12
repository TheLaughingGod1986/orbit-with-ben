#!/usr/bin/env python3
"""J5485: rebuild merge commit with role author; same tree/parents/message/dates. No literals printed."""
import json, re, subprocess, sys
REPO, OLD, ROLE = sys.argv[1], sys.argv[2], sys.argv[3]
PAT = re.compile(rb'[A-Za-z0-9._%+-]+@(gmail|googlemail)\.com', re.I)
def git(*a, inp=None):
    return subprocess.run(['git', '-C', REPO, *a], input=inp, capture_output=True, check=True).stdout
raw = git('cat-file', 'commit', OLD)
head, _, msg = raw.partition(b'\n\n')
lines, out, skip = head.split(b'\n'), [], False
for ln in lines:
    if skip and ln.startswith(b' '): continue
    skip = False
    if ln.startswith(b'gpgsig '): skip = True; continue
    if ln.startswith(b'author '):
        m = re.match(rb'author (.*) <[^>]*> (\d+ [+-]\d{4})$', ln)
        ln = b'author ' + m.group(1) + b' <' + ROLE.encode() + b'> ' + m.group(2)
    out.append(ln)
new_raw = b'\n'.join(out) + b'\n\n' + msg
new = git('hash-object', '-t', 'commit', '-w', '--stdin', inp=new_raw).decode().strip()
def meta(c):
    r = git('cat-file', 'commit', c); h = r.partition(b'\n\n')[0]
    return dict(tree=re.search(rb'^tree (\w+)', h, re.M).group(1).decode(),
                parents=[p.decode() for p in re.findall(rb'^parent (\w+)', h, re.M)],
                msg_sha=subprocess.run(['shasum','-a','256'],input=r.partition(b'\n\n')[2],capture_output=True).stdout.split()[0].decode(),
                personal_matches=len(PAT.findall(r)), signed=b'\ngpgsig ' in r)
o, n = meta(OLD), meta(new)
rec = dict(old=OLD, new=new, old_meta=o, new_meta=n,
           tree_equal=o['tree']==n['tree'], parents_equal=o['parents']==n['parents'],
           message_equal=o['msg_sha']==n['msg_sha'], fsck=subprocess.run(['git','-C',REPO,'fsck','--no-dangling','--connectivity-only'],capture_output=True).returncode)
print(json.dumps(rec, indent=1))
