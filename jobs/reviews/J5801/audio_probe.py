import json, pathlib, subprocess, time, selectors

ROOT = pathlib.Path(__file__).parent
SEALED = ROOT / 'sealed'
MEDIA = ROOT / 'media'
SEALED.mkdir(exist_ok=True)
MEDIA.mkdir(exist_ok=True)
cases = [('The copper lantern rests beside seven blue stones.', 8, 13),
         ('Four quiet foxes crossed the wooden bridge before dawn.', 10, 15)]
answers = []
for n, (sentence, beep, silence) in enumerate(cases, 1):
    answers.append(dict(trial=n, sentence=sentence, beep_s=beep, silence_s=silence))
(SEALED / 'answers.json').write_text(json.dumps(answers, indent=2))
(SEALED / 'answers.json').chmod(0o600)
for a in answers:
    n=a['trial']
    subprocess.run(['say','-r','145','-o',str(SEALED/f'{n}.aiff'),a['sentence']],check=True)
    # Speech at the start, a quiet continuous tone makes the later silence unambiguous.
    f = f"[0:a]apad=whole_dur=20[s];[1:a]volume=0.03,volume=0:enable='between(t,{a['silence_s']},{a['silence_s']+2})'[b];[2:a]adelay={a['beep_s']*1000}|{a['beep_s']*1000}[p];[s][b][p]amix=inputs=3:duration=first:normalize=0[out]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(SEALED/f'{n}.aiff'),'-f','lavfi','-i','sine=frequency=220:duration=20','-f','lavfi','-i','sine=frequency=1000:duration=0.25','-filter_complex',f,'-map','[out]','-ar','24000','-ac','1',str(MEDIA/f'trial{n}.wav')],check=True)

p = subprocess.Popen(['codex','app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open(ROOT/'audio_server.stderr','w'),text=True,bufsize=1)
sel=selectors.DefaultSelector();sel.register(p.stdout,selectors.EVENT_READ)
events=[]
def send(obj):
    p.stdin.write(json.dumps(obj)+'\n');p.stdin.flush()
def wait_for(predicate, timeout=90):
    end=time.monotonic()+timeout
    while time.monotonic()<end:
        if not sel.select(1): continue
        line=p.stdout.readline()
        if not line: raise RuntimeError('app-server closed')
        obj=json.loads(line);events.append(obj)
        if 'method' in obj and 'id' in obj:
            send({'id':obj['id'],'error':{'code':-32601,'message':'Tools disabled for blind media trial'}})
        if predicate(obj):return obj
    raise TimeoutError('app-server response')
try:
    send({'id':1,'method':'initialize','params':{'clientInfo':{'name':'j5801_blind_probe','version':'1'},'capabilities':{'experimentalApi':True}}})
    wait_for(lambda x:x.get('id')==1)
    send({'method':'initialized','params':{}})
    for n in [1,2]:
        send({'id':10+n,'method':'thread/start','params':{'model':'gpt-6.3-astra','cwd':str(MEDIA),'ephemeral':True,'approvalPolicy':'never','sandbox':'read-only','baseInstructions':'Blind audio perception test. Use only attached audio. No tools, no shell, no files, no transcription service. If you cannot perceive audio, say so.','config':{'mcp_servers':{}}}})
        r=wait_for(lambda x:x.get('id')==10+n)
        if 'error' in r: raise RuntimeError(str(r['error']))
        tid=r['result']['thread']['id']
        send({'id':20+n,'method':'turn/start','params':{'threadId':tid,'model':'gpt-6.3-astra','input':[{'type':'text','text':'Transcribe the spoken sentence exactly. Report the onset time of the high beep and the start/end of the two-second silence, in seconds. Return JSON only with sentence, beep_s, silence_start_s, silence_end_s. Do not use tools or infer from filenames.'},{'type':'localAudio','path':str(MEDIA/f'trial{n}.wav')}],'sandboxPolicy':{'type':'readOnly','networkAccess':False}}})
        r=wait_for(lambda x:x.get('id')==20+n)
        if 'error' in r: raise RuntimeError(str(r['error']))
        wait_for(lambda x:x.get('method')=='turn/completed')
        print('trial',n,'completed',flush=True)
finally:
    (ROOT/'audio_events.json').write_text(json.dumps(events,indent=2))
    p.terminate()
