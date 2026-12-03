#!/usr/bin/python3
"""Opt-in Linux permission/recovery qualification, inside a private IPC container.

Uses the actual fleet manager and compiled metadata helper. This proves SHM
access with dropped credentials, not GPS acquisition or target convergence.
"""
import ctypes
import errno
import importlib.util
import json
import os
from pathlib import Path
import pwd
import shutil
import sys
import subprocess
from types import SimpleNamespace
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1]/'scripts'


def load(name, directory=SCRIPTS):
    spec = importlib.util.spec_from_file_location(name, directory/(name+'.py'))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


def main():
    if sys.argv[1:] != ['--private-ipc-container'] or not Path('/run/.containerenv').is_file() or os.geteuid():
        raise SystemExit('run only as container root with private IPC')
    # Match the real installation and invocation layouts. Controller sources and
    # the independent runner deliberately contain no native binary.
    installed = Path('/usr/local/libexec')
    installed.mkdir(parents=True, exist_ok=True)
    # Built on this machine by clockmaker.compile_shm before the network-free
    # container starts; the existing runtime image intentionally has no compiler.
    shutil.copy2(Path('/qualification/shm-access-native'), installed/'shm-access-native')
    for name in ('shm-access.py', 'shm-access.c', 'pps-startup.py'):
        shutil.copy2(SCRIPTS/name, installed/name)
    controller = Path('/opt/qualification-controller/scripts')
    runner = Path('/root/recovery/runner')
    for directory in (controller, Path('/usr/local/bin'), runner):
        directory.mkdir(parents=True, exist_ok=True)
        for name in ('clockmaker.py', 'clockmaker-service.py'):
            shutil.copy2(SCRIPTS/name, directory/name)
    for name in ('pps-startup.py', 'shm-access.py', 'shm-access.c'):
        shutil.copy2(SCRIPTS/name, controller/name)
    assert not (controller/'shm-access-native').exists()
    assert set(p.name for p in runner.iterdir()) == {'clockmaker.py', 'clockmaker-service.py'}
    shm = load('shm-access', installed)
    account = pwd.getpwnam('ntp')
    assert (account.pw_uid, account.pw_gid) == (999, 985)
    libc = ctypes.CDLL(None, use_errno=True)
    libc.shmat.restype = ctypes.c_void_p
    libc.shmdt.argtypes = [ctypes.c_void_p]

    def attachment(allowed):
        child = os.fork()
        if child == 0:
            try:
                os.setgroups([]); os.setgid(985); os.setuid(999)
                found = libc.shmget(shm.KEY, 96, 0o1000 | 0o600)
                if allowed:
                    assert found >= 0
                    pointer = libc.shmat(found, None, 0)
                    assert pointer != ctypes.c_void_p(-1).value
                    assert ctypes.string_at(pointer, 96) == bytes([0xa5])*96
                    assert libc.shmdt(pointer) == 0
                else:
                    assert found == -1 and ctypes.get_errno() == errno.EACCES
            except BaseException:
                os._exit(1)
            os._exit(0)
        assert os.waitpid(child, 0)[1] == 0

    manager = shm.FleetAccess()
    manager.prepare(999, 985)
    before = manager.read()['before']
    pointer = libc.shmat(before['shmid'], None, 0)
    assert pointer != ctypes.c_void_p(-1).value
    ctypes.memset(pointer, 0xa5, 96)
    # The same real manager rejects active consumers before permission mutation.
    try:
        manager.grant()
        raise AssertionError('attached grant accepted')
    except ValueError:
        pass
    assert libc.shmdt(pointer) == 0
    attachment(False)
    manager.grant()
    attachment(True)
    first = manager.new_attempt()
    startup = object.__new__(load('pps-startup').Startup)
    startup.root = Path('/run/qualification-startup'); startup.root.mkdir(mode=0o700)
    startup.status = {'phase': 'failed', 'error': 'partial or unexpected promotion membership',
                      'observed_associations': ['SHM(2)'], 'expected_associations': 5}
    startup.durable = lambda value: manager.write(first, value)
    startup.save()
    original = first.read_bytes()
    # Simulate death after IPC_SET but before the post-grant receipt write.
    value = manager.read(); value.pop('after'); value['phase'] = 'grant_pending'; manager.save(value)
    manager.close()
    recovery = load('clockmaker-service', controller)
    journal = Path('/root/recovery')
    restored = {}
    recovery.restore_shm(journal, restored)
    assert restored['shm_restoration']['phase'] == 'restored'
    # Same recovery function used by recover/restore/expire-service, with real
    # IPC and receipt checks. No mocked resolver, binary or restoration result.
    for directory in (Path('/usr/local/bin'), runner):
        manager = shm.FleetAccess()
        manager.prepare(999, 985); manager.grant(); manager.close()
        restored = {}
        load('clockmaker-service', directory).restore_shm(journal, restored)
        assert restored['shm_restoration']['phase'] == 'restored'
        attachment(False)
    manager = shm.FleetAccess()
    manager.prepare(999, 985); manager.grant(); manager.close()
    binary = installed/'shm-access-native'
    unavailable = binary.with_name('shm-access-native.unavailable')
    binary.rename(unavailable)
    try:
        failed = {}
        try:
            recovery.restore_shm(journal, failed)
            raise AssertionError('missing installed helper accepted')
        except FileNotFoundError:
            assert 'shm_restoration_error' in failed
    finally:
        unavailable.rename(binary)
    recovery.restore_shm(journal, {})
    attachment(False)
    manager = shm.FleetAccess()
    attachment(False)
    assert manager.read()['restored']['mode'] == 0o600
    manager.prepare(999, 985); manager.grant()
    second = manager.new_attempt()
    manager.write(second, {'phase': 'bootstrap'})
    assert first != second and first.read_bytes() == original
    # PID/shmid coincidence is insufficient: identity sequence must still match.
    receipt = manager.read(); wrong = dict(receipt)
    wrong['before'] = dict(receipt['before'], seq=receipt['before']['seq']+1)
    manager.save(wrong)
    try:
        manager.restore()
        raise AssertionError('replacement identity accepted')
    except ValueError:
        pass
    manager.save(receipt); manager.restore(); attachment(False)
    manager.close()
    # Exercise supervisor finally/containment with the actual manager. Hardware
    # discovery and daemon workloads are substituted; no convergence is claimed.
    service = load('timeservice')
    startup = SimpleNamespace(argv=['/usr/local/sbin/ntpd'],
        tick=lambda process: (_ for _ in ()).throw(ValueError('partial or unexpected promotion membership')),
        finish=lambda reason: None, close=lambda: None)
    config = {'uart_device': '/dev/serial0',
        'gpsd': ['/usr/local/sbin/gpsd', '-N', '-n', '-s', '115200', '/dev/serial0', '/dev/pps0'],
        'ntpd': ['/usr/local/sbin/ntpd', '-n', '-m', '-u', '999:985'],
        'startup_gate': {'timeout_seconds': 30, 'matching_samples_per_source': 5,
                         'units': {'TOFF': 'NTP0', 'PPS': 'NTP2'}},
        'pps_startup': load('pps-startup').FLEET_POLICY}
    original_run, original_popen = subprocess.run, subprocess.Popen
    children = []
    def run(argv, **kwargs):
        if argv[0] == '/usr/bin/stty': return SimpleNamespace(returncode=0)
        return original_run(argv, **kwargs)
    def popen(argv, **kwargs):
        if argv[0] in ('/usr/local/sbin/gpsd', '/usr/local/sbin/ntpd'):
            child = original_popen(['/usr/bin/python3', '-c', 'import time; time.sleep(30)'])
            children.append(child)
            return child
        return original_popen(argv, **kwargs)
    with patch.object(service, 'shm_module', return_value=shm), \
            patch.object(service, 'check_startup'), \
            patch.object(service.subprocess, 'run', side_effect=run), \
            patch.object(service.subprocess, 'Popen', side_effect=popen), \
            patch.object(service.importlib.util, 'spec_from_file_location', return_value=SimpleNamespace(loader=SimpleNamespace(exec_module=lambda module: None))), \
            patch.object(service.importlib.util, 'module_from_spec', return_value=SimpleNamespace(Startup=lambda *a, **k: startup)):
        try:
            service.supervise(config)
            raise AssertionError('failed startup accepted')
        except ValueError as error:
            assert str(error) == 'partial or unexpected promotion membership'
    assert len(children) == 2 and all(child.poll() is not None for child in children)
    manager = shm.FleetAccess()
    assert manager.read()['phase'] == 'restored'
    attempts = [json.loads(path.read_bytes()) for path in manager.directory.glob('attempt-*.json')]
    assert any(row.get('phase') == 'failed' and row.get('shm_restoration', {}).get('phase') == 'restored'
               and len(row.get('children', [])) == 2 for row in attempts)
    attachment(False)
    assert first.read_bytes() == original
    assert libc.shmctl(before['shmid'], 0, None) == 0
    manager.close()
    print(json.dumps({'native_shm_grant_and_restore': True, 'dropped_uid': 999,
        'recovery_layouts': ['controller-source-only', 'installed-cli', 'two-file-runner'],
        'missing_installed_binary_rejected_with_receipt': True,
        'dropped_gid': 985, 'sample_bytes_unchanged': True, 'interrupted_grant_recovered': True,
        'attached_and_replaced_rejected': True, 'failure_survived_restart': True,
        'supervisor_failure_stopped_children_and_restored': True, 'target_startup_accepted': False}, sort_keys=True))


if __name__ == '__main__':
    main()
