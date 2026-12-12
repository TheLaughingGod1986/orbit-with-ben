import subprocess,json,re,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
L={r['id']:r for r in json.load(open('lab_rows.json'))}
C=json.load(open('curves6_2026-12-12.json'))
out={}
for line in open('cuts.tsv'):
    v,p,_,_=line.rstrip('\n').split('\t')
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
    rows=C['curves'][v].get('rows') or []
    body=[(rows[i][0],rows[i-1][1]-rows[i][1]) for i in range(2,len(rows)) if rows[i][0]<=0.95]
    bs=sorted(body,key=lambda x:-x[1])[:2]
    sc=subprocess.run(['ffmpeg','-v','info','-i',p,'-vf','scdet=threshold=10','-an','-f','null','-'],capture_output=True,text=True).stderr
    cuts=[float(x) for x in re.findall(r'lavfi\.scd\.time:\s*([\d.]+)',sc)]
    b=[0.0]+cuts+[dur]; holds=[round(b[i+1]-b[i],2) for i in range(len(b)-1)]; li=int(np.argmax(holds))
    pcm=subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'])
    a=np.frombuffer(pcm,np.float32)
    segs,_=m.transcribe(a,word_timestamps=True,language='en')
    w=[(round(x.start,2),round(x.end,2),x.word.strip()) for s in segs for x in s.words]
    fr=a[:len(a)//160*160].reshape(-1,160); rms=np.sqrt((fr**2).mean(1)); thr=max(0.02,rms.max()*0.1)
    on=float(np.argmax(rms>thr))*0.01
    st=[dict(ratio=r,drop_pp=round(d*100,2),at_s=round(r*dur,2)) for r,d in bs]
    for s in st:
        t=s['at_s']; s['words_pm1s']=' '.join(x[2] for x in w if x[0]<=t+1.0 and x[1]>=t-1.0)
    t0=st[0]['at_s'] if st else None
    if t0: subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t0),'-i',p,'-frames:v','1','-vf','scale=360:-1',f'frame_{v}.jpg'])
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-frames:v','1','-vf','scale=360:-1',f'f0_{v}.jpg'])
    subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',p,'-frames:v','1','-vf','scale=360:-1',f'fend_{v}.jpg'])
    out[v]=dict(duration_s=round(dur,3),body_steepest=st,scene_cuts_scdet10=cuts,first_cut_s=cuts[0] if cuts else None,
      longest_hold_s=holds[li],longest_hold_span=[round(b[li],2),round(b[li+1],2)],first_audio_onset_rms_s=round(on,2),
      transcript=' '.join(x[2] for x in w),words=w,asr='faster_whisper small.en (word times run early ~0.3 s)')
    print(v,round(dur,2),'first cut',out[v]['first_cut_s'],'hold',holds[li],'onset',on,[(s['at_s'],s['drop_pp'],s['words_pm1s']) for s in st],flush=True)
json.dump(out,open('fields.json','w'),indent=1)
