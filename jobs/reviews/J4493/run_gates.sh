#!/bin/zsh
# full gates on the assembled voiced Short; each exit code kept
B=/Volumes/MiniWork/scratch/J4493-build; S=${1:-owb_dated_2026_12_14_geminids_v02}; V=$B/$S.mp4; Q=$B/qa; mkdir -p $Q
F=/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/_dated_shorts/2026-12-14_geminids
cd ${0:h}/../../..; : > $Q/exits.txt
g(){ n=$1; shift; "$@" > $Q/$n.log 2>&1; echo "$n $?" >> $Q/exits.txt }
g picture_qa python3 scripts/picture_qa.py $V --cuts $B/cuts.json --pool $B/pool.json --out-dir $Q/picture
g polish python3 scripts/polish_gate.py $V --cuts $B/cuts.json --out $Q/polish.json
g music python3 /Users/benjaminoats/YouTube/orbit-with-ben/scripts/music_gate.py $F --bed $F/05_Music/owb-standalone-shorts_score_bed_v01.mp3 --video $V --out $Q/music_gate.json
g sfx python3 scripts/sfx_kit.py level --vo $B/stem_vo.wav --sfx $B/stem_sfx.wav --bed $B/stem_music.wav --minutes 0.3 --out $Q/sfx_level.json
g shorts_open python3 00_Brand/Channel-Setup/tools/gate_shorts_open.py check $V --air-date 2026-12-10 --sheet-dir $Q/sheet --meta $B/${S}_meta.json --vo $B/stem_vo.wav
g decode ffmpeg -v error -xerror -i $V -f null -
g loudness ffmpeg -hide_banner -nostats -i $V -af ebur128=peak=true -f null -
g probe ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,color_space,pix_fmt:format=duration -of json $V
cat $Q/exits.txt
