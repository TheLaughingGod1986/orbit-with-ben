import wave,array,math,json,hashlib,re
from pathlib import Path
base=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover')
out=Path('/Volumes/MiniWork/scratch/j4929-wt/jobs/reviews/J4929')
stem='hubble_saa_short_vo_v04_t01'
p=base/(stem+'.wav')
with wave.open(str(p),'rb') as f:
 params=f.getparams(); pcm=f.readframes(f.getnframes())
s=array.array('h',pcm);rate=params.framerate;ch=params.nchannels;hop=round(rate*.005)
quiet=[]
for i in range(0,params.nframes,hop):
 a=s[i*ch:min(i+hop,params.nframes)*ch];r=math.sqrt(sum(x*x for x in a)/max(1,len(a)))/32768
 quiet.append(r<=10**(-45/20))
runs=[];start=None
for i,q in enumerate(quiet+[False]):
 if q and start is None:start=i
 if not q and start is not None:
  runs.append((start*hop/rate,min(i*hop,params.nframes)/rate));start=None
w=json.loads((base/'stt'/stem/'stt_raw.json').read_text())['words'];w=[x for x in w if x['type']=='word']
gaps=[];cuts=[]
for a,b in zip(w,w[1:]):
 gap=b['start']-a['end']
 if gap<.25:continue
 candidates=[(x,y) for x,y in runs if x>=a['end']-.10 and y<=b['start']+.10 and y-x>=.25]
 largest=max(candidates,key=lambda z:z[1]-z[0],default=None)
 boundary=a['text'].endswith(('.', '?','!'))
 rec={'after':a['text'],'before':b['text'],'scribe_start':a['end'],'scribe_end':b['start'],'scribe_gap_s':round(gap,6),'quiet_run':largest,'sentence_boundary':boundary}
 if boundary and largest:
  x,y=largest;remove=(y-x)-.20;left=x+.10;right=y-.10
  # Quantize exactly to sample frames; retain a total of .20 seconds of the quiet run.
  i=round(left*rate);j=round(right*rate);cuts.append((i,j));rec['removed_frames']=[i,j];rec['removed_s']=(j-i)/rate
 gaps.append(rec)
cur=0;pieces=[]
for i,j in cuts:pieces.append(pcm[cur*ch*2:i*ch*2]);cur=j
pieces.append(pcm[cur*ch*2:]);der=b''.join(pieces)
dest=base/(stem+'_assembly_v01.wav')
assert not dest.exists(),'refuse overwrite'
with wave.open(str(dest),'wb') as f:f.setparams(params);f.writeframes(der)
def shift(t):return t-sum(max(0,min(t,j/rate)-i/rate) for i,j in cuts if t>i/rate)
adjusted=[{**x,'start':round(shift(x['start']),6),'end':round(shift(x['end']),6)} for x in w]
remaining=[{'after':a['text'],'before':b['text'],'gap_s':round(b['start']-a['end'],6)} for a,b in zip(adjusted,adjusted[1:]) if b['start']-a['end']>.25]
raw_loop=base/(stem+'_loop2_review.wav');asm_loop=base/(stem+'_assembly_v01_loop2_review.wav')
for dest2,data in [(raw_loop,pcm),(asm_loop,der)]:
 assert not dest2.exists()
 with wave.open(str(dest2),'wb') as f:f.setparams(params);f.writeframes(data+data)
paths=[p,base/(stem+'.mp3'),base/(stem+'_TAKE.json'),base/'stt'/stem/'stt_raw.json',dest,raw_loop,asm_loop,out/'HUBBLE_SHORT_VO_v04.txt']
e={'job':'J4929','audio_perception':False,'raw_duration_s':params.nframes/rate,'assembly_duration_s':len(der)/(ch*2*rate),'gaps':gaps,'cuts_frames':cuts,'assembly_words':adjusted,'assembly_scribe_gaps_over_025':remaining,'quiet_runs_over_025':[(x,y) for x,y in runs if y-x>.25],'here_fraction':next(x['start'] for x in adjusted if x['text']=='Here,')/(len(der)/(ch*2*rate)),'hashes':{str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}}
(out/'EVIDENCE.json').write_text(json.dumps(e,indent=2)+'\n')
print(json.dumps({k:v for k,v in e.items() if k not in ['hashes','assembly_words','quiet_runs_over_025']},indent=2))
