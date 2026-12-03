#!/usr/bin/python3
"""Local inspection contracts; no host-capacity or live readiness claims."""
import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'

def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / name)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

R = load('inspect-ntpviz-readiness.py')
H = load('run-production-inspection.py')

class Readiness(unittest.TestCase):
    def spec(self):
        return dict(hostname='test-host', commands={'version': ['/absent/tool']},
                    allowed_status={'version': [0, 1]}, files=[], metadata=[], directories=[])

    def capture(self, spec, boots, result, host='test-host'):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), patch.object(R, 'boot', side_effect=boots), \
             patch.object(R.socket, 'gethostname', return_value=host), \
             patch.object(R.os, 'geteuid', return_value=0), \
             patch.object(H, 'bounded', return_value=result) as command:
            R.collect(spec, H)
        return [json.loads(x) for x in out.getvalue().splitlines()], command.call_count

    def test_optional_absence_and_new_admission_boot(self):
        rows, calls = self.capture(self.spec(), ['new-boot', 'new-boot'], {'returncode': 1})
        self.assertEqual(calls, 1)
        self.assertTrue(rows[-1]['value']['capture_complete'])
        self.assertFalse(rows[-1]['value']['dashboard_accepted'])

    def test_boot_change_and_command_failure_retain_observation(self):
        for boots, result in [(['a','b'], {'returncode': 0}),
                              (['a','a'], {'returncode': None, 'error': 'timeout'})]:
            with self.subTest(boots=boots, result=result):
                rows, _ = self.capture(self.spec(), boots, result)
                self.assertEqual(rows[1]['record'], 'command:version')
                self.assertFalse(rows[-1]['value']['capture_complete'])

    def test_pinned_file_exports_only_exact_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'munin.conf'
            source.write_bytes(b'[master]\n')
            name = str(source)
            spec = dict(self.spec(), files=[name], export_sha256={name: H.sha(source.read_bytes())})
            for changed in (False, True):
                if changed:
                    source.write_bytes(b'[other]\n')
                rows, _ = self.capture(spec, ['current', 'current'], {'returncode': 0})
                record = next(r['value'] for r in rows if r['record'] == 'file:' + name)
                self.assertEqual('base64' in record, not changed)
                self.assertEqual(rows[-1]['value']['capture_complete'], not changed)

    def test_wrong_host_never_runs_commands(self):
        rows, calls = self.capture(self.spec(), ['a'], {}, host='wrong')
        self.assertEqual(calls, 0)
        self.assertFalse(rows[-1]['value']['capture_complete'])

    def test_seal_drift_and_payload_compilation(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            for name, raw in {'runner.py': (SCRIPTS/'inspect-ntpviz-readiness.py').read_bytes(),
                              'helper.py': (SCRIPTS/'run-production-inspection.py').read_bytes(),
                              'spec.json': json.dumps({'node': self.spec()}).encode()}.items():
                (p/name).write_bytes(raw)
            files={x.name: {'sha256': H.sha(x.read_bytes()), 'bytes': x.stat().st_size} for x in p.iterdir()}
            raw=H.encoded({'execution_ready': True, 'files': files})
            (p/'manifest.json').write_bytes(raw)
            spec=R.check(p,H.sha(raw),'node')
            compile(R.payload(p,spec), '<sealed-payload>', 'exec')
            (p/'spec.json').write_text('{}')
            with self.assertRaisesRegex(ValueError,'sealed member drift'):
                R.check(p,H.sha(raw),'node')

    def test_consumed_role_stops_before_ssh(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder); key=p/'key';key.write_text('fixture');key.chmod(0o600)
            spec=self.spec();spec.update(controller_hostname='test-host', target='user@host',
                  host_key_alias='host', transport={'identity_file':str(key),
                  'identity_fingerprint':'SHA256:test','ssh_options':[]})
            (p/'node-execution.json').write_text('{}')
            with patch.object(R,'check',return_value=spec), \
                 patch.object(R.socket,'gethostname',return_value='test-host'), \
                 patch.object(R.subprocess,'check_output',return_value=b'256 SHA256:test label'), \
                 patch.object(R,'load',return_value=H), patch.object(R,'payload',return_value=b'payload'), \
                 patch.object(H,'bounded') as command:
                with self.assertRaises(FileExistsError): R.execute(p,'digest','node')
                command.assert_not_called()

if __name__ == '__main__':
    unittest.main()
