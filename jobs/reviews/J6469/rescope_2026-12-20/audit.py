"""Reproduce the recorded-question inventory; no media or network access."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
result={}
for film in ('033','064'):
 project=next((ROOT/'02_Video-Projects').glob(film+'_*'))
 source=next((project/'02_Voiceover/stt').rglob('stt_raw.json'))
 data=json.loads(source.read_text())
 sentences=[]; current=[]
 for word in data['words']:
  if word.get('type')!='word': continue
  current.append(word)
  if re.search(r'[.!?][”"\x27]?$',word['text']):
   sentences.append(current);current=[]
 questions=[]
 for i,sentence in enumerate(sentences):
  if '?' not in sentence[-1]['text']:continue
  following=sentences[i+1] if i+1<len(sentences) else []
  questions.append(dict(start_s=sentence[0]['start'],end_s=sentence[-1]['end'],duration_s=round(sentence[-1]['end']-sentence[0]['start'],3),text=' '.join(w['text'] for w in sentence),next_sentence=' '.join(w['text'] for w in following),following_gap_s=round(following[0]['start']-sentence[-1]['end'],3) if following else None))
 result[film]=dict(source=str(source.relative_to(ROOT)),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),questions=questions)
Path(__file__).with_name('QUESTIONS.json').write_text(json.dumps(result,indent=2)+'\n')
for film,data in result.items():
 print(film,len(data['questions']),'questions; shortest following gap',min(q['following_gap_s'] for q in data['questions']))
