import json, subprocess, sys, numpy as np
SR=48000
pick_wav, pick_stt, lock_wav, lock_words, out_wav, out_words = sys.argv[1:7]
def load(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,dtype=np.float32)
def words(p):
    d=json.load(open(p)); return [x for x in d['words'] if x.get('type','word')=='word']
PRE,POST,GAP,FADE=0.04,0.06,0.28,0.010
pw=words(pick_stt); lw=words(lock_words)
# locked sentences used, by (first word start, last word end)
sent=[(12.80,13.80),(14.40,16.219),(16.64,18.50),(19.08,20.92),(21.40,22.80),(23.20,25.32),(26.28,28.06),(28.64,29.32)]
segs=[('pickup',pw[0]['start'],pw[-1]['end'],pw)]+[('locked',a,b,[x for x in lw if x['start']>=a-1e-3 and x['end']<=b+1e-3]) for a,b in sent]
P=load(pick_wav); L=load(lock_wav)
out=[]; ow=[]; t=0.0; srcmap=[]
for i,(src,a,b,ws) in enumerate(segs):
    A=load_a=a-PRE; B=b+POST
    x=(P if src=='pickup' else L)[int(round(A*SR)):int(round(B*SR))].copy()
    n=int(FADE*SR); r=np.linspace(0,1,n,dtype=np.float32); x[:n]*=r; x[-n:]*=r[::-1]
    if i: 
        sil=GAP-PRE-POST; out.append(np.zeros(int(round(sil*SR)),np.float32)); t+=sil
    for w in ws: ow.append({'text':w['text'],'start':round(t+w['start']-A,3),'end':round(t+w['end']-A,3),'src':src,'src_start':w['start']})
    srcmap.append({'src':src,'src_in':round(A,3),'src_out':round(B,3),'out_in':round(t,3)})
    out.append(x); t+=len(x)/SR
y=np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le',out_wav],input=y.tobytes(),check=True)
json.dump({'file':out_wav.split('/')[-1],'duration_s':round(len(y)/SR,3),'sources':{'pickup':pick_wav.split('/')[-1],'locked':lock_wav.split('/')[-1]},
 'note':'J4318 ruling 4.2 pickup + locked 025 VO; pauses closed to 0.28 s (ruling 1); word times re-based from Scribe (pickup) and locked words.json',
 'segments':srcmap,'words':ow},open(out_words,'w'),indent=1)
print(round(len(y)/SR,2), ow[:5])
