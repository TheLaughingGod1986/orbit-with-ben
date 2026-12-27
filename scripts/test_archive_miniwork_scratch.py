"""Disposable-fixture tests for scripts/archive_miniwork_scratch.py (J7209, Chief scope 27 Dec 2026).

Every test builds a fresh archive-fixture-* temp dir with the disposable marker. Nothing touches
real scratch, the NAS, the queue or a LaunchAgent.
"""
import importlib.util
import json
import os
import shutil
from pathlib import Path
import sys
import tarfile
import tempfile
import time
import unittest
from unittest.mock import patch

OLD = time.time() - 10 * 86400


class Base(unittest.TestCase):
    move = True

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='archive-fixture-')
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name).resolve()
        (self.base / '.archive-disposable-fixture').touch()
        self.src = self.base / 'src'; self.src.mkdir()
        self.root = self.base / 'dest'; self.root.mkdir()
        self.queue = self.base / 'queue.json'
        self.set_jobs([])
        self.m = self.load()
        self.dest = self.root / 'test-src' / self.m.TODAY

    def load(self, extra=()):
        spec = importlib.util.spec_from_file_location(
            'archive_t', Path(__file__).with_name('archive_miniwork_scratch.py'))
        m = importlib.util.module_from_spec(spec)
        args = ['archive', '--fixture-mode', '--src', str(self.src), '--root', str(self.root),
                '--queue', str(self.queue), '--log', str(self.base / 'log')]
        args += ['--move'] if self.move else []
        with patch.object(sys, 'argv', args + list(extra)):
            spec.loader.exec_module(m)
        self.addCleanup(m.LOG.close)
        m.say = lambda msg: self.said.append(msg)
        self.said = []
        return m

    def set_jobs(self, jobs):
        self.queue.write_text(json.dumps({'next_id': 1, 'jobs': jobs}))

    def old(self, rel='folder/a.txt', data=b'original'):
        p = self.src / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        self.age()
        return p

    def age(self):
        for dp, dns, fns in os.walk(self.src, topdown=False):
            for n in dns + fns:
                os.utime(os.path.join(dp, n), (OLD, OLD), follow_symlinks=False)

    def after_readback(self, fn):
        """Run fn once, straight after the tar read-back (before the pre-removal checks)."""
        real = self.m.tar_read
        def wrapped(tar):
            got = real(tar); fn(); return got
        self.m.tar_read = wrapped

    def manifest(self, name='folder'):
        return json.loads((self.dest / f'{name}.tar.manifest.json').read_text())

    def assert_kept(self, name='folder'):
        self.assertTrue((self.src / name).is_dir())
        self.assertFalse((self.src / name / 'MOVED_TO_NAS.txt').exists())


class CopyOnly(Base):
    move = False

    def test_copy_keeps_source_and_manifest_says_so(self):
        p = self.old()
        os.symlink('a.txt', p.parent / 'link'); self.age()
        self.assertEqual(self.m.main(), 0)
        self.assertEqual(p.read_bytes(), b'original')
        man = self.manifest()
        self.assertFalse(man['source_removed'])
        self.assertEqual(man['entries']['folder/link'], ['link', 'a.txt'])
        self.assertEqual(man['entries']['folder'], ['dir', None])
        self.assertIn('folder/a.txt', (self.dest / 'folder.tar.sha256').read_text())

    def test_dry_run_writes_nothing(self):
        self.old()
        self.m = self.load(['--dry-run'])
        self.assertEqual(self.m.main(), 0)
        self.assertFalse(self.dest.exists())


class Move(Base):
    def test_move_removes_and_leaves_receipt(self):
        self.old(); self.old('folder/sub/b.bin', b'x' * 5000)
        self.assertEqual(self.m.main(), 0)
        self.assertEqual(os.listdir(self.src / 'folder'), ['MOVED_TO_NAS.txt'])
        self.assertIn('folder.tar', (self.src / 'folder/MOVED_TO_NAS.txt').read_text())
        self.assertTrue(self.manifest()['source_removed'])
        with tarfile.open(self.dest / 'folder.tar') as t:
            self.assertEqual(t.extractfile('folder/sub/b.bin').read(), b'x' * 5000)

    # guard 1: hash every file and read the same files back out of the tar
    def test_readback_mismatch_keeps_source(self):
        self.old()
        real = self.m.tar_read
        self.m.tar_read = lambda tar: {**real(tar), 'folder/a.txt': ('file', '0' * 64)}
        self.m.main()
        self.assert_kept()
        self.assertFalse((self.dest / 'folder.tar.manifest.json').exists())

    def test_tar_failure_keeps_source(self):
        self.old()
        real = self.m.subprocess.run
        with patch.object(self.m.subprocess, 'run',
                          lambda *a, **k: real(['/usr/bin/false'], **k)):
            self.m.main()
        self.assert_kept()

    # guard 2: queue, then mount + tar, then source listing, straight before removal
    def test_queue_names_folder_before_removal(self):
        self.old()
        self.after_readback(lambda: self.set_jobs(
            [{'id': 'J9001', 'status': 'open', 'body': 'render into folder now'}]))
        self.m.main(); self.assert_kept()
        self.assertFalse(self.manifest()['source_removed'])

    def test_queue_unreadable_before_removal(self):
        self.old()
        self.after_readback(lambda: self.queue.write_text('{broken'))
        self.m.main(); self.assert_kept()

    def test_mount_lost_before_removal(self):
        self.old()
        real, calls = self.m.mount_dev, []
        def dev():
            calls.append(1)
            if len(calls) > 1:
                raise ValueError('share gone')
            return real()
        self.m.mount_dev = dev
        self.m.main(); self.assert_kept()

    def test_tar_deleted_before_removal(self):
        self.old()
        self.after_readback(lambda: os.unlink(self.dest / 'folder.tar'))
        self.m.main(); self.assert_kept()

    def test_tar_replaced_before_removal(self):
        self.old()
        def swap():
            t = self.dest / 'folder.tar'
            data = t.read_bytes(); os.unlink(t)
            (self.dest / 'pad').write_bytes(b'')  # keep the old inode number from being reused
            t.write_bytes(data)
        self.after_readback(swap)
        self.m.main(); self.assert_kept()

    def test_source_file_changed_before_removal(self):
        p = self.old()
        def change():
            p.write_bytes(b'changed-longer'); os.utime(p, (OLD, OLD))
        self.after_readback(change)
        self.m.main(); self.assertEqual(p.read_bytes(), b'changed-longer')

    def test_source_mtime_changed_before_removal(self):
        p = self.old()
        self.after_readback(lambda: os.utime(p, (OLD + 5, OLD + 5)))
        self.m.main(); self.assert_kept()

    def test_source_file_added_before_removal(self):
        self.old()
        def add():
            q = self.src / 'folder/new.txt'; q.write_bytes(b'n'); os.utime(q, (OLD, OLD))
            os.utime(self.src / 'folder', (OLD, OLD))
        self.after_readback(add)
        self.m.main(); self.assertTrue((self.src / 'folder/new.txt').exists())

    def test_source_gets_master_before_removal(self):
        self.old()
        def add():
            q = self.src / 'folder/028_VO_MASTER.wav'; q.write_bytes(b'n'); os.utime(q, (OLD, OLD))
            os.utime(self.src / 'folder', (OLD, OLD))
        self.after_readback(add)
        self.m.main(); self.assertTrue((self.src / 'folder/028_VO_MASTER.wav').exists())

    # guard 3: no symlinked destination folder; tar on the share's device; mount-line fs type
    def test_symlinked_label_folder_stops(self):
        self.old()
        outside = self.base / 'outside'; outside.mkdir()
        os.symlink(outside, self.root / 'test-src')
        self.assertEqual(self.m.main(), 1)
        self.assert_kept(); self.assertEqual(os.listdir(outside), [])

    def test_symlinked_date_folder_stops(self):
        self.old()
        outside = self.base / 'outside'; outside.mkdir()
        (self.root / 'test-src').mkdir()
        os.symlink(outside, self.dest)
        self.assertEqual(self.m.main(), 1)
        self.assert_kept(); self.assertEqual(os.listdir(outside), [])

    def test_destination_off_share_device_stops(self):
        self.old()
        real = self.m.mount_dev
        self.m.mount_dev = lambda: real() + 1
        self.assertEqual(self.m.main(), 1); self.assert_kept()

    def test_tar_fd_off_share_device_keeps_source(self):
        self.old()
        real = os.fstat
        class Fake:
            def __init__(self, st): self.st = st
            def __getattr__(self, k): return getattr(self.st, k)
            @property
            def st_dev(self): return self.st.st_dev + 1
        with patch.object(self.m.os, 'fstat', lambda fd: Fake(real(fd))):
            self.m.main()
        self.assert_kept()

    def mount_check(self, line):
        m = self.m
        m.A.fixture_mode, m.A.src, m.A.root = False, None, m.ROOT
        real = os.stat
        with patch.object(m.os.path, 'ismount', lambda p: True), \
             patch.object(m.os.path, 'islink', lambda p: False), \
             patch.object(m.subprocess, 'check_output', lambda *a, **k: line + '\n'), \
             patch.object(m.os, 'stat', lambda p, *a, **k: real('/') if p == m.MOUNT else real(p, *a, **k)):
            return m.mount_dev()

    def test_mount_type_read_inside_brackets(self):
        self.assertTrue(self.mount_check(
            '//u@nas._smb._tcp.local/staging on /Volumes/nas-staging (smbfs, nodev, nosuid, mounted by u)'))
        for bad in ('smbfs-copy on /Volumes/nas-staging (apfs, local, journaled)',
                    '/dev/disk9 on /Volumes/nas-staging (apfs, local, nfs-like)',
                    '/dev/disk9 on /Volumes/other (smbfs)'):
            with self.assertRaises(ValueError):
                self.mount_check(bad)

    # guard 4: '--' before names passed to tar
    def test_leading_dash_folder_name(self):
        self.old('-flagdir/a.txt')
        self.assertEqual(self.m.main(), 0)
        self.assertTrue((self.src / '-flagdir/MOVED_TO_NAS.txt').exists())
        self.assertTrue(self.manifest('-flagdir')['source_removed'])

    # guard 5: masters, videos, anything named master, any path a live job names
    def test_masters_and_videos_kept_however_deep(self):
        for rel in ('v/deep/er/clip.MOV', 'w/x/028_VO.wav', 'f/a/b.flac', 'i/c.AIFF',
                    'n/sub/Master_notes.txt', 'MASTER-folder/a.txt', 'm/mastering/a.txt'):
            self.old(rel)
        self.m.main()
        for top in ('v', 'w', 'f', 'i', 'n', 'MASTER-folder', 'm'):
            self.assert_kept(top)
        self.assertFalse(self.dest.exists() and os.listdir(self.dest))

    def test_nested_path_named_by_live_job(self):
        self.old('batch/x/J9999_active_stem.bin'); self.old('batch2/y/stem_042.bin')
        self.old('batch3/old.bin')
        self.set_jobs([{'id': 'J9999', 'status': 'claimed'},
                       {'id': 'J9998', 'status': 'blocked', 'body': 'keep y/stem_042.bin'},
                       {'id': 'J9997', 'status': 'done', 'body': 'batch3'}])
        self.m.main()
        self.assert_kept('batch'); self.assert_kept('batch2')
        self.assertTrue((self.src / 'batch3/MOVED_TO_NAS.txt').exists())

    def test_folder_named_by_live_job(self):
        self.old('J9100_render/a.txt')
        self.set_jobs([{'id': 'J9100', 'status': 'open'}])
        self.m.main(); self.assert_kept('J9100_render')

    def test_unreadable_queue_archives_nothing(self):
        self.old(); self.queue.write_text('not json')
        self.assertEqual(self.m.main(), 1)
        self.assert_kept(); self.assertFalse(self.dest.exists() and os.listdir(self.dest))

    # guard 6: never touch a folder holding MOVED_TO_NAS.txt, whatever its age
    def test_aged_receipt_folder_never_rearchived(self):
        self.old()
        self.assertEqual(self.m.main(), 0)
        receipt = (self.src / 'folder/MOVED_TO_NAS.txt').read_text()
        self.age()
        self.m = self.load()
        os.rename(self.dest / 'folder.tar', self.dest / 'folder.first.tar')
        for s in ('.sha256', '.manifest.json'):
            os.rename(self.dest / f'folder.tar{s}', self.dest / f'folder.first.tar{s}')
        self.m.main()
        self.assertEqual((self.src / 'folder/MOVED_TO_NAS.txt').read_text(), receipt)
        self.assertFalse((self.dest / 'folder.tar').exists())

    def test_nested_receipt_kept(self):
        self.old('outer/inner/MOVED_TO_NAS.txt', b'pointer')
        self.m.main(); self.assert_kept('outer')

    # the "untouched for days" bar and other fail-closed cases
    def test_recent_nested_file_kept(self):
        self.old(); (self.src / 'folder/sub').mkdir()
        os.utime(self.src / 'folder', (OLD, OLD))
        (self.src / 'folder/sub/new.txt').write_bytes(b'new')
        os.utime(self.src / 'folder/sub', (OLD, OLD))
        self.m.main(); self.assert_kept()

    def test_existing_archive_preserved(self):
        self.old(); self.dest.mkdir(parents=True)
        (self.dest / 'folder.tar').write_bytes(b'earlier archive')
        self.m.main(); self.assert_kept()
        self.assertEqual((self.dest / 'folder.tar').read_bytes(), b'earlier archive')

    def test_hard_link_kept(self):
        p = self.old(); os.link(p, p.parent / 'twin'); self.age()
        self.m.main(); self.assert_kept()

    def test_loose_files_and_symlinks_untouched(self):
        self.old('loose.txt'); os.symlink(self.base, self.src / 'lnk')
        self.age(); self.m.main()
        self.assertTrue((self.src / 'loose.txt').exists())
        self.assertFalse(self.dest.exists() and os.listdir(self.dest))

    def test_fixture_mode_needs_marker(self):
        self.old(); os.unlink(self.base / '.archive-disposable-fixture')
        self.assertEqual(self.m.main(), 1); self.assert_kept()


class StudioQueue(unittest.TestCase):
    """Default --queue from the channel registry, for a copy installed outside any checkout (~/bin)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='archive-fixture-')
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name).resolve()
        (self.home / '.archive-disposable-fixture').touch()
        (self.home / 'bin').mkdir()
        self.copy = self.home / 'bin' / 'archive_miniwork_scratch.py'
        shutil.copy(Path(__file__).with_name('archive_miniwork_scratch.py'), self.copy)
        self.src = self.home / 'src'; self.src.mkdir(); (self.home / 'dest').mkdir()
        self.said = []

    def checkout(self, name, mtime):
        root = self.home / 'YouTube' / name
        (root / 'channels').mkdir(parents=True); (root / 'channels' / 'channels.json').write_text('{}')
        (root / 'scripts').mkdir(); (root / 'jobs').mkdir()
        (root / 'scripts' / 'channels.py').write_text(
            'import pathlib\ndef studio_checkout():\n    return pathlib.Path(__file__).resolve().parent.parent\n')
        q = root / 'jobs' / 'queue.json'; q.write_text(json.dumps({'jobs': []})); os.utime(q, (mtime, mtime))
        return q

    def load(self):
        spec = importlib.util.spec_from_file_location('archive_installed', self.copy)
        m = importlib.util.module_from_spec(spec)
        args = ['archive', '--fixture-mode', '--src', str(self.src), '--root', str(self.home / 'dest'),
                '--log', str(self.home / 'log')]
        with patch.dict(os.environ, {'HOME': str(self.home)}), patch.object(sys, 'argv', args):
            spec.loader.exec_module(m)
        self.addCleanup(m.LOG.close)
        m.say = lambda msg: self.said.append(msg)
        return m

    def test_no_registry_archives_nothing(self):
        (self.src / 'folder').mkdir(); (self.src / 'folder' / 'a.txt').write_bytes(b'x')
        os.utime(self.src / 'folder' / 'a.txt', (OLD, OLD)); os.utime(self.src / 'folder', (OLD, OLD))
        m = self.load()
        self.assertIsNone(m.A.queue)
        self.assertEqual(m.main(), 1)
        self.assertTrue((self.src / 'folder' / 'a.txt').is_file())
        self.assertIn('queue unreadable', ' '.join(self.said))

    def test_installed_copy_finds_live_queue(self):
        self.checkout('stale', OLD)
        live = self.checkout('live', time.time())
        self.assertEqual(self.load().A.queue, str(live))


if __name__ == '__main__':
    unittest.main()
