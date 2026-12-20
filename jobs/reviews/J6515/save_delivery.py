#!/usr/bin/env python3
import hashlib,json,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[3];B=Path('/Volumes/MiniWork/scratch/J6515-build')
Q=Path('/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids/09_Delivery');OLD=Q/'v01';D=Q/'v02'
assert all(line.split()[-1]=='0' for line in (B/'qa/exits.txt').read_text().splitlines())
assert not D.exists(), 'Never overwrite an existing delivery'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
D.mkdir();(D/'build').mkdir();(D/'stems').mkdir()
S='owb_dated_2027_01_04_quadrantids_v02'
for name in [S+'.mp4',S+'_meta.json',S+'_words.json','cuts.json','pool.json','unchanged_shots.json','audio_identity.json','encode_command.json','s04_1080.jpg','s04_390.jpg','s04_168.jpg']:shutil.copy2(B/name,D/name)
for p in (OLD/'stems').glob('*'):shutil.copy2(p,D/'stems'/p.name)
shutil.copytree(B/'qa',D/'qa');shutil.copytree(OLD/'11_Upload-Package',D/'11_Upload-Package')
for name in ['build_v02.py','run_gates.sh','save_delivery.py']:shutil.copy2(R/'jobs/reviews/J6515'/name,D/'build'/name)
pkg={str(p.relative_to(OLD/'11_Upload-Package')):h(p) for p in (OLD/'11_Upload-Package').rglob('*') if p.is_file()}
assert all(h(D/'11_Upload-Package'/n)==v for n,v in pkg.items())
(D/'DELIVERY_BINDING.json').write_text(json.dumps({'job':'J6515','maker':'codex','approval':'none; J6516 independent non-maker review required','master':str(D/(S+'.mp4')),'masterSha256':h(D/(S+'.mp4')),'packagePolicy':'Byte-identical historical v01 package retained per brief. Its manifest still points to v01; this binding identifies the candidate v02. No upload approval or live write. Publishing worker must bind the approved master before use.','package_sha256':pkg,'unchanged_picture':'Five original pre-encode shot files have byte-identical and decoded-frame-identical hashes. Whole-master re-encoding changes decoded delivery pixels; these are not claimed pixel-identical to v01 final encode.','grain':'s04 receives grain once in final concat. s03 remains unchanged, including its inherited internal grain, as the explicit brief locks that shot.','sun':'Size comparison removed, as expressly permitted. No new source plate or factual claim. Historical package retains now-unused Sun attribution under no-package-changes lock.'},indent=2))
manifest=''.join(h(p)+'  '+str(p.relative_to(D))+'\n' for p in sorted(D.rglob('*')) if p.is_file())
(D/'SHA256SUMS.txt').write_text(manifest)
for line in manifest.splitlines():digest,name=line.split('  ',1);assert h(D/name)==digest
print(str(D));print(h(D/(S+'.mp4')));print(len(manifest.splitlines()),'files verified')
E=R/'jobs/reviews/J6515'
for name in ['DELIVERY_BINDING.json','unchanged_shots.json','audio_identity.json','encode_command.json']:shutil.copy2(D/name,E/name)
shutil.copy2(D/'qa/exits.txt',E/'GATE_EXITS.txt');shutil.copy2(D/'qa/polish.json',E/'POLISH.json');shutil.copy2(D/'qa/probe.log',E/'PROBE.json')
