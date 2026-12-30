"""Reproduce local installed-chain probes: python PROBE_INSTALLED.py SOURCE PRIVATE_INVENTORY VALID_HOS_SEED. Inventory is local-only JSON containing effective hooks directories; never publish it. Uses synthetic fixtures, actual installed chains and local bare remotes only."""
import sys,pathlib,subprocess,json,hashlib,collections,os,tempfile
root=pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'scripts'))
import install_git_identity as inst
import git_identity as ident
out=root/'jobs/reviews/J7463'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'absent'
def git(p,*args):
 r=subprocess.run(['git','-C',str(p),*args],capture_output=True,text=True)
 if r.returncode: raise RuntimeError('git operation failed')
 return r.stdout.strip()

records=json.loads(pathlib.Path(sys.argv[2]).read_text())
mail='fixture'+'@'+'gmail.com'; net='.'.join(['192','168','5','21'])
env=dict(os.environ);env.pop('STUDIO_IDENTITY_GUARD',None);env.pop('STUDIO_BULK_OK',None)
results=[]
for ix,r in enumerate(records):
 with tempfile.TemporaryDirectory(dir=os.environ.get('STUDIO_SCRATCH'),prefix='J7463-probe-') as td:
  t=pathlib.Path(td); remote=t/'orbit-with-ben.git'; w=t/'work';w.mkdir()
  subprocess.run(['git','init','--bare','-q',str(remote)],check=True,capture_output=True)
  subprocess.run(['git','init','-q','-b','main',str(w)],check=True,capture_output=True)
  git(w,'config','user.name','Ben');git(w,'config','user.email',ident.ROLE)
  git(w,'remote','add','origin',str(remote))
  git(w,'config','core.hooksPath',r['hooks'])
  seed=pathlib.Path(sys.argv[3]).resolve()
  common=pathlib.Path(git(seed,'rev-parse','--git-common-dir'))
  if not common.is_absolute(): common=seed/common
  objects=str((common/'objects').resolve())+'\n'
  for store in (remote/'objects/info',w/'.git/objects/info'):
   store.mkdir(parents=True,exist_ok=True);(store/'alternates').write_text(objects)
  seedsha=git(seed,'rev-parse','HEAD')
  git(remote,'update-ref','refs/heads/main',seedsha)
  git(w,'update-ref','refs/heads/main',seedsha)
  git(w,'read-tree','--empty')
  def commit(files):
   for n,txt in files.items():
    p=w/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(txt)
   git(w,'add','--',*files);git(w,'commit','-qm','synthetic probe')
  def push(expect,case):
   rr=subprocess.run(['git','-C',str(w),'push','-q','origin','main'],env=env,capture_output=True,text=True)
   assert (rr.returncode==0)==expect, 'probe outcome differs: '+case
   for stream in (rr.stdout,rr.stderr):
    assert mail not in stream and net not in stream,'redaction failed'
   if not expect:
    assert 'J7434' in rr.stderr,'content refusal not proven'
    assert git(remote,'rev-parse','main')==base,'refused push changed remote'
   results.append({'installed_chain':ix+1,'case':case,'passed':True})
  commit({'README.md':'clean\n'});push(True,'clean_small_push');base=git(w,'rev-parse','HEAD')
  cases=[('added_email',{'contact.md':mail}),('private_network',{'network.md':net}),('bulk_101',{f'bulk/{i}':'clean' for i in range(101)}),('empty_nested_email',{f'dir/{mail}/empty':''}),('nested_space_b_email',{f'{mail} b/clean':''}),('nested_space_b_network',{f'{net} b/clean':''})]
  for name,files in cases:
   git(w,'reset','--hard',base);commit(files);push(False,name)
  git(w,'reset','--hard',base);commit({'old.md':mail.split('@')[0]+'\n'});git(w,'mv','old.md','new.md');commit({'new.md':mail+'\n'});push(False,'rename_split_email')
 print('installed chain probes completed: '+str(ix+1),flush=True)
(out/'PROBE_COUNTS.json').write_text(json.dumps({'forcing_variable_unset':True,'local_bare_only':True,'installed_chains':len(records),'checks':len(results),'passed':sum(r['passed'] for r in results),'cases':dict(collections.Counter(r['case'] for r in results)),'stdout_stderr_redaction_checked':True},indent=2)+'\n')
print('ALL INSTALLED PROBES PASSED',flush=True)
