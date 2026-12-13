"""J2179 regressions. Synthetic media exercise real hash/probe/decode checks.
Fixture tests isolate the classification from absent production alignment/crop evidence.
"""
import copy
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import picture_qa as qa
import terminal_loop as loop


class TerminalLoop(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.tmp.name)
        cls.src = cls.root/'source.mp4'
        subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=90x160:rate=25',
                        '-t','4','-c:v','libx264','-pix_fmt','yuv420p',str(cls.src)],check=True)
        cls.vo = cls.root/'vo.txt'; cls.vo.write_text('locked VO synthetic bytes')
        cls.words = cls.root/'words.json'
        cls.words.write_text(json.dumps({'vo_sha256':loop.digest(cls.vo), 'words':[{'end':16.5}]}))
        cls.rule = cls.root/'prescription.md'; cls.rule.write_text('Synthetic prescribed terminal return.')
        cls.review_tmp = tempfile.TemporaryDirectory(prefix='terminal-loop-test-',
            dir=Path(__file__).resolve().parents[1]/'jobs/reviews')
        cls.review = Path(cls.review_tmp.name)/'review.md'
        cls.review.write_text('Synthetic review fixture; no production authorization.')

    @classmethod
    def tearDownClass(cls):
        cls.review_tmp.cleanup()
        cls.tmp.cleanup()

    def setup_recipe(self):
        framing = dict(offset=0., crop=[0,0,90,160], output=[90,160])
        def cut(t0,t1,src,row):
            return dict(timeline_in=t0,timeline_out=t1,source=str(src),row=row,
                        framing=copy.deepcopy(framing),upscale=1.,video=True,spoken='')
        body = self.root/'other.mp4'
        body.write_bytes(b'distinct synthetic body identity')
        cuts=[cut(0,2,self.src,'open'),cut(2,17,body,'body'),cut(17,18,self.src,'tail')]
        cuts[-1]['role']='prescribed_terminal_loop'
        cuts[0]['framing']['offset']=1.
        ev=lambda p:dict(path=str(p),sha256=loop.digest(p))
        d=dict(version=1,format='short',cut=2,duration=18,last_vo_word=16.5,
               source=ev(self.src),words=ev(self.words),vo=ev(self.vo),prescription=ev(self.rule),
               source_in=0.,source_out=1.,framing={k:v for k,v in framing.items() if k!='offset'})
        return cuts,d

    def test_real_preflight_and_legacy_optout(self):
        cuts,d=self.setup_recipe(); r=loop.validate(cuts,d)
        self.assertEqual(r['status'],'source_preflight',r)
        self.assertEqual(r['eligible_cut'],2)
        self.assertTrue(qa.reuse_checks(cuts)[2][0])
        self.assertEqual(qa.reuse_checks(cuts,r['eligible_cut'])[2][0],[])
        self.assertIn('rendered pixel/loop checks',r['pending'])
        self.assertEqual(len(qa.source_checks(cuts,{},r)),3)

    def test_channel_duration_boundaries_and_single_authority(self):
        for duration in (15, 16, 17.1, 18, 19, 20):
            with self.subTest(duration=duration):
                c,d=self.setup_recipe()
                c[1]['timeline_out']=duration-1
                c[-1].update(timeline_in=duration-1,timeline_out=duration)
                words=self.root/'band_words.json'
                words.write_text(json.dumps({'vo_sha256':loop.digest(self.vo),'words':[{'end':duration-1.5}]}))
                d.update(duration=duration,last_vo_word=duration-1.5,
                         words=dict(path=str(words),sha256=loop.digest(words)))
                self.assertEqual(loop.validate(c,d)['eligible_cut'] is not None, 16 <= duration <= 19)
        # A channel still using its former band supplies it through the open gate.
        with patch.object(loop,'shorts_band',return_value=(22,27)):
            c,d=self.setup_recipe()
            self.assertIsNone(loop.validate(c,d)['eligible_cut'])

    def authorized_recipe(self, duration=23.667):
        cuts, d = self.setup_recipe()
        cuts[1]['timeline_out'] = duration - 1
        cuts[-1].update(timeline_in=duration - 1, timeline_out=duration)
        words = self.root/'authorized_words.json'
        words.write_text(json.dumps({'vo_sha256': loop.digest(self.vo),
                                     'words': [{'end': duration - 1.5}]}))
        d.update(duration=duration, last_vo_word=duration - 1.5,
                 words=dict(path=str(words), sha256=loop.digest(words)))
        review = self.review
        review_relative = str(review.relative_to(Path(__file__).resolve().parents[1]))
        entry = dict(band=[22,27], declaration_sha256=loop.contract_digest(d),
                     cuts_sha256=loop.contract_digest(cuts),
                     review=dict(path=review_relative, sha256=loop.digest(review)))
        d['duration_authorization'] = 'synthetic-exact-cut'
        registry = dict(version=1, authorizations={'synthetic-exact-cut':entry})
        return cuts, d, registry

    def validate_authorized(self, cuts, d, registry, video=None):
        path = self.root/'duration_registry.json'
        path.write_text(json.dumps(registry))
        with patch.object(loop, 'DURATION_AUTHORIZATIONS', path):
            return loop.validate(cuts, d, video)

    def test_exact_cut_duration_authorization_boundaries(self):
        for duration in (21.999, 22, 23.667, 27, 27.001, 40, 60):
            with self.subTest(duration=duration):
                cuts,d,registry = self.authorized_recipe(duration)
                result = self.validate_authorized(cuts,d,registry)
                self.assertEqual(result['eligible_cut'] is not None, 22 <= duration <= 27, result)
                if result['eligible_cut'] is not None:
                    self.assertEqual(result['evidence']['duration_authorization'],
                                     dict(id='synthetic-exact-cut', **registry['authorizations']['synthetic-exact-cut']))
                    self.assertTrue(result['pending'])
                d.pop('duration_authorization')
                self.assertIsNone(loop.validate(cuts,d)['eligible_cut'])

    def test_duration_authorization_forgery_and_mismatch_fail_closed(self):
        cases = {
            'unknown': lambda c,d,r: d.update(duration_authorization='invented'),
            'boolean': lambda c,d,r: d.update(duration_authorization=True),
            'inline approval': lambda c,d,r: d.update(duration_authorization={'approved':True}),
            'changed duration': lambda c,d,r: d.update(duration=24),
            'changed body': lambda c,d,r: c[1].update(source='another-source.mp4'),
            'changed source': lambda c,d,r: d['source'].update(sha256='0'*64),
            'changed VO': lambda c,d,r: d['vo'].update(sha256='0'*64),
            'changed words': lambda c,d,r: d['words'].update(sha256='0'*64),
            'changed prescription': lambda c,d,r: d['prescription'].update(sha256='0'*64),
            'self attestation': lambda c,d,r: d.update(approved=True),
            'wide band': lambda c,d,r: r['authorizations']['synthetic-exact-cut'].update(band=[22,60]),
            'nonfinite band': lambda c,d,r: r['authorizations']['synthetic-exact-cut'].update(band=[22,float('nan')]),
            'bad review hash': lambda c,d,r: r['authorizations']['synthetic-exact-cut']['review'].update(sha256='0'*64),
            'external review': lambda c,d,r: r['authorizations']['synthetic-exact-cut']['review'].update(path='/tmp/review.md'),
            'escaped review': lambda c,d,r: r['authorizations']['synthetic-exact-cut']['review'].update(path='jobs/reviews/../../AGENTS.md'),
            'bad registry': lambda c,d,r: r.update(version=True),
            'empty registry': lambda c,d,r: r.update(authorizations={}),
        }
        for name, edit in cases.items():
            with self.subTest(name=name):
                cuts,d,registry = self.authorized_recipe()
                edit(cuts,d,registry)
                result = self.validate_authorized(cuts,d,registry)
                self.assertIsNone(result['eligible_cut'], result)
                self.assertEqual(result['status'], 'invalid')
                self.assertTrue(result['errors'])

    def test_reviewed_duration_does_not_waive_other_contract_checks(self):
        # Re-pin each deliberately invalid contract as if its duration alone had
        # been reviewed: original eligibility checks must still reject it.
        cases = {
            'hash': lambda c,d: d['source'].update(sha256='0'*64),
            'VO hash': lambda c,d: d['vo'].update(sha256='0'*64),
            'words hash': lambda c,d: d['words'].update(sha256='0'*64),
            'prescription hash': lambda c,d: d['prescription'].update(sha256='0'*64),
            'timeline gap': lambda c,d: c[1].update(timeline_in=2.5),
            'long tail': lambda c,d: (c[1].update(timeline_out=22), c[-1].update(timeline_in=22)),
            'VO overlap': lambda c,d: d.update(last_vo_word=23.5),
            'framing': lambda c,d: c[-1]['framing'].update(crop=[1,0,89,160]),
            'seam': lambda c,d: c[0]['framing'].update(offset=1.5),
            'role': lambda c,d: c[1].update(role='prescribed_terminal_loop'),
        }
        for name, edit in cases.items():
            with self.subTest(name=name):
                cuts,d,registry = self.authorized_recipe()
                edit(cuts,d)
                entry = registry['authorizations']['synthetic-exact-cut']
                entry['declaration_sha256'] = loop.contract_digest({k:v for k,v in d.items() if k != 'duration_authorization'})
                entry['cuts_sha256'] = loop.contract_digest(cuts)
                result = self.validate_authorized(cuts,d,registry)
                self.assertIsNone(result['eligible_cut'], result)

    def test_authorized_duration_keeps_body_reuse_and_render_checks(self):
        cuts,d,registry = self.authorized_recipe()
        cuts[1]['source'] = cuts[0]['source']
        cuts[1]['framing']['offset'] = 1.
        registry['authorizations']['synthetic-exact-cut']['cuts_sha256'] = loop.contract_digest(cuts)
        result = self.validate_authorized(cuts,d,registry)
        self.assertEqual(result['eligible_cut'], 2, result)
        rows = qa.source_checks(cuts, {}, result)
        self.assertTrue(any('reuse:' in f for row in rows for f in row['fail']))
        # A real source passed as the render has the wrong duration: no exemption.
        cuts,d,registry = self.authorized_recipe()
        result = self.validate_authorized(cuts,d,registry,self.src)
        self.assertIsNone(result['eligible_cut'], result)
        self.assertIn('rendered dimensions/duration', result['errors'][0])

    def test_fractional_pre_roll_join_is_not_rounding_overlap(self):
        c,d=self.setup_recipe()
        c[0]['framing']['offset']=.9
        c[0]['timeline_out']=.8
        c[1].update(timeline_in=.8,timeline_out=16.2)
        c[-1].update(timeline_in=16.2,timeline_out=17.1)
        words=self.root/'fractional_words.json'
        words.write_text(json.dumps({'vo_sha256':loop.digest(self.vo),'words':[{'end':16.}]}))
        d.update(duration=17.1,last_vo_word=16.,source_out=.9,
                 words=dict(path=str(words),sha256=loop.digest(words)))
        r=loop.validate(c,d)
        self.assertEqual(r['eligible_cut'],2,r)
        self.assertEqual(qa.source_checks(c,{},r)[-1]['fail'],[])

    def test_overlapping_undeclared_second_and_body_returns_fail(self):
        for mode in ('overlap', 'undeclared', 'second', 'body'):
            with self.subTest(mode=mode):
                c,d=self.setup_recipe()
                if mode == 'overlap': c[0]['framing']['offset']=.5
                if mode == 'undeclared': c[-1].pop('role')
                if mode == 'second': c[1]['role']='prescribed_terminal_loop'
                if mode == 'body':
                    c.insert(2,copy.deepcopy(c[0]))
                    c[1]['timeline_out']=15
                    c[2].update(timeline_in=15,timeline_out=17,row='body_repeat')
                    d['cut']=3
                r=loop.validate(c,d)
                rows=qa.source_checks(c,{},r)
                self.assertTrue(any(row['fail'] for row in rows))
                if mode != 'body':
                    self.assertIsNone(r['eligible_cut'])
                    self.assertTrue(qa.reuse_checks(c,len(c)-1)[len(c)-1][0])

    def test_invalid_contracts_fail_closed(self):
        cases = {
          'extra return':lambda c,d:d.update(returns=[0,2]),
          'boolean version':lambda c,d:d.update(version=True),
          'body row':lambda c,d:d.update(cut=1),
          'multiple roles':lambda c,d:c[0].update(role='prescribed_terminal_loop'),
          'no role':lambda c,d:c[-1].pop('role'),
          'false role':lambda c,d:c[-1].update(role='body'),
          'over one second':lambda c,d:(c[-1].update(timeline_in=16.9), c[1].update(timeline_out=16.9)),
          'VO overlap':lambda c,d:d.update(last_vo_word=17.1),
          'wrong hash':lambda c,d:d['source'].update(sha256='0'*64),
          'wrong source':lambda c,d:c[-1].update(source=__file__),
          'framing mismatch':lambda c,d:c[-1]['framing'].update(crop=[1,0,89,160]),
          'missing framing':lambda c,d:c[-1]['framing'].pop('crop'),
          'missing evidence':lambda c,d:d.pop('prescription'),
          'wrong word hash':lambda c,d:d['words'].update(sha256='0'*64),
          'under channel band':lambda c,d:d.update(duration=15),
          'wrong duration':lambda c,d:d.update(duration=60),
          'duration mismatch':lambda c,d:d.update(duration=17.5),
          'negative offset':lambda c,d:d.update(source_in=-1),
          'out of range':lambda c,d:d.update(source_out=40),
          'bad interval':lambda c,d:d.update(source_out=.5),
          'NaN':lambda c,d:d.update(source_in=float('nan')),
          'infinity':lambda c,d:c[-1]['framing'].update(offset=float('inf')),
          'boolean number':lambda c,d:d.update(source_in=False),
          'source offset mismatch':lambda c,d:c[-1]['framing'].update(offset=1),
          'spoken tail':lambda c,d:c[-1].update(spoken='unfinished speech'),
          'timeline gap':lambda c,d:c[1].update(timeline_in=2.5),
          'long format':lambda c,d:d.update(format='long'),
          'wrong crop bounds':lambda c,d:d['framing'].update(crop=[0,0,1000,160]),
        }
        for name,edit in cases.items():
            with self.subTest(name=name):
                c,d=self.setup_recipe(); edit(c,d); r=loop.validate(c,d)
                self.assertIsNone(r['eligible_cut'],r)
                self.assertEqual(r['status'],'invalid')
                self.assertTrue(r['errors'])


    def test_reviewed_ok_cannot_waive_reuse_or_contract(self):
        rows=[dict(source='x',offset=0,fail=['reuse: repeat','terminal loop: invalid'],warn=[])]
        qa.apply_reviewed(rows,{'x':dict(kinds=['reuse','terminal loop'],note='waive')},protect_reuse=True)
        self.assertEqual(len(rows[0]['fail']),2)

    def test_within_run_replay_and_body_quality_remain(self):
        c,d=self.setup_recipe(); c[-2]['source']=str(self.src)
        r=loop.validate(c,d)
        self.assertEqual(r['eligible_cut'],2)
        self.assertTrue(any('replays frames' in e for e in qa.reuse_checks(c,2)[2][0]))
        c,d=self.setup_recipe(); c[-1]['upscale']=3
        rows=qa.source_checks(c,{qa.stem(self.src):'Computer reconstruction'},loop.validate(c,d))
        self.assertTrue(any('sharpness' in e for e in rows[-1]['fail']))
        self.assertTrue(any('kind of picture' in e for e in rows[-1]['fail']))

    def test_optin_body_alias_still_repeats(self):
        c,d=self.setup_recipe()
        alias=self.root/'copy.mp4'; alias.write_bytes(self.src.read_bytes())
        c.insert(2,copy.deepcopy(c[0])); c[1]['timeline_out']=15
        c[2].update(timeline_in=15,timeline_out=17,source=str(alias),row='body_repeat')
        d['cut']=3
        r=loop.validate(c,d)
        rows=qa.source_checks(c,{},r)
        self.assertTrue(any('same stretch' in e for e in rows[2]['fail']))
        self.assertEqual(r['eligible_cut'],3)

    def test_missing_or_unreadable_body_source_fails_without_review_override(self):
        for kind in ('absent', 'broken_link', 'directory', 'unreadable'):
            with self.subTest(kind=kind):
                c,d=self.setup_recipe()
                path=self.root/('source_'+kind)
                if kind == 'broken_link' and not path.is_symlink():
                    path.symlink_to(self.root/'absent_target')
                if kind == 'directory': path.mkdir(exist_ok=True)
                c[1]['source']=str(path if kind != 'unreadable' else self.src)
                original=loop.digest
                def guarded(p):
                    if kind == 'unreadable' and Path(p).resolve() == self.src.resolve():
                        raise PermissionError('synthetic unreadable source')
                    return original(p)
                r=loop.validate(c,d)
                with patch.object(loop,'digest',side_effect=guarded):
                    rows=qa.source_checks(c,{},r)
                qa.apply_reviewed(rows,{c[1]['source']:dict(kinds=['terminal loop'],note='waive')},True)
                self.assertTrue(any('cannot verify reuse identity' in e for e in rows[1]['fail']))

    def test_invalid_body_offsets_cannot_downgrade_adjacent_footage(self):
        for bad in ('missing', None, float('nan'), float('inf'), -1, True, 'zero'):
            with self.subTest(offset=bad):
                c,d=self.setup_recipe()
                c[0]['framing']['offset']=0.
                # All adjacent rows use identical footage. The terminal return
                # must still fail within-run replay against the opening.
                c[1]['source']=str(self.src)
                if bad == 'missing': c[1]['framing'].pop('offset')
                else: c[1]['framing']['offset']=bad
                rows=qa.source_checks(c,{},loop.validate(c,d))
                self.assertTrue(any('finite nonnegative' in e for e in rows[1]['fail']))
                self.assertTrue(any('replays frames' in e for e in rows[2]['fail']))
        c,d=self.setup_recipe(); c[1]['source']=str(self.src)
        rows=qa.source_checks(c,{},loop.validate(c,d))
        self.assertTrue(any('replays frames' in e for e in rows[1]['fail']))
        self.assertTrue(any('replays frames' in e for e in rows[2]['fail']))

    def test_optin_legitimate_still_and_optout_missing_sources_unchanged(self):
        c,d=self.setup_recipe()
        still=self.root/'still.jpg'; still.write_bytes(b'distinct still bytes')
        c[1].update(source=str(still),video=False,framing={})
        rows=qa.source_checks(c,{},loop.validate(c,d))
        self.assertEqual(rows[1]['fail'],[])
        c[1]['source']=str(self.root/'not_here.mp4')
        c[1].update(video=True,framing={})
        self.assertEqual(qa.source_checks(c,{})[1]['fail'],[])

    def test_alignment_and_bounds(self):
        for end in (17.1, float('nan'), -1):
            c,d=self.setup_recipe()
            p=self.root/'bad_words.json'
            p.write_text(json.dumps({'vo_sha256':loop.digest(self.vo),'words':[{'end':end}]}))
            d.update(words=dict(path=str(p),sha256=loop.digest(p)),last_vo_word=end)
            self.assertIsNone(loop.validate(c,d)['eligible_cut'])
        c,d=self.setup_recipe(); c[0]['timeline_out']=5; c[1]['timeline_in']=5
        self.assertIsNone(loop.validate(c,d)['eligible_cut'])

    def test_real_render_correspondence_and_wrong_picture(self):
        c,d=self.setup_recipe(); render=self.root/'render.mp4'
        # Real source repeated for synthetic 18s output: only sample correspondence
        # is under test here, not all-body QA or production approval.
        subprocess.run(['ffmpeg','-v','error','-y','-stream_loop','-1','-i',str(self.src),
                        '-t','18','-vf',"setpts=PTS-STARTPTS",'-c:v','libx264',str(render)],check=True)
        # Tail at 17s in a 4s repeating source is wrong and must fail.
        self.assertIsNone(loop.validate(c,d,render)['eligible_cut'])
        good=self.root/'good.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(self.src),'-filter_complex',
          '[0:v]split=3[a][b][c];[a]trim=start=1:duration=2,setpts=PTS-STARTPTS[x];'
          '[c]trim=duration=1,setpts=PTS-STARTPTS,loop=loop=14:size=25:start=0[z];'
          '[b]trim=duration=1,setpts=PTS-STARTPTS[y];[x][z][y]concat=n=3:v=1:a=0',
          '-t','18','-c:v','libx264',str(good)],check=True)
        r=loop.validate(c,d,good)
        self.assertEqual(r['status'],'rendered_correspondence',r)
        self.assertIn('samples do not establish seamless motion',r['pending'][0])

    def test_cli_preflight_is_not_pass_and_invalid_is_fail(self):
        c,d=self.setup_recipe()
        paths=[]
        for name,data in [('cuts',c),('declaration',d)]:
            p=self.root/(name+'.json');p.write_text(json.dumps(data)); paths.append(str(p))
        args=['--cuts',paths[0],'--terminal-loop',paths[1],'--out-dir',str(self.root/'report')]
        self.assertEqual(qa.main(args),2)
        report=json.loads((self.root/'report/picture_qa.json').read_text())
        self.assertEqual(report['verdict'],'PREFLIGHT')
        self.assertEqual(len(report['rows']),3)
        d.pop('source');Path(paths[1]).write_text(json.dumps(d))
        self.assertEqual(qa.main(args),1)

    def test_j2169_complete_cut_lists_preserve_body_failures(self):
        expected={'B':['S04','S05'],'C':['S05']}
        for label,body in expected.items():
            c=json.loads((Path(__file__).parent/'fixtures/terminal_loop'/f'Short_{label}_cuts.json').read_text())
            self.assertEqual([c[k]['row'] for k,v in qa.reuse_checks(c).items() if v[0]],body+['loop_tail'])
            # A completed evidence contract may classify ONLY the final loop.
            # Original fixture has no crop/alignment contract and is not approved.
            self.assertEqual([c[k]['row'] for k,v in qa.reuse_checks(c,len(c)-1).items() if v[0]],body+['loop_tail'])
            self.assertEqual(loop.validate(c,{})['status'],'invalid')
            # Complete only synthetic framing/alignment/source evidence to exercise
            # structural eligibility, without certifying the real production crop.
            completed=copy.deepcopy(c); _,d=self.setup_recipe()
            opening_source=completed[0]['source']
            sources={opening_source: str(self.src)}
            for row in completed:
                original=row['source']
                if original not in sources:
                    local=self.root/('fixture_'+str(len(sources))+'.mp4')
                    local.write_bytes(original.encode())
                    sources[original]=str(local)
                row['source']=sources[original]
            for row in (completed[0],completed[-1]):
                row['framing']=dict(offset=0.,**d['framing'])
            completed[-1]['role']='prescribed_terminal_loop'
            completed[0]['framing']['offset']=1.
            length=completed[-1]['timeline_out']-completed[-1]['timeline_in']
            completed[-1]['framing']['offset']=1.-length
            d.update(cut=len(completed)-1,duration=completed[-1]['timeline_out'],source_in=1.-length,source_out=1.)
            with patch.object(loop,'shorts_band',return_value=(22,27)):
                result=loop.validate(completed,d)
            self.assertEqual(result['eligible_cut'],len(completed)-1,result)
            rows=qa.source_checks(completed,{},result)
            self.assertEqual([r['row'] for r in rows if r['fail']],body+['loop_tail'])


class ScaleBeforeCrop(TerminalLoop):
    """Exercise the v2 contract as well as all inherited v1 protections."""

    def v2_recipe(self, actual=False):
        c,d=self.setup_recipe()
        if actual:
            source=self.root/'wide.mp4'
            if not source.exists():
                subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i',
                    'testsrc2=size=1280x720:rate=30','-t','4','-c:v','libx264',
                    '-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',str(source)],check=True)
            for row in (c[0],c[-1]): row['source']=str(source)
            d['source']=dict(path=str(source),sha256=loop.digest(source))
            sw,sh,x,w,h=3008,1692,1028,952,1692
        else:
            sw,sh,x,w,h=180,320,0,180,320
        f=dict(operations=[dict(op='scale',width=sw,height=sh,interpolation='lanczos'),
                           dict(op='crop',x=x,y=0,width=w,height=h),
                           dict(op='setsar',num=1,den=1),dict(op='fps',num=30,den=1)],
               output=[w,h],portrait_width='nearest_even')
        d.update(version=2,framing=f)
        for row in (c[0],c[-1]):
            row['framing']={'offset':row['framing']['offset'],**copy.deepcopy(f)}
        return c,d

    def match_rows(self,c,d):
        for row in (c[0],c[-1]):
            row['framing']={'offset':row['framing']['offset'],**copy.deepcopy(d['framing'])}

    def test_v2_allowlist_and_bounds(self):
        cases={
            'order':lambda f:f['operations'].reverse(),
            'interpolation':lambda f:f['operations'][0].update(interpolation='bilinear'),
            'nonuniform':lambda f:f['operations'][0].update(width=182),
            'excessive scale':lambda f:f['operations'][0].update(width=270,height=480),
            'outside crop':lambda f:f['operations'][1].update(x=1),
            'negative crop':lambda f:f['operations'][1].update(x=-1),
            'output mismatch':lambda f:f.update(output=[178,320]),
            'not nearest even':lambda f:(f['operations'][1].update(width=178),f.update(output=[178,320])),
            'odd size':lambda f:(f['operations'][1].update(width=179),f.update(output=[179,320])),
            'wrong SAR':lambda f:f['operations'][2].update(num=2),
            'zero fps':lambda f:f['operations'][3].update(num=0),
            'boolean fps':lambda f:f['operations'][3].update(num=True),
            'NaN scale':lambda f:f['operations'][0].update(width=float('nan')),
            'inf crop':lambda f:f['operations'][1].update(x=float('inf')),
            'float crop':lambda f:f['operations'][1].update(x=0.),
            'missing fps':lambda f:f['operations'].pop(),
            'missing flag':lambda f:f['operations'][0].pop('interpolation'),
            'arbitrary filter':lambda f:f.update(filter='hflip'),
            'extra operation':lambda f:f['operations'].append(dict(op='hflip')),
            'extra parameter':lambda f:f['operations'][0].update(speed=2),
            'missing width rule':lambda f:f.pop('portrait_width'),
            'percentage tolerance':lambda f:f.update(portrait_width='tolerance'),
        }
        for name,edit in cases.items():
            with self.subTest(name=name):
                c,d=self.v2_recipe(); edit(d['framing']); self.match_rows(c,d)
                r=loop.validate(c,d)
                self.assertIsNone(r['eligible_cut'],r)
                self.assertTrue(r['errors'])
        for rule in ('exact','nearest_even'):
            c,d=self.v2_recipe(); d['framing']['portrait_width']=rule; self.match_rows(c,d)
            self.assertEqual(loop.validate(c,d)['status'],'source_preflight')

    def test_v2_evidence_timeline_and_reuse_protections(self):
        for mode in ('overlap','undeclared','second','body','offset','hash','VO','changed framing'):
            with self.subTest(mode=mode):
                c,d=self.v2_recipe()
                if mode=='overlap': c[0]['framing']['offset']=.5
                if mode=='undeclared': c[-1].pop('role')
                if mode=='second': c[1]['role']='prescribed_terminal_loop'
                if mode=='body':
                    c.insert(2,copy.deepcopy(c[0]));c[1]['timeline_out']=15
                    c[2].update(timeline_in=15,timeline_out=17);d['cut']=3
                if mode=='offset': c[-1]['framing']['offset']=.1
                if mode=='hash': d['source']['sha256']='0'*64
                if mode=='VO': d['last_vo_word']=17.1
                if mode=='changed framing': c[-1]['framing']['operations'][1]['x']=1
                r=loop.validate(c,d)
                if mode=='body':
                    self.assertTrue(any(row['fail'] for row in qa.source_checks(c,{},r)))
                else: self.assertIsNone(r['eligible_cut'],r)
        c,d=self.v2_recipe();r=loop.validate(c,d)
        self.assertEqual(qa.reuse_checks(c,r['eligible_cut'])[2][0],[])
        self.assertTrue(qa.reuse_checks(c)[2][0])

    def test_actual_recipe_rendered_correspondence_and_inverse_difference(self):
        c,d=self.v2_recipe(actual=True);src=Path(d['source']['path'])
        output,filters=loop.scale_before_crop(d['framing'],loop.probe(src)['streams'][0])
        expected=loop.frame(src,1,recipe=filters)
        inverse=loop.frame(src,1,crop=[437,0,405,720])
        self.assertNotEqual(expected,inverse,'rounded inverse is a different resampling operation')
        good=self.root/'v2_good.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-filter_complex',
            '[0:v]split=2[a][b];[a]trim=start=1:duration=2,setpts=PTS-STARTPTS,'+
            ','.join(filters)+',tpad=stop_mode=clone:stop_duration=15[x];'
            '[b]trim=duration=1,setpts=PTS-STARTPTS,'+','.join(filters)+
            '[y];[x][y]concat=n=2:v=1:a=0',
            '-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p',str(good)],check=True)
        r=loop.validate(c,d,good)
        self.assertEqual(r['status'],'rendered_correspondence',r)
        for name,edit in {
            'offset':lambda c,d:c[0]['framing'].update(offset=1.5),
            'crop':lambda c,d:d['framing']['operations'][1].update(x=0),
            'fps':lambda c,d:d['framing']['operations'][3].update(num=25),
            'scale':lambda c,d:d['framing']['operations'][0].update(width=2944,height=1656),
        }.items():
            with self.subTest(name=name):
                badc,badd=copy.deepcopy(c),copy.deepcopy(d);edit(badc,badd);self.match_rows(badc,badd)
                self.assertIsNone(loop.validate(badc,badd,good)['eligible_cut'])
        original_probe=loop.probe
        for change in ({'sample_aspect_ratio':'2:1'}, {'avg_frame_rate':'25/1'},
                       {'width':950}, {'avg_frame_rate':'0/0'}):
            def changed_probe(path):
                info=original_probe(path)
                if Path(path)==good: info['streams'][0].update(change)
                return info
            with self.subTest(render_probe=change), patch.object(loop,'probe',side_effect=changed_probe):
                self.assertIsNone(loop.validate(c,d,good)['eligible_cut'])
        # Type equality is strict even where Python considers True == 1.
        c,d=self.v2_recipe();c[-1]['framing']['operations'][2]['num']=True
        self.assertIsNone(loop.validate(c,d)['eligible_cut'])
        # No aspect tolerance: 950 is even and close, but not nearest-even.
        c,d=self.v2_recipe(actual=True)
        d['framing']['output'][0]=950;d['framing']['operations'][1]['width']=950;self.match_rows(c,d)
        self.assertIsNone(loop.validate(c,d)['eligible_cut'])

    def test_v2_render_fractional_timing_and_fps(self):
        c,d=self.v2_recipe()
        rate=30000/1001
        opening=24/rate;tail=27/rate;duration=540/rate
        c[0]['timeline_out']=opening;c[0]['framing']['offset']=tail
        c[1].update(timeline_in=opening,timeline_out=duration-tail)
        c[-1].update(timeline_in=duration-tail,timeline_out=duration)
        d.update(duration=duration,source_out=tail)
        d['framing']['operations'][3].update(num=30000,den=1001);self.match_rows(c,d)
        _,filters=loop.scale_before_crop(d['framing'],loop.probe(self.src)['streams'][0])
        good=self.root/'fractional.mp4'
        # 24 opening, 489 body and 27 return frames at 30000/1001 fps.
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(self.src),'-filter_complex',
            '[0:v]split=2[a][b];[a]trim=start='+str(tail)+',setpts=PTS-STARTPTS,'+
            ','.join(filters)+',trim=end_frame=24,tpad=stop_mode=clone:stop=489[x];'
            '[b]setpts=PTS-STARTPTS,'+','.join(filters)+',trim=end_frame=27[y];'
            '[x][y]concat=n=2:v=1:a=0',
            '-c:v','libx264','-preset','ultrafast','-crf','12',str(good)],check=True)
        r=loop.validate(c,d,good)
        self.assertEqual(r['status'],'rendered_correspondence',r)

    def test_v2_ties_source_sar_and_fractional_boundaries(self):
        # Fixed-height tie at width 9: nearest-even exact tie chooses 10.
        stream=dict(width=90,height=160,sample_aspect_ratio='1:1')
        c,d=self.v2_recipe();f=d['framing']
        f['operations'][1].update(width=10,height=16);f['output']=[10,16]
        self.assertEqual(loop.scale_before_crop(f,stream)[0],[10,16])
        f['operations'][1]['width']=8;f['output'][0]=8
        self.assertRaises(ValueError,loop.scale_before_crop,f,stream)
        c,d=self.v2_recipe()
        self.assertRaises(ValueError,loop.scale_before_crop,d['framing'],dict(stream,sample_aspect_ratio='2:1'))
        # Rational fps and fractional pre-roll bounds are represented without rounding.
        for length in (1/30, 1001/30000, .9):
            c,d=self.v2_recipe(); c[0]['framing']['offset']=length
            c[1]['timeline_out']=18-length;c[-1]['timeline_in']=18-length
            d.update(source_out=length)
            d['framing']['operations'][3].update(num=30000,den=1001);self.match_rows(c,d)
            r=loop.validate(c,d);self.assertEqual(r['status'],'source_preflight',r)
            d['source_out']=length+1e-4
            self.assertIsNone(loop.validate(c,d)['eligible_cut'])



class AbsentSourceSAR(TerminalLoop):
    """Real encoded absent metadata, with all inherited v1 evidence safeguards."""
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.absent = cls.root/'absent.mkv'
        cls.square = cls.root/'square.mkv'
        cls.nonsquare = cls.root/'nonsquare.mkv'
        for path, sar in ((cls.absent, '0'), (cls.square, '1'), (cls.nonsquare, '2')):
            subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i',
                'testsrc2=size=1280x720:rate=24','-vf','setsar='+sar,
                '-t','4','-c:v','libx264','-preset','ultrafast',str(path)],check=True)
        cls.absent_probe = loop.probe(cls.absent)
        assert 'sample_aspect_ratio' not in cls.absent_probe['streams'][0]
        assert 'display_aspect_ratio' not in cls.absent_probe['streams'][0]
        assert loop.probe(cls.square)['streams'][0]['sample_aspect_ratio'] == '1:1'
        assert loop.probe(cls.nonsquare)['streams'][0]['sample_aspect_ratio'] == '2:1'

    match_rows = ScaleBeforeCrop.match_rows

    def v3_recipe(self):
        c,d=self.setup_recipe()
        d.update(version=3, source=dict(path=str(self.absent),sha256=loop.digest(self.absent)))
        d['framing']=dict(source_sar_policy=loop.ABSENT_SAR_POLICY,
            operations=[dict(op='scale',width=3008,height=1692,interpolation='lanczos'),
                        dict(op='crop',x=1028,y=0,width=952,height=1692),
                        dict(op='setsar',num=1,den=1),dict(op='fps',num=30,den=1)],
            output=[952,1692],portrait_width='nearest_even')
        for row in (c[0],c[-1]): row['source']=str(self.absent)
        self.match_rows(c,d)
        return c,d

    def test_absence_policy_and_probe_values_fail_closed(self):
        c,d=self.v3_recipe(); before=copy.deepcopy(self.absent_probe)
        r=loop.validate(c,d)
        self.assertEqual(r['status'],'source_preflight',r)
        self.assertEqual(r['evidence']['source_pixel_metadata'],{})
        self.assertEqual(r['evidence']['source_sar_policy'],loop.ABSENT_SAR_POLICY)
        self.assertEqual(before,self.absent_probe)
        for key in ('sample_aspect_ratio','display_aspect_ratio'):
            for value in (None,'',True,1,0,'N/A','0:0','0:1','bad','1:1','2:1','16:9'):
                stream=copy.deepcopy(before['streams'][0]);stream[key]=value
                with self.subTest(key=key,value=value):
                    self.assertRaises(ValueError,loop.scale_before_crop,d['framing'],stream,3)
        for path in (self.square,self.nonsquare):
            self.assertRaises(ValueError,loop.scale_before_crop,d['framing'],loop.probe(path)['streams'][0],3)
        f=copy.deepcopy(d['framing']);f.pop('source_sar_policy')
        self.assertRaises(ValueError,loop.scale_before_crop,f,before['streams'][0],3)
        for mode in ('missing','wrong','mismatch','boolean','version2'):
            c,d=self.v3_recipe()
            if mode=='missing': d['framing'].pop('source_sar_policy');self.match_rows(c,d)
            if mode=='wrong': d['framing']['source_sar_policy']='assume_square';self.match_rows(c,d)
            if mode=='boolean': d['framing']['source_sar_policy']=True;self.match_rows(c,d)
            if mode=='mismatch': c[-1]['framing']['source_sar_policy']='assume_square'
            if mode=='version2':
                d['version']=2;d['framing'].pop('source_sar_policy');self.match_rows(c,d)
            self.assertIsNone(loop.validate(c,d)['eligible_cut'],mode)

    def test_actual_absent_source_render_and_negatives(self):
        c,d=self.v3_recipe()
        _,filters=loop.scale_before_crop(d['framing'],self.absent_probe['streams'][0],3)
        good=self.root/'v3_good.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(self.absent),'-filter_complex',
            '[0:v]split=2[a][b];[a]trim=start=1:duration=2,setpts=PTS-STARTPTS,'+
            ','.join(filters)+',tpad=stop_mode=clone:stop_duration=15[x];'
            '[b]trim=duration=1,setpts=PTS-STARTPTS,'+','.join(filters)+
            '[y];[x][y]concat=n=2:v=1:a=0','-c:v','libx264','-preset','ultrafast',
            '-crf','12','-pix_fmt','yuv420p',str(good)],check=True)
        r=loop.validate(c,d,good)
        self.assertEqual(r['status'],'rendered_correspondence',r)
        self.assertEqual(len(r['evidence']['rendered_frame_mae']),4)
        for mode in ('offset','order','crop','interpolation','fps','dimensions','policy','hash',
                     'overlap','second','lastword','longtail','adjacency','bool'):
            bc,bd=copy.deepcopy(c),copy.deepcopy(d)
            ops=bd['framing']['operations']
            if mode=='offset': bc[0]['framing']['offset']=1.5
            if mode=='order': ops.reverse()
            if mode=='crop': ops[1]['x']=0
            if mode=='interpolation': ops[0]['interpolation']='bilinear'
            if mode=='fps': ops[3]['num']=25
            if mode=='dimensions': ops[1]['width']=950;bd['framing']['output'][0]=950
            if mode=='policy': bd['framing'].pop('source_sar_policy')
            if mode=='hash': bd['source']['sha256']='0'*64
            if mode=='overlap': bc[0]['framing']['offset']=.5
            if mode=='second': bc[1]['role']='prescribed_terminal_loop'
            if mode=='lastword': bd['last_vo_word']=17.1
            if mode=='longtail': bc[-1]['timeline_in']=16.9;bc[1]['timeline_out']=16.9
            if mode=='adjacency': bd['source_in']=.1;bd['source_out']=1.1;bc[-1]['framing']['offset']=.1
            if mode=='bool': ops[2]['num']=True
            self.match_rows(bc,bd)
            with self.subTest(mode=mode):self.assertIsNone(loop.validate(bc,bd,good)['eligible_cut'])
        for label, sar in (('absent', '0'), ('nonsquare', '2')):
            encoded=self.root/('render_'+label+'.mkv')
            subprocess.run(['ffmpeg','-v','error','-i',str(good),'-vf','setsar='+sar,
                '-c:v','libx264','-preset','ultrafast',str(encoded)],check=True)
            metadata=loop.probe(encoded)['streams'][0]
            if label=='absent':
                self.assertNotIn('sample_aspect_ratio',metadata)
                self.assertNotIn('display_aspect_ratio',metadata)
            else: self.assertEqual(metadata['sample_aspect_ratio'],'2:1')
            self.assertIsNone(loop.validate(c,d,encoded)['eligible_cut'])
        original_probe=loop.probe
        for value in ('absent','2:1',None,'N/A'):
            def changed(path):
                info=original_probe(path)
                if Path(path)==good:
                    if value=='absent': info['streams'][0].pop('sample_aspect_ratio',None)
                    else: info['streams'][0]['sample_aspect_ratio']=value
                return info
            with patch.object(loop,'probe',side_effect=changed):
                self.assertIsNone(loop.validate(c,d,good)['eligible_cut'])
        wrong=self.root/'wrong.mp4'
        subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','color=white:size=952x1692:rate=30',
            '-t','18','-c:v','libx264','-preset','ultrafast',str(wrong)],check=True)
        r=loop.validate(c,d,wrong)
        self.assertIsNone(r['eligible_cut'])
        self.assertEqual(len(r['evidence']['rendered_frame_mae']),4)
        # Body repeats and aliases stay failures after a valid v3 preflight.
        bc=copy.deepcopy(c);bc[1]['source']=str(self.absent)
        rows=qa.source_checks(bc,{},loop.validate(bc,d))
        self.assertTrue(any('replays frames' in e for e in rows[1]['fail']))


if __name__=='__main__': unittest.main()
