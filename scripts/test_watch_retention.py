import json
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import watch_retention as wr

class Retention(unittest.TestCase):
    def test_even_existing_same_size_proxy_is_protected_without_exact_object_checksum(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d);reg=root/'05_Analytics/kanban/watch_uploads.json';reg.parent.mkdir(parents=True)
            proxy=root/'old_PHONE.mp4';proxy.write_bytes(b'1234')
            reg.write_text(json.dumps({'files':{'current.mp4':'current'}}))
            local=root/'local.json';local.write_text('{"files":{}}')
            board=root/'board.json';board.write_text('{"watch":"https://board.invalid/api/watch?v=board-only&e=1"}')
            inv={'objects':[{'key':f'watch/{wid}/rand-file.mp4','size':4,'mod':'2026-12-22T00:00:00Z'} for wid in ['current','old','board-only','unknown']]+[{'key':'social/a.mp4','size':5,'mod':'2026-12-22T00:00:00Z'}]}
            history=json.dumps({'files':{str(proxy):'old'}})
            with patch('subprocess.check_output',side_effect=['revision\n',history]),patch.object(wr.queue_store,'load',return_value={'jobs':[]}):
                doc=wr.proposal(root,inv,local,board)
            self.assertEqual(doc['summary']['totalBytes'],21)
            self.assertEqual(doc['summary']['reclaimableBytes'],0)
            self.assertEqual(doc['summary']['proposedRetainedBytes'],21)
            self.assertEqual(len(doc['objects']),4)
            self.assertTrue(all(r['action']=='PROTECT' for r in doc['objects']))
            old=next(r for r in doc['objects'] if r['watchId']=='old')
            self.assertTrue(old['recovery']['localCandidates'][0]['sizeMatchesObject'])
            self.assertFalse(old['recovery']['verified'])
            self.assertFalse(next(r for r in doc['objects'] if r['watchId']=='board-only')['obsoleteForInvestigation'])
if __name__=='__main__':unittest.main()
