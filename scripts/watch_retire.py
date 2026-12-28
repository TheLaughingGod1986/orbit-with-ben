#!/usr/bin/env python3
"""Retire watch copies of finished films from the R2 watch store (J6794, Chief ruling 23 Dec 2026).

A copy under watch/ may go only when ALL of these hold:
 a. its key is under watch/ (never social/ or anything else);
 b. no live job waiting on Ben names it, and it is not the newest cut (the board's link) of a film still to be released;
 c. its film or Short is Public on YouTube, or a newer cut of the same film replaced it, or nothing points to it;
 d. the video it was made from still exists (> 0 bytes) in the iCloud UAT folders or the NAS. No source found: keep it.

Dry run (default) lists every watch object, its size and the rule that lets it go (or why it is kept).
--apply deletes allowed copies oldest first until the bucket is under --target-bytes, through scripts/watch_delete.mjs,
and marks each one in the local register's (--local-register) "retired" map so no script uploads it again and its card links to YouTube or iCloud.
Never touches the NAS, iCloud or YouTube: they are only read (stat).
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))

TARGET = 6_000_000_000
REL = '05_Analytics/kanban/watch_uploads.json'


def load(p):
    return json.loads(Path(p).read_text())


SHORT_RE = re.compile(r'short|(?:^|[_/-])s\d+(?=[_./-]|$)|(?:^|[_/-])sa_|social_|(?:^|[_/-])(?:mon|tue|wed|thu|fri|sat|sun)\d+'
                      r'(?=[_./-])|(?:^|/)10_shorts/|(?:^|/)shorts/', re.I)
MIN_MP4 = 10_000   # r2sign.newestWatchUrl serves .mp4 only; a smaller object is a stub, never a real cut


def is_short(path: str) -> bool:
    """A Short or social clip (J6797): 'short', _sNN, _sa_, social_, weekday prefixes (fri06_), 10_Shorts/, /Shorts/."""
    return bool(SHORT_RE.search(path))


def cut_slug(path: str) -> str:
    """The cut's name with version, _PHONE and _uat_proxy stripped: 'x/031_short04_global_auroras_v05_PHONE.mp4' ->
    '031_short04_global_auroras'."""
    stem = Path(path).stem.lower()
    stem = re.sub(r'_(?:phone|uat_proxy)(?=_|$)', '', stem)
    stem = re.sub(r'_v\d+[a-z]*(?=_|$)', '', stem)
    return re.sub(r'__+', '_', stem).strip('_-')


def film_of(path: str, wid: str = ''):
    """(channel, film number, version, short) from a register path, e.g. 'OWB UAT/024_LightSpeed_v05b_PHONE.mp4'.
    Absolute paths take the channel from the watch id's prefix (owb-/hos-/ww2-)."""
    top = path.split('/', 1)[0]
    ch = top.split(' ', 1)[0].upper() if top.endswith(' UAT') else wid.split('-', 1)[0].upper()
    name = Path(path).name
    m = re.search(r'(?:^|[_/-])(\d{3})(?=[_-])', path.split('/', 1)[-1])
    vs = re.findall(r'_v(\d+)([a-z]*)(?=[_.]|$)', Path(name).stem, flags=re.I)
    ver = (int(vs[-1][0]), vs[-1][1].lower()) if vs else (-1, '')
    return ch, (m.group(1) if m else ''), ver, is_short(path)


def cut_key(path: str, wid: str = '', short_slugs=frozenset()):
    """The specific cut a copy belongs to (J6797): a film's long is one lineage, keyed by film number (or by its name
    when the film has no 3-digit number, e.g. the sleep film or J01); every Short is its own cut, keyed by its name.
    `short_slugs` are names the channel's upload records call Shorts (catches Shorts with no marker in the path)."""
    ch, film, ver, short = film_of(path, wid)
    slug = cut_slug(path)
    if short or slug in short_slugs:
        return ('short', ch, film, slug), ver
    return ('long', ch, film or slug), ver


def registers(root: Path, local: Path, git_history=True):
    """wid -> [file, ...] from both current registers and every git revision of the tracked one; plus current retired."""
    regs, current, retired = defaultdict(set), {}, {}
    for p in (root / REL, local):
        try:
            doc = load(p)
        except (OSError, ValueError):
            continue
        for f, w in (doc.get('files') or {}).items():
            regs[w].add(f)
            current[f] = w
        retired.update(doc.get('retired') or {})
    if git_history:
        try:
            commits = subprocess.check_output(['git', '-C', str(root), 'log', '--all', '--format=%H', '--', REL], text=True).split()
        except (OSError, subprocess.CalledProcessError):
            commits = []
        for c in commits:
            try:
                doc = json.loads(subprocess.check_output(['git', '-C', str(root), 'show', f'{c}:{REL}'], text=True,
                                                         stderr=subprocess.DEVNULL))
                for f, w in (doc.get('files') or {}).items():
                    regs[w].add(f)
            except (ValueError, subprocess.CalledProcessError):
                continue
    return regs, current, retired


def board_ids(board) -> set:
    out = set()

    def visit(v):
        if isinstance(v, dict):
            for x in v.values():
                visit(x)
        elif isinstance(v, list):
            for x in v:
                visit(x)
        elif isinstance(v, str) and '/api/watch?' in v:
            out.update(parse_qs(urlsplit(v).query).get('v', []))
    visit(board)
    return out


def source_exists(files, icloud: Path, nas_roots, name_index) -> str | None:
    """A > 0-byte source for the copy: a registered path in iCloud, else the same file name under iCloud UAT or NAS."""
    for f in sorted(files):
        p = Path(f) if f.startswith('/') else icloud / f
        try:
            if p.is_file() and p.stat().st_size > 0:
                return str(p)
        except OSError:
            pass
    for f in sorted(files):
        for p in name_index.get(Path(f).name, []):
            return p
    return None


def index_names(roots) -> dict:
    """basename -> [paths > 0 bytes] for video files under the given roots (stat only)."""
    idx = defaultdict(list)
    for r in roots:
        for dp, _dn, fn in os.walk(r):
            for n in fn:
                if n.startswith('._') or not n.lower().endswith(('.mp4', '.mov', '.m4v')):
                    continue
                p = os.path.join(dp, n)
                try:
                    if os.stat(p).st_size > 0:
                        idx[n].append(p)
                except OSError:
                    pass
    return idx


def object_name(key: str) -> str:
    """watch/<id>/<16-hex>-<file> -> <file>."""
    tail = key.split('/', 2)[-1]
    return re.sub(r'^[0-9a-f]{16}-', '', tail)


def real_mp4(o) -> bool:
    return o['key'].lower().endswith('.mp4') and int(o.get('size') or 0) >= MIN_MP4


def plan(inventory, regs, current, retired, protected_ids, board, public, icloud, nas_roots=(), name_index=None,
         short_slugs=frozenset()):
    """Rows for every watch/ object with action RETIRE or KEEP and the rule. `public` maps cut_key -> YouTube link."""
    name_index = name_index if name_index is not None else {}
    on_board = board_ids(board)
    objs = [o for o in inventory['objects'] if o['key'].startswith('watch/')]
    # /api/watch?v=<id> serves only the newest real .mp4 under watch/<id>/ (r2sign.newestWatchUrl): older ones are dead
    newest_obj = {}
    for o in objs:
        if real_mp4(o):
            w = o['key'].split('/')[1]
            if w not in newest_obj or (o.get('mod', ''), o['key']) > (newest_obj[w].get('mod', ''), newest_obj[w]['key']):
                newest_obj[w] = o
    # newest version per specific cut among currently registered cuts whose real copy is in the bucket
    newest = {}
    for f, w in current.items():
        k, ver = cut_key(f, w, short_slugs)
        if w in newest_obj and (k[0] == 'short' or k[2]):
            newest[k] = max(newest.get(k, (-1, '')), ver)
    rows = []
    for o in inventory['objects']:
        key = o['key']
        if not key.startswith('watch/'):
            continue  # rule a: never anything outside watch/
        wid = key.split('/')[1]
        files = set(regs.get(wid, set()))
        row = dict(key=key, watchId=wid, bytes=o['size'], lastModified=o.get('mod', ''), files=sorted(files))
        if not real_mp4(o):
            rows.append(dict(row, action='KEEP', rule='a: not a real .mp4 copy (sidecar or stub): never a replacement, left alone'))
            continue
        if newest_obj[wid] is not o:
            if cut_slug(object_name(key)) == cut_slug(object_name(newest_obj[wid]['key'])):
                # d: the newest real .mp4 under the same id is the same cut and stays, so this one can be made from it
                rows.append(dict(row, action='RETIRE', source=newest_obj[wid]['key'], link='', duplicate=True,
                                 rule='c: a newer upload of the same watch id replaced it (player never serves it)'))
                continue
            # a different cut shared this id (old id scheme): the player never serves it, but its own source must exist
            src = source_exists({object_name(key)}, icloud, nas_roots, name_index)
            rows.append(dict(row, action='RETIRE', source=src, link='', duplicate=True,
                             rule='c: a newer upload of the same watch id replaced it (a different cut; player never serves it)')
                        if src else dict(row, action='KEEP', rule='d: a different cut under a reused watch id has no source'))
            continue
        if wid in protected_ids:
            rows.append(dict(row, action='KEEP', rule='b: a live job waiting on Ben names it'))
            continue
        cur = [f for f, w in current.items() if w == wid]
        why, link = None, None
        if not files:
            files = {object_name(key)}
            why = 'c: nothing points to it (no register, no board card)' if wid not in on_board else None
        else:
            keys = [cut_key(f, wid, short_slugs) for f in sorted(files)]
            pub = [k for k, _v in keys if k in public]
            if pub and len({k for k, _v in keys}) == 1:   # every registered path is that same Public cut
                k = pub[0]
                label = f"{k[1]} {k[2] or k[-1]}" + (f" Short {k[3]}" if k[0] == 'short' else '')
                why, link = f'c: {label} is Public on YouTube', public[k]
            elif all(k in newest and ver < newest[k] for k, ver in keys):
                k = keys[0][0]
                why = f"c: a newer cut of {k[1]} {k[2]}{' Short ' + k[3] if k[0] == 'short' else ''} replaced it"
            if why is None and not cur and wid not in on_board:
                why = 'c: nothing points to it now (only an old register revision)'
        if why is None:
            rule = 'b: newest cut of a film still to be released' if wid in on_board or cur else 'c: no rule lets it go'
            rows.append(dict(row, action='KEEP', rule=rule))
            continue
        if wid in on_board and not link and 'newer cut' not in why:
            rows.append(dict(row, action='KEEP', rule='b: a board card still plays it'))
            continue
        src = source_exists(files, icloud, nas_roots, name_index)
        if not src:
            rows.append(dict(row, action='KEEP', rule='d: no source found on iCloud UAT or the NAS'))
            continue
        rows.append(dict(row, action='RETIRE', rule=why, source=src, link=link or ''))
    return rows


def choose(rows, total, target):
    """Retire list that brings the bucket under target (all allowed if target is 0), oldest first within tiers (J6797):
    Public cuts and same-cut duplicates, then dead/orphan copies, and only then older cuts a newer cut replaced."""
    out = []
    def tier(r):
        rule = r.get('rule', '')
        if 'Public on YouTube' in rule or (r.get('duplicate') and 'different cut' not in rule):
            return 0   # the cut is live on YouTube, or the same cut still plays from a newer copy
        return 2 if 'newer cut' in rule else 1
    for r in sorted((r for r in rows if r['action'] == 'RETIRE'), key=lambda r: (tier(r), r['lastModified'])):
        if target and total < target:
            break
        out.append(r)
        total -= r['bytes']
    return out, total


def whole_ids(gone, rows):
    """Rows to mark retired: only ids with no object left in the bucket (a duplicate's newest copy still plays)."""
    gone_keys = {r['key'] for r in gone}
    left = {r['watchId'] for r in rows if r['key'] not in gone_keys}
    return [r for r in gone if r['watchId'] not in left and not r.get('duplicate')]


def mark_retired(register: Path, rows, now=None):
    """Record retired copies so no script uploads them again (kanban_snapshot.watch_retired)."""
    now = now or dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    try:
        doc = load(register)
    except (OSError, ValueError):
        doc = {}
    ret = doc.setdefault('retired', {})
    for r in rows:
        ret[r['watchId']] = dict(at=now, rule=r['rule'], key=r['key'], bytes=r['bytes'], link=r.get('link', ''))
    register.parent.mkdir(parents=True, exist_ok=True)
    register.write_text(json.dumps(doc, indent=2) + '\n')


def protected(root: Path):
    """Watch ids named by live asks waiting on Ben (registered file or the id the board would generate)."""
    import queue_store
    import kanban_snapshot as ks
    from video_tracker import ask_entries, ask_waiting
    jobs = queue_store.load(root / 'jobs/queue.json')['jobs']
    reg = ks.watch_register()
    out = set()
    for e in ask_entries(jobs):
        if not ask_waiting(e):   # also a finished checking job whose cut Ben has still to watch (28 Dec 2026)
            continue
        f = str(e.get('file') or '').removeprefix(str(ks.ICLOUD) + '/')
        if f in reg:
            out.add(reg[f])
        out.add(ks.watch_id(e.get('channel', ''), e.get('askId') or e.get('askJob') or e['id'], e.get('version', ''),
                            Path(f).name))
    return out


def public_ids(snapshot_dir: Path, vids: dict) -> set:
    """Video ids that are Public now (J6797): the channel's latest analytics snapshot when it has one, else upload
    records whose privacyStatus is explicitly "public". Empty latest snapshots authorise nothing; invalid or unreadable
    latest snapshots abort retirement. A past publishAt alone never makes a video Public."""
    snaps = sorted(snapshot_dir.glob('*.json')) if snapshot_dir.is_dir() else []
    if snaps:
        sp = snaps[-1]   # select once: missing evidence never revives older Public records
        try:
            doc = load(sp)
            if not isinstance(doc, dict) or not isinstance(doc.get('videos'), list):
                raise ValueError('expected an object with a videos list')
            videos = doc['videos']
            if any(not isinstance(v, dict) or not isinstance(v.get('id'), str) or not v['id']
                   or v.get('privacy') not in ('public', 'private', 'unlisted') for v in videos):
                raise ValueError('expected video rows with nonempty string id and public/private/unlisted privacy')
        except (OSError, ValueError) as exc:
            raise SystemExit(f'Retirement aborted: latest snapshot {sp} is unavailable or invalid: {exc}') from exc
        return {v['id'] for v in videos if v['privacy'] == 'public'}
    return {vid for vid, v in vids.items() if isinstance(v, dict) and v.get('privacyStatus') == 'public'}


def channel_public(label: str, vids: dict, public: set, release=None, wid_prefix='') -> tuple[dict, set]:
    """(cut_key -> link, Short names) for one channel. Only ids in `public` (public_ids()) count: a scheduled publishAt
    or a release receipt alone never makes a cut Public."""
    out, shorts = {}, set()
    for vid, v in vids.items():
        if isinstance(v, dict) and v.get('kind') == 'short' and v.get('file'):
            shorts.add(cut_slug(str(v['file'])))
    for vid, v in vids.items():
        if not isinstance(v, dict) or vid not in public:   # public_ids() is the authority (latest snapshot wins)
            continue
        f = str(v.get('file') or '')
        if not f:
            continue
        k, _ver = cut_key(f, wid_prefix, shorts if v.get('kind') == 'short' else frozenset())
        if v.get('kind') == 'short' and k[0] != 'short':
            k = ('short', k[1], k[2] if len(k) > 2 else '', cut_slug(f))
        if v.get('kind') != 'short' and k[0] == 'short':
            continue   # a long record whose file looks like a Short: don't guess
        k = (k[0], label) + k[2:]
        out.setdefault(k, f'https://youtu.be/{vid}')
    for film, rec in (release or {}).items():
        if rec and rec.get('videoId') in public:
            out.setdefault(('long', label, film), f"https://youtu.be/{rec['videoId']}")
    return out, shorts


def public_films(root: Path):
    """(cut_key -> YouTube link, Short names) for cuts that are Public now (authoritative, J6797)."""
    import channels
    import kanban_snapshot as ks
    out, shorts = {}, set()
    for slug in channels.slugs():
        label = channels.label(slug).upper()
        try:
            repo = channels.repo_path(slug)
        except Exception:
            continue
        try:
            vids = json.loads(ks.uploads_path(slug).read_text()).get('videos', {})
        except (OSError, ValueError, AttributeError, TypeError):
            vids = {}
        pub = public_ids(root / '05_Analytics' / slug / 'snapshots', vids)
        release = {d.name[:3]: ks.release_record(d.name[:3], repo)
                   for d in sorted((repo / '02_Video-Projects').glob('[0-9][0-9][0-9]_*'))}
        o, s = channel_public(label, vids, pub, release, label.lower() + '-')
        out.update(o)
        shorts |= s
    return out, frozenset(shorts)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent)
    p.add_argument('--inventory', type=Path, required=True, help='bucket listing JSON {"objects":[{key,size,mod}]}')
    p.add_argument('--board', type=Path, help='published board.json (cards that still play a copy)')
    p.add_argument('--local-register', type=Path,
                   default=Path.home() / '.config/studio-kanban/watch_uploads.json')
    p.add_argument('--tracked-register', type=Path,
                   help='also record retired ids in this tracked register (commit it from a clean worktree yourself)')
    p.add_argument('--nas', type=Path, action='append', default=[], help='NAS folder to look for sources (read only)')
    p.add_argument('--target-bytes', type=int, default=TARGET)
    p.add_argument('--apply', action='store_true')
    p.add_argument('--out', type=Path)
    a = p.parse_args()
    import kanban_snapshot as ks
    inv = load(a.inventory)
    regs, current, retired = registers(a.root, a.local_register)
    board = load(a.board) if a.board else {}
    roots = [r for r in ks.ICLOUD.glob('* UAT') if r.is_dir()] + [r for r in a.nas if r.is_dir()]
    public, short_slugs = public_films(a.root)
    rows = plan(inv, regs, current, retired, protected(a.root), board, public, ks.ICLOUD,
                a.nas, index_names(roots), short_slugs)
    total = sum(o['size'] for o in inv['objects'])
    picked, after = choose(rows, total, a.target_bytes)
    summary = dict(bucketBytes=total, watchObjects=len(rows), retireAllowed=sum(r['action'] == 'RETIRE' for r in rows),
                   retireAllowedBytes=sum(r['bytes'] for r in rows if r['action'] == 'RETIRE'),
                   picked=len(picked), pickedBytes=sum(r['bytes'] for r in picked), bucketAfter=after,
                   targetBytes=a.target_bytes, reachesTarget=after < a.target_bytes, applied=False)
    for r in sorted(rows, key=lambda r: r['lastModified']):
        print(f"{r['action']:6} {r['bytes'] / 1e6:8.1f} MB  {r['watchId'][:40]:40}  {r['rule']}")
    if a.apply and picked:
        keys = '\n'.join(r['key'] for r in picked) + '\n'
        res = subprocess.run(['node', str(a.root / 'scripts/watch_delete.mjs')], input=keys, text=True, capture_output=True)
        done = {ln.strip() for ln in res.stdout.splitlines() if ln.strip()}
        gone = [r for r in picked if r['key'] in done]
        mark = whole_ids(gone, rows)
        if mark:
            # the local register outlives board_publish.py's reset of its worktree; kanban_snapshot and watch_upload read it
            mark_retired(a.local_register, mark)
            if a.tracked_register:
                mark_retired(a.tracked_register, mark)
        summary.update(applied=True, deleted=len(gone), deletedBytes=sum(r['bytes'] for r in gone),
                       deleteErrors=res.stderr.strip()[-300:])
    if a.out:
        a.out.write_text(json.dumps(dict(summary=summary, objects=rows), indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
