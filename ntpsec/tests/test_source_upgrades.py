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
    def test_sender(self):
        import base64
        import os
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, CREDENTIALS_DIRECTORY=tmp), \
                patch.object(r.socket, 'gethostname', return_value='j2-svntp1') as host, \
                patch.object(r, 'STATE', Path(tmp) / 'state.json'), patch.object(r, 'HTTPSConnection') as tls:
            password = Path(tmp) / 'apprise-password'
            password.write_bytes(b'x' * 24)
            password.chmod(0o644)
            with self.assertRaises(ValueError):
                r.authorization()
            password.chmod(0o600)
            for name, suffix in [('j2-svntp', '50'), ('j2-svntp1', '51')]:
                host.return_value = name
                self.assertEqual(base64.b64decode(r.authorization()[6:]), b'ntp-release-' + suffix.encode() + b':' + b'x' * 24)
            conn = tls.return_value
            conn.getresponse.return_value.status = 302
            with self.assertRaises(ValueError):
                r.send('test', 'body', 'info')
            with self.assertRaises(FileExistsError):
                r.send('test', 'body', 'info')
            self.assertEqual(conn.request.call_count, 1)
            self.assertEqual(conn.request.call_args.args[:2], ('POST', '/notify/apprise'))
            self.assertEqual(tls.call_args.args, ('apprise.local.theama.co',))
            self.assertTrue(tls.call_args.kwargs['context'].check_hostname)
            host.return_value = 'unknown'
            with self.assertRaises(ValueError):
                r.authorization()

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
              'after': {'ntpsec': '1.2.6', 'gpsd': '3.28'}, 'operator_sha256': n.sha(BASE/'native.py')}
        worker = Mock(return_value=json.dumps(op))
        with patch.dict(program.__globals__, clients=Mock(), worker=worker), patch.object(
                sys, 'argv', ['ntp-fleet-upgrade', 'j2-svntp']), patch.object(
                n.subprocess, 'check_output', return_value=revision), patch.object(sys.stdin, 'isatty', return_value=False):
            with self.assertRaisesRegex(SystemExit, 'Cancelled'):
                program()
        worker.assert_called_once_with('j2-svntp', 'preview')

    def test_operator_reviews_versions_and_worker_receives_full_identity(self):
        program = runpy.run_path(str(BASE / 'ntp-fleet-upgrade'))['main']
        host, peer = 'j2-svntp', 'j2-svntp1'
        op = {'hostname': host, 'previous': 'c'*64, 'candidate': 'd'*64, 'revision': 'b'*40,
              'after': {'ntpsec': '1.2.6', 'gpsd': '3.28'}, 'operator_sha256': n.sha(BASE/'native.py')}
        phrase = f'upgrade {host} ntpsec 1.2.6 gpsd 3.28 redirect on {peer}'
        for reply, failure in ((phrase.replace(peer, host), False), (phrase.replace('3.28', '3.27'), False),
                               (phrase, True), (phrase, False)):
            worker = Mock(side_effect=[json.dumps(op), 'applied', 'terminal'])
            clients = Mock()
            accept = Mock(side_effect=[RuntimeError('failed acceptance'), None] if failure else [None])
            with self.subTest(reply=reply, failure=failure), patch.dict(program.__globals__, worker=worker, clients=clients,
                    accept=accept), patch.object(sys, 'argv', ['ntp-fleet-upgrade', host]), patch.object(
                    n.subprocess, 'check_output', return_value=op['revision']), patch.object(
                    sys.stdin, 'isatty', return_value=True), patch('builtins.input', return_value=reply) as prompt:
                if reply != phrase:
                    with self.assertRaisesRegex(SystemExit, 'Cancelled'):
                        program()
                    worker.assert_called_once_with(host, 'preview')
                    continue
                if failure:
                    with self.assertRaisesRegex(RuntimeError, 'failed acceptance'):
                        program()
                    worker.assert_called_with(host, 'recover', op['candidate'], timeout=360)
                    self.assertEqual(accept.call_count, 2)
                else:
                    program()
                    worker.assert_called_with(host, 'commit', op['candidate'])
                    accept.assert_called_once_with(host, peer, 32)
                prompt.assert_called_once()
                self.assertIn(phrase, prompt.call_args.args[0])
                self.assertNotIn(n.token(op)[:12], prompt.call_args.args[0])
                self.assertEqual(clients.call_count, 2)
                worker.assert_any_call(host, 'apply', n.token(op), timeout=360)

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
