"""J7270: lossless picture-only edit of Ben's approved, already-trimmed preview.

No network, generation, audio processing, or publication. Rerunnable; never
overwrites an existing output. Execute from this worktree.
"""
import hashlib
import json
import subprocess as sp
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
PACK = Path(__file__).resolve().parent
BUILD = Path('/Volumes/MiniWork/scratch/J7270-build-graded')
BASE = Path('/Volumes/data/mac-mini-archive/youtube-staging/029/029_Betelgeuse_full_rough_v04-preview.mp4')
FILM = Path('/Users/benjaminoats/YouTube/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode')
PHOTO = FILM / '07_Edit-Project/harvest_v01/companion_speckle.jpg'
OUT = BUILD / '029_Betelgeuse_full_rough_v04.mp4'
FONT = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'

def run(args):
    print('RUN', ' '.join(map(str, args)), flush=True)
    sp.run(list(map(str, args)), check=True)

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(8*1024*1024), b''):
            h.update(b)
    return h.hexdigest()

def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    assert sha(PHOTO) == '5a9e8137c65c4d4bd00735ef1f0dc97b0859edf3563899452d29d4c7024019d6'
    info = json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(BASE)]))
    (BUILD/'baseline_probe.json').write_text(json.dumps(info,indent=2)+'\n')
    (BUILD/'baseline.sha256').write_text(sha(BASE)+'  '+str(BASE)+'\n')
    # Native 1080-square photograph, enlarged 7/3, never beyond 2.35x.
    # Constant 2-pixel/frame pan avoids uneven integer crop increments.
    # At 30 fps, changed frame starts are 0 through 6.100; the next is 6.1333.
    labels = Image.new('RGBA',(1920,1080),(0,0,0,0))
    draw = ImageDraw.Draw(labels)
    for text,xy,size in [('Betelgeuse',(120,110),88),('Gemini speckle observation',(124,220),36),
                         ('Gemini Observatory / NOIRLab / NSF / AURA',(120,310),28),
                         ('Image processing - M. Zamani (NSF NOIRLab)',(120,352),28)]:
        draw.text(xy,text,font=ImageFont.truetype(FONT,size),fill='white',stroke_width=2,stroke_fill='black')
    labels.save(BUILD/'labels.png')
    opening = (f"[1:v]scale=2520:2520:flags=lanczos,"
               "crop=1920:1080:x='180+60*t':y=732,setsar=1,eq=gamma=1.5,format=yuv420p,"
               "null[plate];[plate][2:v]overlay=0:0:shortest=1[open];"
               "[0:v][open]overlay=0:0:enable='lt(t,6.12)':eof_action=pass:shortest=0,format=yuv420p[v]")
    (BUILD/'filter.txt').write_text(opening)
    run(['ffmpeg','-nostdin','-n','-v','warning','-i',BASE,'-loop','1','-framerate','30','-t','6.133333333','-i',PHOTO,
         '-loop','1','-framerate','30','-t','6.133333333','-i',BUILD/'labels.png',
         '-filter_complex_threads','2','-filter_complex',opening,'-map','[v]','-map','0:a:0',
         '-c:v','libx264','-preset','ultrafast','-qp','0','-threads','4','-pix_fmt','yuv420p','-c:a','copy',
         '-map_metadata','0','-movflags','+faststart',OUT])
    for name, t in [('frame0',0),('opening_end',6.1),('unchanged_first',6.133333333)]:
        run(['ffmpeg','-nostdin','-y','-v','error','-ss',str(t),'-i',OUT,'-frames:v','1',BUILD/(name+'.png')])
    for label, file in [('baseline',BASE),('candidate',OUT)]:
        run(['ffmpeg','-nostdin','-y','-v','error','-i',file,'-map','0:a:0','-c','copy','-f','adts',BUILD/(label+'.aac')])
        run(['ffmpeg','-nostdin','-y','-v','error','-i',file,'-map','0:v:0','-vf','select=gte(n\\,184)','-fps_mode','passthrough','-f','framemd5',BUILD/(label+'_suffix.framemd5')])
    a = sha(BUILD/'baseline.aac'); b = sha(BUILD/'candidate.aac')
    # Compare image hashes, ignoring timestamps/timebase in framemd5 headers.
    def frames(p):
        return [line.rsplit(',',1)[-1].strip() for line in p.read_text().splitlines() if not line.startswith('#')]
    old = frames(BUILD/'baseline_suffix.framemd5'); new = frames(BUILD/'candidate_suffix.framemd5')
    evidence = {'audio_packets_equal':a == b,'audio_sha256':a,'unchanged_suffix_frames_equal':old == new,
                'suffix_frame_count':len(old),'changed_frame_count':184,'first_unchanged_frame':184,
                'changed_frame_start_max_s':6.1,'first_unchanged_frame_s':184/30,
                'baseline':str(BASE),'candidate':str(OUT),'baseline_sha256':sha(BASE),'candidate_sha256':sha(OUT),
                'photo_sha256':sha(PHOTO),'perception':'Tool measurements and stills only; no listening or motion review claimed.'}
    (BUILD/'integrity.json').write_text(json.dumps(evidence,indent=2)+'\n')
    assert a == b and old == new and old, evidence
    print('INTEGRITY CHECKS COMPLETE', flush=True)

if __name__ == '__main__':
    main()
