#!/usr/bin/python3
"""Local lifecycle contracts; substitute workload does not prove host capacity."""
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'ntpviz'))
import recurring as app
import spool


class Recurring(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.state, self.web = self.root / 'state', self.root / 'web'
        for p in (self.state / 'snapshots', self.state / 'summaries', self.web / 'releases', self.root / 'status'):
            p.mkdir(parents=True, exist_ok=True)
        self.config = json.loads((ROOT / 'ntpviz/permanent/svmf.json').read_text())
        self.config.update(state=str(self.state), web=str(self.web), status=str(self.root / 'status/status.json'))

    def generation(self, name, previous=None):
        path = self.web / 'releases' / str(name)
        path.mkdir()
        digest = str(name).zfill(64)
        snapshot = self.state / 'snapshots' / digest
        snapshot.mkdir(exist_ok=True)
        for days in ('1', '7', '30'):
            (path / days).mkdir()
            (path / days / 'index.html').write_text('report')
        (path / 'index.html').write_text('report')
        app.atomic(path / 'status.json', dict(snapshot_sha256=digest, previous_generation=previous,
                                            latest_input_epoch=time.time(), generated_epoch=time.time()))
        return path

    def test_prune_keeps_current_and_previous_not_foreign(self):
        old = self.generation(1)
        previous = self.generation(2)
        current = self.generation(3, '2')
        app.pipeline.publish(self.web / 'releases', current, self.web / 'current')
        app.prune(self.state, self.web)
        self.assertFalse(old.exists())
        self.assertTrue(previous.exists())
        self.assertTrue(current.exists())
        foreign = self.web / 'releases/4'
        foreign.symlink_to(self.root)
        with self.assertRaises(ValueError):
            app.prune(self.state, self.web)
        self.assertTrue(self.root.exists())

    def test_restore_retains_exact_page_and_rotation_remains_valid(self):
        previous = self.generation(1)
        current = self.generation(2, '1')
        original = (previous / 'index.html').read_bytes()
        app.pipeline.publish(self.web / 'releases', current, self.web / 'current')
        app.restore(self.config, '1')
        app.prune(self.state, self.web)
        self.assertEqual((self.web / 'current').resolve(), previous)
        self.assertEqual((previous / 'index.html').read_bytes(), original)
        self.assertTrue(current.exists())
        self.assertFalse(app.read(self.config['status'])['success'])
        with self.assertRaises(ValueError):
            app.restore(self.config, '../foreign')

    def test_budget_rejects_hardlinks_and_exhaustion(self):
        (self.state / 'data').write_bytes(b'x' * 8192)
        with self.assertRaisesRegex(ValueError, 'budget'):
            app.bounded(self.state, 4096)
        os.link(self.state / 'data', self.state / 'alias')
        with self.assertRaisesRegex(ValueError, 'unsafe'):
            app.usage(self.state)

    def test_accounting_rescans_real_generation_rename(self):
        stage = self.web / 'releases/.render-race'
        (stage / '30').mkdir(parents=True)
        (stage / '30/local-offset-histogram.png').write_bytes(b'x' * 8192)
        work = self.state / 'work'
        work.mkdir()
        original = os.listdir
        changed = False

        def rename(fd):
            nonlocal changed
            names = original(fd)
            if not changed and isinstance(fd, int) and os.readlink(f'/proc/self/fd/{fd}') == str(stage):
                stage.rename(stage.with_name('12345'))
                changed = True
            return names

        result = {'phase': 'render'}
        with patch.object(app.os, 'listdir', side_effect=rename):
            app.measure_runtime(self.state, self.web, work, result, time.monotonic() + 2)
        self.assertTrue(changed)
        self.assertEqual(result['accounting_rescans'], 1)
        self.assertEqual(result['accounting']['sizes'], app.runtime_usage(self.state, self.web, work))
        self.assertIn('12345', result['accounting']['sizes']['generations'])

    def test_accounting_detects_creation_removal_and_root_movement(self):
        original = os.listdir
        for action in ('create', 'remove', 'move-root'):
            with self.subTest(action=action):
                tree = self.root / action
                tree.mkdir()
                (tree / 'data').write_bytes(b'x' * 8192)
                changed = False

                def mutate(fd):
                    nonlocal changed
                    names = original(fd)
                    if not changed:
                        changed = True
                        if action == 'create':
                            (tree / 'new').write_text('new')
                        elif action == 'remove':
                            (tree / 'data').unlink()
                        else:
                            tree.rename(tree.with_name(action + '-moved'))
                    return names

                with patch.object(app.os, 'listdir', side_effect=mutate):
                    with self.assertRaises(app.AccountingChanged):
                        app.usage(tree)
                if action == 'move-root':
                    with self.assertRaises(app.AccountingChanged):
                        app.usage(tree)  # Missing must not become a zero total.
                    self.assertGreater(app.usage(tree.with_name(action + '-moved'))['logical_bytes'], 0)

    def test_accounting_churn_is_bounded_and_quiescent_checks_do_not_retry(self):
        work = self.state / 'work'
        work.mkdir()
        original = os.listdir
        count = 0

        def churn(fd):
            nonlocal count
            names = original(fd)
            if os.readlink(f'/proc/self/fd/{fd}') == str(self.state):
                count += 1
                (self.state / f'new-{count}').write_text('changed')
            return names

        result = {'phase': 'render'}
        with patch.object(app.os, 'listdir', side_effect=churn):
            with self.assertRaises(app.AccountingChanged):
                app.measure_runtime(self.state, self.web, work, result, time.monotonic() + 2)
        self.assertEqual(count, 3)
        self.assertFalse(result['accounting']['complete'])
        self.assertFalse(result['accounting_last_incomplete']['complete'])
        with patch.object(app.os, 'listdir', side_effect=churn):
            with self.assertRaises(app.AccountingChanged):
                app.measure_runtime(self.state, self.web, work, {'phase': 'publication'})
        self.assertEqual(count, 4)
        with self.assertRaises(TimeoutError):
            app.usage(self.state, time.monotonic() - 1)
        (work / 'unsafe').symlink_to(self.root)
        with self.assertRaisesRegex(ValueError, 'unsafe'):
            app.measure_runtime(self.state, self.web, work, {'phase': 'render'}, time.monotonic() + 2)

    def test_real_pipeline_accounting_restore_and_next_cycle(self):
        # Native files/subprocess and actual pipeline rename/publication. The tiny
        # plot producer substitutes only plotting, never named-host capacity.
        import hashlib
        import subprocess
        snapshot = self.state / 'snapshots' / ('a' * 64)
        snapshot.mkdir()
        now = time.time() + 3506716800
        (snapshot / 'loopstats.test').write_text(f'{int(now // 86400)} {now % 86400} 0 0\n')
        renderer = self.root / 'plot.py'
        renderer.write_text("""import argparse,pathlib,time
p=argparse.ArgumentParser();p.add_argument('-o');a,_=p.parse_known_args()
d=pathlib.Path(a.o);d.mkdir();(d/'index.html').write_text('<html>local contract</html>')
for n in ('local-offset','local-jitter','local-stability','peer-offsets','peer-jitters'):
 (d/(n+'.png')).write_bytes(b'\\x89PNG\\r\\n\\x1a\\n'+b'x'*32)
time.sleep(.02)
""")
        work = self.state / 'work'
        work.mkdir()
        result = {'phase': 'render'}
        def page_hashes(generation):
            return {str(p.relative_to(generation)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in generation.rglob('*') if p.suffix in ('.html', '.png')}
        def cycle(index):
            argv = [sys.executable, '-I', '-B', str(ROOT / 'ntpviz/pipeline.py'),
                    'render', '--snapshot', str(snapshot), '--releases', str(self.web / 'releases'),
                    '--name', 'local-contract', '--', sys.executable, '-I', '-B', str(renderer)]
            app.controlled(argv, work / f'out{index}', work / f'err{index}', 10,
                           lambda: app.measure_runtime(self.state, self.web, work, result),
                           lambda deadline: app.measure_runtime(self.state, self.web, work, result, deadline))
            generation = Path((work / f'out{index}').read_text().strip())
            previous = app.accepted(self.web)
            report = app.read(generation / 'status.json')
            report['previous_generation'] = previous[0].name if previous else None
            app.atomic(generation / 'status.json', report)
            app.pipeline.publish(self.web / 'releases', generation, self.web / 'current')
            app.prune(self.state, self.web)
            self.assertTrue(result['accounting']['complete'])
            return generation
        first, second = cycle(1), cycle(2)
        hashes = {p.name: page_hashes(p) for p in (first, second)}
        document = (ROOT / 'ntpviz/permanent/EXECUTION.md').read_text()
        block = document.split('<!-- restoration-step:start -->')[1].split('```python\n')[1].split('```')[0]
        config = self.root / 'config.json'
        config.write_text(json.dumps(self.config))
        for action, target in [('reject', second), ('previous', first), ('previous', second)]:
            completed = subprocess.run([sys.executable, '-I', '-B', '-', str(ROOT/'ntpviz'),
                                        str(config), action], input=block, text=True,
                                       capture_output=True, timeout=10)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            records = [json.loads(line) for line in completed.stdout.splitlines()]
            self.assertEqual(records[-1]['generation'], target.name)
            self.assertEqual(page_hashes((self.web / 'current').resolve()), hashes[target.name])
            if action == 'previous':
                self.assertFalse(app.read(self.config['status'])['success'])
            app.measure_runtime(self.state, self.web, work, result)
        third = cycle(3)
        self.assertFalse(first.exists())
        self.assertEqual(app.accepted(self.web), [third, second])
        self.assertEqual(page_hashes(second), hashes[second.name])

    def test_command_abort_retains_partial_and_status(self):
        output, error = self.root / 'out', self.root / 'err'
        def check():
            if output.stat().st_size:
                raise ValueError('aggregate runtime budget exceeded')
        with self.assertRaisesRegex(ValueError, 'budget'):
            app.controlled([sys.executable, '-c', "import time; print('partial',flush=True); time.sleep(30)"],
                           output, error, 3, check)
        self.assertIn('partial', output.read_text())
        self.assertLess(app.read(self.root / 'out.command.json')['returncode'], 0)

    def test_accounting_failure_keeps_last_good_and_partial_child_evidence(self):
        current = self.generation(1)
        app.pipeline.publish(self.web / 'releases', current, self.web / 'current')
        snapshot = self.state / 'snapshots' / ('a' * 64)
        def receive(*_):
            snapshot.mkdir()
            app.atomic(snapshot / 'manifest.json', dict(hostname='j2-svntp1',
                       boot_id='source-boot', captured_epoch=time.time()))
            return snapshot
        actual_controlled, original_listdir = app.controlled, os.listdir
        changes = 0
        def churn(fd):
            nonlocal changes
            names = original_listdir(fd)
            out = self.state / 'work/render.stdout'
            if (out.exists() and out.stat().st_size and
                    os.readlink(f'/proc/self/fd/{fd}') == str(self.state)):
                changes += 1
                (self.state / f'churn-{changes}').write_text('measurement changed')
            return names
        def workload(argv, output, error, timeout, check, active_check=None):
            if 'render' not in argv:
                output.write_text('archive');error.write_text('');check();return
            actual_controlled([sys.executable, '-c',
                               "import time;print('partial renderer output',flush=True);time.sleep(30)"],
                              output, error, 3, check, active_check)
        floors = dict(memory_available_bytes=8*1024**3,
                      filesystems={'test': {'available_bytes':100*1024**3,'free_inode_fraction':.9}})
        with patch.object(app.resource_admission,'admit'), patch.object(app,'reserves',return_value=floors), \
                patch.object(app.pipeline,'receive',side_effect=receive), \
                patch.object(app,'controlled',side_effect=workload), \
                patch.object(app.os,'listdir',side_effect=churn):
            with self.assertRaises(app.AccountingChanged):app.run(self.config)
        self.assertEqual((self.web/'current').resolve(),current)
        result=app.read(next((self.state/'summaries').iterdir()))
        self.assertFalse(result['success'])
        self.assertFalse(result['accounting']['complete'])
        self.assertTrue(result['cleanup_ok'])
        self.assertEqual(result['accounting_rescans'],3)
        self.assertIn('partial renderer output',result['diagnostics']['render.stdout'])
        self.assertLess(result['commands']['render.stdout.command.json']['returncode'],0)

    def test_failure_summaries_prioritize_latest_failure(self):
        root = self.state / 'summaries'
        for i, success in enumerate((True, False, False)):
            app.atomic(root / f'{i}.json', dict(success=success, finished_epoch=0))
        app.summaries(root, time.time())
        self.assertEqual([p.name for p in root.iterdir()], ['2.json'])

    def test_monitoring_status_excludes_private_command_output(self):
        target = self.root / 'status/status.json'
        app.write_status(target, dict(schema=1, success=False, cleanup_ok=True, phase='render',
                         error='raw input line', diagnostics={'stderr': 'private statistics'},
                         commands={'argv': 'private path'}, last_success_epoch=None))
        public = target.read_text()
        self.assertNotIn('raw input', public)
        self.assertNotIn('private', public.replace('private summary', ''))
        self.assertNotIn('diagnostics', public)

    def test_spool_reserve_rejection_preserves_current(self):
        destination = self.root / 'spool'
        destination.mkdir()
        (destination / 'current.tar').write_bytes(b'last-good')
        empty = type('FS', (), dict(f_bavail=0, f_frsize=1, f_files=100, f_favail=90))()
        with patch.object(spool.os, 'statvfs', return_value=empty), \
                patch.object(spool.pipeline, 'snapshot') as capture:
            with self.assertRaisesRegex(ValueError, 'reserve'):
                spool.run(self.root, destination)
            capture.assert_not_called()
        self.assertEqual((destination / 'current.tar').read_bytes(), b'last-good')

    def test_spool_removes_abandoned_copy_under_writer_lock(self):
        destination = self.root / 'spool'
        destination.mkdir()
        (destination / 'current.tar').write_bytes(b'old')
        (destination / '.snapshot-interrupted').write_bytes(b'partial')
        space = type('FS', (), dict(f_bavail=100*1024**3, f_frsize=1, f_files=100, f_favail=90))()
        with patch.object(spool.os, 'statvfs', return_value=space), \
                patch.object(spool.pipeline, 'snapshot', side_effect=lambda source, output: output.write(b'new')):
            spool.run(self.root, destination)
        self.assertEqual((destination / 'current.tar').read_bytes(), b'new')
        self.assertFalse((destination / '.snapshot-interrupted').exists())

    def test_schema_has_no_expiry_or_historical_receipt(self):
        path = self.root / 'config.json'
        path.write_text(json.dumps(self.config))
        self.assertEqual(app.load_config(path)['node'], 'j2-svntp1')
        self.config['node_boot_id'] = 'historical'
        path.write_text(json.dumps(self.config))
        with self.assertRaises(ValueError):
            app.load_config(path)

    def test_admission_rejects_before_command_and_retains_failure(self):
        with patch.object(app.resource_admission, 'admit', side_effect=ValueError('memory unavailable')), \
                patch.object(app, 'controlled') as command:
            with self.assertRaisesRegex(ValueError, 'memory unavailable'):
                app.run(self.config)
        command.assert_not_called()
        status = app.read(self.config['status'])
        self.assertFalse(status['success'])
        self.assertTrue(status['cleanup_ok'])
        self.assertEqual(status['phase'], 'admission')
        self.assertIn('finished_epoch', status)

    def test_failed_render_preserves_last_good(self):
        current = self.generation(1)
        app.pipeline.publish(self.web / 'releases', current, self.web / 'current')
        with patch.object(app.resource_admission, 'admit', side_effect=ValueError('native guard failed')):
            with self.assertRaises(ValueError):
                app.run(self.config)
        self.assertEqual((self.web / 'current').resolve(), current)
        self.assertTrue(current.exists())

    def test_success_then_workload_failure_keeps_published_generation(self):
        current = self.generation(1)
        app.pipeline.publish(self.web / 'releases', current, self.web / 'current')
        captured = self.state / 'snapshots' / ('a' * 64)
        def receive(*_):
            captured.mkdir()
            app.atomic(captured / 'manifest.json', dict(hostname='j2-svntp1',
                       boot_id='source-current-boot', captured_epoch=time.time()))
            return captured
        def workload(argv, output, error, timeout, check, active_check=None):
            error.write_text('')
            output.write_text('input')
            check()
            if 'render' in argv:
                target = self.generation(2)
                app.atomic(target / 'status.json', dict(snapshot_sha256='a' * 64,
                           latest_input_epoch=time.time()))
                output.write_text(str(target) + '\n')
        # Only platform availability and the renderer are substitutes; publication,
        # rotation, cleanup and status use their actual repository implementations.
        floors = dict(memory_available_bytes=8*1024**3, filesystems={'test': {'available_bytes': 100*1024**3, 'free_inode_fraction': .9}})
        with patch.object(app.resource_admission, 'admit'), \
                patch.object(app, 'reserves', return_value=floors), \
                patch.object(app.pipeline, 'receive', side_effect=receive), \
                patch.object(app, 'controlled', side_effect=workload), \
                patch.object(app, 'resources', return_value=dict(memory_peak_bytes=1024, cpu_usage_usec=1)):
            app.run(self.config)
        result = app.read(self.config['status'])
        self.assertTrue(result['success'])
        self.assertTrue(result['cleanup_ok'])
        self.assertEqual((self.web / 'current').resolve().name, '2')
        self.assertTrue(current.exists())
        with patch.object(app.resource_admission, 'admit', side_effect=ValueError('native failure')):
            with self.assertRaises(ValueError):
                app.run(self.config)
        self.assertEqual((self.web / 'current').resolve().name, '2')
        self.assertEqual(app.read(self.config['status'])['last_success_epoch'], result['last_success_epoch'])

    def test_changed_boot_stops_before_publication(self):
        floors = dict(memory_available_bytes=8*1024**3, filesystems={'test': {'available_bytes': 100*1024**3, 'free_inode_fraction': .9}})
        def workload(argv, output, error, timeout, check, active_check=None):
            output.write_text('')
            error.write_text('')
            check()
        with patch.object(app, 'boot', side_effect=['admitted', 'changed']), \
                patch.object(app.resource_admission, 'admit'), \
                patch.object(app, 'reserves', return_value=floors), \
                patch.object(app, 'controlled', side_effect=workload):
            with self.assertRaisesRegex(ValueError, 'boot changed'):
                app.run(self.config)
        self.assertFalse((self.web / 'current').exists())
        summary = app.read(next((self.state / 'summaries').iterdir()))
        self.assertIn('boot changed', summary['error'])
        self.assertNotIn('commands', app.read(self.config['status']))

    def test_overlap_is_recorded_without_starting_work(self):
        import fcntl
        with (self.state / 'job.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with patch.object(app.resource_admission, 'admit') as admit:
                with self.assertRaises(BlockingIOError):
                    app.run(self.config)
                admit.assert_not_called()
        self.assertEqual(app.read(self.root / 'status/overlap.json')['error'], 'overlapping job')

    def test_fresh_boot_is_captured_for_each_invocation(self):
        for identity in ('boot-one', 'boot-two'):
            with patch.object(app, 'boot', return_value=identity), \
                    patch.object(app.resource_admission, 'admit', side_effect=ValueError('stop before work')):
                with self.assertRaises(ValueError):
                    app.run(self.config)
            latest = max((self.state / 'summaries').iterdir(), key=lambda p: int(p.stem))
            self.assertEqual(app.read(latest)['boot_id'], identity)


if __name__ == '__main__':
    unittest.main()
