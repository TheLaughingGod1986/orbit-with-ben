"""Trace retained intermediates; never rebuild or modify media."""
import runpy,json,hashlib
from pathlib import Path
x=runpy.run_path(str(Path(__file__).with_name('diagnose.py'))); P=x['P']; frames=x['frames']; pts=x['pts']; mae=x['mae']; r=x['r']
W=Path('/Volumes/MiniWork/scratch/J3871-build-v04'); result={}
for name in ['seg0.mp4','seg1.mp4','picture.mp4']:
 a=frames(str(W/name),'null'); p=pts(str(W/name)); result[name]=dict(frame_count=len(a),first_pts=p[:3],last_pts=p[-3:],sha256=hashlib.sha256((W/name).read_bytes()).hexdigest())
 if name=='seg0.mp4': result[name]['last_frame_source40_mae']=mae(a[-1],x['s'][40])
 if name=='seg1.mp4': result[name]['final_frame23_to_segment_first_mae']=mae(r[23],a[0])
 if name=='picture.mp4':
  result[name]['around_cut']=[dict(index=i,pts=p[i],final_mae=mae(r[i],a[i]),source40_mae=mae(a[i],x['s'][40])) for i in range(21,26)]
result['commands']=x['commands']
b=Path('/Volumes/MiniWork/scratch/J3871-hos/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/_build_s03_apple_head_v04.py')
result['builder']=dict(path=str(b),sha256=hashlib.sha256(b.read_bytes()).hexdigest())
(P/'BUILDER_TRACE.json').write_text(json.dumps(result,indent=2)+'\n'); print(json.dumps({k:v for k,v in result.items() if k!='commands'},indent=2))
