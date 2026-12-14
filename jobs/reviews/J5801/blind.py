import pathlib,json,subprocess,secrets,wave,struct,math,hashlib
p=pathlib.Path('/Volumes/MiniWork/scratch/J5801-blind');p.mkdir(exist_ok=True)
for i in (1,2):
 sentence=secrets.choice(['The amber lantern rests beside seven wooden spoons.','Four silver buttons fell beneath the velvet chair.','A blue umbrella sheltered nine paper rabbits.'])
 beep=secrets.choice([7,8,9]);silence=secrets.choice([12,13,14]);flash=secrets.choice([3,4,5]);numbertime=secrets.choice([8,9,10]);cut=secrets.choice([14,15,16]);number=secrets.randbelow(80)+10
 answers={'sentence':sentence,'beep_second':beep,'silence_start':silence,'silence_end':silence+2,'flash_second':flash,'number_second':numbertime,'number':number,'hard_cut_second':cut}
 sealed=p/f'answers{i}.json';sealed.write_text(json.dumps(answers,indent=2));sealed.chmod(0o600)
 subprocess.run(['say','-r','145','-o',str(p/f'speech{i}.aiff'),sentence],check=True)
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(p/f'speech{i}.aiff'),'-ar','16000','-ac','1',str(p/f'speech{i}.wav')],check=True)
 with wave.open(str(p/f'speech{i}.wav')) as w: speech=w.readframes(w.getnframes())
 samples=list(struct.unpack('<'+'h'*(len(speech)//2),speech));rate=16000;out=[]
 for n in range(20*rate):
  t=n/rate;v=samples[n] if n<len(samples) else int(180*math.sin(2*math.pi*240*t))
  if beep<=t<beep+.25:v+=int(6000*math.sin(2*math.pi*1000*t))
  if silence<=t<silence+2:v=0
  out.append(max(-32768,min(32767,v)))
 with wave.open(str(p/f'audio{i}.wav'),'wb') as w:w.setparams((1,2,rate,0,'NONE','not compressed'));w.writeframes(struct.pack('<'+'h'*len(out),*out))
 from PIL import Image,ImageDraw,ImageFont
 font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',90)
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p',str(p/f'video{i}.mp4')],stdin=subprocess.PIPE)
 for f in range(600):
  t=f/30;im=Image.new('RGB',(640,360),'blue' if t>=cut else ('yellow' if flash<=t<flash+.2 else 'red'))
  if numbertime<=t<numbertime+1:ImageDraw.Draw(im).text((280,120),str(number),font=font,fill='white')
  proc.stdin.write(im.tobytes())
 proc.stdin.close();assert proc.wait()==0
print('Created two sealed-answer audio/video fixtures; no answers shown.')
