#!/usr/bin/python3
"""Measurement boundaries and cleanup; no native hardware acceptance claimed."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import select
import sys
import tempfile
import unittest
from unittest.mock import patch


path = Path(__file__).resolve().parents[1] / 'scripts' / 'observe-clockmaker-pair.py'
spec = importlib.util.spec_from_file_location('pair_observer', path)
observer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(observer)


class PairTests(unittest.TestCase):
    def test_cli_dispatch_and_missing_output(self):
        argv = ['observe-pairing', '--input', '/release.json', '--sha256', 'a' * 64,
                '--output', '/new-observation']
        with patch.object(observer.c, 'observe_pairing', return_value={'observed': False}) as call:
            with contextlib.redirect_stdout(io.StringIO()) as output:
                observer.c.main(argv)
            self.assertFalse(json.loads(output.getvalue())['observed'])
            call.assert_called_once_with(Path('/release.json'), 'a' * 64, Path('/new-observation'))
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            observer.c.parse_arguments(argv[:-2])

    def test_duration_and_release_admission_precede_launch(self):
        with patch.object(observer.subprocess, 'Popen') as launch:
            with self.assertRaisesRegex(ValueError, 'duration'):
                observer.observe(Path('/release'), 'a' * 64, Path('/out'), 1801)
            with patch.object(observer.os, 'geteuid', return_value=0), \
                    patch.object(observer.s, 'protected'), \
                    patch.object(observer.c, 'read_release', side_effect=ValueError('bad digest')):
                with self.assertRaisesRegex(ValueError, 'bad digest'):
                    observer.observe(Path('/release'), 'a' * 64, Path('/out'), 90)
            launch.assert_not_called()

    def test_partial_lines_and_output_bound(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'stream'
            source.write_bytes(b'complete\npartial')
            self.assertEqual(observer.complete_lines(source), 'complete\n')
            with patch.object(observer, 'LIMIT', 4), self.assertRaisesRegex(ValueError, 'bound'):
                observer.complete_lines(source)

    def test_reaps_real_children_including_term_resistant_child(self):
        resistant = subprocess.Popen([sys.executable, '-c',
                'import signal,time; signal.signal(signal.SIGTERM, signal.SIG_IGN); '
                'print("ready",flush=True); time.sleep(60)'], stdout=subprocess.PIPE)
        ordinary = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])
        try:
            self.assertTrue(select.select([resistant.stdout], [], [], 3)[0])
            self.assertEqual(resistant.stdout.readline(), b'ready\n')
            real_wait = resistant.wait
            with patch.object(resistant, 'wait', side_effect=lambda timeout: real_wait(timeout=min(timeout, 0.2))):
                observer.reap([ordinary, resistant])
            self.assertIsNotNone(ordinary.poll())
            self.assertIsNotNone(resistant.poll())
        finally:
            for child in (ordinary, resistant):
                if child.poll() is None:
                    child.kill()
                child.wait(timeout=5)
            resistant.stdout.close()

    def test_launch_failure_retains_result_and_partial_streams(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'observation'
            def save(path, value):
                path.write_text(json.dumps(value))
            with patch.object(observer.os, 'geteuid', return_value=0), \
                    patch.object(observer.s, 'protected'), \
                    patch.object(observer.s, 'save', side_effect=save), \
                    patch.object(observer.s, 'installed'), \
                    patch.object(observer.s, 'hardware'), \
                    patch.object(observer.c, 'read_release', return_value={}), \
                    patch.object(observer.c, 'require_no_package_applications'), \
                    patch.object(observer.c, 'require_stopped_daemons'), \
                    patch.object(observer.socket, 'socket'), \
                    patch.object(observer.subprocess, 'Popen', side_effect=OSError('launch denied')):
                with self.assertRaisesRegex(OSError, 'launch denied'):
                    observer.observe(Path('/release'), 'a' * 64, output, 90)
            result = json.loads((output / 'result.json').read_text())
            self.assertFalse(result['observed'])
            self.assertTrue(result['cleanup_complete'])
            self.assertEqual(result['error'], 'launch denied')
            self.assertEqual(result['commands'][0]['name'], 'gpsd')
            self.assertTrue((output / 'gpsd.stdout').is_file())
            self.assertTrue((output / 'gpsd.stderr').is_file())

    def test_existing_pairing_validator_does_not_accept_missing_evidence(self):
        result = observer.pairing.pairing_evidence('', '')
        self.assertFalse(result['observed'])
        self.assertIn('WATCH', result['reason'].upper())


if __name__ == '__main__':
    unittest.main()
