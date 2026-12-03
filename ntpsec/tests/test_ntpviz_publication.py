#!/usr/bin/python3
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import unittest

SOURCE=Path(__file__).resolve().parents[1]/'ntpviz/publication.py'
spec=importlib.util.spec_from_file_location('publication',SOURCE)
pub=importlib.util.module_from_spec(spec);spec.loader.exec_module(pub)

class Publication(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);(self.root/'etc').mkdir()
        self.target=self.root/'etc/ntpviz.json';self.record=self.root/'record'
    def test_existing_roundtrip_and_drift_refusal(self):
        self.target.write_bytes(b'before');self.target.chmod(0o640)
        pub.publish(self.root,'/etc/ntpviz.json',b'after',pub.digest(b'before'),self.record)
        self.target.write_bytes(b'foreign')
        with self.assertRaises(ValueError):pub.restore(self.root,self.record)
        self.target.write_bytes(b'after')
        self.assertEqual(pub.restore(self.root,self.record),'restored')
        self.assertEqual(self.target.read_bytes(),b'before')
        self.assertEqual(self.target.stat().st_mode & 0o777,0o640)
    def test_absent_removal_and_one_use(self):
        pub.publish(self.root,'/etc/ntpviz.json',b'new','absent',self.record)
        with self.assertRaises(FileExistsError):
            pub.publish(self.root,'/etc/ntpviz.json',b'new',pub.digest(b'new'),self.record)
        pub.restore(self.root,self.record);self.assertFalse(self.target.exists())
        self.assertEqual(pub.restore(self.root,self.record),'already-before')
    def test_rejects_links_and_wrong_scope(self):
        self.target.symlink_to('/etc/passwd')
        with self.assertRaises(OSError):pub.publish(self.root,'/etc/ntpviz.json',b'x','absent',self.record)
        with self.assertRaises(ValueError):pub.publish(self.root,'/etc/shadow',b'x','absent',self.record)

    def test_maintenance_scope_requires_exact_source_target_and_mode(self):
        target = '/etc/cron.d/needrestart_check'
        path = self.root / target[1:]
        path.parent.mkdir()
        source = self.root / 'candidate'
        source.write_bytes(b'new')
        base = [sys.executable, '-I', '-B', str(SOURCE), 'publish', '--root', str(self.root),
                '--target', target, '--source', str(source), '--expected', 'absent',
                '--record', str(self.record)]
        def run(extra):
            return subprocess.run(base + extra, capture_output=True).returncode
        self.assertNotEqual(run([]), 0)
        self.assertNotEqual(run(['--scope', 'maintenance', '--source-sha256', 'wrong']), 0)
        valid = ['--scope', 'maintenance', '--source-sha256', pub.digest(b'new')]
        self.assertNotEqual(run(valid + ['--mode', '0755']), 0)
        self.assertFalse(self.record.exists())
        self.assertEqual(run(valid), 0)
        with self.assertRaises(ValueError):
            pub.restore(self.root, self.record)
        self.assertEqual(pub.restore(self.root, self.record, 'maintenance'), 'restored')
        self.assertFalse(path.exists())

    def sequence_inputs(self):
        stage = self.root/'stage'
        source = stage/'inputs/homelab-ntp/ntpsec/ntpviz/publication.py'
        source.parent.mkdir(parents=True)
        source.write_bytes(SOURCE.read_bytes())
        (stage/'candidate').write_bytes(b'candidate')
        rows = [dict(host='master', source='candidate', target=target,
                     mode='0o644', expected='absent', sha256=pub.digest(b'candidate'))
                for target in ['/etc/ntpviz.json', '/etc/ntpviz-known-hosts']]
        (stage/'publication-manifest.json').write_text(json.dumps(rows))
        block = (SOURCE.parent/'permanent/EXECUTION.md').read_text().split(
            '<!-- publication-sequence:start -->')[1].split('<!-- publication-sequence:end -->')[0]
        code = re.search(r'```python\n(.*?)```', block, re.S).group(1)
        return stage, code

    def sequence(self, stage, code, action):
        return subprocess.run([sys.executable, '-I', '-B', '-', action,
                               str(self.root), str(stage), 'master'],
                              input=code, capture_output=True, text=True)

    def test_replacement_include_preserves_main_proof_and_rejects_live_drift(self):
        stage, code = self.sequence_inputs()
        manifest = stage/'publication-manifest.json'
        row = json.loads(manifest.read_text())[0]
        row['target'] = pub.REPLACEMENT_INCLUDE
        manifest.write_text(json.dumps([row]))
        target = self.root / row['target'][1:]
        target.parent.mkdir(parents=True)
        main = target.parent.parent/'munin.conf'
        main.write_text('includedir /etc/munin/munin-conf.d\n')
        proof = self.root/'protected-main'
        os.link(main, proof)
        (stage/'munin-include-baseline.json').write_text(json.dumps(
            pub.replacement_includes(self.root)))
        drift = target.parent/'unexpected'
        drift.write_text('[another-node]\n')
        self.assertNotEqual(self.sequence(stage, code, 'publish').returncode, 0)
        self.assertFalse((stage/'publication').exists())
        drift.unlink()
        for action in ('check', 'publish', 'restore'):
            result = self.sequence(stage, code, action)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(target.exists())
        self.assertTrue(main.samefile(proof))
        self.assertEqual(main.stat().st_nlink, 2)

    def test_exact_sequence_claim_publication_and_restoration(self):
        stage, code = self.sequence_inputs()
        # Actual V4 defect: direct first-file publication lacks the record parent.
        with self.assertRaises(FileNotFoundError):
            pub.publish(self.root, '/etc/ntpviz.json', b'candidate', 'absent',
                        stage/'publication/0')
        self.assertFalse(self.target.exists())
        result = self.sequence(stage, code, 'check')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((stage/'publication').exists())
        result = self.sequence(stage, code, 'publish')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((stage/'publication').stat().st_mode & 0o777, 0o700)
        for name in ('ntpviz.json', 'ntpviz-known-hosts'):
            self.assertEqual((self.root/'etc'/name).read_bytes(), b'candidate')
        self.assertNotEqual(self.sequence(stage, code, 'publish').returncode, 0)
        result = self.sequence(stage, code, 'restore')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.target.exists())
        self.assertFalse((self.root/'etc/ntpviz-known-hosts').exists())
        self.assertTrue((stage/'publication/0/record.json').exists())

    def test_exact_sequence_retains_partial_claim_and_refuses_drift(self):
        stage, code = self.sequence_inputs()
        (stage/'candidate').write_bytes(b'changed')
        result = self.sequence(stage, code, 'publish')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('expected_source', result.stdout)
        self.assertFalse((stage/'publication').exists())
        (stage/'candidate').write_bytes(b'candidate')
        (stage/'publication').mkdir(mode=0o700)
        pub.publish(self.root, '/etc/ntpviz.json', b'candidate', 'absent', stage/'publication/0')
        # Interruption after row zero: no adoption or second-row mutation.
        self.assertNotEqual(self.sequence(stage, code, 'publish').returncode, 0)
        self.assertFalse((self.root/'etc/ntpviz-known-hosts').exists())
        self.target.write_bytes(b'foreign')
        self.assertNotEqual(self.sequence(stage, code, 'restore').returncode, 0)
        self.assertEqual(self.target.read_bytes(), b'foreign')
        self.assertTrue((stage/'publication/0/record.json').exists())
        self.target.write_bytes(b'candidate')
        result = self.sequence(stage, code, 'restore')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.target.exists())

    @unittest.skipUnless(os.geteuid() == 0, 'run in a disposable root user namespace')
    def test_root_owned_release_access(self):
        # Permissions only: no native ARM execution or capacity claim.
        self.root.chmod(0o755)
        source = self.root/'build-release'
        source.mkdir(mode=0o700)
        archive = os.environ.get('NTPVIZ_RELEASE_ARCHIVE')
        if archive:
            with tarfile.open(archive) as retained:
                for member in retained:
                    path = Path(member.name)
                    if not path.parts or path.parts[0] != 'build-release':
                        continue
                    self.assertNotIn('..', path.parts)
                    self.assertTrue(member.isdir() or member.isfile())
                    target = self.root/path
                    if member.isdir():
                        target.mkdir(parents=True, exist_ok=True)
                    else:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_bytes(retained.extractfile(member).read())
                    target.chmod(member.mode & 0o777)
        else:
            (source/'launcher.py').write_text('pass\n')
            (source/'python').mkdir()
            (source/'python/native.so').write_bytes(b'permission-only input')
        self.assertEqual(stat.S_IMODE(source.stat().st_mode), 0o700)
        expected = {str(f.relative_to(source)): pub.digest(f.read_bytes())
                    for f in source.rglob('*') if f.is_file()}
        old = self.root/'old-release'
        shutil.copytree(source, old)
        probe = '''import os, pathlib, sys
os.setgroups([])
os.setgid(65534)
os.setuid(65534)
p = pathlib.Path(sys.argv[1])
(p/'launcher.py').read_bytes()
if len(sys.argv) > 2:
    for name in sys.argv[2:]:
        f = p/name
        f.read_bytes()
        try: fd = os.open(f, os.O_WRONLY)
        except PermissionError: pass
        else: os.close(fd); raise AssertionError('writable release file')
    for d in [p, *(f for f in p.rglob('*') if f.is_dir())]:
        try: (d/'forbidden').mkdir()
        except PermissionError: pass
        else: raise AssertionError('writable release directory')
'''
        failed = subprocess.run([sys.executable, '-I', '-B', '-c', probe, str(old)],
                                capture_output=True)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn(b'PermissionError', failed.stderr)
        runbook = SOURCE.parent/'permanent/EXECUTION.md'
        block = runbook.read_text().split('<!-- release-permissions:start -->')[1]
        command = re.search(r'```sh\n(.*?)```', block, re.S).group(1)
        destination = self.root/'release'
        command = command.replace('/var/lib/ntpviz/build-release', str(source))
        command = command.replace('/opt/ntpviz/release', str(destination))
        subprocess.run(['bash', '-c', command], check=True, capture_output=True)
        for f in [destination, *destination.rglob('*')]:
            self.assertEqual((f.stat().st_uid, f.stat().st_gid), (0, 0))
            self.assertEqual(stat.S_IMODE(f.stat().st_mode), 0o755 if f.is_dir() else 0o644)
        self.assertEqual(expected, {str(f.relative_to(destination)): pub.digest(f.read_bytes())
                                   for f in destination.rglob('*') if f.is_file()})
        subprocess.run([sys.executable, '-I', '-B', '-c', probe, str(destination), *expected],
                       check=True, capture_output=True)

if __name__=='__main__':unittest.main()
