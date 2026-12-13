import contextlib,io,json,os,pathlib,subprocess,sys,tempfile
from unittest.mock import patch
repo=pathlib.Path(sys.argv[1]);sys.path.insert(0,str(repo/'scripts'))
import chief_relay as chief,macbook_worker as mac
root=pathlib.Path(tempfile.mkdtemp(prefix='J5761-launch-',dir='/Volumes/MiniWork/scratch'))
child=root/'child.py'
child.write_text('''import json,os,pathlib,shutil,subprocess,sys
expected=pathlib.Path(sys.argv[1]).resolve()
actual=pathlib.Path(shutil.which('gh')).resolve()
assert actual==expected, (actual,expected)
rows=[]
for args in [['pr','merge','0'],['api','repos/o/r/pulls/0/merge'],['--version']]:
 r=subprocess.run(['gh',*args],capture_output=True,text=True)
 assert r.returncode==(0 if args==['--version'] else 64),r.stderr
 rows.append({'case':args[0] if len(args)==1 else ' '.join(args[:2]),'exit':r.returncode})
pathlib.Path(sys.argv[2]).write_text(json.dumps({'guardResolved':True,'cases':rows}))
''')
expected=repo/'scripts/agent_gh_guard.py'
with patch.object(chief,'cli_spec',return_value=(sys.executable,[str(child),str(expected),str(root/'chief.json')])),patch.object(chief,'log'),patch.object(chief,'STUDIO',repo),contextlib.redirect_stdout(io.StringIO()):
 code,_=chief.run_cli('codex','offline probe',30)
assert code==0,code
code=mac.run_capped([sys.executable,str(child),str(expected),str(root/'mac.json')],repo,30)
assert code==0,code
installed=pathlib.Path.home()/'_desk/bin/agent_gh_guard.py'
assert installed.read_bytes()==expected.read_bytes()
assert (repo/'scripts/agent-bin/gh').is_symlink()
receipt={'repo':str(repo),'helperMatchesInstalled':True,'symlinkIncluded':True,'miniLauncher':json.loads((root/'chief.json').read_text()),'macbookLauncherOnMini':json.loads((root/'mac.json').read_text()),'scope':'Actual launcher functions started harmless Python child instead of model CLI; both prepend deployed guard, deny two forms, pass offline gh --version. Physical MacBook slots remain separate follow-up.'}
(root/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'privateReceipt':str(root/'receipt.json'),'receipt':receipt}))
