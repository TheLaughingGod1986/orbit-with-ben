import hashlib, json
from PIL import Image
D="/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5718_corrected_starts_v02/"
EXP={"P3:10a":"c50b5c4d55b88025d2820b05095efc0c8339f46c7d1aad83f92a241b3ec1f904","P4:07a":"2c558b3b6bb732a9e72a89b9915b32ab44632aa81d7a9f625a79377dfcbaacb3","P4:07b":"d90586a1d980bbceaff47de61234ef67e2bebe0c96960034c7e09a87c1a9b6f4","P5:09a":"1291d63baf9ba670c6b890e649b3a4dbe321343b8f1d9fb43476fbe192cdd8ce"}
sh=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
H=[];C=[]
for rid,e in EXP.items():
    p=D+rid.replace(':','_')+"_start_v02.png"; live=sh(p); im=Image.open(p)
    H.append({"row_id":rid,"path":p,"expected_sha256":e,"live_sha256":live,"match":live==e,"size":list(im.size)})
    c=im.crop((8,1,1368,766)); assert c.size==(1360,765)
    out=f"/Volumes/MiniWork/scratch/J5735/crops/{rid.replace(':','_')}_start_v02_crop16x9.png"; c.save(out)
    C.append({"row_id":rid,"source_sha256":live,"box_ltrb":[8,1,1368,766],"size":[1360,765],"derived_path":out,"derived_sha256":sh(out),"removed_px":{"left":8,"right":8,"top":1,"bottom":2}})
json.dump(H,open("/Users/benjaminoats/_desk/J5735/evidence/START_HASHES.json","w"),indent=1)
json.dump({"recipe":"PIL Image.crop((8,1,1368,766)) on the accepted 1376x768 PNG -> 1360x765 exact 16:9; no resize, no padding, no stretch; original untouched","ratio":1360/765,"rows":C},open("/Users/benjaminoats/_desk/J5735/evidence/CROP_RECIPE.json","w"),indent=1)
for h,c in zip(H,C): print(h["row_id"],h["match"],h["size"],c["derived_sha256"][:12])
