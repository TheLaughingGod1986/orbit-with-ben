import sys,json,subprocess
sys.path.insert(0,'scripts')
from test_push_content_guard import PushContent,git,MAIL,NET
out=[]
for case in ('merge_email','merge_bulk','binary_text','header_like_text'):
 t=PushContent(); t.setUp()
 try:
  if case.startswith('merge'):
   git(t.work,'checkout','-qb','side')
   t.commit({'side.txt':'side\n'})
   git(t.work,'checkout','-q','main')
   t.commit({'main.txt':'main\n'})
   git(t.work,'merge','--no-commit','--no-ff','side')
   files={'contact.txt':MAIL+'\n'} if case=='merge_email' else t._many(101)
   tip=t.commit(files,'merge resolution')
  elif case=='binary_text':
   tip=t.commit({'data.txt':'prefix\x00'+MAIL+'\n'})
  else:
   tip=t.commit({'text.txt':'++ '+MAIL+'\n'})
  rr=t.hooks(tip)
  out.append({'case':case,'shell_exit':rr[0].returncode,'python_exit':rr[1].returncode,'matched_text_printed':any(MAIL in r.stderr for r in rr)})
 finally:t.doCleanups()
print(json.dumps(out,indent=2))
