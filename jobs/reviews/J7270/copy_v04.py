"""Copy verified J7270 deliverables to the existing private NAS/UAT locations."""
import hashlib
import json
import shutil
import time
from pathlib import Path

BUILD=Path('/Volumes/MiniWork/scratch/J7270-build-graded')
PACK=Path(__file__).resolve().parent
NAS=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/09_Final-Export/J7270_v04')
UAT=Path('/Users/benjaminoats/Library/Mobile Documents/com~apple~CloudDocs/OWB UAT')

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(500000),b''):h.update(b)
    return h.hexdigest()

def main():
    deadline=time.monotonic()+300
    for job in ['J7270-verify','J7270-phone']:
        done=Path('/Users/benjaminoats/_desk/logs')/(job+'.done')
        while not done.exists():
            assert time.monotonic()<deadline, 'Verification still running; read logs before resuming'
            time.sleep(5)
        assert done.read_text().strip()=='0', f'{job} failed; do not copy to UAT'
    assert not any(json.loads((BUILD/'gate_exit_codes.json').read_text()).values())
    assert Path('/Volumes/data').is_mount(), 'NAS must be mounted'
    integrity=json.loads((BUILD/'integrity.json').read_text())
    assert integrity['audio_packets_equal'] and integrity['unchanged_suffix_frames_equal']
    NAS.mkdir(parents=True,exist_ok=True)
    assert UAT.is_dir()
    copies=[]
    files=['029_Betelgeuse_full_rough_v04.mp4','029_Betelgeuse_full_rough_v04_PHONE.mp4']
    for name in files:
        src=BUILD/name; digest=sha(src)
        for dest in [NAS/name,UAT/name]:
            if dest.exists():
                size=dest.stat().st_size
                if size<src.stat().st_size:
                    # Resume only our byte-matching incomplete private copy.
                    with src.open('rb') as a,dest.open('rb') as b:
                        while chunk:=b.read(500000):
                            assert a.read(len(chunk))==chunk, f'Different partial file: {dest}'
                    with src.open('rb') as a,dest.open('ab') as b:
                        a.seek(size);shutil.copyfileobj(a,b,length=500000)
                else:
                    assert sha(dest)==digest, f'Existing different file: {dest}'
            else:
                with src.open('rb') as a,dest.open('xb') as b:
                    shutil.copyfileobj(a,b,length=500000)
            assert sha(dest)==digest
            copies.append({'file':str(dest),'sha256':digest,'bytes':dest.stat().st_size})
    for name in ['integrity.json','caption_gate.json','polish.json','gate_exit_codes.json','frame0.png','opening_end.png','unchanged_first.png']:
        dest=NAS/name
        if not dest.exists():
            with (BUILD/name).open('rb') as a,dest.open('xb') as b:shutil.copyfileobj(a,b,length=500000)
    for name in ['cuts_v04.json','captions_v04_en-GB.srt','gate_pool.json','gate_rulings.json']:
        dest=NAS/name
        if not dest.exists():
            with (PACK/name).open('rb') as a,dest.open('xb') as b:shutil.copyfileobj(a,b,length=500000)
    (BUILD/'copies.json').write_text(json.dumps(copies,indent=2)+'\n')
    print(json.dumps(copies,indent=2),flush=True)

if __name__=='__main__':main()
