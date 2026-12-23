import json
import pathlib
import sys
import tempfile
import unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import watch_retire as wr


def obj(wid, size=100, mod='2026-10-01T00:00:00Z', name='cut.mp4', prefix='watch'):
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
        self.public = {('OWB', '024', False): 'https://youtu.be/abc', ('OWB', '028', False): 'https://youtu.be/def'}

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


if __name__ == '__main__':
    unittest.main()
