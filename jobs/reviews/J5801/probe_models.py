import json,subprocess,selectors,time
p=subprocess.Popen(['codex','app-server','--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1)
sel=selectors.DefaultSelector();sel.register(p.stdout,selectors.EVENT_READ)
def call(i,method,params):
 p.stdin.write(json.dumps({'id':i,'method':method,'params':params})+'\n');p.stdin.flush()
 until=time.monotonic()+45
 while time.monotonic()<until:
  if not sel.select(timeout=1): continue
  line=p.stdout.readline()
  if not line: raise RuntimeError('app-server exited')
  x=json.loads(line)
  if x.get('id')==i:return x
 raise TimeoutError(method)
try:
 init=call(1,'initialize',{'clientInfo':{'name':'studio-model-probe','version':'1.0'},'capabilities':{'experimentalApi':True}})
 p.stdin.write(json.dumps({'method':'initialized'})+'\n');p.stdin.flush()
 models=call(2,'model/list',{'includeHidden':True,'limit':100})
 data=models.get('result',{}).get('data',[])
 print(json.dumps({'models':[{'id':m.get('id'),'model':m.get('model'),'displayName':m.get('displayName')} for m in data],'nextCursor':models.get('result',{}).get('nextCursor'),'error':models.get('error')},indent=2))
 # Only expose availability and aggregate rate windows, never account identity or credit balance.
 limits=call(3,'account/rateLimits/read',{})
 r=limits.get('result',{})
 print(json.dumps({'rate_limit_read_available':bool(r),'rate_limit_error':limits.get('error')},indent=2))
finally:
 p.terminate()
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill()
