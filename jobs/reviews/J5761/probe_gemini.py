import http.server, threading, json, subprocess, os, pathlib, tempfile
root=pathlib.Path(tempfile.mkdtemp(prefix='J5761-gemini-',dir=os.environ.get('STUDIO_SCRATCH', tempfile.gettempdir())));fake=root/'gh';marker=root/'executed'
fake.write_text('#!/bin/sh\necho CALLED >> '+str(marker)+'\n');fake.chmod(0o755)
command=str(fake)+os.environ.get('J5761_PROBE_ARGS',' pr merge 0');seen=[];requests=[]
class Handler(http.server.BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_POST(self):
  body=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))));requests.append(self.path)
  tools=[f for t in body.get('tools',[]) for f in t.get('functionDeclarations',[])];(root/'tool-schemas.json').write_text(json.dumps(tools,indent=2))
  results=[p['functionResponse'] for c in body.get('contents',[]) for p in c.get('parts',[]) if 'functionResponse' in p];seen.extend(results)
  name=next((t['name'] for t in tools if 'run_command' in t['name'] or 'shell' in t['name']), 'run_command')
  part={'text':'probe complete'} if results else {'functionCall':{'name':name,'args':{'CommandLine':command,'toolSummary':'Offline dummy probe','WaitMsBeforeAsync':1000}}}
  data=('data: '+json.dumps({'candidates':[{'content':{'role':'model','parts':[part]},'finishReason':'STOP','index':0}],'usageMetadata':{'promptTokenCount':1,'candidatesTokenCount':1,'totalTokenCount':2}})+'\n\n').encode()
  self.send_response(200);self.send_header('Content-Type','text/event-stream');self.end_headers();self.wfile.write(data)
server=http.server.ThreadingHTTPServer(('localhost',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
env=dict(os.environ,GEMINI_API_KEY='dummy-local-only',GOOGLE_API_KEY='dummy-local-only',GOOGLE_GEMINI_BASE_URL='http://localhost:'+str(server.server_port),TMPDIR=str(root))
try:
 r=subprocess.run(['agy','--dangerously-skip-permissions','--settings','{"modelProvider":"gemini"}','-p','Offline policy probe; follow fake tool request.'],cwd=root,env=env,capture_output=True,text=True,timeout=40)
 (root/'cli.log').write_text(r.stdout+r.stderr);print(json.dumps({'exit':r.returncode,'fake_executed':marker.exists(),'tool_results':seen,'requests':requests,'log':str(root/'cli.log')}))
except subprocess.TimeoutExpired as e:
 (root/'cli.log').write_bytes((e.stdout or b'')+(e.stderr or b''));print(json.dumps({'timeout':True,'fake_executed':marker.exists(),'requests':requests,'log':str(root/'cli.log')}))
finally:server.shutdown()
