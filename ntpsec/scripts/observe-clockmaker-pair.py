#!/usr/bin/python3
"""Bounded pre-activation GPSD pairing measurement; run in a reviewed systemd unit.

Uses the installed release and real pairing validator. Does not start NTP, alter
receiver settings, generate acceptance, or import historical operation inputs.
"""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import resource
import signal
import socket
import subprocess
import time


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


c = module('clockmaker')
s = module('clockmaker-service')
pairing = module('gpsd-pairing')
LIMIT = 8 * 1024 * 1024


def limit_output():
    resource.setrlimit(resource.RLIMIT_FSIZE, (LIMIT, LIMIT))


def complete_lines(path):
    with path.open('rb') as stream:
        raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError('measurement output bound exceeded: ' + path.name)
    return raw[:raw.rfind(b'\n') + 1].decode()


def credentials(pid):
    root = Path('/proc') / str(pid)
    if os.readlink(root / 'exe') != '/usr/local/sbin/gpsd':
        raise ValueError('unexpected GPSD executable')
    rows = dict(line.split(':', 1) for line in (root / 'status').read_text().splitlines())
    return {name.lower(): [int(i) for i in rows[name].split()] for name in ('Uid', 'Gid')}


def reap(children):
    failures = []
    for child in reversed(children):
        if child.poll() is None:
            child.terminate()
        try:
            child.wait(timeout=10)
        except subprocess.TimeoutExpired:
            child.kill()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                failures.append(child.pid)
    if failures:
        raise ValueError('child cleanup incomplete: ' + repr(failures))


def observe(release_path, checksum, output, seconds):
    if type(seconds) is not int or not 90 <= seconds <= 1800:
        raise ValueError('measurement duration must be 90..1800 seconds')
    if os.geteuid() != 0:
        raise ValueError('root required for device/SHM observation')
    s.protected(output.parent)
    s.protected(release_path)
    release = c.read_release(release_path, checksum)
    s.installed(release)
    c.require_no_package_applications()
    c.require_stopped_daemons()
    s.hardware({'uart_device': '/dev/serial0'})
    # Never attach to an already-running listener, including an unrelated one.
    with socket.socket() as listener:
        listener.bind(('127.0.0.1', 2947))
    output.mkdir(mode=0o700)
    boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    result = {'boot': boot, 'release_sha256': checksum, 'started_epoch': time.time(),
              'seconds': seconds, 'observed': False, 'time_service_accepted': False,
              'cleanup_complete': False, 'commands': [], 'error': None}
    s.save(output / 'result.json', result)
    children = []
    streams = []
    deadline = time.monotonic() + seconds

    def start(name, argv):
        result['commands'].append({'name': name, 'argv': argv})
        s.save(output / 'result.json', result)
        out = (output / (name + '.stdout')).open('xb')
        err = (output / (name + '.stderr')).open('xb')
        os.chmod(out.name, 0o600); os.chmod(err.name, 0o600)
        streams.extend((out, err))
        child = subprocess.Popen(argv, stdout=out, stderr=err, env=s.ENV,
                                 preexec_fn=limit_output)
        children.append(child)
        return child

    try:
        gpsd = start('gpsd', ['/usr/local/sbin/gpsd', '-b', '-N', '-n', '-s', '115200',
                              '/dev/serial0', '/dev/pps0'])
        ready = min(deadline, time.monotonic() + 15)
        while True:
            if gpsd.poll() is not None or time.monotonic() >= ready:
                raise ValueError('GPSD listener startup failed')
            try:
                with socket.create_connection(('127.0.0.1', 2947), timeout=1):
                    break
            except OSError:
                time.sleep(0.25)
        start('json', ['/usr/local/bin/gpspipe', '-B', '-w', '-P', '-x', str(seconds + 5),
                       '127.0.0.1:2947'])
        start('shm', ['/usr/local/bin/ntpshmmon', '-t', str(seconds + 5)])
        while time.monotonic() < deadline:
            if any(child.poll() is not None for child in children):
                raise ValueError('measurement child exited before completion')
            for stream in streams:
                if os.fstat(stream.fileno()).st_size > LIMIT:
                    raise ValueError('measurement stream bound exceeded')
            evidence = pairing.pairing_evidence(complete_lines(output / 'json.stdout'),
                                                complete_lines(output / 'shm.stdout'))
            result['pairing'] = evidence
            result['credentials'] = credentials(gpsd.pid)
            result['last_epoch'] = time.time()
            s.save(output / 'result.json', result)
            if evidence['observed']:
                if Path('/proc/sys/kernel/random/boot_id').read_text().strip() != boot:
                    raise ValueError('boot changed during measurement')
                result['observed'] = True
                break
            time.sleep(1)
        else:
            raise ValueError('pairing acquisition deadline exceeded')
    except BaseException as error:
        result['error'] = str(error)
        raise
    finally:
        try:
            reap(children)
            result['cleanup_complete'] = True
        except BaseException as error:
            result['cleanup_error'] = str(error)
            raise
        finally:
            result['returncodes'] = [child.poll() for child in children]
            result['finished_epoch'] = time.time()
            for stream in streams:
                stream.close()
            s.save(output / 'result.json', result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release', type=Path, required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--seconds', type=int, default=1800)
    args = parser.parse_args()
    def interrupted(signum, frame):
        raise InterruptedError('measurement interrupted: ' + str(signum))
    signal.signal(signal.SIGTERM, interrupted)
    print(json.dumps(observe(args.release, args.sha256, args.output, args.seconds)))


if __name__ == '__main__':
    main()
