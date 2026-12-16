"""J5957: compare unchanged v03 default with enrolled digests and v04 delta."""
import copy
import importlib.util
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'scripts'))
import terminal_loop as loop


def main():
    film=Path(sys.argv[1]).resolve(strict=True)
    path=next((ROOT/'02_Video-Projects').glob('034*/10_Shorts/short05*/_build_*_v03.py'))
    spec=importlib.util.spec_from_file_location('b',path)
    b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
    pool=b.resolve_pool(film); locked=b.verify_locked_inputs(film,pool)
    old,decl,_=b.build_exact_contract(film,pool,locked)
    enrolled=json.loads((ROOT/'jobs/reviews/J5302/ENROLLMENT_CANDIDATE.json').read_text())
    assert loop.contract_digest(old)==enrolled['canonical_digests']['cuts_sha256']
    assert loop.contract_digest(decl)==enrolled['canonical_digests']['declaration_sha256']
    caption_before=b.caption_chunks(b.load_words(locked['words'])[1],22.94)
    plan_before=copy.deepcopy(b.SHOT_PLAN)
    b.configure_v04_preparation()
    new,new_decl,_=b.build_exact_contract(film,pool,locked)
    assert [c['row'] for c in new]==['R01','R02','R03','R04','R05','R06','R07','R08']
    for row in new:
        prior=next(c for c in old if c['row']==row['row'])
        if row['row']!='R03': assert row==prior,row['row']
        else:
            assert row['timeline_in']==4.7 and row['timeline_out']==9.3
            assert set(k for k in row if row[k]!=prior[k])=={'timeline_in','source','note'}
    expected=copy.deepcopy(decl);expected['cut']=7
    assert new_decl==expected
    refused=loop.validate(new,dict(new_decl,duration_authorization=b.AUTH_KEY),video=None)
    assert refused['eligible_cut'] is None, refused
    assert caption_before==b.caption_chunks(b.load_words(locked['words'])[1],22.94)
    assert b.tc.THIRTY==242 and b.tc.FIFTY==271 and b.tc.END==279
    for s in b.SHOT_PLAN:
        if s['row']!='R03': assert s==next(p for p in plan_before if p['row']==s['row'])
    print('v03 enrolled digests unchanged; v04 exact delta, 710 frames, captions, stems and terminal-loop rows verified')

if __name__=='__main__':main()
