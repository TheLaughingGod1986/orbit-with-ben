"""Disposable-only regression tests for the source-retaining J7209 candidate."""
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch


class ArchiveSafety(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='archive-fixture-')
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.src = self.base / 'src'; self.src.mkdir()
        self.root = self.base / 'dest'; self.root.mkdir()
        (self.base / '.archive-disposable-fixture').touch()
        self.queue = self.base / 'queue.json'
        self.queue.write_text('{"jobs": []}')
        spec = importlib.util.spec_from_file_location('archive_test', Path(__file__).with_name('archive_miniwork_scratch.py'))
        self.m = importlib.util.module_from_spec(spec)
        args = ['archive', '--fixture-mode', '--src', str(self.src), '--root', str(self.root), '--queue', str(self.queue), '--log', str(self.base / 'log')]
        with patch.object(sys, 'argv', args):
            spec.loader.exec_module(self.m)
        self.addCleanup(self.m.log.close)
        self.m.say = lambda message: None
        self.dest = self.root / 'test-src' / self.m.TODAY

    def old(self, name='folder/a', content=b'original'):
        p = self.src / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(content)
        for entry in (p, p.parent):
            os.utime(entry, (time.time() - 864000,) * 2)
        return p

    def mutate_after_read(self, fn):
        real = self.m.tar_manifest
        def changed(tar):
            got = real(tar); fn(); return got
        self.m.tar_manifest = changed

    def test_verified_copy_retains_source_and_complete_manifest(self):
        p = self.old(); os.symlink('a', p.parent / 'link')
        os.utime(p.parent / 'link', (time.time()-864000,)*2, follow_symlinks=False)
        os.utime(p.parent, (time.time()-864000,)*2)
        self.assertEqual(self.m.main(), 0)
        self.assertEqual(p.read_bytes(), b'original')
        entries = json.loads((self.dest / 'folder.tar.manifest.json').read_text())['entries']
        self.assertEqual(entries['folder/link'], ['link', 'a'])
        self.assertEqual(entries['folder'], ['dir', None])
        self.assertFalse((p.parent / 'MOVED_TO_NAS.txt').exists())

    def test_modified_during_read_kept(self):
        p = self.old(); self.mutate_after_read(lambda: p.write_bytes(b'new'))
        self.m.main(); self.assertEqual(p.read_bytes(), b'new')

    def test_added_during_read_kept(self):
        p = self.old(); self.mutate_after_read(lambda: (p.parent/'new').write_bytes(b'new'))
        self.m.main(); self.assertTrue((p.parent/'new').exists())

    def test_replaced_during_read_kept(self):
        p = self.old()
        def replace():
            q = p.with_name('replacement'); q.write_bytes(b'replacement'); q.replace(p)
        self.mutate_after_read(replace); self.m.main(); self.assertEqual(p.read_bytes(), b'replacement')

    def test_new_master_during_read_kept(self):
        p = self.old(); self.mutate_after_read(lambda: (p.parent/'final.mp4').write_bytes(b'master'))
        self.m.main(); self.assertTrue((p.parent/'final.mp4').exists())

    def test_new_job_during_read_kept(self):
        p = self.old()
        self.mutate_after_read(lambda: self.queue.write_text(json.dumps({'jobs':[{'id':'J9999','status':'blocked','body':str(p.parent)}]})))
        self.m.main(); self.assertTrue(p.exists())

    def test_loose_master_and_job_guards(self):
        master = self.old('final.mp4'); active = self.old('active.bin')
        self.queue.write_text(json.dumps({'jobs':[{'id':'J9999','status':'blocked','body':str(active)}]}))
        self.m.main(); self.assertTrue(master.exists()); self.assertTrue(active.exists())
        self.assertEqual(list(self.dest.glob('*.tar')), [])

    def test_ambiguous_video_in_folder_guarded(self):
        self.old('folder/release_v02.mov'); self.m.main()
        self.assertFalse((self.dest/'folder.tar').exists())

    def test_collisions_preserve_original_paths(self):
        self.old(); self.dest.mkdir(parents=True)
        for suffix in ('', '.sha256', '.manifest.json'):
            p = self.dest / ('folder.tar'+suffix); p.write_bytes(b'prior')
        self.m.main()
        for p in self.dest.iterdir(): self.assertEqual(p.read_bytes(), b'prior')
        self.assertEqual(len(list(self.dest.iterdir())), 3)

    def test_sidecar_only_collision(self):
        self.old(); self.dest.mkdir(parents=True)
        (self.dest/'folder.tar.sha256').write_bytes(b'prior')
        self.m.main(); self.assertFalse((self.dest/'folder.tar').exists())

    def test_unmounted_destination_rejected(self):
        self.old(); self.m.A.fixture_mode=False; self.m.A.src=None
        self.m.A.root='/Volumes/nas-staging/mac-mini-archive'
        with patch.object(self.m.os.path, 'ismount', return_value=False):
            self.assertEqual(self.m.main(), 1)

    def test_mount_change_rejected(self):
        p=self.old()
        with patch.object(self.m, 'destination_identity', side_effect=[(1,), (1,), (2,)]):
            self.assertEqual(self.m.main(), 1)
        self.assertTrue(p.exists()); self.assertFalse((self.dest/'folder.tar').exists())

    def test_overlapping_archiver_rejected(self):
        self.old()
        with self.m.archive_lock(): self.assertEqual(self.m.main(), 1)

    def test_malformed_queue_fails_closed(self):
        for data in ('null', '{"jobs": [4]}', '{"jobs": [{"id":"J1"}]}', '{'):
            self.queue.write_text(data); self.assertEqual(self.m.main(), 1)

    def test_unreadable_scan_retains(self):
        p=self.old()
        with patch.object(self.m, 'scan', side_effect=PermissionError): self.m.main()
        self.assertTrue(p.exists()); self.assertFalse((self.dest/'folder.tar').exists())

    def test_corrupt_archive_retains_source(self):
        p=self.old()
        with patch.object(self.m, 'tar_manifest', side_effect=ValueError('corrupt')): self.m.main()
        self.assertTrue(p.exists()); self.assertFalse((self.dest/'folder.tar.manifest.json').exists())

    def test_special_file_rejected(self):
        p=self.old(); os.mkfifo(p.parent/'fifo'); os.utime(p.parent,(time.time()-864000,)*2)
        os.utime(p.parent/'fifo',(time.time()-864000,)*2)
        self.m.main(); self.assertTrue(p.exists()); self.assertFalse((self.dest/'folder.tar').exists())

    def test_fixture_override_requires_marker(self):
        self.old(); (self.base/'.archive-disposable-fixture').unlink()
        self.assertEqual(self.m.main(),1)

if __name__ == '__main__': unittest.main()
