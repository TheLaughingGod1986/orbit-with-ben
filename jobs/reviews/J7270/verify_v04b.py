"""Tool evidence only. No approval, upload, board change or publication."""
import hashlib
import json
import re
import subprocess as sp
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PACK = Path(__file__).resolve().parent
BUILD = Path('/Volumes/MiniWork/scratch/J7270-build-v04b')
DONE = Path.home()/('_desk/logs/J7270-v04b.done')

def main():
    deadline = time.monotonic()+900
    while not DONE.exists():
        if time.monotonic()>deadline:
            raise RuntimeError('Render still running; do not start another copy')
        time.sleep(5)
    assert DONE.read_text().strip() == '0', 'Read render log before continuing'
    integrity = json.loads((BUILD/'integrity.json').read_text())
    assert integrity['audio_packets_equal'] and integrity['unchanged_suffix_frames_equal']
    video = Path(integrity['candidate'])
    probe = json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]))
    base = json.loads((BUILD/'baseline_probe.json').read_text())
    assert probe['format']['duration'] == base['format']['duration']
    (BUILD/'candidate_probe.json').write_text(json.dumps(probe,indent=2)+'\n')
    def stamp(s):
        h,m,x=s.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(x)
    srt = (PACK/'captions_v04_en-GB.srt').read_text()
    cues=[(stamp(a),stamp(b),c.strip()) for a,b,c in re.findall(r'(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)\n(.*?)(?=\n\n|\Z)',srt,re.S)]
    errors=[]
    duration=float(probe['format']['duration'])
    for i,(a,b,text) in enumerate(cues):
        if not (0<=a<b<=duration): errors.append(f'cue {i+1} outside film')
        if i and a<cues[i-1][1]:errors.append(f'cue {i+1} overlaps')
    assert len(cues)==169
    check={'verdict':'FAIL' if errors else 'PASS','errors':errors,'cues':len(cues),
           'duration_s':duration,'caption_sha256':hashlib.sha256(srt.encode()).hexdigest(),
           'basis':'Exact serving en-GB captions saved by J7073 on 25 December, copied unchanged. Alignment inherited from approved shortened preview and byte-identical audio; no new listening or ASR claimed.',
           'chapter_starts_s':[0,22,90,155,233,328],'end_screen_s':[506+28/30,526+27/30],
           'picture_label_max_y':265,'caption_zone_min_y':860,'credit_y':1036,'credit_font_px':25,'credit_corner':'bottom left',
           'supergiant_cue_start_s':next(a for a,b,t in cues if 'Betelgeuse is a red supergiant.' in t)}
    (BUILD/'caption_gate.json').write_text(json.dumps(check,indent=2)+'\n')
    results={}
    commands={
      'picture':['scripts/picture_qa.py',str(video),'--cuts',str(PACK/'cuts_v04b.json'),'--pool',str(PACK/'gate_pool.json'),'--reviewed-ok',str(PACK/'gate_rulings.json'),'--out-dir',str(BUILD/'picture_qa')],
      'polish':['scripts/polish_gate.py',str(video),'--cuts',str(PACK/'cuts_v04b.json'),'--reviewed-ok',str(PACK/'gate_rulings.json'),'--out',str(BUILD/'polish.json')]
    }
    for name,args in commands.items():
        with (BUILD/(name+'.log')).open('w') as log:
            results[name]=sp.run([sys.executable,*args],cwd=ROOT,stdout=log,stderr=sp.STDOUT).returncode
    results['captions']=1 if errors else 0
    (BUILD/'gate_exit_codes.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results),flush=True)
    return 0 if not any(results.values()) else 1

if __name__=='__main__':
    sys.exit(main())
