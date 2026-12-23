"""W-023 disposable systemd test. No receiver, credentials or network."""
import importlib.util
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time


ROOT = Path('/run/w023')
SOURCE = Path('/source/receiver-operation.py')


def run(*args):
    return subprocess.check_output(args, text=True, timeout=12).strip()


def main(action):
    if (socket.gethostname() != 'w023-lab' or not Path('/run/.containerenv').is_file()
            or set(os.listdir('/sys/class/net')) != {'lo'} or Path('/dev/serial0').exists()):
        raise RuntimeError('requires isolated W-023 container')
    spec = importlib.util.spec_from_file_location('operation', SOURCE)
    op = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(op)
    t = op.t
    op.HERE = t.HERE = ROOT
    host = dict(boot=t.rb.BOOT.read_text().strip(), device='disposable')
    t.identity = lambda: host
    t.acq.idle = lambda: None  # No GPSD or UART in the container.
    if action in ('failed-worker', 'timeout', 'refused', 'late-failure'):
        ROOT.mkdir(mode=0o700)
        for name in ('receiver-operation.py', 'receiver-trial.py'):
            shutil.copyfile(__file__, ROOT / name)
        (ROOT / action).touch()
        t.put(ROOT, 'host.json', host)
        t.put(ROOT, 'sampler.json', dict(stage='test'))
        unit = Path('/run/systemd/system/timeservice.service')
        with unit.open('x') as stream:
            stream.write('[Service]\nType=exec\nExecStart=/usr/bin/sleep 90\n')
        run('systemd-analyze', 'verify', str(unit))
        if action == 'refused':
            (unit.parent / 'ntp-receiver-verification.service').symlink_to('/dev/null')
        run('systemctl', 'daemon-reload')
        run('systemctl', 'start', t.rb.SERVICE)
        props = t.recovery_properties(ROOT, runtime=3 if action == 'timeout' else 201600)
        run('systemd-run', '--unit=w023-worker', *('--property=' + p for p in props),
            '/usr/bin/python3', '-IB', str(ROOT / 'receiver-trial.py'), 'worker')
        cleanup = ROOT / 'cleanup'
        terminal = 'verification-failed.json' if action == 'refused' else 'verifier-exit.json'
        for _ in range(100):
            if (cleanup / terminal).exists():
                break
            time.sleep(.2)
        result = run('systemctl', 'show', 'w023-worker', '-p', 'Result', '--value')
        print(action, result, 'service', t.rb.state(), flush=True)
        assert (ROOT / 'mixed/stop.intent').is_file()
        window = t.get(cleanup, 'restart.json')
        assert result == ('timeout' if action == 'timeout' else 'exit-code')
        assert t.get(cleanup, 'service-started.json') == host
        if action == 'refused':
            assert t.rb.state() == 'active'
            assert window['service'] == run('systemctl', 'show', t.rb.SERVICE, '-p', 'InvocationID', '--value')
            assert t.get(cleanup, terminal)['observed'] < window['deadline']
            assert not any((cleanup / name).exists() for name in (
                'verification.intent', 'verifier-exit.json', 'local-health.json'))
            print('verified', action)
            return
        proof = t.get(cleanup, 'verifier-exit.json')
        print('verifier', proof['result'], proof['code'], proof['status'], flush=True)
        expected = action == 'failed-worker'
        if action == 'late-failure':
            assert (proof['result'], proof['code'], proof['status']) == ('exit-code', 'exited', '7')
            health = t.get(cleanup, 'local-health.json')
            assert health['service'] == window['service'] and t.rb.state() == 'active'
            try:
                op.require_exit(cleanup, host, window, health)
            except ValueError as error:
                assert str(error) == 'verifier exit not established'
            else:
                raise AssertionError('accepted abnormal exit')
            print('verified', action)
            return
        assert t.rb.state() == 'active' and window['deadline'] == window['start'] + 1920
        assert window['service'] == run('systemctl', 'show', t.rb.SERVICE, '-p', 'InvocationID', '--value')
        assert proof['window'] == window and proof['host'] == host
        assert proof['ended'] < window['deadline']
        assert proof['verifier'] == t.get(cleanup, 'verification.intent')['verifier']
        assert (proof['result'], proof['code'], proof['status']) == (
            ('success', 'exited', '0') if expected else ('exit-code', 'exited', '1'))
        assert (cleanup / 'local-health.json').exists() == expected
        assert (cleanup / 'verification-failed.json').exists() != expected
        print('verified', action)
    elif action == 'worker':
        if (ROOT / 'failed-worker').exists():
            fields = ('InvocationID,MainPID,KillMode,Restart,WorkingDirectory,'
                      'RuntimeMaxUSec,TimeoutStopUSec,ExecStopPost')
            data = run('systemctl', 'show', 'w023-worker', '-p', fields)
            op.armed(dict(line.split('=', 1) for line in data.splitlines()),
                     ROOT, os.environ['INVOCATION_ID'], baseline=True)
        t.put(ROOT, 'admission.json', dict(unit=os.environ['INVOCATION_ID'], host=host, digest='test'))
        t.put(t.stage(ROOT, 'mixed'), 'stop.intent', host)
        run('systemctl', 'stop', t.rb.SERVICE)
        if (ROOT / 'timeout').exists():
            time.sleep(60)
        sys.exit(7)
    elif action in ('recover', 'retain-exit'):
        def stage(path):
            if path != ROOT or Path.cwd() != ROOT or ROOT.stat().st_mode & 0o077:
                raise RuntimeError('unexpected test stage')
        t.check_stage = stage
        if action == 'recover':
            t.recover_unit(ROOT)
            t.launch_verification()
        else:
            t.retain_exit(ROOT)
    elif action == 'verify-recovery':
        def sample(*args):
            if (ROOT / 'timeout').exists():
                raise TimeoutError('simulated missing health evidence')
            return run('systemctl', 'show', t.rb.SERVICE, '-p', 'InvocationID', '--value')
        op.inputs = lambda policy: None
        op.sample = sample
        op.verify_recovery({}, host)
        if (ROOT / 'late-failure').exists():
            sys.exit(7)
    else:
        raise ValueError('unsupported test')


if __name__ == '__main__':
    main(sys.argv[1])
