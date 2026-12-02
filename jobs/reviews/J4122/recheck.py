"""Read-only numerical correspondence receipt for retained J3871 inputs."""
import argparse
import copy
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'scripts'))
import terminal_loop as loop

p=argparse.ArgumentParser()
p.add_argument('--prior',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
c=json.loads((a.prior/'cuts.json').read_text())
d=json.loads((a.prior/'terminal_loop.json').read_text())
hashes=json.loads((a.prior/'HASHES.json').read_text())
for item in hashes.values():
    assert loop.digest(item['path']) == item['sha256']
d['version']=3
d['framing']['source_sar_policy']=loop.ABSENT_SAR_POLICY
for row in (c[0],c[-1]):
    row['framing']['source_sar_policy']=loop.ABSENT_SAR_POLICY
result=dict(hashes=hashes,original_contract_sha256=loop.digest(a.prior/'terminal_loop.json'),
    original_cuts_sha256=loop.digest(a.prior/'cuts.json'),
    source_probe=loop.probe(d['source']['path']),render_probe=loop.probe(hashes['video']['path']),
    preflight=loop.validate(c,d),correspondence=loop.validate(c,d,hashes['video']['path']),
    declaration=d,cuts=c,no_media_changes=True,heard=False,watched=False)
a.out.write_text(json.dumps(result,indent=2)+'\n')
print(result['correspondence']['status'],result['correspondence']['errors'])
