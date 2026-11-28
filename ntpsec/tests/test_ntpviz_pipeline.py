#!/usr/bin/env python3
"""Local boundaries; these tests do not establish target capacity or SSH access."""
import importlib.util
import io
import os
import sys
from pathlib import Path
import tarfile
import tempfile
import time
import unittest

spec = importlib.util.spec_from_file_location('pipeline', Path(__file__).parents[1]/'ntpviz/pipeline.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

launch_spec = importlib.util.spec_from_file_location(
    'build_launch', Path(__file__).parents[1]/'ntpviz/build-launch.py')
build_launch = importlib.util.module_from_spec(launch_spec)
launch_spec.loader.exec_module(build_launch)


class ResourceAdmissionTests(unittest.TestCase):
    def setUp(self):
        import contextlib
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)/'cgroup'
        self.group = self.root/'system.slice/job.service'
        self.group.mkdir(parents=True)
        self.membership = Path(self.temp.name)/'membership'
        self.membership.write_text('0::/system.slice/job.service\n')
        sys.path.insert(0, str(Path(__file__).parents[1]/'ntpviz'))
        self.addCleanup(sys.path.pop, 0)
        import resource_admission
        self.resources = resource_admission
        self.records = []
        self.output = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.output)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)
        for group in (self.root, self.group.parent):
            (group/'cgroup.controllers').write_text('cpuset cpu io memory pids\n')
            (group/'cgroup.subtree_control').write_text('cpu memory pids\n')
        for name, value in {'memory.max':'max', 'cpu.max':'max 100000', 'pids.max':'max'}.items():
            (self.group.parent/name).write_text(value)
        for name, value in {'memory.max':str(1024**3), 'cpu.max':'50000 100000',
                            'pids.max':'64', 'memory.current':'4096', 'memory.peak':'8192',
                            'memory.events':'max 0\noom 0\noom_kill 0\n',
                            'cpu.stat':'usage_usec 123\n'}.items():
            (self.group/name).write_text(value)

    def admit(self, tasks=64, record=None):
        return self.resources.admit(tasks, record or self.records.append,
                                    self.root, self.membership)

    def test_success_and_distinct_rejections_retain_observations(self):
        self.assertTrue(self.admit()['accepted'])
        for name, value in [('memory.max', 'max'), ('cpu.max', 'max 100000'),
                            ('pids.max', '128'), ('memory.peak', 'invalid')]:
            path=self.group/name; original=path.read_text()
            with self.subTest(name=name), self.assertRaises(ValueError):
                path.write_text(value); self.admit()
            self.assertFalse(self.records[-1]['accepted'])
            self.assertIn('system.slice/job.service/'+name, self.records[-1]['observed'])
            path.write_text(original)
        (self.group/'memory.peak').unlink()
        with self.assertRaises(ValueError): self.admit()
        self.assertIn('error', self.records[-1]['observed']['system.slice/job.service/memory.peak'])

    def test_ancestor_constraint_and_membership_escape_rejected(self):
        (self.group.parent/'memory.max').write_text('1024')
        with self.assertRaisesRegex(ValueError, 'ancestor memory'): self.admit()
        self.membership.write_text('0::/../escape\n')
        with self.assertRaisesRegex(ValueError, 'membership'): self.admit()

    def test_retained_master_absence_stops_build_and_render_before_work(self):
        from unittest.mock import patch
        import json
        import build
        import job
        # Exact controller value retained by the November 27 master inspection.
        (self.root/'cgroup.controllers').write_text('cpuset cpu io pids\n')
        original = self.resources.admit
        def admission(tasks, record):
            return original(tasks, record, self.root, self.membership)
        base=Path(self.temp.name); state=base/'state'; web=base/'web'
        state.mkdir();web.mkdir()
        config={'expires_epoch':time.time()+60,
                'master_boot_id':Path('/proc/sys/kernel/random/boot_id').read_text().strip()}
        with patch.object(self.resources, 'admit', side_effect=admission), \
             patch.object(build.os,'geteuid',return_value=1000), \
             patch.object(build.subprocess,'run') as command, \
             patch.object(job.pipeline,'render') as render:
            with self.assertRaisesRegex(ValueError,'root controllers unavailable'):
                build.build(base/'nonexistent-source',base/'release')
            self.assertFalse((base/'release').exists())
            with self.assertRaisesRegex(ValueError,'root controllers unavailable'):
                job.run(config,state,web,['not-executed'])
            command.assert_not_called();render.assert_not_called()
        result=json.loads((state/'attempt-1/result.json').read_text())
        self.assertFalse(result['success'])
        self.assertFalse(result['resource_admission']['accepted'])
        self.assertFalse((state/'attempt-1/input.tar').exists())
        self.assertIn('cpuset cpu io pids', self.output.getvalue())


class BuildCaptureTests(unittest.TestCase):
    def test_real_exit_and_timeout_keep_both_streams_and_status(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            records = Path(tmp)
            for name, end, expected in [('success', 'pass', 0),
                                        ('failure', 'sys.exit(7)', 7),
                                        ('timeout', 'time.sleep(10)', None)]:
                with self.subTest(name=name):
                    code = ('import sys,time; print("before",flush=True); '
                            'print("diagnostic",file=sys.stderr,flush=True); ' + end)
                    result = build_launch.capture(
                        [sys.executable, '-c', code], records, name, timeout=1)
                    self.assertEqual(result['rc'], expected)
                    self.assertEqual(result['timed_out'], name == 'timeout')
                    self.assertEqual((records/(name+'.stdout')).read_text(), 'before\n')
                    self.assertEqual((records/(name+'.stderr')).read_text(), 'diagnostic\n')
                    self.assertEqual(json.loads((records/(name+'.json')).read_text()), result)
                    with self.assertRaises(FileExistsError):
                        build_launch.capture([sys.executable, '-c', 'pass'], records, name)

    def test_spawn_failure_retains_terminal_receipt(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            records = Path(tmp)
            with self.assertRaises(FileNotFoundError):
                build_launch.capture([str(records/'absent')], records, 'missing')
            result = json.loads((records/'missing.json').read_text())
            self.assertIsNone(result['rc'])
            self.assertIn('FileNotFoundError', result['error'])
            self.assertIn('finished_epoch', result)

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.stats = self.root/'stats'; self.stats.mkdir()
        self.snapshots = self.root/'snapshots'; self.snapshots.mkdir()
        self.day = time.strftime('%Y%m%d', time.gmtime())
        for stream in ['loopstats', 'peerstats']:
            (self.stats/(stream+'.'+self.day)).write_bytes(b'complete line\nincomplete')

    def archive(self):
        output = io.BytesIO(); p.snapshot(self.stats, output)
        archive = self.root/'input.tar'; archive.write_bytes(output.getvalue())
        return archive

    def test_snapshot_prefix_and_no_active_alias(self):
        (self.stats/'loopstats').write_text('not dated\n')
        result = p.receive(self.archive(), self.snapshots)
        self.assertEqual((result/('loopstats.'+self.day)).read_bytes(), b'complete line\n')
        self.assertFalse((result/'loopstats').exists())

    def test_forced_command_and_symlink_rejected(self):
        from unittest.mock import patch
        with patch.dict(os.environ, {'SSH_ORIGINAL_COMMAND': 'cat /etc/passwd'}):
            with self.assertRaises(ValueError): self.archive()
        f = self.stats/('loopstats.'+self.day); f.unlink(); f.symlink_to('/etc/passwd')
        with self.assertRaises(OSError): self.archive()

    def test_dated_hardlink_rejected(self):
        source = self.stats/('loopstats.'+self.day)
        os.link(source, self.root/'outside')
        with self.assertRaises(ValueError): self.archive()

    def test_active_alias_is_verified_but_never_exported(self):
        source = self.stats/('loopstats.'+self.day)
        os.link(source, self.stats/'loopstats')
        result = p.receive(self.archive(), self.snapshots)
        self.assertEqual((result/source.name).read_bytes(), b'complete line\n')
        self.assertFalse((result/'loopstats').exists())

    def test_wrong_alias_symlink_and_extra_link_rejected(self):
        source = self.stats/('loopstats.'+self.day)
        alias = self.stats/'loopstats'
        outside = self.root/'outside'; os.link(source, outside)
        for kind in ['wrong', 'symlink', 'third-link']:
            with self.subTest(kind=kind):
                if kind=='wrong': alias.write_bytes(b'other inode\n')
                elif kind=='symlink': alias.symlink_to(source)
                else: os.link(source,alias)
                with self.assertRaises(ValueError): self.archive()
                alias.unlink()

    def during_read(self, action):
        # Real file mutation at the open-descriptor boundary; metadata stays native.
        from unittest.mock import patch
        original = p.os.fstat
        inode = (self.stats/('loopstats.'+self.day)).stat().st_ino
        count = 0
        def observe(fd):
            nonlocal count
            value = original(fd)
            if value.st_ino==inode:
                count += 1
                if count==2: action(); value=original(fd)
            return value
        return patch.object(p.os,'fstat',side_effect=observe)

    def test_append_retains_initial_complete_prefix(self):
        source=self.stats/('loopstats.'+self.day)
        def append():
            with source.open('ab') as f: f.write(b' completed\nnew line\n')
        with self.during_read(append): archive=self.archive()
        result=p.receive(archive,self.snapshots)
        self.assertEqual((result/source.name).read_bytes(),b'complete line\n')

    def test_alias_rotation_keeps_open_dated_prefix(self):
        source=self.stats/('loopstats.'+self.day);alias=self.stats/'loopstats'
        os.link(source,alias)
        def rotate(): alias.unlink();alias.write_bytes(b'new active generation\n')
        with self.during_read(rotate): archive=self.archive()
        result=p.receive(archive,self.snapshots)
        self.assertEqual((result/source.name).read_bytes(),b'complete line\n')

    def test_truncate_or_replace_preserves_last_good_spool(self):
        for change in ['truncate','replace','directory']:
            with self.subTest(change=change):
                self.setUp()
                source=self.stats/('loopstats.'+self.day)
                spool=self.root/'spool';spool.mkdir();p.spool(self.stats,spool)
                before=(spool/'current.tar').read_bytes()
                def mutate():
                    if change=='truncate':source.write_bytes(b'')
                    elif change=='replace':source.unlink();source.write_bytes(b'replacement\n')
                    else:self.stats.rename(self.root/'old-stats');self.stats.mkdir()
                with self.during_read(mutate):
                    with self.assertRaises((ValueError,FileNotFoundError)):p.spool(self.stats,spool)
                self.assertEqual((spool/'current.tar').read_bytes(),before)
                self.assertFalse(list(spool.glob('.snapshot-*')))

    def test_traversal_archive_rejected_before_publication(self):
        archive = self.root/'bad.tar'
        with tarfile.open(archive, 'w') as t:
            x = tarfile.TarInfo('../escape'); x.size = 1; t.addfile(x, io.BytesIO(b'x'))
        with self.assertRaises(ValueError): p.receive(archive, self.snapshots)
        self.assertEqual(list(self.snapshots.iterdir()), [])

    def generation(self, releases, name):
        generation = releases/name; generation.mkdir()
        for f in ['index.html','status.json','1/index.html','7/index.html','30/index.html']:
            target = generation/f; target.parent.mkdir(exist_ok=True); target.write_text('{}')
        return generation

    def test_atomic_publication_restore_and_incomplete_rejection(self):
        releases = self.root/'releases'; releases.mkdir()
        first = self.generation(releases,'1'); second = self.generation(releases,'2')
        current = self.root/'current'
        self.assertIsNone(p.publish(releases,first,current))
        self.assertEqual(p.publish(releases,second,current),str(first))
        self.assertEqual(p.publish(releases,first,current),str(second))
        (second/'7/index.html').unlink()
        with self.assertRaises(FileNotFoundError):p.publish(releases,second,current)
        self.assertEqual(current.resolve(),first)

    def test_renderer_failure_never_publishes(self):
        import sys
        now=time.time();mjd=int(now//86400)+40587;sec=now%86400
        (self.stats/('loopstats.'+self.day)).write_text(f'{mjd} {sec} 0 0 0 0 6\n')
        releases=self.root/'releases';releases.mkdir()
        import subprocess
        with self.assertRaises(subprocess.CalledProcessError):
            p.render(self.stats,releases,[sys.executable,'-c','import sys;sys.stderr.write("intentional renderer failure\\n");sys.exit(3)'],'test')
        self.assertEqual([x.name for x in releases.iterdir()],['.render.lock'])

    def test_foreign_publication_refused(self):
        releases = self.root/'releases'; releases.mkdir()
        generation = self.generation(releases,'1')
        current = self.root/'current'; current.symlink_to(self.stats)
        with self.assertRaises(ValueError):p.publish(releases,generation,current)
        self.assertEqual(current.resolve(),self.stats)

class SpoolTests(unittest.TestCase):
    setUp = PipelineTests.setUp
    def test_last_spool_survives_failed_generation(self):
        spool = self.root/'spool';spool.mkdir()
        p.spool(self.stats,spool)
        before = (spool/'current.tar').read_bytes()
        (self.stats/('loopstats.'+self.day)).unlink()
        with self.assertRaises(ValueError):p.spool(self.stats,spool)
        self.assertEqual((spool/'current.tar').read_bytes(),before)
        self.assertEqual((spool/'current.tar').stat().st_mode & 0o777,0o640)

    def test_serve_requires_command_and_fresh_spool(self):
        from unittest.mock import patch
        spool = self.root/'spool';spool.mkdir();p.spool(self.stats,spool)
        path=spool/'current.tar'
        with patch.dict(os.environ, {'SSH_ORIGINAL_COMMAND':'stats-v1'}):
            out=io.BytesIO();p.serve(path,out)
            self.assertEqual(out.getvalue(),path.read_bytes())
            os.utime(path,(0,0))
            with self.assertRaises(ValueError):p.serve(path,io.BytesIO())

class FiniteJobTests(unittest.TestCase):
    def test_failure_retained_no_third_start_and_boot_expiry(self):
        import sys
        from unittest.mock import patch
        sys.path.insert(0,str(Path(__file__).parents[1]/'ntpviz'))
        import job
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);state=root/'state';state.mkdir();web=root/'web';web.mkdir()
            config=dict(expires_epoch=time.time()+100,master_boot_id=Path('/proc/sys/kernel/random/boot_id').read_text().strip())
            with patch.object(job.resource_admission, 'admit'), \
                 patch.object(job.subprocess,'run',side_effect=RuntimeError('retained failure')) as native:
                for i in (1,2):
                    with self.assertRaises(RuntimeError):job.run(config,state,web,[])
                    self.assertIn('retained failure',(state/f'attempt-{i}/result.json').read_text())
                with self.assertRaises(ValueError):job.run(config,state,web,[])
                self.assertEqual(native.call_count,2)
                config['master_boot_id']='changed'
                with self.assertRaises(ValueError):job.run(config,state,web,[])
                config['expires_epoch']=0
                with self.assertRaises(ValueError):job.run(config,state,web,[])
                self.assertEqual(native.call_count,2)

if __name__ == '__main__': unittest.main()
