#!/bin/zsh
B=/Volumes/MiniWork/scratch/J6515-build; S=owb_dated_2027_01_04_quadrantids_v02; V=$B/$S.mp4; Q=$B/qa; mkdir -p $Q
F=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2027-01-04_quadrantids
cd /Volumes/MiniWork/scratch/J6515-wt; : > $Q/exits.txt
g(){ n=$1; shift; "$@" > $Q/$n.log 2>&1; echo "$n $?" >> $Q/exits.txt }
g picture_qa /Users/benjaminoats/_desk/venvs/owb-cg/bin/python scripts/picture_qa.py $V --cuts $B/cuts.json --pool $B/pool.json --out-dir $Q/picture
g polish /Users/benjaminoats/_desk/venvs/owb-cg/bin/python scripts/polish_gate.py $V --cuts $B/cuts.json --out $Q/polish.json
g music /Users/benjaminoats/_desk/venvs/owb-cg/bin/python scripts/music_gate.py $F --bed $F/05_Music/owb-quadrantids-short_score_bed_v01.mp3 --video $V --out $Q/music_gate.json
g sfx /Users/benjaminoats/_desk/venvs/owb-cg/bin/python scripts/sfx_kit.py level --vo $B/stem_vo.wav --sfx $B/stem_sfx.wav --bed $B/stem_music.wav --minutes 0.3 --out $Q/sfx_level.json
g shorts_open /Users/benjaminoats/_desk/venvs/owb-cg/bin/python 00_Brand/Channel-Setup/tools/gate_shorts_open.py check $V --air-date 2026-12-31 --sheet-dir $Q/sheet --meta $B/${S}_meta.json --vo $B/stem_vo.wav
g decode ffmpeg -v error -xerror -i $V -f null -
g loudness ffmpeg -hide_banner -nostats -i $V -af ebur128=peak=true -f null -
g probe ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,color_space,pix_fmt:format=duration -of json $V
cat $Q/exits.txt
