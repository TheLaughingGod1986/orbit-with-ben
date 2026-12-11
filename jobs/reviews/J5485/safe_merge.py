#!/usr/bin/env python3
"""J5485 prevention: merge a GitHub PR WITHOUT GitHub's merge button/API, so GitHub never
generates author metadata. Builds the merge commit locally with the repo's role identity,
proves it carries no personal address, then fast-forwards main with a plain (non-force)
push (server refuses non-fast-forward). Dry run by default; --push is required for any write.

usage: safe_merge.py --repo <git dir> --pr <N> [--remote origin] [--push]
Prints hashes and counts only, never identity literals.
"""
import argparse, json, re, subprocess, sys
PAT = re.compile(rb'[A-Za-z0-9._%+-]+@(gmail|googlemail)\.com', re.I)
ROLE_RE = re.compile(r'^acct-[0-9a-f]{12}@example\.invalid$')
ap = argparse.ArgumentParser(); ap.add_argument('--repo', required=True); ap.add_argument('--pr', type=int, required=True)
ap.add_argument('--remote', default='origin'); ap.add_argument('--push', action='store_true')
ap.add_argument('--base-sha'); ap.add_argument('--head-sha'); ap.add_argument('--head-label')
a = ap.parse_args()
def git(*x, env=None, inp=None):
    import os; e = dict(os.environ, **(env or {}))
    return subprocess.run(['git', '-C', a.repo, *x], capture_output=True, check=True, env=e, input=inp).stdout.decode().strip()
def gh(*x): return subprocess.run(['gh', *x], capture_output=True, check=True).stdout.decode()
role = git('config', '--local', 'user.email')
name = git('config', '--local', 'user.name')
if not ROLE_RE.match(role): sys.exit('STOP: repo-local user.email is not a role identity (set it with git config --local)')
if a.base_sha and a.head_sha:            # offline replay/test mode
    base, head, label, title = a.base_sha, a.head_sha, a.head_label or 'test', ''
else:
    pr = json.loads(gh('pr', 'view', str(a.pr), '--json', 'headRefOid,headRefName,headRepositoryOwner,title,baseRefName,state,mergeable,statusCheckRollup'))
    if pr['state'] != 'OPEN' or pr['baseRefName'] != 'main': sys.exit('STOP: PR not open against main')
    bad = [c for c in pr['statusCheckRollup'] if (c.get('conclusion') or c.get('state')) not in ('SUCCESS', 'SKIPPED', 'NEUTRAL')]
    if bad: sys.exit(f'STOP: {len(bad)} checks not passing')
    git('fetch', '-q', a.remote, 'main', f'pull/{a.pr}/head')
    base = git('rev-parse', f'{a.remote}/main') if not a.base_sha else a.base_sha
    head = pr['headRefOid']
    if git('rev-parse', 'FETCH_HEAD') != head: sys.exit('STOP: fetched head differs from PR head')
    label, title = f"{pr['headRepositoryOwner']['login']}/{pr['headRefName']}", pr['title']
tree = git('merge-tree', '--write-tree', base, head).splitlines()[0]
msg = f'Merge pull request #{a.pr} from {label}\n\n{title}\n' if title else f'Merge pull request #{a.pr} from {label}\n'
env = {'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': role, 'GIT_COMMITTER_NAME': name, 'GIT_COMMITTER_EMAIL': role}
new = git('commit-tree', tree, '-p', base, '-p', head, '-m', msg, env=env)
raw = subprocess.run(['git', '-C', a.repo, 'cat-file', 'commit', new], capture_output=True, check=True).stdout
hits = len(PAT.findall(raw))
rng = git('rev-list', f'{base}..{new}').split()
range_hits = sum(len(PAT.findall(subprocess.run(['git','-C',a.repo,'cat-file','commit',c],capture_output=True).stdout)) for c in rng)
rec = dict(pr=a.pr, base=base, head=head, merge=new, tree=tree, personal_matches_merge=hits,
           commits_scanned=len(rng), personal_matches_range=range_hits, pushed=False)
if hits or range_hits: rec['verdict'] = 'STOP: personal metadata'; print(json.dumps(rec, indent=1)); sys.exit(2)
if not (a.base_sha and a.head_sha) and git('rev-parse', f'{a.remote}/main') != base: sys.exit('STOP: main moved')
cmd = ['push', '--porcelain', a.remote, f'{new}:refs/heads/main']
if not a.push: cmd.insert(1, '--dry-run')
# NO force, NO lease (a lease permits forced updates): plain push = server refuses non-fast-forward
rec['push_cmd'] = 'git ' + ' '.join(cmd)
if a.push or not (a.base_sha and a.head_sha):
    r = subprocess.run(['git', '-C', a.repo, *cmd], capture_output=True, text=True); rec['push_rc'] = r.returncode
    rec['pushed'] = a.push and r.returncode == 0
rec['verdict'] = 'OK'
print(json.dumps(rec, indent=1))
