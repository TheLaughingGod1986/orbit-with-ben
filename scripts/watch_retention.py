#!/usr/bin/env python3
"""Read-only watch retention proposal. Never fetches media, uploads, deletes, or changes registers.

Inputs: a whole-bucket listing and the studio checkout. Output is local evidence, not a cleanup command.
Absent an independently recorded exact-object SHA-256, a local master/proxy is not recovery proof.
"""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from collections import defaultdict
sys.path.insert(0, str(Path(__file__).resolve().parent))
import queue_store
import kanban_snapshot as ks
from video_tracker import ask_entries, approved_entries

LIMIT = 7_000_000_000

def load(p):
    return json.loads(Path(p).read_text())

def proposal(root, inventory, local_register, board_file):
    regs = defaultdict(list)
    sources = []
    failures = []
    def add(doc, source, current):
        files = doc.get('files', {})
        if not isinstance(files, dict):
            raise ValueError('invalid register')
        for file, wid in files.items():
            regs[wid].append(dict(file=file,source=source,current=current))
        sources.append(source)
    for file, label in [(root/'05_Analytics/kanban/watch_uploads.json','current-tracked'),(local_register,'current-mini')]:
        try:add(load(file),label,True)
        except (OSError,ValueError) as e:failures.append(label+': '+type(e).__name__)
    rel = '05_Analytics/kanban/watch_uploads.json'
    commits = subprocess.check_output(['git','-C',str(root),'log','--all','--format=%H','--',rel],text=True).split()
    for commit in commits:
        try:
            raw = subprocess.check_output(['git','-C',str(root),'show',f'{commit}:{rel}'],text=True,stderr=subprocess.DEVNULL)
            add(json.loads(raw),'git:'+commit,False)
        except (ValueError,subprocess.CalledProcessError) as e:failures.append('git:'+commit+': '+type(e).__name__)
    jobs = queue_store.load(root/'jobs/queue.json')['jobs']
    asks, approved = ask_entries(jobs), approved_entries(jobs)
    board = load(board_file)
    by_file = defaultdict(list)
    for e in asks:
        by_file[e.get('file')].append(dict(type='awaits_ben',job=e['job'],status=e['jobStatus'],version=e['version']))
    for e in approved:
        by_file[e.get('file')].append(dict(type='approved_delivery',job=e['job'],status=e['jobStatus'],version=e['version']))
    # Record every exact watch ID anywhere in current board data (gallery, player and delivery cards).
    from urllib.parse import urlsplit, parse_qs
    board_ids = set()
    def visit(value):
        if isinstance(value, dict):
            for item in value.values():visit(item)
        elif isinstance(value, list):
            for item in value:visit(item)
        elif isinstance(value, str):
            if '/api/watch?' in value:
                board_ids.update(parse_qs(urlsplit(value).query).get('v', []))
    visit(board)
    def norm(s):
        return str(s).removeprefix(str(ks.ICLOUD)+'/')
    file_refs = defaultdict(list)
    for file, refs in by_file.items():
        file_refs[norm(file)].extend(refs)
    rows=[]
    for obj in inventory['objects']:
        if not obj['key'].startswith('watch/'):
            continue
        wid = obj['key'].split('/')[1]
        refs=regs.get(wid,[])
        queue_refs=[]
        for r in refs:queue_refs.extend(file_refs.get(norm(r['file']),[]))
        # Also cover IDs generated for pending entries that have not yet reached a register.
        for e in asks+approved:
            generated=ks.watch_id(e.get('channel',''),e.get('askId') or e.get('askJob') or e['id'],e.get('version',''),Path(e.get('file','')).name)
            if generated==wid:
                queue_refs.append(dict(type='generated-entry',job=e['job'],status=e['jobStatus'],version=e['version']))
        board_ref = wid in board_ids
        current = [r for r in refs if r['current']]
        active = [r for r in queue_refs if r['status'] in queue_store.LIVE]
        candidates=[]
        for f in sorted({r['file'] for r in refs}):
            p=Path(f) if f.startswith('/') else ks.ICLOUD/f
            try:
                st=p.stat()
                candidates.append(dict(path=str(p),exists=p.is_file(),bytes=st.st_size,sizeMatchesObject=st.st_size==obj['size']))
            except OSError:candidates.append(dict(path=str(p),exists=False))
        # Deliberately do not invent a remote checksum from a matching filename, file size, or source master.
        reason = 'current reference or pending delivery' if current or active or board_ref else 'exact proxy recovery checksum is unavailable'
        rows.append(dict(key=obj['key'],bytes=obj['size'],lastModified=obj['mod'],watchId=wid,
                         currentRegisters=current,historicalRegisters=[r for r in refs if not r['current']],
                         queueReferences=queue_refs,currentBoardReference=board_ref,
                         obsoleteForInvestigation=not(current or active or board_ref),
                         recovery=dict(verified=False,reason='No independently recorded exact-object SHA-256; local existence or a master is not proof.',localCandidates=candidates),
                         action='PROTECT',reason=reason,referencesChecked=['current tracked and Mini registers','all git register revisions','complete current and archived queue','active awaits_ben','approved delivery cards','current published board']))
    total=sum(o['size'] for o in inventory['objects'])
    return dict(schema=1,at=dt.datetime.now(dt.timezone.utc).isoformat(),inventorySha256=hashlib.sha256(json.dumps(inventory,sort_keys=True).encode()).hexdigest(),
                referenceSources=sources,referenceReadFailures=failures,jobCount=len(jobs),
                summary=dict(objects=len(inventory['objects']),watchObjects=len(rows),totalBytes=total,watchBytes=sum(r['bytes'] for r in rows),
                             proposedRetainedBytes=total,reclaimableBytes=0,targetBytes=LIMIT,gapBytes=max(0,total-LIMIT),
                             investigationObjects=sum(r['obsoleteForInvestigation'] for r in rows),
                             cleanupAuthorised=False),objects=rows)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True);p.add_argument('--inventory',type=Path,required=True)
    p.add_argument('--local-register',type=Path,required=True);p.add_argument('--board',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();result=proposal(a.root,load(a.inventory),a.local_register,a.board)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result['summary'],indent=2))
if __name__=='__main__':main()
