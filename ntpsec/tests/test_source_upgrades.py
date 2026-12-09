#!/usr/bin/python3
"""Regression tests for fleet release decisions and upgrade recovery boundaries."""
import hashlib
import importlib.util
import io
import json
import runpy
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch, Mock

BASE = Path(__file__).resolve().parents[1] / 'operations/source-upgrade'


def module(name):
    spec = importlib.util.spec_from_file_location(name, BASE / (name + '.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


r = module('release_check')
n = module('native')


class ReleaseDecisions(unittest.TestCase):
    def test_versions(self):
        index = b'<a href="gpsd-3.9.tar.gz"><a href="gpsd-3.28.tar.gz"><a href="gpsd-4.0rc1.tar.gz">'
        from contextlib import nullcontext
        connection = Mock()
        connection.makefile.return_value = io.BytesIO(b'{"class":"VERSION","release":"3.27.5"}\n')
        with patch.object(r, 'fetch', return_value=index), patch.object(
                r.socket, 'create_connection', return_value=nullcontext(connection)):
            self.assertEqual(r.application('gpsd')[0:2], ('3.27.5', '3.28'))
        with patch.object(r, 'fetch', return_value=b'<a href="login">'), patch.object(
                r.subprocess, 'check_output', return_value='ntpd ntpsec-1.2.5'):
            with self.assertRaisesRegex(ValueError, 'no stable'):
                r.application('ntpsec')

    def test_partial_discovery_retry_and_dedup(self):
        def app(name):
            if name == 'gpsd':
                raise ValueError('offline')
            return '1.2.5', '1.2.6', 'upstream', True

        with tempfile.TemporaryDirectory() as directory, patch.object(r, 'application', side_effect=app), patch.object(
                r, 'helper', return_value=('legacy', '', '', False)), patch.object(r, 'send') as send:
            path = Path(directory) / 'state.json'
            with self.assertRaisesRegex(ValueError, 'offline'):
                r.check('host', True, state_path=path)
            self.assertFalse(path.exists())
            send.side_effect = OSError('delivery failed')
            with self.assertRaises(OSError):
                r.check('host', state_path=path)
            self.assertFalse(path.exists())
            send.side_effect = None
            for _ in range(2):
                with self.assertRaisesRegex(ValueError, 'offline'):
                    r.check('host', state_path=path)
            self.assertEqual(send.call_count, 2)
            self.assertIn('ntp-fleet-upgrade host --preview', send.call_args.args[1])

    def test_current_and_changed_helper_source(self):
        with tempfile.TemporaryDirectory() as directory:
            binary = Path(directory)/'native'
            binary.write_bytes(b'accepted binary')
            manifest = binary.with_suffix('.json')
            source = hashlib.sha256(b'source').hexdigest()
            manifest.write_text(json.dumps({'hostname': 'host', 'helpers': {'shm-access.c': source},
                'files': {str(binary).lstrip('/'): {'sha256': n.sha(binary)}}}))
            commit = json.dumps({'sha': 'b'*40}).encode()
            with patch.object(r, 'MANIFEST', manifest), patch.object(r, 'NATIVE', binary):
                for data, changed in [(b'source', False), (b'new', True)]:
                    with patch.object(r, 'fetch', side_effect=[commit, data]):
                        self.assertEqual(r.helper('host')[-1], changed)

    def test_helper_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            binary = Path(directory) / 'native'
            binary.write_text('changed')
            manifest = binary.with_suffix('.json')
            manifest.write_text(json.dumps({'hostname': 'host', 'helpers': {'shm-access.c': 'source'},
                                            'files': {str(binary).lstrip('/'): {'sha256': 'accepted'}}}))
            with patch.object(r, 'MANIFEST', manifest), patch.object(r, 'NATIVE', binary):
                with self.assertRaisesRegex(ValueError, 'integrity'):
                    r.helper('host')


class SourceUpgrade(unittest.TestCase):
    def test_workstation_cancellation(self):
        program = runpy.run_path(str(BASE / 'ntp-fleet-upgrade'))['main']
        revision = 'b'*40
        op = {'hostname': 'j2-svntp', 'previous': 'c'*64, 'candidate': 'd'*64, 'revision': revision,
              'operator_sha256': n.sha(BASE/'native.py')}
        worker = Mock(return_value=json.dumps(op))
        with patch.dict(program.__globals__, clients=Mock(), worker=worker), patch.object(
                sys, 'argv', ['ntp-fleet-upgrade', 'j2-svntp']), patch.object(
                n.subprocess, 'check_output', return_value=revision), patch.object(sys.stdin, 'isatty', return_value=False):
            with self.assertRaisesRegex(SystemExit, 'Cancelled'):
                program()
        worker.assert_called_once_with('j2-svntp', 'preview')

    def test_wrong_approval_before_stop(self):
        with patch.object(n, 'facts', return_value={}), patch.object(n, 'run') as run:
            with self.assertRaisesRegex(ValueError, 'changed'):
                n.apply('host', Path('/candidate'), 'old-preview')
            run.assert_not_called()

    def test_failure_before_install_restores_predecessor(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            active = base / 'active'
            active.mkdir()
            previous = base / 'accepted.json'
            previous.write_text('old')
            op = {'candidate': 'a'*64, 'previous': n.sha(previous), 'boot': n.BOOT.read_text().strip()}
            (active / 'operation.json').write_text(json.dumps(op))
            with patch.object(n, 'ACTIVE', active), patch.object(n, 'ACCEPTED', previous), patch.object(
                    n, 'load') as load, patch.object(n, 'finish') as finish, patch.object(n, 'run') as run:
                with self.assertRaisesRegex(ValueError, 'unrelated'):
                    n.recovery('b'*64)
                run.assert_not_called()
                n.recovery(op['candidate'])
                load.return_value.inspect_installed.assert_called_once_with(previous, op['previous'])
                run.assert_called_with('systemctl', 'start', n.UNIT)
                finish.assert_called_once_with('restored', op)

    def test_protected_handoff_checks_payload(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            payload = b'package'
            filename = 'usr/local/bin/example'
            manifest = json.dumps({'schema': 1, 'files': {filename: {'type': 'file', 'mode': 0o755,
                                  'sha256': hashlib.sha256(payload).hexdigest()}}}).encode()
            def archive(data):
                stream = io.BytesIO()
                with tarfile.open(fileobj=stream, mode='w') as tar:
                    for name, content in [('release.json', manifest), ('stage/'+filename, data)]:
                        info = tarfile.TarInfo(name)
                        info.size = len(content)
                        tar.addfile(info, io.BytesIO(content))
                stream.seek(0)
                return Mock(buffer=stream)
            digest = hashlib.sha256(manifest).hexdigest()
            with patch.object(n, 'BASE', base), patch.object(n, 'ACTIVE', base/'active'), patch.object(n, 'facts'):
                with patch.object(sys, 'stdin', archive(b'wrong')), self.assertRaisesRegex(ValueError, 'mismatch'):
                    n.stage('host', digest)
                self.assertFalse((base/'candidate').exists())
                with patch.object(sys, 'stdin', archive(payload)):
                    n.stage('host', digest)
                self.assertEqual((base/'candidate/stage'/filename).read_bytes(), payload)


if __name__ == '__main__':
    unittest.main()
