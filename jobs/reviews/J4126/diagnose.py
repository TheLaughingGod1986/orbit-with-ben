"""Read-only decoded-frame investigation. Writes JSON receipts only."""
import json, subprocess, hashlib
from pathlib import Path
P=Path(__file__).parent
c=json.loads((P/'CORRESPONDENCE.json').read_text()); src=c['hashes']['source']['path']; vid=c['hashes']['video']['path']
commands=[]
def run(args):
 commands.append(args); return subprocess.run(args,capture_output=True,check=True).stdout
def frames(path,vf):
 raw=run(['ffmpeg','-v','error','-i',path,'-an','-vf',vf+',scale=96:170,format=gray','-fps_mode','passthrough','-f','rawvideo','-'])
 return [raw[i:i+16320] for i in range(0,len(raw),16320)]
def mae(a,b): return round(sum(abs(x-y) for x,y in zip(a,b))/len(a),4)
def pts(path):
 return json.loads(run(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=pts,pts_time,best_effort_timestamp_time,pkt_duration_time','-of','json',path]))['frames']
recipe='scale=3008:1692:flags=lanczos,crop=952:1692:1028:0,setsar=1,fps=30'
# Sequential native source frames with production spatial transform; no fps conversion.
s=frames(src,recipe.rsplit(',fps=',1)[0]); r=frames(vid,'null'); sp=pts(src); rp=pts(vid)
seek=[]
for path,t,vf in [(src,1.7-1/24,recipe),(vid,.8-1/24,'null')]:
 raw=run(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-frames:v','1','-vf',vf+',scale=96:170,format=gray','-f','rawvideo','-'])
 arr=s if path==src else r; ps=sp if path==src else rp
 best=sorted((mae(raw,b),i,ps[i]['pts_time']) for i,b in enumerate(arr))[:5]
 seek.append(dict(path=path,time=t,sha256=hashlib.sha256(raw).hexdigest(),nearest=best))
rows=[]
for i in range(20,27):
 best=sorted((mae(r[i],b),j,sp[j]['pts_time']) for j,b in enumerate(s))[:3]
 rows.append(dict(render_index=i,pts=rp[i],nearest_source=best,mae_to_expected_source40=mae(r[i],s[40])))
result=dict(seek=seek,around_failure=rows,source_pts=sp[37:44],render_pts=rp[20:27],commands=commands,hashes={})
for k,v in c['hashes'].items():
 actual=hashlib.sha256(Path(v['path']).read_bytes()).hexdigest(); assert actual==v['sha256']; result['hashes'][k]=actual
for k in ['words','prescription']:
 v=c['declaration'][k]; actual=hashlib.sha256(Path(v['path']).read_bytes()).hexdigest(); assert actual==v['sha256']; result['hashes'][k]=actual
(P/'DIAGNOSIS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(seek=seek,around_failure=rows),indent=2))
