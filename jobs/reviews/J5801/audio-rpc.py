import subprocess,json,selectors,time,pathlib,threading,queue
out=pathlib.Path('/Volumes/MiniWork/scratch/J5801-probe')
p=subprocess.Popen(['codex','app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=(out/'audio-server.stderr').open('w'),text=True,bufsize=1)
q=queue.Queue()
def pump():
 for line in p.stdout:
  try:q.put(json.loads(line))
  except ValueError:pass
threading.Thread(target=pump,daemon=True).start()
def read(timeout=30):
 try:return q.get(timeout=timeout)
 except queue.Empty:return None
def req(i,m,params):
 p.stdin.write(json.dumps({'id':i,'method':m,'params':params})+'\n');p.stdin.flush()
 end=time.time()+20
 while time.time()<end:
  x=read(1)
  if x and x.get('id')==i:return x
 return {'error':'timeout'}
try:
 req(1,'initialize',{'clientInfo':{'name':'j5801-blind','version':'1'},'capabilities':{'experimentalApi':True}})
 usage=req(2,'account/rateLimits/read',{}).get('result',{});usage.pop('accountId',None)
 (out/'usage-after-smoke.json').write_text(json.dumps(usage,indent=2))
 results=[]
 for i in (1,2):
  t=req(10*i,'thread/start',{'model':'gpt-6.3-astra','cwd':'/Volumes/MiniWork/scratch/J5801-probe','ephemeral':True,'approvalPolicy':'never','sandbox':'read-only','developerInstructions':'This is a blind perception test. Do not call any tools, read any file, execute code, use ASR, or infer from filenames. Only perceive the audio attached as native input. If you cannot perceive it, say so. Return JSON: sentence, beep_second, silence_start, silence_end. Transcribe every spoken word exactly and locate the beep and the two-second silence within half a second.'})
  if 'error' in t:results.append(t);break
  tid=t['result']['thread']['id'];start=time.monotonic()
  r=req(10*i+1,'turn/start',{'threadId':tid,'input':[{'type':'text','text':'Transcribe the spoken sentence and locate the beep and the two-second silence. Use only the attached audio; no tools.'},{'type':'localAudio','path':f'/Volumes/MiniWork/scratch/J5801-blind/audio{i}.wav'}]})
  events=[]
  if 'error' not in r:
   end=time.time()+120
   while time.time()<end:
    x=read(1)
    if x:
     method=x.get('method','')
     if method in ('item/completed','turn/completed','error'):events.append(x)
     if method=='turn/completed':break
  result={'trial':i,'start_result':r,'seconds':round(time.monotonic()-start,2),'events':events}
  results.append(result);(out/'audio-final-results.json').write_text(json.dumps(results,indent=2));print('trial',i,'seconds',result['seconds'],'error',r.get('error'),flush=True)
finally:p.terminate()
