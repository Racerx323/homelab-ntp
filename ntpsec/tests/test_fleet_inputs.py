#!/usr/bin/python3
"""Native-input rendering contracts, independently of installation acceptance."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('fleet_inputs', ROOT / 'scripts/prepare-fleet-inputs.py')
inputs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inputs)


def write(path, value):
    path.write_text(json.dumps(value))
    return hashlib.sha256(path.read_bytes()).hexdigest()


def helper_records():
    names = ('pps-startup.py', 'timeservice.py', 'shm-access.py', 'shm-access.c')
    return {'usr/local/libexec/' + name: {'type': 'file', 'mode': 0o755,
            'sha256': inputs.c.digest((ROOT / 'scripts' / name).read_bytes())} for name in names} | {
        'usr/local/libexec/shm-access-native': {'type': 'file', 'mode': 0o755, 'sha256': 'a' * 64}}


class InputTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.policy = json.loads((ROOT / 'configs/j2-svntp-fleet-policy.json').read_text())
        self.policy['hostname'] = 'qualification-second-host'
        for name in ('recipe', 'ntp_template', 'unit'):
            self.policy[name]['path'] = str((ROOT / 'configs' / self.policy[name]['path']).resolve())
        self.policy_path = self.root / 'policy.json'
        self.policy_sha = write(self.policy_path, self.policy)

    def test_host_records_native_packages_and_python_without_history(self):
        recipe = json.loads((ROOT / 'configs/source-build-recipe.json').read_text())
        required = set(recipe['build_roots']) | {'python3', 'libc6', 'binutils', 'gcc', 'g++', 'make'}
        native = ''.join(name + '\t1.0-test\tii \n' for name in sorted(required)).encode()
        with patch.object(inputs.c, 'target_identity') as identity, \
                patch.object(inputs.subprocess, 'check_output', return_value=native), \
                patch.object(inputs.sysconfig, 'get_path', return_value='/usr/local/lib/python3.13/dist-packages'):
            result = inputs.host_inputs(self.policy_path, self.policy_sha, self.root / 'host')
        host = json.loads(Path(result['path']).read_text())
        identity.assert_called_once_with('qualification-second-host')
        self.assertEqual(set(host['packages']), required)
        self.assertEqual(host['hostname'], 'qualification-second-host')
        self.assertFalse(result['installed'])
        self.assertNotIn('.local-evidence', Path(result['path']).read_text())

    def test_missing_installed_package_stops_before_output(self):
        with patch.object(inputs.c, 'target_identity'), \
                patch.object(inputs.subprocess, 'check_output', return_value=b'python3\t1\tii \n'):
            with self.assertRaisesRegex(ValueError, 'missing'):
                inputs.host_inputs(self.policy_path, self.policy_sha, self.root / 'missing')
        self.assertFalse((self.root / 'missing').exists())

    def service_fixture(self):
        release = self.root / 'release.json'
        release_sha = write(release, {'schema': 1, 'hostname': 'qualification-second-host', 'files': helper_records()})
        paired = {'boot': Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
                  'release_sha256': release_sha, 'observed': True, 'cleanup_complete': True,
                  'error': None, 'credentials': {'uid': [65534]*4, 'gid': [20]*4},
                  'pairing': {'observed': True, 'sources': {
                      'TOFF': {'device': '/dev/serial0', 'unit': 'NTP4', 'matching_samples': 61},
                      'PPS': {'device': '/dev/pps0', 'unit': 'NTP7', 'matching_samples': 60}}}}
        pair = self.root / 'pair.json'
        pair_sha = write(pair, paired)
        leap = self.root / 'leap'
        leap.write_text('#@ 4999999999\n')
        return [release, release_sha, pair, pair_sha, leap, inputs.c.digest(leap.read_bytes())], paired

    def test_mapping_and_credentials_come_from_complete_observation(self):
        args, _ = self.service_fixture()
        output = self.root / 'service'
        with patch.object(inputs.c, 'target_identity'), \
                patch.object(inputs.pwd, 'getpwnam', return_value=SimpleNamespace(pw_uid=123)), \
                patch.object(inputs.grp, 'getgrnam', return_value=SimpleNamespace(gr_gid=124)):
            result = inputs.service_inputs(self.policy_path, self.policy_sha, *args, output)
        config, _ = inputs.c.configuration_inputs(output / 'configuration.json', result['configuration_sha256'])
        service = json.loads((output / 'service.json').read_text())
        self.assertEqual(config['timeservice']['startup_gate']['units'], {'TOFF': 'NTP4', 'PPS': 'NTP7'})
        self.assertEqual(config['timeservice']['pps_startup'], inputs.pps.FLEET_POLICY)
        self.assertEqual(inputs.pps.fleet_sources(config['timeservice'])[:2], (7, 4))
        inputs.pps.bootstrap((output / 'ntp.conf').read_bytes(), Path('/run/test-key'),
                             'refclock shm unit 7 prefer refid PPS flag4 1',
                             inputs.pps.fleet_sources(config['timeservice'])[3])
        self.assertEqual(service['health']['peers'][:2], ['SHM(4)', 'SHM(7)'])
        self.assertEqual(service['health']['credentials']['ntpd'], {'uid': [123]*4, 'gid': [124]*4})
        self.assertEqual(service['health']['credentials']['gpsd']['uid'], [65534]*4)
        self.assertEqual(service['health']['timeout_seconds'], 1800)
        self.assertFalse(result['installed'])

    def test_wrong_boot_or_partial_pairing_cannot_generate_service(self):
        args, paired = self.service_fixture()
        for key, value in (('boot', 'another-boot'), ('cleanup_complete', False), ('observed', False)):
            with self.subTest(key=key):
                changed = copy.deepcopy(paired)
                changed[key] = value
                args[3] = write(args[2], changed)
                with patch.object(inputs.c, 'target_identity'), self.assertRaisesRegex(ValueError, 'same-boot'):
                    inputs.service_inputs(self.policy_path, self.policy_sha, *args, self.root / key)
                self.assertFalse((self.root / key).exists())

    def test_refresh_preserves_installed_inputs_without_native_pairing(self):
        args, _ = self.service_fixture()
        old = self.root / 'old'
        with patch.object(inputs.c, 'target_identity'), \
                patch.object(inputs.pwd, 'getpwnam', return_value=SimpleNamespace(pw_uid=123)), \
                patch.object(inputs.grp, 'getgrnam', return_value=SimpleNamespace(gr_gid=124)):
            inputs.service_inputs(self.policy_path, self.policy_sha, *args, old)
        baseline = json.loads((old / 'configuration.json').read_text())
        baseline['timeservice'].pop('pps_startup')
        baseline['timeservice'].pop('pps_upstreams')
        config_sha = write(old / 'configuration.json', baseline)
        service = json.loads((old / 'service.json').read_text())
        service['configuration']['sha256'] = config_sha
        service_sha = write(old / 'service.json', service)
        release = {'schema': 1, 'hostname': service['hostname'], 'update_kind': 'cli-and-startup',
                   'previous_release_sha256': service['release']['sha256'], 'files': helper_records()}
        new_release = self.root / 'new-release.json'
        release_sha = write(new_release, release)
        output = self.root / 'refreshed'
        with patch.object(inputs.c, 'target_identity', side_effect=AssertionError('no native inspection')):
            result = inputs.refresh_service_inputs(old / 'service.json', service_sha,
                old / 'configuration.json', config_sha, new_release, release_sha, output, args[0])
        refreshed, _ = inputs.c.configuration_inputs(output / 'configuration.json', result['configuration_sha256'])
        self.assertEqual(refreshed['timeservice'].pop('pps_startup'), inputs.pps.FLEET_POLICY)
        self.assertEqual(refreshed['timeservice'].pop('pps_upstreams'), self.policy['upstreams'])
        self.assertEqual(refreshed, baseline)
        current = json.loads((output / 'service.json').read_text())
        self.assertEqual(current['health'], service['health'])
        self.assertEqual(current['client'], service['client'])
        for name in ('ntp.conf', 'timeservice.service', 'leap-seconds.list'):
            self.assertEqual((old / name).read_bytes(), (output / name).read_bytes())
        for field in ('hostname', 'previous_release_sha256'):
            bad = dict(release, **{field: 'wrong'})
            bad_sha = write(new_release, bad)
            rejected = self.root / field
            with self.assertRaisesRegex(ValueError, 'bound installed'):
                inputs.refresh_service_inputs(old / 'service.json', service_sha,
                    old / 'configuration.json', config_sha, new_release, bad_sha, rejected, args[0])
            self.assertFalse(rejected.exists())

        changed = copy.deepcopy(release)
        changed['files']['usr/local/sbin/gpsd'] = {
            'type': 'file', 'mode': 0o755, 'sha256': 'a'*64}
        changed_sha = write(new_release, changed)
        with self.assertRaisesRegex(ValueError, 'receiver/runtime payload'):
            inputs.refresh_service_inputs(old / 'service.json', service_sha,
                old / 'configuration.json', config_sha, new_release, changed_sha,
                self.root / 'runtime-change', args[0])
        self.assertFalse((self.root / 'runtime-change').exists())

    def test_cli_only_refresh_preserves_startup_and_rejects_runtime_change(self):
        args, _ = self.service_fixture()
        old = self.root / 'old'
        with patch.object(inputs.c, 'target_identity'), \
                patch.object(inputs.pwd, 'getpwnam', return_value=SimpleNamespace(pw_uid=123)), \
                patch.object(inputs.grp, 'getgrnam', return_value=SimpleNamespace(gr_gid=124)):
            original = inputs.service_inputs(self.policy_path, self.policy_sha, *args, old)
        release = json.loads(args[0].read_text())
        release.update(update_kind='cli-only', previous_release_sha256=args[1])
        candidate = self.root / 'candidate.json'
        checksum = write(candidate, release)
        output = self.root / 'refresh'
        inputs.refresh_service_inputs(old / 'service.json', original['service_sha256'],
            old / 'configuration.json', original['configuration_sha256'],
            candidate, checksum, output, args[0])
        for name in ('configuration.json', 'ntp.conf', 'timeservice.service', 'leap-seconds.list'):
            self.assertEqual((old / name).read_bytes(), (output / name).read_bytes())
        release['files']['usr/local/libexec/shm-access-native']['sha256'] = 'b' * 64
        checksum = write(candidate, release)
        with self.assertRaisesRegex(ValueError, 'receiver/runtime payload'):
            inputs.refresh_service_inputs(old / 'service.json', original['service_sha256'],
                old / 'configuration.json', original['configuration_sha256'],
                candidate, checksum, self.root / 'rejected', args[0])
        self.assertFalse((self.root / 'rejected').exists())

    def test_both_paths_reject_nonindependent_client_before_output(self):
        args, _ = self.service_fixture()
        old = self.root / 'old'
        with patch.object(inputs.c, 'target_identity'), \
                patch.object(inputs.pwd, 'getpwnam', return_value=SimpleNamespace(pw_uid=123)), \
                patch.object(inputs.grp, 'getgrnam', return_value=SimpleNamespace(gr_gid=124)):
            inputs.service_inputs(self.policy_path, self.policy_sha, *args, old)
            bad_policy = copy.deepcopy(self.policy)
            bad_policy['client']['ipv4'] = bad_policy['ipv4']
            policy_sha = write(self.policy_path, bad_policy)
            with self.assertRaisesRegex(ValueError, 'independent client source'):
                inputs.service_inputs(self.policy_path, policy_sha, *args, self.root / 'bad-fresh')
        self.assertFalse((self.root / 'bad-fresh').exists())
        service = json.loads((old / 'service.json').read_text())
        service['client']['ipv4'] = service['health']['ipv4']
        service_sha = write(old / 'service.json', service)
        release = json.loads(args[0].read_text())
        release.update(update_kind='cli-and-startup', previous_release_sha256=args[1])
        new_release = self.root / 'new-release.json'
        release_sha = write(new_release, release)
        with self.assertRaisesRegex(ValueError, 'independent client source'):
            inputs.refresh_service_inputs(old / 'service.json', service_sha,
                old / 'configuration.json', service['configuration']['sha256'],
                new_release, release_sha, self.root / 'bad-refresh', args[0])
        self.assertFalse((self.root / 'bad-refresh').exists())


if __name__ == '__main__':
    unittest.main()
