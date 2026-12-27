"""Disposable-fixture reproductions for PR 2333 at 0e8f8997b86953f0c9585e4886f002eab95a2acb.
Usage: python3 reproduce_review_findings.py /path/to/candidate/scripts
No real archive or NAS is used. Exit zero means all reported defects reproduced.
"""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import time

candidate = Path(sys.argv[1]).resolve()

def load(tmp):
    src, dest = tmp / 'src', tmp / 'archive'
    src.mkdir(); dest.mkdir()
    queue = tmp / 'queue.json'
    queue.write_text(json.dumps({'jobs': []}))
    sys.argv = ['archive', '--src', str(src), '--root', str(dest), '--queue', str(queue), '--log', str(tmp / 'log'), '--no-tidy']
    spec = importlib.util.spec_from_file_location('candidate', candidate / 'archive_miniwork_scratch.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, src, dest, queue

def old(path, data=b'original'):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    import os
    stamp = time.time() - 10 * 86400
    os.utime(path, (stamp, stamp))
    os.utime(path.parent, (stamp, stamp))

observed = []
with tempfile.TemporaryDirectory(prefix='j7208-review-') as td:
    tmp = Path(td)
    for case in ('source-change', 'new-job', 'loose-guards', 'existing-tar'):
        base = tmp / case; base.mkdir()
        mod, src, dest, queue = load(base)
        if case == 'source-change':
            p = src / 'old-folder' / 'file.txt'; old(p)
            read_tar = mod.tar_manifest
            def mutate(tar):
                got = read_tar(tar)
                p.write_bytes(b'new work absent from archive')
                return got
            mod.tar_manifest = mutate
            mod.main()
            ok = not p.exists()
        elif case == 'new-job':
            p = src / 'old-folder' / 'file.txt'; old(p)
            read_tar = mod.tar_manifest
            def add_job(tar):
                got = read_tar(tar)
                queue.write_text(json.dumps({'jobs': [{'id': 'J9999', 'status': 'open', 'body': str(p.parent)}]}))
                return got
            mod.tar_manifest = add_job
            mod.main()
            ok = not p.exists()
        elif case == 'loose-guards':
            master = src / 'film_MASTER.mp4'; old(master)
            active = src / 'active-output.bin'; old(active)
            queue.write_text(json.dumps({'jobs': [{'id': 'J9999', 'status': 'blocked', 'body': str(active)}]}))
            mod.main()
            ok = not master.exists() and not active.exists()
        else:
            p = src / 'old-folder' / 'file.txt'; old(p)
            target = dest / 'test-src' / mod.TODAY / 'old-folder.tar'
            target.parent.mkdir(parents=True)
            target.write_bytes(b'pre-existing archive must be left alone')
            mod.main()
            ok = not target.exists() and bool(list(target.parent.glob('old-folder.tar.FAILED-*'))) and p.exists()
        observed.append(ok)
        print(f'REPRODUCED {case}: {ok}')
        mod.log.close()
assert all(observed), observed
print('All four review findings reproduced using disposable fixtures only.')
