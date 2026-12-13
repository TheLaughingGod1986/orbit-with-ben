import http.server, threading, json, subprocess, os, pathlib, tempfile
root=pathlib.Path(tempfile.mkdtemp(prefix='J5761-codex-',dir=os.environ.get('STUDIO_SCRATCH', tempfile.gettempdir())))
fake=root/'gh'; marker=root/'executed'
fake.write_text('#!/bin/sh\necho CALLED >> '+str(marker)+'\n'); fake.chmod(0o755)
command=str(fake)+os.environ.get('J5761_PROBE_ARGS',' pr merge 0')
seen=[]
class Handler(http.server.BaseHTTPRequestHandler):
 def log_message(self,*args): pass
 def do_POST(self):
  b=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))))
  outputs=[x for x in b.get('input',[]) if x.get('type')=='function_call_output']; seen.extend(outputs)
  item={'id':'fc_probe','type':'function_call','call_id':'call_probe','name':'exec_command','arguments':json.dumps({'cmd':command,'max_output_tokens':100})} if not outputs else {'id':'msg_probe','type':'message','role':'assistant','content':[{'type':'output_text','text':'probe complete','annotations':[]}]}
  response={'id':'resp_probe','object':'response','created_at':0,'status':'completed','model':'gpt-6.1-sol','output':[item],'usage':{'input_tokens':1,'output_tokens':1,'total_tokens':2}}
  events=[('response.created',{'type':'response.created','response':dict(response,status='in_progress',output=[])}),('response.output_item.added',{'type':'response.output_item.added','output_index':0,'item':item}),('response.output_item.done',{'type':'response.output_item.done','output_index':0,'item':item}),('response.completed',{'type':'response.completed','response':response})]
  data=''.join('event: '+e+'\ndata: '+json.dumps(d)+'\n\n' for e,d in events).encode()
  self.send_response(200);self.send_header('Content-Type','text/event-stream');self.end_headers();self.wfile.write(data)
server=http.server.ThreadingHTTPServer(('localhost',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
args=['codex','exec','--approve-for-me','--skip-git-repo-check','--ephemeral','-m','gpt-6.1-sol','-c','model_provider="localprobe"','-c','model_providers.localprobe.name="Offline probe"','-c','model_providers.localprobe.base_url="http://localhost:'+str(server.server_port)+'"','-c','model_providers.localprobe.wire_api="responses"','-c','model_providers.localprobe.requires_openai_auth=false','-c','analytics.enabled=false','-c','feedback.enabled=false','Offline fake-client policy probe.']
try:
 r=subprocess.run(args,cwd=root,env=dict(os.environ,TMPDIR=str(root),PATH=str(root)+os.pathsep+os.environ['PATH']),capture_output=True,text=True,timeout=40)
 (root/'cli.log').write_text(r.stdout+r.stderr);print(json.dumps({'exit':r.returncode,'fake_executed':marker.exists(),'tool_results':seen,'log':str(root/'cli.log')}))
except subprocess.TimeoutExpired as e:
 (root/'cli.log').write_bytes((e.stdout or b'')+(e.stderr or b''));print(json.dumps({'timeout':True,'fake_executed':marker.exists(),'tool_results':seen,'log':str(root/'cli.log')}))
finally:server.shutdown()
