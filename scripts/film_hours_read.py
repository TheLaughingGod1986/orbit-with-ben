#!/usr/bin/env python3
"""Read each public video's Since published Studio totals; never play or edit media.

Without --publish, write only film_hours.json in this checkout. --publish uses
an isolated detached checkout and retries concurrent main advances three times.
A missing browser, busy Studio lock or different signed-in channel is a quiet skip.
"""
from __future__ import annotations
import argparse
from contextlib import contextmanager
import datetime as dt
import fcntl
import json
import math
import os
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.parse

import channels
from cdp_tabs import reuse_page

ROOT = Path(__file__).resolve().parents[1]
ID_JS = "() => {try {return ytcfg.get('CHANNEL_ID') || null} catch(e) {return null}}"


def number(value):
    if isinstance(value, bool):
        return None
    try:
        n = float(value)
        return n if math.isfinite(n) and n >= 0 else None
    except (TypeError, ValueError):
        return None


def totals(payload, video_id=None):
    """Only exact key-card totals, totals queries, or the selected video totals row.

    Never sum chart rows or accept a rounded, formatted display string.
    """
    if video_id is not None:
        selected = []
        def select(v):
            if isinstance(v, dict):
                if v.get('key') in ('0__SINCE_PUBLISH_HOURLY_TOTALS_QUERY', '0__SINCE_PUBLISH_DAILY_TOTALS_QUERY'):
                    table = v.get('value', {}).get('resultTable', {})
                    dims = table.get('dimensionColumns', [])
                    if (len(dims) == 1 and dims[0].get('dimension', {}).get('type') == 'VIDEO'
                            and dims[0].get('strings', {}).get('values') == [video_id]):
                        selected.append({'key': '0__TOTALS_SUMS_QUERY_KEY',
                                         'value': {'metricColumns': table.get('metricColumns', [])}})
                    return
                for child in v.values():
                    select(child)
            elif isinstance(v, list):
                for child in v:
                    select(child)
        select(payload)
        return totals(selected)
    found = {}
    def walk(v, sums=False):
        if isinstance(v, list):
            for a in v:
                walk(a, sums)
        elif isinstance(v, dict):
            primary = v.get('primaryContent', {})
            if isinstance(primary, dict) and primary.get('metric') in ('EXTERNAL_WATCH_TIME', 'EXTERNAL_VIEWS'):
                n = number(primary.get('total'))
                if n is not None:
                    found[primary['metric']] = n
            sums = sums or v.get('key') == '0__TOTALS_SUMS_QUERY_KEY'
            if sums and not v.get('dimensionColumns'):
                for col in v.get('metricColumns', []):
                    metric = col.get('metric', {}).get('type')
                    if metric not in ('EXTERNAL_WATCH_TIME', 'EXTERNAL_VIEWS') or 0 in col.get('undefinedValueIndices', []):
                        continue
                    for key in ('counts', 'millis', 'milliseconds', 'float64s', 'doubles'):
                        values = col.get(key, {}).get('values', [])
                        if len(values) == 1 and number(values[0]) is not None:
                            found[metric] = number(values[0])
            for a in v.values():
                if isinstance(a, (dict, list)):
                    walk(a, sums)
    walk(payload)
    ms = found.get('EXTERNAL_WATCH_TIME')
    views = found.get('EXTERNAL_VIEWS')
    return {'watchHours': round(ms / 3600000, 4) if ms is not None else None,
            'views': int(views) if views is not None and views.is_integer() else None}


def add_read(old, channel_id, read_at, films):
    if old is not None and old.get('channelId') != channel_id:
        raise ValueError('Stored channel identity differs')
    reads = [r for r in (old or {}).get('reads', []) if r['readAt'] != read_at]
    return {'channelId': channel_id, 'reads': sorted(reads + [{'readAt': read_at, 'films': films}], key=lambda r: r['readAt'])[-400:]}


@contextmanager
def studio_lock(port, directory=None):
    directory = directory or Path.home() / '_desk/locks'
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / f'studio-{port}.lock').open('a') as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            yield False
            return
        try:
            yield True
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def channel_matches(page, expected):
    return page.evaluate(ID_JS) == expected


def ports(slug):
    """The channel's configured Studio window first, then the other channels'. The registry can lag behind which
    window is signed in to what (28 Dec 2026), so the channel id on the page decides, never the port."""
    own = channels.studio_port(slug)
    return [p for p in dict.fromkeys([own, *map(channels.studio_port, channels.slugs())]) if p]


def out_now(snapshot, now):
    """Public in the morning count, or due out since: a film's launch evening is when its hours matter most."""
    return [v['id'] for v in snapshot['videos'] if v.get('privacy') == 'public'
            or (v.get('publishAt') and dt.datetime.fromisoformat(v['publishAt'].replace('Z', '+00:00')) <= now)]


def collect(slug, read=None):
    meta = channels.get(slug)
    channel_id = meta['youtube']['id']
    folder = channels.analytics_dir(slug)
    snapshots = sorted((folder / 'snapshots').glob('20*.json'))
    snapshot = json.loads(snapshots[-1].read_text())
    if snapshot['channelId'] != channel_id:
        raise ValueError('Snapshot channel identity differs')
    videos = out_now(snapshot, dt.datetime.now(dt.timezone.utc))
    if not all(re.fullmatch(r'[\w-]{11}', v) for v in videos):
        raise ValueError('Invalid snapshot video id')
    for port in ports(slug):
        got = (read or read_window)(port, channel_id, videos)
        if got is not None:
            # Nothing loaded at all is a failed read, not a set of hidden figures.
            return got if any(f['watchHours'] is not None for f in got[2].values()) else None
    return None


def read_window(port, channel_id, videos):
    """The channel's figures from the browser on this port; None when it is down, busy or signed in to another channel."""
    from playwright.sync_api import Error
    try:
        return _read_window(port, channel_id, videos)
    except Error:
        return None


def _read_window(port, channel_id, videos):
    from playwright.sync_api import sync_playwright, Error
    with studio_lock(port) as acquired:
        if not acquired:
            return None
        with sync_playwright() as p:
            try:
                browser = p.chromium.connect_over_cdp(f'http://127.0.0.1:{port}', timeout=5000)
            except Error:
                return None
            contexts = browser.contexts
            # A missing Studio window is a skip, not permission to open or sign in.
            ctx = next((c for c in contexts if any(urllib.parse.urlsplit(t.url).hostname == 'studio.youtube.com' for t in c.pages)), None)
            if ctx is None:
                return None
            page = reuse_page(ctx, 'studio.youtube.com')
            if not channel_matches(page, channel_id):
                return None
            films = {}
            for video_id in videos:
                captured = []
                def response(resp):
                    if resp.status == 200 and any(x in resp.url for x in ('/yta/get_screen', '/yta_web/join')):
                        try:
                            captured.append(resp.json())
                        except (ValueError, Error):
                            pass
                page.on('response', response)
                try:
                    # Enter through Studio's own navigation: a cold deep link can
                    # fail for older films even when its URL matches the UI link.
                    page.goto(f'https://studio.youtube.com/video/{video_id}/analytics/tab-overview/period-default',
                              wait_until='domcontentloaded', timeout=45000)
                    page.get_by_text('Advanced mode', exact=True).click()
                    page.wait_for_url('**/explore?**', timeout=30000)
                    if 'time_period=since_publish&' not in page.url:
                        page.get_by_text('Last 28 days', exact=True).click()
                        captured.clear()  # Never mix the default 28-day figures into this read.
                        page.locator('ytcp-text-menu').get_by_text('Since published', exact=True).click()
                    for _ in range(20):
                        page.wait_for_timeout(500)
                        result = totals(captured, video_id)
                        if all(v is not None for v in result.values()):
                            break
                    if not channel_matches(page, channel_id):
                        return None  # discard entire read if identity changes
                    films[video_id] = totals(captured, video_id)
                except Error:
                    if not channel_matches(page, channel_id):
                        return None
                    films[video_id] = {'watchHours': None, 'views': None}
                finally:
                    page.remove_listener('response', response)
                print(f'{video_id}: {films[video_id]}', flush=True)
            return channel_id, dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), films


def write_read(root, relative, collected):
    path = root / relative
    old = json.loads(path.read_text()) if path.exists() else None
    data = add_read(old, *collected)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + '\n')


def git(root, *args, check=True):
    return subprocess.run(['git', '-C', str(root), *args], check=check, capture_output=True, text=True)


def publish(relative, collected):
    scratch = Path(os.environ.get('STUDIO_SCRATCH', tempfile.gettempdir()))
    scratch.mkdir(parents=True, exist_ok=True)
    # Keep failed publication worktrees for recovery; successful ones are removed.
    tree = Path(tempfile.mkdtemp(prefix='film-hours-', dir=scratch))
    for attempt in range(3):
        git(ROOT, 'fetch', 'origin', 'main')
        if attempt == 0:
            git(ROOT, 'worktree', 'add', '--detach', str(tree), 'origin/main')
        else:
            git(tree, 'reset', '--hard', 'origin/main')
        write_read(tree, relative, collected)
        git(tree, 'add', '--', str(relative))
        changed = git(tree, 'diff', '--cached', '--name-only').stdout.splitlines()
        if changed != [str(relative)]:
            raise RuntimeError('Unexpected publication scope')
        git(tree, 'commit', '-m', 'analytics: exact per-film Studio hours')
        result = git(tree, 'push', 'origin', 'HEAD:main', check=False)
        if result.returncode == 0:
            git(ROOT, 'worktree', 'remove', str(tree))
            return
        if not any(marker in result.stderr for marker in ('non-fast-forward', 'fetch first')):
            raise RuntimeError(f'Publication refused; retained {tree}')
    raise RuntimeError(f'Publication failed after three attempts; retained {tree}')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--channel', required=True, choices=channels.slugs())
    ap.add_argument('--publish', action='store_true')
    args = ap.parse_args()
    collected = collect(args.channel)
    if collected is None:
        print('Skipped: Studio unavailable, busy, or channel identity differs.')
        return
    relative = channels.analytics_dir(args.channel).relative_to(ROOT) / 'film_hours.json'
    if args.publish:
        publish(relative, collected)
    else:
        write_read(ROOT, relative, collected)


if __name__ == '__main__':
    main()
