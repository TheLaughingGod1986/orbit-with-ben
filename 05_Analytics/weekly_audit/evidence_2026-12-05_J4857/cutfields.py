import subprocess,json,re,numpy as np
from faster_whisper import WhisperModel
import sys


def read_cuts(path='cuts.tsv'):
    # J4857 rev3: cuts.tsv has four tab-separated columns (video id, MP4 path, SHA-256, receipt ref).
    # Accept that layout; refuse any row with fewer than two columns rather than guessing.
    rows=[]
    for n,line in enumerate(open(path),1):
        parts=line.rstrip('\n').split('\t')
        if not line.strip():
            continue
        if len(parts)<2:
            raise ValueError(f'cuts.tsv line {n}: expected >=2 columns, got {len(parts)}')
        rows.append((parts[0],parts[1]))
    return rows


if '--parse-only' in sys.argv:
    # Validate the input file without running ffmpeg, ASR or any API read.
    r=read_cuts(); print(f'{len(r)} rows parsed:',' '.join(v for v,_ in r)); sys.exit(0)

m=WhisperModel("small.en",device="cpu",compute_type="int8")
out={}
for v,p in read_cuts():
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
    sc=subprocess.run(['ffmpeg','-v','info','-i',p,'-vf','scdet=threshold=10','-an','-f','null','-'],capture_output=True,text=True).stderr
    cuts=[float(x) for x in re.findall(r'lavfi\.scd\.time:\s*([\d.]+)',sc)]
    b=[0.0]+cuts+[dur]; holds=[round(b[i+1]-b[i],2) for i in range(len(b)-1)]
    li=int(np.argmax(holds))
    pcm=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'])
    a=np.frombuffer(pcm,np.float32)
    segs,_=m.transcribe(a,word_timestamps=True,language='en')
    w=[(round(x.start,2),round(x.end,2),x.word.strip()) for s in segs for x in s.words]
    # RMS onset (word times run early)
    fr=a[:len(a)//160*160].reshape(-1,160); rms=np.sqrt((fr**2).mean(1)); thr=max(0.02,rms.max()*0.1)
    on=float(np.argmax(rms>thr))*0.01
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-frames:v','1','-vf','scale=360:-1',f'f0_{v}.jpg'])
    subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',p,'-frames:v','1','-vf','scale=360:-1',f'fend_{v}.jpg'])
    out[v]=dict(file=p,duration_s=round(dur,3),scene_cuts_scdet10=cuts,first_distinct_cut_s=cuts[0] if cuts else None,
      longest_hold_s=holds[li],longest_hold_span=[round(b[li],2),round(b[li+1],2)],first_audio_onset_rms_s=round(on,2),
      first_word_asr=w[0] if w else None,transcript=' '.join(x[2] for x in w),words=w)
    print(v,dur,'cuts',len(cuts),'first',out[v]['first_distinct_cut_s'],'hold',holds[li],'onset',on,flush=True)
json.dump(out,open('cutfields.json','w'),indent=1)
