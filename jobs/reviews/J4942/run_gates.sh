#!/bin/zsh
R=/Users/benjaminoats/YouTube/orbit-with-ben
F=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters
E=$F/10_Shorts/short04_double_world/06_Final-Exports
S=034_short04_double_world_v01
O=~/_desk/J4942/gates
cd $R
echo "## 0 sha"; shasum -a 256 $E/$S.mp4
echo "## 1 gate_shorts_open"; python3 00_Brand/Channel-Setup/tools/gate_shorts_open.py check $E/$S.mp4 --air-date 2026-12-27 --meta $E/${S}_meta.json --vo $E/${S}_stem_vo.wav --sheet-dir $O; echo "rc=$?"
echo "## 2 picture_qa"; python3 scripts/picture_qa.py $E/$S.mp4 --cuts $E/cuts_v01.json --pool $E/pool_v01.json --pool $F/07_Edit-Project/HARVEST_POOL_v01.json --out-dir $O/picture_qa; echo "rc=$?"
echo "## 3 polish_gate"; python3 scripts/polish_gate.py $E/$S.mp4 --cuts $E/cuts_v01.json --out $O/polish_gate.json; echo "rc=$?"
echo "## 4 music_gate"; python3 scripts/music_gate.py $R/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters --bed $R/02_Video-Projects/034_Why-Plutos-Frozen-Heart-Has-Zero-Craters/05_Music/pluto_score_bed_v01.mp3 --video $E/$S.mp4 --out $O/music_gate.json 2>&1 | grep -v "couldn't read"; echo "rc=${pipestatus[1]}"
echo "## 5 sfx level"; python3 scripts/sfx_kit.py level --vo $E/${S}_stem_vo.wav --sfx $E/${S}_stem_sfx.wav --bed $E/${S}_stem_bed.wav --minutes 0.429 --out $O/sfx_level.json; echo "rc=$?"
echo "## 6 thumb_preview"; python3 00_Brand/Channel-Setup/tools/thumb_preview.py short $E/${S}_cover.jpg --out $O/cover_preview.jpg; echo "rc=$?"
echo "## 7 cfr"; PYTHONPATH=$R/04_Audio/tools python3 -c "import orbit_cfr_delivery as c,json,sys;r=c.assess_file(sys.argv[1]);print(json.dumps({k:r.get(k) for k in ('ok','variable_frame_rate','r_frame_rate','avg_frame_rate','width','height','errors','warnings','video_duration','audio_duration')}))" $E/$S.mp4; echo "rc=$?"
echo "## 0b sha after"; shasum -a 256 $E/$S.mp4
