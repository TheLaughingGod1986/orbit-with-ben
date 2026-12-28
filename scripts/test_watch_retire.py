import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import watch_retire as wr


def obj(wid, size=50_000, mod='2026-10-01T00:00:00Z', name='cut.mp4', prefix='watch'):
    return {'key': f'{prefix}/{wid}/0123456789abcdef-{name}', 'size': size, 'mod': mod}


class Rules(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.icloud = pathlib.Path(self.d.name)
        (self.icloud / 'OWB UAT').mkdir()
        for n in ['024_LightSpeed_v05b_PHONE.mp4', '026_Star_v04_PHONE.mp4', '026_Star_v05_PHONE.mp4', '030_New_v02_PHONE.mp4']:
            (self.icloud / 'OWB UAT' / n).write_bytes(b'x')
        (self.icloud / 'OWB UAT' / '028_Empty_v01_PHONE.mp4').write_bytes(b'')
        self.current = {'OWB UAT/024_LightSpeed_v05b_PHONE.mp4': 'owb-024', 'OWB UAT/026_Star_v04_PHONE.mp4': 'owb-026-v04',
                        'OWB UAT/026_Star_v05_PHONE.mp4': 'owb-026-v05', 'OWB UAT/030_New_v02_PHONE.mp4': 'owb-030',
                        'OWB UAT/028_Empty_v01_PHONE.mp4': 'owb-028'}
        self.regs = {w: {f} for f, w in self.current.items()}
        self.board = {'c': ['https://b.invalid/api/watch?v=owb-030&e=1', 'https://b.invalid/api/watch?v=owb-026-v05']}
        self.public = {('long', 'OWB', '024'): 'https://youtu.be/abc', ('long', 'OWB', '028'): 'https://youtu.be/def'}

    def tearDown(self):
        self.d.cleanup()

    def rows(self, objs, protected=(), name_index=None):
        r = wr.plan({'objects': objs}, self.regs, self.current, {}, set(protected), self.board, self.public, self.icloud,
                    name_index=name_index or {})
        return {x['watchId']: x for x in r}

    def test_a_only_watch_prefix(self):
        r = self.rows([obj('owb-024', prefix='social'), obj('owb-024')])
        self.assertEqual(len(r), 1)
        self.assertTrue(all(k.startswith('watch/') for k in (x['key'] for x in r.values())))

    def test_b_live_ask_kept_even_if_public(self):
        self.assertEqual(self.rows([obj('owb-024')], protected={'owb-024'})['owb-024']['action'], 'KEEP')

    def test_b_newest_unreleased_cut_kept(self):
        r = self.rows([obj('owb-030'), obj('owb-026-v05')])
        self.assertEqual(r['owb-030']['action'], 'KEEP')
        self.assertEqual(r['owb-026-v05']['action'], 'KEEP')

    def test_c_public_retired_with_youtube_link(self):
        x = self.rows([obj('owb-024')])['owb-024']
        self.assertEqual((x['action'], x['link']), ('RETIRE', 'https://youtu.be/abc'))
        self.assertIn('Public', x['rule'])

    def test_c_newer_cut_replaced(self):
        x = self.rows([obj('owb-026-v04'), obj('owb-026-v05')])['owb-026-v04']
        self.assertEqual(x['action'], 'RETIRE')
        self.assertIn('newer cut', x['rule'])

    def test_c_orphan_with_source_retired_without_source_kept(self):
        r = self.rows([obj('lost-1', name='099_X_v01.mp4'), obj('lost-2', name='098_Y_v01.mp4')],
                      name_index={'099_X_v01.mp4': ['/nas/099_X_v01.mp4']})
        self.assertEqual(r['lost-1']['action'], 'RETIRE')
        self.assertEqual(r['lost-2']['action'], 'KEEP')
        self.assertTrue(r['lost-2']['rule'].startswith('d:'))

    def test_d_zero_byte_source_kept(self):
        x = self.rows([obj('owb-028')])['owb-028']
        self.assertEqual(x['action'], 'KEEP')
        self.assertTrue(x['rule'].startswith('d:'))

    def test_choose_oldest_first_until_target(self):
        rows = [dict(action='RETIRE', bytes=50, lastModified='2026-11-01'), dict(action='RETIRE', bytes=50, lastModified='2026-10-01'),
                dict(action='KEEP', bytes=50, lastModified='2026-09-01')]
        picked, after = wr.choose(rows, 150, 110)
        self.assertEqual([p['lastModified'] for p in picked], ['2026-10-01'])
        self.assertEqual(after, 100)

    def test_c_older_duplicate_of_same_id_retired_newest_kept(self):
        objs = [obj('owb-030', mod='2026-10-01T00:00:00Z'), dict(obj('owb-030', mod='2026-11-01T00:00:00Z'), key='watch/owb-030/fedcba9876543210-cut.mp4')]
        r = wr.plan({'objects': objs}, self.regs, self.current, {}, set(), self.board, self.public, self.icloud)
        acts = {x['key']: x['action'] for x in r}
        self.assertEqual(acts[objs[0]['key']], 'RETIRE')
        self.assertEqual(acts[objs[1]['key']], 'KEEP')
        # deleting only the duplicate never marks the id retired
        self.assertEqual(wr.whole_ids([x for x in r if x['action'] == 'RETIRE'], r), [])

    def test_film_of_absolute_path_takes_channel_from_id(self):
        self.assertEqual(wr.film_of('/Volumes/x/02_Video-Projects/004_Torpedoes/ww2_004_v04.mp4', 'ww2-004-v04')[:2], ('WW2', '004'))

    def test_mark_retired_register(self):
        reg = self.icloud / 'reg.json'
        reg.write_text(json.dumps({'files': {'a.mp4': 'w1'}}))
        wr.mark_retired(reg, [dict(watchId='w1', rule='c: x', key='watch/w1/k', bytes=3, link='https://youtu.be/abc')])
        doc = json.loads(reg.read_text())
        self.assertEqual(doc['files'], {'a.mp4': 'w1'})
        self.assertEqual(doc['retired']['w1']['link'], 'https://youtu.be/abc')

    def test_board_card_links_out_for_retired(self):
        import kanban_snapshot as ks
        reg = self.icloud / 'reg.json'
        reg.write_text(json.dumps({'files': {}, 'retired': {'w1': {'link': 'https://youtu.be/abc'}, 'w2': {'link': ''}}}))
        old = ks.WATCH_REGISTER, ks.WATCH_LOCAL_REGISTER
        ks.WATCH_REGISTER = ks.WATCH_LOCAL_REGISTER = reg
        try:
            self.assertEqual(ks.retired_link('w1', 'OWB UAT/a.mp4', 'v1')['url'], 'https://youtu.be/abc')
            self.assertTrue(ks.retired_link('w2', 'OWB UAT/a.mp4', 'v1')['url'].startswith('shareddocuments://'))
        finally:
            ks.WATCH_REGISTER, ks.WATCH_LOCAL_REGISTER = old

    # J6797 regressions
    def latest_snapshot_fixture(self):
        snaps = self.icloud / 'snaps'
        snaps.mkdir()
        (snaps / '2026-12-21.json').write_text(json.dumps({'videos': [{'id': 'old-public', 'privacy': 'public'}]}))
        latest = snaps / '2026-12-22.json'
        vids = {'upload-public': {'privacyStatus': 'public'}}
        return snaps, latest, vids

    def test_latest_empty_snapshot_never_uses_older_or_upload_records(self):
        snaps, latest, vids = self.latest_snapshot_fixture()
        latest.write_text(json.dumps({'videos': []}))
        self.assertEqual(wr.public_ids(snaps, vids), set())

    def test_latest_invalid_json_aborts_without_fallback(self):
        snaps, latest, vids = self.latest_snapshot_fixture()
        latest.write_text('{invalid')
        with self.assertRaisesRegex(SystemExit, 'Retirement aborted: latest snapshot .*2026-12-22.json'):
            wr.public_ids(snaps, vids)

    def test_latest_invalid_schema_aborts_without_fallback(self):
        snaps, latest, vids = self.latest_snapshot_fixture()
        for doc in [[], {}, {'videos': None}, {'videos': {}}, {'videos': 'bad'},
                    {'videos': [None]}, {'videos': [{'id': 'x'}]},
                    {'videos': [{'id': None, 'privacy': 'public'}]},
                    {'videos': [{'id': '', 'privacy': 'public'}]},
                    {'videos': [{'id': 'x', 'privacy': 'unknown'}]},
                    {'videos': [{'id': 'valid', 'privacy': 'public'}, 'invalid']}]:
            with self.subTest(doc=doc):
                latest.write_text(json.dumps(doc))
                with self.assertRaisesRegex(SystemExit, 'Retirement aborted: latest snapshot'):
                    wr.public_ids(snaps, vids)

    def test_latest_unreadable_snapshot_aborts_without_fallback(self):
        snaps, latest, vids = self.latest_snapshot_fixture()
        latest.write_text(json.dumps({'videos': []}))
        def unreadable(path):
            if path == latest:
                raise PermissionError('fixture access denied')
            self.fail('must not read an older snapshot')
        with mock.patch.object(wr, 'load', side_effect=unreadable) as read:
            with self.assertRaisesRegex(SystemExit, 'Retirement aborted: latest snapshot .*fixture access denied'):
                wr.public_ids(snaps, vids)
            read.assert_called_once_with(latest)

    def test_no_snapshots_allows_only_explicit_public_uploads(self):
        snaps = self.icloud / 'empty-snaps'
        vids = {'public': {'privacyStatus': 'public'}, 'private': {'privacyStatus': 'private'},
                'unlisted': {'privacyStatus': 'unlisted'}, 'scheduled': {'publishAt': '2020-01-01T00:00:00Z'},
                'missing': {}, 'invalid': None}
        self.assertEqual(wr.public_ids(snaps, vids), {'public'})
        snaps.mkdir()
        self.assertEqual(wr.public_ids(snaps, vids), {'public'})

    def test_1_public_only_from_snapshot_or_explicit_status(self):
        snaps = self.icloud / 'snaps'
        vids = {'pubA': {'kind': 'long', 'privacyStatus': 'public'},
                'sched': {'kind': 'long', 'privacyStatus': None, 'publishAt': '2020-01-01T00:00:00Z'},
                'priv': {'kind': 'long', 'privacyStatus': 'private', 'publishAt': '2020-01-01T00:00:00Z'}}
        self.assertEqual(wr.public_ids(snaps, vids), {'pubA'})   # no snapshot: explicit "public" only, never past publishAt
        snaps.mkdir()
        (snaps / '2026-12-21.json').write_text(json.dumps({'videos': [{'id': 'pubA', 'privacy': 'public'}]}))
        (snaps / '2026-12-22.json').write_text(json.dumps({'videos': [{'id': 'pubA', 'privacy': 'private'},
                                                                       {'id': 'sched', 'privacy': 'public'}]}))
        self.assertEqual(wr.public_ids(snaps, vids), {'sched'})   # the latest snapshot is the authority

    def test_1_rescheduled_private_long_not_public(self):
        vids = {'vP1': {'kind': 'long', 'privacyStatus': 'private', 'file': '/Volumes/x/029/029_Betelgeuse_full_rough_v03b.mp4'}}
        rel = {'029': {'videoId': 'vP1', 'state': 'scheduled', 'publishAt': '2020-01-01T00:00:00Z'}}
        public = wr.public_ids(self.icloud / 'none', vids)
        self.assertEqual(wr.channel_public('OWB', vids, public, rel, 'owb-')[0], {})   # past publishAt never makes it Public
        snaps = self.icloud / 'snaps'
        snaps.mkdir()
        (snaps / '2026-12-22.json').write_text(json.dumps({'videos': [{'id': 'vP1', 'privacy': 'private'}]}))
        self.assertEqual(wr.channel_public('OWB', vids, wr.public_ids(snaps, vids), rel, 'owb-')[0], {})

    def test_choose_public_before_superseded_cuts(self):
        rows = [dict(action='RETIRE', bytes=50, lastModified='2026-09-01', rule='c: a newer cut of OWB 033 replaced it'),
                dict(action='RETIRE', bytes=50, lastModified='2026-11-01', rule='c: OWB 024 is Public on YouTube')]
        picked, _after = wr.choose(rows, 150, 110)
        self.assertEqual([p['lastModified'] for p in picked], ['2026-11-01'])

    def test_1_non_numbered_public_long_recognised(self):
        vids = {'13q4': {'kind': 'long', 'privacyStatus': 'public',
                         'file': '/Volumes/d/02_Video-Projects/_sleep_video_01/sleep_video_01_master_v02.mp4'},
                'ile': {'kind': 'long', 'privacyStatus': 'public',
                        'file': '/Volumes/d/02_Video-Projects/J01_Journey-To-Every-World/07_Edit-Project/J01_Journey_v03.mp4'}}
        out, _ = wr.channel_public('OWB', vids, {'13q4', 'ile'}, {}, 'owb-')
        self.assertEqual(out[('long', 'OWB', 'sleep_video_01_master')], 'https://youtu.be/13q4')
        self.assertEqual(out[('long', 'OWB', 'j01_journey')], 'https://youtu.be/ile')
        k, _v = wr.cut_key('/Volumes/d/02_Video-Projects/_sleep_video_01/sleep_video_01_master_v01_PHONE.mp4', 'owb-x')
        self.assertIn(k, out)   # an older cut of the Public sleep film matches the same long

    def test_2_short_public_only_by_its_own_record(self):
        vids = {'QEo': {'kind': 'short', 'privacyStatus': 'public',
                        'file': '/V/031_X/10_Shorts/sat12_solar_wind_air/06_Final-Exports/031_short_sat12_solar_wind_air_v03.mp4'},
                '2Bi': {'kind': 'short', 'privacyStatus': 'private',
                        'file': '/V/031_X/10_Shorts/global_auroras/06_Final-Exports/v05/031_short_global_auroras_v05.mp4'}}
        public, shorts = wr.channel_public('OWB', vids, {'QEo'}, {}, 'owb-')
        self.current = {'OWB UAT/031_short_global_auroras_v05_PHONE.mp4': 'owb-031-s4',
                        'OWB UAT/031_short_sat12_solar_wind_air_v03_PHONE.mp4': 'owb-031-s2'}
        self.regs = {w: {f} for f, w in self.current.items()}
        for f in self.current:
            (self.icloud / f).write_bytes(b'x')
        self.public, self.board = public, {}
        r = self.rows([obj('owb-031-s4'), obj('owb-031-s2')])
        self.assertEqual(r['owb-031-s4']['action'], 'KEEP')
        self.assertEqual((r['owb-031-s2']['action'], r['owb-031-s2']['link']), ('RETIRE', 'https://youtu.be/QEo'))

    def test_2_distinct_shorts_never_replace_each_other(self):
        self.current = {'OWB UAT/033_short01_a_v02_PHONE.mp4': 'owb-033-s1', 'OWB UAT/033_short02_b_v05_PHONE.mp4': 'owb-033-s2',
                        'OWB UAT/033_short02_b_v04_PHONE.mp4': 'owb-033-s2-old'}
        self.regs = {w: {f} for f, w in self.current.items()}
        for f in self.current:
            (self.icloud / f).write_bytes(b'x')
        self.board = {}
        r = self.rows([obj('owb-033-s1'), obj('owb-033-s2'), obj('owb-033-s2-old')])
        self.assertEqual(r['owb-033-s1']['action'], 'KEEP')       # a different Short's higher vNN doesn't replace it
        self.assertEqual(r['owb-033-s2']['action'], 'KEEP')
        self.assertEqual(r['owb-033-s2-old']['action'], 'RETIRE')  # the same Short's newer cut does
        self.assertIn('newer cut', r['owb-033-s2-old']['rule'])

    def test_2_standalone_short_in_other_film_folder_not_public(self):
        self.current = {'OWB UAT/026_shorts_first_second_recut_J2494/owb_sa_s7_pluto_heart_v02.mp4': 'owb-j2494-1-v02'}
        self.regs = {w: {f} for f, w in self.current.items()}
        (self.icloud / 'OWB UAT/026_shorts_first_second_recut_J2494').mkdir()
        (self.icloud / next(iter(self.current))).write_bytes(b'x')
        self.public = {('short', 'OWB', '026', '026_short_other'): 'https://youtu.be/aEf', ('long', 'OWB', '026'): 'https://youtu.be/L'}
        self.assertEqual(self.rows([obj('owb-j2494-1-v02')])['owb-j2494-1-v02']['action'], 'KEEP')

    def test_3_short_markers_without_the_word_short(self):
        for p in ['HOS UAT/hos_007_s04_x_v02.mp4', 'OWB UAT/024_fri06_muons_ground_v01.mp4', 'OWB UAT/025_wed11_opening_testA_v02.mp4',
                  'HOS UAT/hos_sa_s1_herschel_v01.mp4', '/V/ww2/005_X/ww2_005_st_nazaire_social_01_v01.mp4',
                  '/V/02_Video-Projects/027_X/10_Shorts/earth/earth_v03.mp4', '/V/x/Shorts/a_v01.mp4']:
            self.assertTrue(wr.is_short(p), p)
            self.assertEqual(wr.cut_key(p, 'owb-x')[0][0], 'short', p)
        for p in ['OWB UAT/024_LightSpeed_v05b_PHONE.mp4', 'HOS UAT/hos_007_newton_master_v03.mp4', 'OWB UAT/031_Sunday_v02.mp4']:
            self.assertFalse(wr.is_short(p), p)
        # a Short whose path has no marker is still a Short when the upload records call that name a Short
        k, _v = wr.cut_key('OWB UAT/027_earth_equator_weight_v03/earth_equator_weight_v03_PHONE.mp4', '', {'earth_equator_weight'})
        self.assertEqual(k[0], 'short')

    def test_3_short_never_matches_parent_long_public(self):
        self.current = {'OWB UAT/024_fri06_muons_ground_v01_PHONE.mp4': 'owb-024-fri06'}
        self.regs = {w: {f} for f, w in self.current.items()}
        (self.icloud / next(iter(self.current))).write_bytes(b'x')
        self.board = {}
        self.assertEqual(self.rows([obj('owb-024-fri06')])['owb-024-fri06']['action'], 'KEEP')

    def test_4_sidecar_and_stub_never_shadow_real_mp4(self):
        real = obj('owb-030', mod='2026-10-01T00:00:00Z')
        srt = dict(obj('owb-030', mod='2026-12-01T00:00:00Z', name='cut_en-GB.srt', size=30_000))
        stub = dict(obj('owb-030', mod='2026-12-02T00:00:00Z', name='stub.mp4', size=10), key='watch/owb-030/fedcba9876543210-stub.mp4')
        r = wr.plan({'objects': [real, srt, stub]}, self.regs, self.current, {}, set(), self.board, self.public, self.icloud)
        by = {x['key']: x for x in r}
        self.assertEqual(by[real['key']]['action'], 'KEEP')          # rule b still decides the real cut
        self.assertNotIn('duplicate', by[real['key']])
        self.assertEqual(by[srt['key']]['action'], 'KEEP')
        self.assertEqual(by[stub['key']]['action'], 'KEEP')

    def test_5_apply_writes_local_register_and_splits_lines(self):
        import subprocess
        import unittest.mock as um
        local, tracked = self.icloud / 'local.json', self.icloud / 'tracked.json'
        inv = self.icloud / 'inv.json'
        inv.write_text(json.dumps({'objects': [obj('owb-024')]}))
        local.write_text(json.dumps({'files': self.current}))
        done = subprocess.CompletedProcess([], 0, stdout=obj('owb-024')['key'] + '\r\n', stderr='')
        argv = ['watch_retire.py', '--root', str(self.icloud), '--inventory', str(inv), '--local-register', str(local),
                '--target-bytes', '0', '--apply']
        with um.patch.object(sys, 'argv', argv), um.patch.object(wr, 'protected', return_value=set()), \
                um.patch.object(wr, 'public_films', return_value=(self.public, frozenset())), \
                um.patch.object(wr, 'registers', return_value=(self.regs, self.current, {})), \
                um.patch.object(wr.subprocess, 'run', return_value=done), um.patch('builtins.print'):
            import kanban_snapshot as ks
            with um.patch.object(ks, 'ICLOUD', self.icloud):
                wr.main()
        self.assertIn('owb-024', json.loads(local.read_text())['retired'])
        self.assertFalse(tracked.exists())
        self.assertFalse((self.icloud / wr.REL).exists())   # never dirties the board worktree's tracked register

    def test_6_retired_link_absolute_path(self):
        import kanban_snapshot as ks
        reg = self.icloud / 'reg.json'
        reg.write_text(json.dumps({'files': {}, 'retired': {'w2': {'link': ''}}}))
        old = ks.WATCH_REGISTER, ks.WATCH_LOCAL_REGISTER
        ks.WATCH_REGISTER = ks.WATCH_LOCAL_REGISTER = reg
        try:
            card = ks.retired_link('w2', '/Volumes/data/studio-live/x/033_X_v05.mp4', 'v05')
            self.assertNotIn('shareddocuments://', card['url'])
            self.assertNotIn('Mobile%20Documents', card['url'])
        finally:
            ks.WATCH_REGISTER, ks.WATCH_LOCAL_REGISTER = old

    def test_4_other_cut_under_same_id_needs_own_source(self):
        newest = dict(obj('owb-030', mod='2026-11-01T00:00:00Z', name='030_New_v02_PHONE.mp4'), key='watch/owb-030/fedcba9876543210-030_New_v02_PHONE.mp4')
        other = obj('owb-030', mod='2026-10-01T00:00:00Z', name='030_short02_ice_v01.mp4')
        r = wr.plan({'objects': [newest, other]}, self.regs, self.current, {}, set(), self.board, self.public, self.icloud)
        self.assertEqual({x['key']: x['action'] for x in r}[other['key']], 'KEEP')
        r = wr.plan({'objects': [newest, other]}, self.regs, self.current, {}, set(), self.board, self.public, self.icloud,
                    name_index={'030_short02_ice_v01.mp4': ['/nas/030_short02_ice_v01.mp4']})
        self.assertEqual({x['key']: x['action'] for x in r}[other['key']], 'RETIRE')


class Protected(unittest.TestCase):
    def test_a_cut_ben_is_still_to_watch_is_kept_though_its_job_is_done(self):
        # 28 Dec 2026: a checker closes its own job and leaves the watch with Ben; his copy must not be cleared away.
        import datetime as dt
        import kanban_snapshot as ks
        soon = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=3)).strftime('%Y-%m-%dT%H:%MZ')
        def job(jid, due):
            return dict(id=jid, status='done', repo='ww2', awaits_ben=dict(channel='WW2', card='WW2:022', version='v03b',
                                                                          file=f'WW2 UAT/{jid}.mp4', due=due))
        reg = {'WW2 UAT/J1.mp4': 'ww2-j1', 'WW2 UAT/J2.mp4': 'ww2-j2'}
        with tempfile.TemporaryDirectory() as d:
            (pathlib.Path(d) / 'jobs').mkdir()
            (pathlib.Path(d) / 'jobs/queue.json').write_text(json.dumps({'jobs': [job('J1', soon), job('J2', '2026-12-01T12:00Z')]}))
            with mock.patch.object(ks, "watch_register", return_value=reg):
                kept = wr.protected(pathlib.Path(d))
        self.assertIn('ww2-j1', kept)
        self.assertNotIn('ww2-j2', kept)


if __name__ == '__main__':
    unittest.main()
