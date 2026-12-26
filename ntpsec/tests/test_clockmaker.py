#!/usr/bin/python3
"""Offline source/staging/install rejection, rollback, PPS and pair lifecycle tests."""
import copy
import importlib.util
import io
import json
import os
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
import stat
import subprocess
import tarfile
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch


SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CLOCK = load('clockmaker')
PIN = load('pinup')
SERVICE = load('timeservice')
STARTUP_GATE = {'timeout_seconds':30,'matching_samples_per_source':5,'units':{'TOFF':'NTP0','PPS':'NTP2'}}


def write_json(path, data):
    path.write_text(json.dumps(data))
    return CLOCK.digest(path.read_bytes())


def source_tar(name='waf', link=False, commit='a' * 40):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode='w', format=tarfile.PAX_FORMAT,
                      pax_headers={'comment': commit}) as archive:
        item = tarfile.TarInfo(name)
        if link:
            item.type = tarfile.SYMTYPE
            item.linkname = '/etc/passwd'
            archive.addfile(item)
        else:
            item.size = 1
            archive.addfile(item, io.BytesIO(b'x'))
    return output.getvalue()


class ClockmakerTests(unittest.TestCase):
    def test_standard_os_release_symlink_is_supported_but_other_targets_are_rejected(self):
        with patch.object(CLOCK.Path, 'is_symlink', return_value=True), \
                patch.object(CLOCK.Path, 'resolve', return_value=Path('/usr/lib/os-release')), \
                patch.object(CLOCK, 'regular_bytes', return_value=b'VERSION_ID="13"\n') as read, \
                patch.object(CLOCK.os, 'uname', return_value=SimpleNamespace(nodename='fixture', machine='aarch64')):
            CLOCK.target_identity('fixture')
            read.assert_called_once_with(Path('/usr/lib/os-release'))
        with patch.object(CLOCK.Path, 'is_symlink', return_value=True), \
                patch.object(CLOCK.Path, 'resolve', return_value=Path('/tmp/untrusted-release')):
            with self.assertRaises(ValueError):
                CLOCK.target_identity('fixture')

    def test_all_retained_flags_dispatch_to_the_correct_operation(self):
        operations = {'refresh-cli': 'refresh_cli', 'build': 'build', 'update': 'build', 'configure': 'configure',
                      'inspect': 'inspect_installed', 'install': 'install', 'rollback': 'rollback'}
        for mode, operation in operations.items():
            aliases = [mode, '--' + mode, '-' + mode]
            if mode == 'configure':
                aliases += ['--config', '-config']
            for alias in aliases:
                with self.subTest(flag=alias):
                    argv = [alias, '--input', 'input.json', '--sha256', 'a' * 64]
                    if mode in ('refresh-cli', 'build', 'update', 'configure'):
                        argv += ['--output', 'candidate']
                    if mode == 'install':
                        argv += ['--state', 'state.json', '--state-sha256', 'b' * 64,
                                 '--journal', 'journal', '--previous', 'old.json', '--previous-sha256', 'c' * 64]
                    with patch.object(CLOCK, operation, return_value={'fixture': True}) as handler, \
                            redirect_stdout(io.StringIO()) as stdout:
                        CLOCK.main(argv)
                    handler.assert_called_once()
                    self.assertEqual(json.loads(stdout.getvalue()), {'fixture': True})
                    if mode in ('build', 'update'):
                        self.assertEqual(handler.call_args.args[-1], mode == 'update')
                    if mode == 'install':
                        self.assertEqual(handler.call_args.args[-2:], (Path('old.json'), 'c' * 64))

    def test_flag_requirements_removed_modes_and_wrong_scope_fail(self):
        cases = [['--build'], ['--install'], ['--mask'], ['--secure'], ['--strip'],
                 ['inspect', '--output', 'ignored'], ['build', '--output', 'candidate', '--journal', 'wrong'],
                 ['inspect', '--previous', 'old.json']]
        for argv in cases:
            with self.subTest(argv=argv), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    CLOCK.parse_arguments(argv + ['--input', 'input.json', '--sha256', 'a' * 64])
                self.assertEqual(exc.exception.code, 2)

    def profile(self, base):
        archive = base / 'source.tar'
        archive.write_bytes(source_tar())
        source = {'origin': 'https://example.test/reviewed-source', 'release_tag': 'v1.0',
                  'commit': 'a' * 40, 'archive': archive.name,
                  'sha256': CLOCK.digest(archive.read_bytes()), 'options': []}
        return {'schema': 1, 'hostname': 'fixture', 'prefix': '/usr/local',
                'packages': {'build-essential': '1'},
                'helpers': {n + '.py': CLOCK.digest((SCRIPTS / (n + '.py')).read_bytes())
                            for n in ('clockmaker', 'pinup', 'timeservice')},
                'sources': {'gpsd': dict(source), 'ntpsec': dict(source)}}

    def test_archive_identity_traversal_and_links_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            for data, commit in ((source_tar('../escape'), 'a' * 40),
                                 (source_tar(link=True), 'a' * 40),
                                 (source_tar(), 'b' * 40)):
                with self.assertRaises(ValueError):
                    CLOCK.unpack_source(data, {'commit': commit, 'sha256': CLOCK.digest(data)}, Path(directory))
            self.assertFalse((Path(directory) / 'waf').exists())
            CLOCK.unpack_source(source_tar(), {'commit': 'a' * 40,
                                'sha256': CLOCK.digest(source_tar())}, Path(directory))
            self.assertEqual((Path(directory) / 'waf').read_bytes(), b'x')

    def test_publisher_archive_root_and_internal_source_link(self):
        output = io.BytesIO()
        with tarfile.open(fileobj=output, mode='w') as archive:
            file = tarfile.TarInfo('release/PIVOT.h')
            file.size = 1
            archive.addfile(file, io.BytesIO(b'x'))
            link = tarfile.TarInfo('release/include/PIVOT.h')
            link.type = tarfile.SYMTYPE
            link.linkname = '../PIVOT.h'
            archive.addfile(link)
        data = output.getvalue()
        source = {'archive_format': 'publisher-release', 'archive_root': 'release',
                  'commit': 'a' * 40, 'sha256': CLOCK.digest(data)}
        with tempfile.TemporaryDirectory() as directory:
            root = CLOCK.unpack_source(data, source, Path(directory))
            self.assertEqual(root, Path(directory) / 'release')
            self.assertEqual((root / 'include/PIVOT.h').read_bytes(), b'x')
        source['archive_root'] = 'wrong'
        with tempfile.TemporaryDirectory() as directory, self.assertRaises(ValueError):
            CLOCK.unpack_source(data, source, Path(directory))

    def test_source_hardlinks_and_nonmember_symlinks_rejected(self):
        for kind, target in ((tarfile.LNKTYPE, 'file'), (tarfile.SYMTYPE, 'missing')):
            output = io.BytesIO()
            with tarfile.open(fileobj=output, mode='w', format=tarfile.PAX_FORMAT,
                              pax_headers={'comment': 'a' * 40}) as archive:
                item = tarfile.TarInfo('link'); item.type = kind; item.linkname = target
                archive.addfile(item)
            data = output.getvalue()
            with tempfile.TemporaryDirectory() as directory, self.assertRaises(ValueError):
                CLOCK.unpack_source(data, {'sha256': CLOCK.digest(data), 'commit': 'a' * 40}, Path(directory))

    def test_build_failure_stops_before_install_and_preserves_log(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            profile = base / 'profile.json'
            expected = write_json(profile, self.profile(base))
            output = base / 'candidate'
            def fail(argv, cwd, env, log):
                log.write_text('compile failed')
                raise subprocess.CalledProcessError(2, argv)
            with patch.object(CLOCK.os, 'geteuid', return_value=1000), \
                    patch.object(CLOCK, 'target_identity'), \
                    patch.object(CLOCK, 'require_no_package_applications'), \
                    patch.object(CLOCK.subprocess, 'check_output', return_value=b'1\tii '), \
                    patch.object(CLOCK, 'run', side_effect=fail) as run:
                with self.assertRaises(subprocess.CalledProcessError):
                    CLOCK.build(profile, expected, output)
            self.assertEqual(run.call_count, 1)
            self.assertTrue((output / 'build.log').exists())
            self.assertFalse((output / 'release.json').exists())

    def test_build_native_staging_and_configuration_preservation(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            profile = base / 'profile.json'
            build_profile = self.profile(base)
            build_profile['jobs'] = 2
            for name in CLOCK.FLEET_HELPERS:
                build_profile['helpers'][name] = CLOCK.digest((SCRIPTS/name).read_bytes())
            build_profile['python'] = {'executable': '/usr/bin/python3',
                'version': list(CLOCK.sys.version_info[:2]),
                'module_directory': CLOCK.sysconfig.get_path('purelib')}
            expected = write_json(profile, build_profile)
            existing = base / 'ntp.conf'
            existing.write_text('local config')
            commands = []
            environments = []
            def native(argv, cwd, env, log):
                commands.append(argv)
                environments.append(dict(env))
                with log.open('a') as stream:
                    stream.write(json.dumps(argv) + '\n')
                if 'install' in argv:
                    stage = Path(env.get('DESTDIR') or next(a.split('=', 1)[1] for a in argv if a.startswith('--destdir=')))
                    required = ('sbin/gpsd',) if 'scons' in argv[0] else ('sbin/ntpd', 'bin/ntpq', 'bin/ntpleapfetch')
                    for filename in required:
                        path = stage / 'usr/local' / filename
                        path.parent.mkdir(parents=True, exist_ok=True)
                        path.write_bytes(b'binary fixture')
                        path.chmod(0o755)
                    if 'scons' in argv[0]:
                        package = stage / build_profile['python']['module_directory'].lstrip('/') / 'gps'
                        package.mkdir(parents=True)
                        (package / '__init__.py').write_text('GPSD package fixture')
            with patch.object(CLOCK.os, 'geteuid', return_value=1000), \
                    patch.object(CLOCK, 'target_identity'), \
                    patch.object(CLOCK, 'require_no_package_applications'), \
                    patch.object(CLOCK.subprocess, 'check_output', return_value=b'1\tii '), \
                    patch.object(CLOCK, 'run', side_effect=native):
                result = CLOCK.build(profile, expected, base / 'candidate')
            manifest = CLOCK.bound_json(Path(result['manifest']), result['sha256'])
            self.assertEqual(manifest['operation'], 'build')
            for name in CLOCK.SHM_PAYLOADS:
                self.assertIn(name, manifest['files'])
                staged = base / 'candidate/stage' / name
                self.assertEqual(manifest['files'][name]['sha256'], CLOCK.digest(staged.read_bytes()))
                self.assertEqual(stat.S_IMODE(staged.stat().st_mode),
                                 0o644 if name.endswith('.c') else 0o755)
            self.assertIn('usr/local/bin/clockmaker-service.py', manifest['files'])
            self.assertFalse(any(name.startswith('usr/local/bin/shm-access') for name in manifest['files']))
            self.assertIn('usr/local/libexec/timeservice.py', manifest['files'])
            self.assertTrue(any('check' in c for c in commands))
            self.assertTrue(all('-j2' in c for c in commands[3:]))
            self.assertFalse(any('git' in c[0] or 'apt' in c[0] or 'reboot' in c for c in commands))
            self.assertEqual(existing.read_text(), 'local config')
            self.assertFalse(any(p.startswith('etc/') for p in manifest['files']))
            self.assertIn('python_libdir=' + build_profile['python']['module_directory'], commands[3])
            self.assertTrue(any('--pythondir=' + build_profile['python']['module_directory'] in c for c in commands))
            self.assertIn('PYTHONPATH', environments[-1])
            dependency = base / 'candidate/ntpsec/build/main/tests/pylib/gps'
            self.assertTrue(dependency.is_symlink())

    def test_gpsd_dependency_is_available_to_isolated_binary_tests(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, stage = base / 'ntpsec', base / 'stage'
            source.mkdir()
            module_directory = '/usr/local/lib/python3/dist-packages'
            package = stage / module_directory.lstrip('/') / 'gps'
            with self.assertRaisesRegex(ValueError, 'staged GPSD'):
                CLOCK.link_gpsd_test_dependency(source, stage, module_directory)
            package.mkdir(parents=True)
            (package / '__init__.py').write_text('fixture = 42\n')
            CLOCK.link_gpsd_test_dependency(source, stage, module_directory)
            library = source / 'build/main/tests/pylib'
            result = subprocess.run([CLOCK.sys.executable, '-B', '-c',
                                     'import gps; print(gps.fixture)'], cwd=source,
                                    env={'PATH': '/usr/bin:/bin', 'PYTHONPATH': str(library)},
                                    check=True, capture_output=True, text=True)
            self.assertEqual(result.stdout, '42\n')
            self.assertEqual((library / 'gps').resolve(), package.resolve())
            with self.assertRaisesRegex(ValueError, 'existing GPSD'):
                CLOCK.link_gpsd_test_dependency(source, stage, module_directory)
            (library / 'gps').unlink()
            (library / 'gps').symlink_to(base / 'missing')
            with self.assertRaisesRegex(ValueError, 'existing GPSD'):
                CLOCK.link_gpsd_test_dependency(source, stage, module_directory)

    def test_symlinked_gpsd_dependency_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            package = base / 'stage/usr/local/lib/gps'
            package.parent.mkdir(parents=True)
            package.symlink_to(base, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, 'staged GPSD'):
                CLOCK.link_gpsd_test_dependency(base / 'ntpsec', base / 'stage', '/usr/local/lib')

    def test_parallelism_is_bounded(self):
        with tempfile.TemporaryDirectory() as directory:
            profile = self.profile(Path(directory))
            for jobs in (0, 5, True, '2'):
                profile['jobs'] = jobs
                with self.subTest(jobs=jobs), self.assertRaisesRegex(ValueError, 'build jobs'):
                    CLOCK.validate_profile(profile)

    def test_publisher_profile_requires_observed_python_binding(self):
        with tempfile.TemporaryDirectory() as directory:
            profile = self.profile(Path(directory))
            profile['sources']['ntpsec'].update(archive_format='publisher-release', archive_root='release')
            profile['packages'].update({'pps-tools':'1','bc':'1'})
            with self.assertRaisesRegex(ValueError, 'observed Python'):
                CLOCK.validate_profile(profile)
            profile['python'] = {'executable': '/usr/bin/python3',
                'version': list(CLOCK.sys.version_info[:2]),
                'module_directory': CLOCK.sysconfig.get_path('purelib')}
            CLOCK.validate_profile(profile)
            for dependency in ('bc','pps-tools'):
                missing=copy.deepcopy(profile)
                missing['packages'].pop(dependency)
                with self.subTest(dependency=dependency),self.assertRaisesRegex(ValueError,'publisher builds'):
                    CLOCK.validate_profile(missing)
            profile['sources']['ntpsec']['options'] = ['--pythondir=/usr/lib']
            with self.assertRaises(ValueError):
                CLOCK.validate_profile(profile)

    def test_profiles_do_not_allow_prefix_override_or_moving_commits(self):
        with tempfile.TemporaryDirectory() as directory:
            profile = self.profile(Path(directory))
            for option in ('--prefix=/usr', '--destdir=/'):
                profile['sources']['ntpsec']['options'] = [option]
                with self.assertRaises(ValueError):
                    CLOCK.validate_profile(profile)
            profile['sources']['ntpsec']['options'] = []
            profile['sources']['gpsd']['commit'] = 'master'
            with self.assertRaises(ValueError):
                CLOCK.validate_profile(profile)

    def test_configuration_staging_keeps_live_inputs_and_binds_files(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            ntp = base / 'ntp.conf'
            ntp.write_text('refclock shm unit 1\n')
            unit = base / 'timeservice.service'
            unit.write_bytes((SCRIPTS.parent / 'templates/timeservice.service').read_bytes())
            profile = base / 'config-profile.json'
            sha = write_json(profile, {'schema': 1, 'hostname': 'fixture',
                'ntp_config': {'path': ntp.name, 'sha256': CLOCK.digest(ntp.read_bytes())},
                'unit': {'path': unit.name, 'sha256': CLOCK.digest(unit.read_bytes())},
                'timeservice': {'uart_device': '/dev/observed-gps',
                    'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'],
                    'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m', '-u', '123:123', '-c', '/etc/ntp.conf']}})
            result = CLOCK.configure(profile, sha, base / 'configuration')
            self.assertEqual(ntp.read_text(), 'refclock shm unit 1\n')
            self.assertEqual(CLOCK.bound_json(Path(result['manifest']), result['sha256'])['state'],
                             'configuration_staged_not_installed')
            self.assertTrue((base / 'configuration/ntpsec-timeservice.json').exists())
            invalid = json.loads(profile.read_text())
            invalid['timeservice']['gpsd'][3] = '9600'
            sha = write_json(profile, invalid)
            with self.assertRaises(ValueError):
                CLOCK.configure(profile, sha, base / 'invalid-configuration')

    def test_package_conflicts_and_live_daemons_hold(self):
        with patch.object(CLOCK.subprocess, 'check_output', return_value=b'gpsd\tii \n'):
            with self.assertRaises(ValueError):
                CLOCK.require_no_package_applications()
        with tempfile.TemporaryDirectory() as directory:
            comm = Path(directory) / 'comm'
            comm.write_text('ntpd\n')
            with patch.object(CLOCK.Path, 'glob', return_value=[comm]):
                with self.assertRaises(ValueError):
                    CLOCK.require_stopped_daemons()

    def test_staging_rejects_paths_outside_prefix_and_escaping_links(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / 'etc/ntp.conf'
            path.parent.mkdir()
            path.write_text('not permitted')
            with self.assertRaises(ValueError):
                CLOCK.inventory(root)
            path.unlink()
            path = root / 'usr/local/escape'
            path.parent.mkdir(parents=True)
            path.symlink_to('/etc/passwd')
            with self.assertRaises(ValueError):
                CLOCK.inventory(root)

    def test_install_rejects_path_traversal_and_changed_stage_before_writes(self):
        with self.assertRaises(ValueError):
            CLOCK.safe_destination('usr/local/../../etc/passwd')
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            record = {'type': 'file', 'mode': 0o755, 'sha256': CLOCK.digest(b'good')}
            release = base / 'release.json'
            sha = write_json(release, {'schema': 1, 'hostname': 'fixture', 'files': {'usr/local/bin/tool': record}})
            payload = base / 'stage/usr/local/bin/tool'
            payload.parent.mkdir(parents=True)
            payload.write_bytes(b'changed')
            state = base / 'state.json'
            state_sha = write_json(state, {'fixture': True})
            journal = base / 'journal'
            with patch.object(CLOCK.os, 'geteuid', return_value=0), \
                    patch.object(CLOCK, 'target_identity'), \
                    patch.object(CLOCK, 'require_no_package_applications'), \
                    patch.object(CLOCK, 'require_stopped_daemons'), \
                    patch.object(CLOCK, 'inspect_install', return_value={'fixture': True}):
                with self.assertRaisesRegex(ValueError, 'staged payload'):
                    CLOCK.install(release, sha, state, state_sha, journal)
            self.assertFalse(journal.exists())

    def test_refresh_cli_preserves_payload_and_rejects_staged_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            files = {}
            helpers = {}
            for name in ('clockmaker.py', 'clockmaker-service.py', *CLOCK.STARTUP_UPDATE_HELPERS, 'ntpd'):
                relative = ('usr/local/libexec/' if name in CLOCK.STARTUP_UPDATE_HELPERS else 'usr/local/bin/') + name
                staged = base / 'stage' / relative
                staged.parent.mkdir(parents=True, exist_ok=True)
                staged.write_bytes((SCRIPTS / name).read_bytes() if name in CLOCK.STARTUP_UPDATE_HELPERS else name.encode())
                files[relative] = {'type': 'file', 'mode': 0o755,
                                   'sha256': CLOCK.digest(staged.read_bytes())}
                if name != 'ntpd': helpers[name] = files[relative]['sha256']
            CLOCK.compile_shm(base/'stage')
            native = 'usr/local/libexec/shm-access-native'
            files[native] = {'type': 'file', 'mode': 0o755, 'sha256': CLOCK.digest((base/'stage'/native).read_bytes())}
            release = base / 'release.json'
            sha = write_json(release, {'schema': 1, 'hostname': 'fixture',
                'operation': 'build', 'files': files, 'helpers': helpers,
                'build_log_sha256': 'a' * 64, 'sources': {'retained': True}})
            binary = base / 'stage/usr/local/bin/ntpd'
            binary.write_bytes(b'drift')
            with self.assertRaisesRegex(ValueError, 'staged payload drift'):
                CLOCK.refresh_cli(release, sha, base / 'rejected')
            self.assertFalse((base / 'rejected').exists())
            binary.write_bytes(b'ntpd')
            result = CLOCK.refresh_cli(release, sha, base / 'candidate')
            updated = CLOCK.read_release(Path(result['release']), result['sha256'])
            self.assertEqual(updated['previous_release_sha256'], sha)
            self.assertEqual(updated['sources'], {'retained': True})
            self.assertEqual(updated['build_log_sha256'], 'a' * 64)
            self.assertEqual(updated['files']['usr/local/bin/ntpd'], files['usr/local/bin/ntpd'])
            for name in helpers:
                expected = helpers[name] if name in CLOCK.STARTUP_UPDATE_HELPERS else CLOCK.digest((SCRIPTS / name).read_bytes())
                self.assertEqual(updated['helpers'][name], expected)
            runtime = CLOCK.refresh_cli(release, sha, base / 'runtime-candidate', include_startup=True)
            runtime_release = CLOCK.read_release(Path(runtime['release']), runtime['sha256'])
            self.assertEqual(runtime_release['update_kind'], 'cli-and-startup')
            self.assertEqual(runtime_release['files']['usr/local/bin/ntpd'], files['usr/local/bin/ntpd'])
            self.assertEqual(runtime_release['helpers']['pps-startup.py'], CLOCK.digest((SCRIPTS / 'pps-startup.py').read_bytes()))
            self.assertEqual(CLOCK.digest(release.read_bytes()), sha)
            with patch.object(CLOCK, 'target_identity'):
                with self.assertRaisesRegex(ValueError, 'previous release digest mismatch'):
                    CLOCK.inspect_install(Path(result['release']), result['sha256'], release, 'b' * 64)
            older = json.loads(release.read_text())
            old_startup = base / 'stage/usr/local/libexec/pps-startup.py'
            old_startup.write_bytes(b'older startup implementation')
            older['files']['usr/local/libexec/pps-startup.py']['sha256'] = CLOCK.digest(old_startup.read_bytes())
            older['helpers']['pps-startup.py'] = CLOCK.digest(old_startup.read_bytes())
            old_manifest = base / 'older-release.json'
            old_sha = write_json(old_manifest, older)
            with self.assertRaisesRegex(ValueError, 'include-startup'):
                CLOCK.refresh_cli(old_manifest, old_sha, base / 'missing-dependency')
            self.assertFalse((base / 'missing-dependency').exists())
            repaired = CLOCK.refresh_cli(old_manifest, old_sha, base / 'with-dependency', include_startup=True)
            repaired_release = CLOCK.read_release(Path(repaired['release']), repaired['sha256'])
            self.assertEqual(repaired_release['helpers']['pps-startup.py'], CLOCK.digest((SCRIPTS / 'pps-startup.py').read_bytes()))
            self.assertEqual(repaired_release['files']['usr/local/bin/ntpd'], older['files']['usr/local/bin/ntpd'])

            legacy = json.loads(release.read_bytes())
            for name in CLOCK.SHM_PAYLOADS | {'usr/local/bin/clockmaker-service.py', 'usr/local/libexec/pps-startup.py'}:
                del legacy['files'][name]
                legacy['helpers'].pop(Path(name).name, None)
            old_sha = write_json(old_manifest, legacy)
            with self.assertRaisesRegex(ValueError, 'missing prior helper'):
                CLOCK.refresh_cli(old_manifest, old_sha, base/'partial', include_startup=True)
            pin = base/'stage/usr/local/bin/pinup.py'
            pin.write_bytes(b'unchanged')
            legacy['helpers']['pinup.py'] = CLOCK.digest(pin.read_bytes())
            legacy['files']['usr/local/bin/pinup.py'] = dict(type='file', mode=0o755,
                                                              sha256=legacy['helpers']['pinup.py'])
            old_sha = write_json(old_manifest, legacy)
            result = CLOCK.refresh_cli(old_manifest, old_sha, base/'legacy', include_startup=True)
            updated = CLOCK.read_release(Path(result['release']), result['sha256'])
            self.assertEqual(set(updated['helpers']), CLOCK.SHM_FLEET_HELPERS)
            self.assertEqual(len(updated['files']) - len(legacy['files']), 9)
            self.assertEqual(set(updated['files']) - set(legacy['files']), CLOCK.startup_additions(legacy))
            self.assertEqual(updated['previous_release_sha256'], old_sha)
            self.assertEqual(updated['files'][native]['mode'], 0o755)

    def test_inspect_cli_verifies_installed_update_not_its_predecessor(self):
        # Only host identity and destination root differ from deployment. Real
        # manifest parsing, filesystem snapshots, comparisons and CLI dispatch run.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / 'target'
            target.mkdir()
            current = target / 'tool'
            current.write_bytes(b'installed update'); current.chmod(0o755)
            record = {'type': 'file', 'sha256': CLOCK.digest(current.read_bytes()), 'mode': 0o755}
            release = root / 'release.json'
            checksum = write_json(release, {'schema': 1, 'hostname': 'fixture',
                'operation': 'update', 'previous_release_sha256': 'b' * 64,
                'files': {'usr/local/bin/tool': record}})
            with patch.object(CLOCK, 'target_identity'), \
                    patch.object(CLOCK, 'safe_destination', return_value=current):
                with self.assertRaisesRegex(ValueError, 'accepted previous release'):
                    CLOCK.inspect_install(release, checksum)
                argv = ['inspect', '--input', str(release), '--sha256', checksum]
                with redirect_stdout(io.StringIO()) as output:
                    CLOCK.main(argv)
                self.assertEqual(json.loads(output.getvalue())['state'], 'installed_release_verified')
                current.write_bytes(b'drift')
                with redirect_stderr(io.StringIO()) as errors, self.assertRaises(SystemExit) as failed:
                    CLOCK.main(argv)
                self.assertEqual(failed.exception.code, 1)
                self.assertIn('installed release mismatch', errors.getvalue())
                self.assertIn('expected', errors.getvalue())
                self.assertIn('observed', errors.getvalue())

    def test_native_install_obsolete_files_and_rollback(self):
        # Simulate protected root metadata for a private offline fixture only.
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / 'target'
            target.mkdir()
            old = target / 'old'
            old.write_bytes(b'old')
            old.chmod(0o644)
            stable = target / 'stable'
            stable.write_bytes(b'unchanged'); stable.chmod(0o644)
            stable_inode = stable.stat().st_ino
            stable_record = {'type': 'file', 'mode': 0o644, 'sha256': CLOCK.digest(b'unchanged')}
            release = base / 'release.json'
            new_record = {'type': 'file', 'mode': 0o755, 'sha256': CLOCK.digest(b'new')}
            sha = write_json(release, {'schema': 1, 'hostname': 'fixture', 'operation': 'update',
                            'files': {'usr/local/new': new_record, 'usr/local/stable': stable_record}})
            previous = base / 'previous.json'
            old_sha = write_json(previous, {'schema': 1, 'hostname': 'fixture',
                'files': {'usr/local/stable': stable_record, 'usr/local/old': {'type': 'file', 'mode': 0o644, 'sha256': CLOCK.digest(b'old')}}})
            staged = base / 'stage/usr/local/new'
            staged.parent.mkdir(parents=True)
            staged.write_bytes(b'new')
            (staged.parent / 'stable').write_bytes(b'unchanged')
            state = base / 'state.json'
            journal = base / 'journal'
            real_lstat = Path.lstat
            def protected(path, *args, **kwargs):
                info = real_lstat(path, *args, **kwargs)
                fields = list(info)
                fields[4] = 0
                fields[5] = 0
                if stat.S_ISDIR(info.st_mode):
                    fields[0] &= ~0o022
                return os.stat_result(fields)
            def destination(relative):
                return target / Path(relative).name
            with patch.object(CLOCK.os, 'geteuid', return_value=0), \
                    patch.object(CLOCK, 'target_identity'), \
                    patch.object(CLOCK, 'require_no_package_applications'), \
                    patch.object(CLOCK, 'require_stopped_daemons'), \
                    patch.object(CLOCK, 'safe_destination', side_effect=destination), \
                    patch.object(Path, 'lstat', protected), \
                    patch.object(CLOCK.os, 'fchown'):
                state_sha = write_json(state, CLOCK.inspect_install(release, sha, previous, old_sha))
                CLOCK.install(release, sha, state, state_sha, journal, previous, old_sha)
                with redirect_stdout(io.StringIO()) as output:
                    CLOCK.main(['inspect', '--input', str(release), '--sha256', sha])
                self.assertEqual(json.loads(output.getvalue())['state'], 'installed_release_verified')
                self.assertEqual(stable.stat().st_ino, stable_inode)
                self.assertEqual(json.loads((journal / 'receipt.json').read_text())['installed'], ['usr/local/new'])
                self.assertEqual((target / 'new').read_bytes(), b'new')
                self.assertFalse(old.exists())
                receipt = journal / 'receipt.json'
                receipt_sha = CLOCK.digest(receipt.read_bytes())
                (target / 'new').write_bytes(b'drifted')
                with self.assertRaisesRegex(ValueError, 'changed after install'):
                    CLOCK.rollback(receipt, receipt_sha)
                self.assertFalse((journal / 'rollback.json').exists())
                (target / 'new').write_bytes(b'new')
                result = CLOCK.rollback(receipt, CLOCK.digest(receipt.read_bytes()))
                self.assertEqual(result['state'], 'restored_not_activated')
                self.assertEqual(old.read_bytes(), b'old')
                self.assertFalse((target / 'new').exists())
                with redirect_stdout(io.StringIO()) as output:
                    CLOCK.main(['inspect', '--input', str(previous), '--sha256', old_sha])
                self.assertEqual(json.loads(output.getvalue())['state'], 'installed_release_verified')

    def test_fresh_profiles_in_clean_checkout_without_pilot_history(self):
        # Real CLI preparation and config validation; no native build is claimed.
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            checkout = base / 'checkout'
            scripts = checkout / 'ntpsec/scripts'
            scripts.mkdir(parents=True)
            for name in CLOCK.FLEET_HELPERS:
                (scripts / name).write_bytes((SCRIPTS / name).read_bytes())
            cache = base / 'artifacts'
            cache.mkdir()
            source = self.profile(cache)['sources']
            recipe = base / 'recipe.json'
            recipe_sha = write_json(recipe, {'schema': 1, 'prefix': '/usr/local',
                'jobs': 2, 'build_roots': ['build-essential'], 'sources': source})
            original_files = sorted(str(p.relative_to(cache)) for p in cache.rglob('*'))
            results = []
            for hostname in ('ntp-east.example.test', 'ntp-west.example.test'):
                host = base / (hostname + '.json')
                host_sha = write_json(host, {'schema': 1, 'hostname': hostname,
                    'recipe': {'path': recipe.name, 'sha256': recipe_sha},
                    'packages': {p: '1' for p in ('build-essential', 'python3', 'libc6',
                                                 'binutils', 'gcc', 'g++', 'make')},
                    'python': {'executable': '/usr/bin/python3', 'version': [3, 13],
                               'module_directory': '/usr/local/lib/python3.13/dist-packages'}})
                out = base / (hostname + '-prepared')
                command = [CLOCK.sys.executable, '-I', '-B', str(scripts / 'clockmaker.py'),
                    'prepare', '--input', str(host), '--sha256', host_sha,
                    '--artifact-cache', str(cache), '--output', str(out)]
                result = subprocess.run(command, cwd=checkout, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                manifest = json.loads(result.stdout)
                profile = CLOCK.bound_json(Path(manifest['profile']), manifest['sha256'])
                self.assertEqual(profile['hostname'], hostname)
                self.assertEqual(profile['recipe_sha256'], recipe_sha)
                self.assertEqual(list(out.iterdir()), [out / 'profile.json'])
                self.assertEqual((out / 'profile.json').stat().st_mode & 0o777, 0o600)
                self.assertNotIn('j2-svntp1', (out / 'profile.json').read_text())
                self.assertNotIn('.local-evidence', (out / 'profile.json').read_text())
                results.append(profile)
                ntp = base / 'ntp.conf'
                ntp.write_text('refclock shm unit 1\n')
                unit = base / 'timeservice.service'
                unit.write_bytes((SCRIPTS.parent / 'templates/timeservice.service').read_bytes())
                config = base / (hostname + '-config.json')
                config_sha = write_json(config, {'schema': 1, 'hostname': hostname,
                    'ntp_config': {'path': ntp.name, 'sha256': CLOCK.digest(ntp.read_bytes())},
                    'unit': {'path': unit.name, 'sha256': CLOCK.digest(unit.read_bytes())},
                    'timeservice': {'uart_device': '/dev/observed-gps',
                        'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'],
                        'ntpd': ['/usr/local/sbin/ntpd', '-n', '-u', '123:123', '-c', '/etc/ntp.conf']}})
                common = [CLOCK.sys.executable, '-I', '-B', str(scripts / 'clockmaker.py')]
                inputs = ['--input', str(config), '--sha256', config_sha]
                checked = subprocess.run(common + ['preflight', '--for', 'configure'] + inputs,
                                         cwd=checkout, capture_output=True, text=True)
                self.assertEqual(checked.returncode, 0, checked.stderr)
                configured = base / (hostname + '-configuration')
                staged = subprocess.run(common + ['configure', '--output', str(configured)] + inputs,
                                        cwd=checkout, capture_output=True, text=True)
                self.assertEqual(staged.returncode, 0, staged.stderr)
                for name, checksum in json.loads(checked.stdout)['files'].items():
                    self.assertEqual(CLOCK.digest((configured / name).read_bytes()), checksum)
                ntp.write_text('changed\n')
                for mode in (['preflight', '--for', 'configure'],
                             ['configure', '--output', str(base / 'rejected-config')]):
                    rejected = subprocess.run(common + mode + inputs, cwd=checkout,
                                              capture_output=True, text=True)
                    self.assertNotEqual(rejected.returncode, 0)
                self.assertFalse((base / 'rejected-config').exists())
                # Reuse must not overwrite an earlier prepared profile.
                again = subprocess.run(command, cwd=checkout, capture_output=True, text=True)
                self.assertNotEqual(again.returncode, 0)
            self.assertNotEqual(results[0]['host_profile_sha256'], results[1]['host_profile_sha256'])
            self.assertEqual(results[0]['sources'], results[1]['sources'])
            self.assertEqual(original_files, sorted(str(p.relative_to(cache)) for p in cache.rglob('*')))
            self.assertFalse((base / '.local-evidence').exists())
            self.assertEqual(len(list(scripts.iterdir())), len(CLOCK.FLEET_HELPERS))

    def test_preparation_rejects_incomplete_inputs_before_output(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            recipe = base / 'recipe.json'
            profile = self.profile(base)
            recipe_sha = write_json(recipe, {'schema': 1, 'prefix': '/usr/local', 'jobs': 2,
                'build_roots': ['build-essential'], 'sources': profile['sources']})
            host = {'schema': 1, 'hostname': 'ntp-west.example.test',
                    'recipe': {'path': recipe.name, 'sha256': recipe_sha},
                    'packages': {p: '1' for p in ('build-essential', 'python3', 'libc6',
                                                 'binutils', 'gcc', 'g++', 'make')}, 'python': {}}
            path = base / 'host.json'
            for change in ('missing-package', 'recipe-drift', 'cache-drift', 'archive-traversal'):
                candidate = copy.deepcopy(host)
                original = (base / 'source.tar').read_bytes()
                if change == 'missing-package': del candidate['packages']['gcc']
                elif change == 'recipe-drift': candidate['recipe']['sha256'] = '0' * 64
                elif change == 'cache-drift': (base / 'source.tar').write_bytes(b'corrupt')
                else:
                    altered = json.loads(recipe.read_text())
                    altered['sources']['gpsd']['archive'] = '../source.tar'
                    candidate['recipe']['sha256'] = write_json(recipe, altered)
                checksum = write_json(path, candidate)
                with self.subTest(change=change), self.assertRaises(ValueError):
                    CLOCK.prepare(path, checksum, base / 'output', base)
                self.assertFalse((base / 'output').exists())
                (base / 'source.tar').write_bytes(original)

    def test_build_preflight_and_execution_reject_same_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            profile = self.profile(base)
            path = base / 'profile.json'
            checksum = write_json(path, profile)
            with patch.object(CLOCK.os, 'geteuid', return_value=1000), \
                    patch.object(CLOCK, 'target_identity'), \
                    patch.object(CLOCK, 'require_no_package_applications'), \
                    patch.object(CLOCK.subprocess, 'check_output', return_value=b'1\tii '), \
                    patch.object(CLOCK, 'run') as execute:
                self.assertEqual(CLOCK.preflight(path, checksum, 'build', base)['state'],
                                 'build_inputs_verified')
                (base / 'source.tar').write_bytes(b'changed')
                for function in (lambda: CLOCK.preflight(path, checksum, 'build', base),
                                 lambda: CLOCK.build(path, checksum, base / 'output', artifact_cache=base)):
                    with self.assertRaisesRegex(ValueError, 'archive hash'):
                        function()
                execute.assert_not_called()
                self.assertFalse((base / 'output').exists())

    def test_fresh_install_preflight_install_and_rollback_second_host(self):
        # Exercise file mutation/rollback in an isolated root with explicit OS seams.
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / 'target'
            target.mkdir()
            path = base / 'release.json'
            record = {'type': 'file', 'mode': 0o755, 'sha256': CLOCK.digest(b'new')}
            checksum = write_json(path, {'schema': 1, 'hostname': 'ntp-west.example.test',
                'operation': 'build', 'files': {'usr/local/bin/tool': record}})
            stage = base / 'stage/usr/local/bin/tool'
            stage.parent.mkdir(parents=True)
            stage.write_bytes(b'new')
            real_lstat = Path.lstat
            def protected(path, *args, **kwargs):
                fields = list(real_lstat(path, *args, **kwargs))
                fields[4] = fields[5] = 0
                if stat.S_ISDIR(fields[0]): fields[0] &= ~0o022
                return os.stat_result(fields)
            with patch.object(CLOCK.os, 'geteuid', return_value=0), \
                    patch.object(CLOCK, 'target_identity') as identity, \
                    patch.object(CLOCK, 'require_no_package_applications'), \
                    patch.object(CLOCK, 'require_stopped_daemons'), \
                    patch.object(CLOCK, 'safe_destination', side_effect=lambda p: target / Path(p).name), \
                    patch.object(Path, 'lstat', protected), patch.object(CLOCK.os, 'fchown'):
                state = CLOCK.preflight(path, checksum, 'install')
                self.assertIsNone(state['previous_sha256'])
                self.assertTrue(all(v is None for v in state['files'].values()))
                state_path = base / 'state.json'
                state_sha = write_json(state_path, state)
                (target / 'tool').write_bytes(b'unexpected')
                with self.assertRaisesRegex(ValueError, 'pre-state changed'):
                    CLOCK.install(path, checksum, state_path, state_sha, base / 'journal')
                self.assertFalse((base / 'journal').exists())
                (target / 'tool').unlink()
                CLOCK.install(path, checksum, state_path, state_sha, base / 'journal')
                self.assertEqual((target / 'tool').read_bytes(), b'new')
                receipt = base / 'journal/receipt.json'
                CLOCK.rollback(receipt, CLOCK.digest(receipt.read_bytes()))
                self.assertFalse((target / 'tool').exists())
                self.assertTrue(all(c.args == ('ntp-west.example.test',) for c in identity.call_args_list))


class PinupTests(unittest.TestCase):
    def test_hash_mismatch_prevents_boot_edit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'config.txt'
            path.write_text('[all]\n')
            real_lstat = Path.lstat
            def protected(p, *args, **kwargs):
                info = list(real_lstat(p, *args, **kwargs))
                info[4] = 0
                info[0] &= ~0o022
                return os.stat_result(info)
            with patch.object(PIN.os, 'geteuid', return_value=0), \
                    patch.object(PIN, 'require_target'), patch.object(Path, 'lstat', protected), \
                    patch.object(PIN.os, 'fstat', return_value=os.stat_result([stat.S_IFREG | 0o644, 0, 0, 1, 0, 0, 6, 0, 0, 0])):
                with self.assertRaisesRegex(ValueError, 'hash mismatch'):
                    PIN.update(path, '0' * 64, 18, 'fixture')
            self.assertEqual(path.read_text(), '[all]\n')
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_no_arbitrary_root_file_or_wrong_node_edit(self):
        with self.assertRaises(ValueError):
            PIN.require_target(Path('/etc/passwd'), 'fixture')

    def test_comments_parameters_and_noop(self):
        text = '#dtoverlay=pps-gpio,gpiopin=4\n[all]\ndtoverlay=pps-gpio,gpiopin=18,assert_falling_edge #checked\n'
        self.assertEqual(PIN.edit(text, 18), text)
        changed = PIN.edit(text, 4)
        self.assertIn('#dtoverlay=pps-gpio,gpiopin=4', changed)
        self.assertIn('assert_falling_edge,gpiopin=4 #checked', changed)
        self.assertEqual(PIN.inspect(text), 'dtoverlay=pps-gpio,gpiopin=18,assert_falling_edge')

    def test_first_overlay_and_ambiguity_rejections(self):
        self.assertIn('[all]\ndtoverlay=pps-gpio,gpiopin=18', PIN.edit('[pi4]\n', 18))
        for text in ('[pi4]\ndtoverlay=pps-gpio,gpiopin=18\n',
                     'dtoverlay=pps-gpio,gpiopin=18\ndtoverlay=pps-gpio,gpiopin=4\n',
                     'include usercfg.txt\n', 'dtoverlay=pps-gpio,gpiopin=x\n'):
            with self.assertRaises(ValueError):
                PIN.edit(text, 18)
        with self.assertRaises(ValueError):
            PIN.edit('', 40)


class TimeserviceTests(unittest.TestCase):
    def test_foreground_and_absolute_source_paths_required(self):
        SERVICE.validate({'uart_device': '/dev/observed-gps', 'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'], 'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']})
        for config in ({'gpsd': ['/usr/sbin/gpsd', '-N'], 'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']},
                       {'gpsd': ['/usr/local/sbin/gpsd'], 'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']}):
            with self.assertRaises(ValueError):
                SERVICE.validate(config)

    def test_ntpsec_runtime_mdns_is_required(self):
        config={'uart_device': '/dev/observed-gps',
                'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'],
                'ntpd': ['/usr/local/sbin/ntpd', '-n']}
        with self.assertRaisesRegex(ValueError,'mDNS'):
            SERVICE.validate(config)
        for flag in ('-m', '--mdns'):
            SERVICE.validate(dict(config, ntpd=[*config['ntpd'], flag]))

    def test_uart_speed_is_required_and_conflicting_overrides_rejected(self):
        for argv in (['-N', '/dev/observed-gps'],
                     ['-N', '-s', '9600', '/dev/observed-gps'],
                     ['-N', '-s', '115200', '--speed=9600', '/dev/observed-gps'],
                     ['-N', '-s', '115200', '-s', '9600', '/dev/observed-gps'],
                     ['-N', '-s', '115200', '/dev/other']):
            with self.subTest(argv=argv), self.assertRaises(ValueError):
                SERVICE.validate({'uart_device': '/dev/observed-gps',
                                  'gpsd': ['/usr/local/sbin/gpsd', *argv],
                                  'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']})

    def test_uart_initialization_failure_prevents_both_daemons(self):
        config = {'startup_gate':STARTUP_GATE,'uart_device': '/dev/observed-gps',
                  'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'],
                  'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']}
        for error in (subprocess.CalledProcessError(1, 'stty'),
                      subprocess.TimeoutExpired('stty', 10)):
            with patch.object(SERVICE.subprocess, 'run', side_effect=error) as stty, \
                    patch.object(SERVICE.subprocess, 'Popen') as launch:
                with self.assertRaises(subprocess.SubprocessError):
                    SERVICE.supervise(config)
                launch.assert_not_called()
                self.assertEqual(stty.call_args.args[0],
                                 ['/usr/bin/stty', '-F', '/dev/observed-gps', 'raw',
                                  '115200', 'cs8', '-parenb', 'clocal', '-cstopb', '-crtscts'])
                self.assertTrue(stty.call_args.kwargs['check'])

    def test_either_daemon_failure_stops_the_other(self):
        class Process:
            def __init__(self, exited): self.exited = exited; self.stopped = False
            def poll(self): return 2 if self.exited else None
            def terminate(self): self.stopped = True; self.exited = True
            def wait(self, timeout=None): return 0
        first, second = Process(False), Process(True)
        config = {'startup_gate':STARTUP_GATE,'uart_device': '/dev/observed-gps', 'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'], 'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']}
        with patch.object(SERVICE.subprocess, 'run') as stty, patch.object(SERVICE, 'check_startup'):
            def launch(argv, **kwargs):
                stty.assert_called_once()
                return first if argv[0].endswith('/gpsd') else second
            with patch.object(SERVICE.subprocess, 'Popen', side_effect=launch):
                self.assertEqual(SERVICE.supervise(config), 1)
        self.assertTrue(first.stopped)

    def test_second_daemon_launch_error_cleans_up_first(self):
        process = unittest.mock.Mock()
        process.poll.return_value = None
        with patch.object(SERVICE, 'check_startup'), patch.object(SERVICE.subprocess, 'run'), patch.object(SERVICE.subprocess, 'Popen', side_effect=[process, OSError('launch failed')]):
            with self.assertRaises(OSError):
                SERVICE.supervise({'startup_gate':STARTUP_GATE,'uart_device': '/dev/observed-gps', 'gpsd': ['/usr/local/sbin/gpsd', '-N', '-s', '115200', '/dev/observed-gps'], 'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m']})
        process.terminate.assert_called_once()


if __name__ == '__main__':
    unittest.main()
